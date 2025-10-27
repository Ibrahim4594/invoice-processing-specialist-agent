"""
Invoice Processing Specialist Agent
A UiPath SDK-powered agent that autonomously processes invoices with decision-making capabilities.
"""

import os
from typing import Dict, List, Optional, Any
from datetime import datetime
from pydantic import BaseModel, Field

from langchain.agents import AgentExecutor, create_react_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.tools import Tool

# UiPath SDK imports
try:
    from uipath_langchain.tools import UiPathTool
    from uipath_langchain.storage import UiPathStorage
except ImportError:
    print("Warning: UiPath SDK not installed. Install with: pip install uipath-langchain")


class InvoiceData(BaseModel):
    """Structured invoice data model"""
    invoice_number: str = Field(description="Unique invoice identifier")
    vendor_name: str = Field(description="Name of the vendor")
    invoice_date: str = Field(description="Date of invoice issuance")
    due_date: str = Field(description="Payment due date")
    total_amount: float = Field(description="Total invoice amount")
    line_items: List[Dict[str, Any]] = Field(default_factory=list, description="Invoice line items")
    tax_amount: float = Field(default=0.0, description="Tax amount")
    currency: str = Field(default="USD", description="Currency code")

class InvoiceDecision(BaseModel):
    """Agent decision output"""
    decision: str = Field(description="approve, escalate, or reject")
    confidence: float = Field(description="Confidence score 0-1")
    reasoning: str = Field(description="Explanation for the decision")
    flags: List[str] = Field(default_factory=list, description="Any issues detected")
    recommended_action: str = Field(description="Next steps")


class InvoiceProcessingAgent:
    """
    Specialist Agent for Invoice Processing

    Capabilities:
    - Extract data from invoice documents
    - Validate against business rules
    - Detect anomalies and duplicates
    - Make autonomous approval/escalation decisions
    - Provide clear reasoning for all decisions
    """

    def __init__(self, google_api_key: str, use_uipath: bool = True):
        self.google_api_key = google_api_key
        self.use_uipath = use_uipath

        # Configuration
        self.config = {
            "auto_approval_limit": float(os.getenv("AUTO_APPROVAL_LIMIT", "5000")),
            "escalation_threshold": float(os.getenv("INVOICE_AMOUNT_THRESHOLD", "10000")),
            "duplicate_check_enabled": os.getenv("DUPLICATE_CHECK_ENABLED", "true").lower() == "true"
        }

        # Initialize LLM - Using Google Gemini (FREE!)
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",  # Latest free Gemini model
            temperature=0.1,  # Low temperature for consistent decisions
            google_api_key=google_api_key
        )

        # Initialize storage for context
        self.processed_invoices: Dict[str, InvoiceData] = {}

        # Build agent
        self.agent_executor = self._build_agent()

    def _create_tools(self) -> List[Tool]:
        """Create tools for the agent"""

        def validate_vendor(vendor_name: str) -> str:
            """Validate vendor against approved vendor list"""
            # Simulated vendor database - expanded for better testing
            approved_vendors = [
                "Acme Corp", "TechSupplies Inc", "Office Depot",
                "Cloud Services LLC", "Global Logistics",
                "Microsoft Corporation", "Amazon Web Services",
                "Dell Technologies", "HP Inc", "Cisco Systems",
                "Oracle Corporation", "IBM", "SAP",
                "Adobe Inc", "Salesforce", "ServiceNow",
                "FedEx", "UPS", "DHL Express",
                "Staples", "Costco Wholesale", "Best Buy"
            ]

            if vendor_name in approved_vendors:
                return f"OK - Vendor '{vendor_name}' is approved and in good standing"
            else:
                return f"WARNING - Vendor '{vendor_name}' not found in approved vendor list - requires review"

        def check_duplicate(invoice_number: str) -> str:
            """Check if invoice has been processed before"""
            if not self.config["duplicate_check_enabled"]:
                return "Duplicate check disabled"

            if invoice_number in self.processed_invoices:
                prev = self.processed_invoices[invoice_number]
                return f"ALERT - DUPLICATE DETECTED: Invoice {invoice_number} was already processed (date: {prev.invoice_date}, amount: ${prev.total_amount})"
            else:
                return f"OK - No duplicate found for invoice {invoice_number}"

        def validate_amount(amount: float, line_items_total: float) -> str:
            """Validate that total matches sum of line items"""
            tolerance = 0.01  # Allow 1 cent difference for rounding

            if abs(amount - line_items_total) <= tolerance:
                return f"OK - Amount validation passed: ${amount:,.2f} matches line items total"
            else:
                diff = abs(amount - line_items_total)
                return f"ERROR - Amount discrepancy: Total ${amount:,.2f} differs from line items ${line_items_total:,.2f} by ${diff:.2f}"

        def check_business_rules(amount: float, vendor: str, days_until_due: int) -> str:
            """Check invoice against business rules"""
            issues = []
            warnings = []

            if amount > self.config["escalation_threshold"]:
                issues.append(f"Amount ${amount:,.2f} exceeds escalation threshold ${self.config['escalation_threshold']:,.2f}")

            if days_until_due < 0:
                issues.append(f"Invoice is OVERDUE by {abs(days_until_due)} days - CRITICAL")
            elif days_until_due < 3:
                warnings.append(f"Invoice due in {days_until_due} days - urgent processing needed")
            elif days_until_due < 7:
                warnings.append(f"Invoice due in {days_until_due} days - priority processing recommended")

            if amount <= 0:
                issues.append("Invalid amount: must be greater than zero")

            if amount > 50000:
                warnings.append(f"High-value invoice (${amount:,.2f}) - executive approval may be required")

            result = []
            if issues:
                result.append("CRITICAL Issues:\n" + "\n".join(f"  - {issue}" for issue in issues))
            if warnings:
                result.append("Warnings:\n" + "\n".join(f"  - {warn}" for warn in warnings))

            if not issues and not warnings:
                return "OK - All business rules passed"
            else:
                return "\n".join(result)

        def calculate_risk_score(amount: float, vendor_status: str, has_duplicates: bool) -> str:
            """Calculate risk score for the invoice"""
            risk_score = 0.0
            factors = []

            # Amount risk
            if amount > self.config["escalation_threshold"]:
                risk_score += 0.3
                factors.append("High amount")
            elif amount > self.config["auto_approval_limit"]:
                risk_score += 0.15
                factors.append("Moderate amount")

            # Vendor risk
            if "not found" in vendor_status.lower() or "requires review" in vendor_status.lower():
                risk_score += 0.4
                factors.append("Unapproved vendor")

            # Duplicate risk
            if has_duplicates:
                risk_score += 0.5
                factors.append("Duplicate invoice")

            risk_level = "HIGH" if risk_score > 0.5 else "MEDIUM" if risk_score > 0.2 else "LOW"

            return f"Risk Score: {risk_score:.2f} ({risk_level})\nFactors: {', '.join(factors) if factors else 'None'}"

        tools = [
            Tool(
                name="validate_vendor",
                func=validate_vendor,
                description="Validates if a vendor is in the approved vendor list. Input: vendor_name (string)"
            ),
            Tool(
                name="check_duplicate",
                func=check_duplicate,
                description="Checks if an invoice number has been processed before. Input: invoice_number (string)"
            ),
            Tool(
                name="validate_amount",
                func=lambda input_str: validate_amount(*[float(x.strip()) for x in input_str.split(",")]),
                description="Validates invoice total against line items sum. Input: 'total_amount,line_items_total' (comma-separated floats)"
            ),
            Tool(
                name="check_business_rules",
                func=lambda input_str: check_business_rules(
                    *[float(input_str.split(",")[0]),
                      input_str.split(",")[1].strip(),
                      int(input_str.split(",")[2])]
                ),
                description="Checks invoice against business rules. Input: 'amount,vendor,days_until_due' (comma-separated)"
            ),
            Tool(
                name="calculate_risk_score",
                func=lambda input_str: calculate_risk_score(
                    float(input_str.split("|")[0]),
                    input_str.split("|")[1],
                    input_str.split("|")[2].lower() == "true"
                ),
                description="Calculates risk score. Input: 'amount|vendor_status|has_duplicates' (pipe-separated)"
            )
        ]

        return tools

    def _build_agent(self) -> AgentExecutor:
        """Build the LangChain agent with tools and prompt"""

        tools = self._create_tools()

        # Create ReAct prompt for Gemini compatibility
        template = """You are an Invoice Processing Specialist Agent with autonomous decision-making capabilities.

Your responsibilities:
1. Extract and validate invoice data
2. Check for duplicates and vendor approval
3. Validate amounts and business rules
4. Calculate risk scores
5. Make autonomous decisions: approve, escalate, or reject
6. Provide clear reasoning for all decisions

Decision Guidelines:
- APPROVE: Low risk, all validations pass, amount ≤ ${auto_approval_limit}
- ESCALATE: Medium/high risk, validation warnings, amount > ${auto_approval_limit}, or uncertain
- REJECT: Critical failures (duplicates, invalid data, unauthorized vendor)

Always:
- Use tools to validate ALL aspects before deciding
- Explain your reasoning clearly
- Include confidence scores
- List any flags or concerns
- Recommend specific next actions

You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Begin!

Question: {input}
Thought:{agent_scratchpad}"""

        prompt = PromptTemplate.from_template(template)
        prompt = prompt.partial(auto_approval_limit=str(self.config["auto_approval_limit"]))

        agent = create_react_agent(self.llm, tools, prompt)

        agent_executor = AgentExecutor(
            agent=agent,
            tools=tools,
            verbose=True,
            max_iterations=15,
            handle_parsing_errors=True
        )

        return agent_executor

    def process_invoice(self, invoice_data: InvoiceData) -> InvoiceDecision:
        """
        Process an invoice and make an autonomous decision

        Args:
            invoice_data: Structured invoice information

        Returns:
            InvoiceDecision with decision, reasoning, and recommended actions
        """

        # Calculate days until due
        try:
            due_date = datetime.strptime(invoice_data.due_date, "%Y-%m-%d")
            days_until_due = (due_date - datetime.now()).days
        except:
            days_until_due = 30  # Default if date parsing fails

        # Calculate line items total
        line_items_total = sum(item.get("amount", 0) for item in invoice_data.line_items)

        # Prepare context for agent
        context = f"""
Process the following invoice and make a decision (approve/escalate/reject):

INVOICE DETAILS:
- Invoice Number: {invoice_data.invoice_number}
- Vendor: {invoice_data.vendor_name}
- Invoice Date: {invoice_data.invoice_date}
- Due Date: {invoice_data.due_date} ({days_until_due} days from now)
- Total Amount: ${invoice_data.total_amount} {invoice_data.currency}
- Tax Amount: ${invoice_data.tax_amount}
- Line Items Total: ${line_items_total}
- Number of Line Items: {len(invoice_data.line_items)}

VALIDATION REQUIRED:
1. Check if vendor is approved (use validate_vendor tool)
2. Check for duplicates (use check_duplicate tool)
3. Validate amount matches line items (use validate_amount tool)
4. Check business rules compliance (use check_business_rules tool)
5. Calculate overall risk score (use calculate_risk_score tool)

Based on ALL validation results, make your decision and provide:
- Decision (approve/escalate/reject)
- Confidence score (0.0-1.0)
- Clear reasoning
- List of any flags or concerns
- Recommended next action
"""

        # Execute agent
        result = self.agent_executor.invoke({"input": context})

        # Parse agent output into structured decision
        output = result["output"]

        # Improved parsing logic
        import re
        decision_type = "escalate"  # Default to safe option

        # Look for explicit "Decision: XXXX" pattern first
        decision_match = re.search(r'Decision:\s*(APPROVE|ESCALATE|REJECT)', output, re.IGNORECASE)
        if decision_match:
            decision_type = decision_match.group(1).lower()
        else:
            # Fallback to keyword search
            output_lower = output.lower()
            if "decision: approve" in output_lower or (output_lower.count("approve") > output_lower.count("escalate") and output_lower.count("approve") > output_lower.count("reject")):
                decision_type = "approve"
            elif "decision: reject" in output_lower or "reject" in output_lower:
                decision_type = "reject"
            elif "decision: escalate" in output_lower or "escalate" in output_lower:
                decision_type = "escalate"

        # Extract confidence (look for patterns like "confidence: 0.8" or "confidence score: 0.8")
        confidence = 0.75  # Default
        conf_match = re.search(r'confidence[:\s]+(?:score[:\s]+)?([0-9.]+)', output.lower())
        if conf_match:
            conf_value = float(conf_match.group(1))
            # Normalize if it's already a percentage (e.g., 95 instead of 0.95)
            confidence = conf_value if conf_value <= 1.0 else conf_value / 100.0

        # Store processed invoice
        if decision_type != "reject":
            self.processed_invoices[invoice_data.invoice_number] = invoice_data

        return InvoiceDecision(
            decision=decision_type,
            confidence=confidence,
            reasoning=output,
            flags=[],  # Would extract from output
            recommended_action=f"Invoice {invoice_data.invoice_number}: {decision_type.upper()}"
        )

    def get_processing_summary(self) -> Dict[str, Any]:
        """Get summary of processed invoices"""
        total_processed = len(self.processed_invoices)
        total_amount = sum(inv.total_amount for inv in self.processed_invoices.values())

        return {
            "total_invoices_processed": total_processed,
            "total_amount_processed": total_amount,
            "processed_invoice_numbers": list(self.processed_invoices.keys())
        }


def main():
    """Main execution function"""
    import json
    from dotenv import load_dotenv

    # Load environment variables
    load_dotenv()

    google_api_key = os.getenv("GOOGLE_API_KEY")
    if not google_api_key:
        print("Error: GOOGLE_API_KEY not found in environment")
        print("Get your free API key at: https://makersuite.google.com/app/apikey")
        return

    # Initialize agent
    print("\n" + "="*60)
    print("INVOICE PROCESSING SPECIALIST AGENT")
    print("Powered by UiPath SDK + LangChain + Google Gemini (FREE!)")
    print("="*60 + "\n")

    agent = InvoiceProcessingAgent(google_api_key=google_api_key)

    # Sample invoice for testing
    sample_invoice = InvoiceData(
        invoice_number="INV-2024-001",
        vendor_name="Acme Corp",
        invoice_date="2024-01-15",
        due_date="2024-02-15",
        total_amount=3500.00,
        tax_amount=350.00,
        line_items=[
            {"description": "Software License", "quantity": 1, "amount": 3000.00},
            {"description": "Support Services", "quantity": 1, "amount": 500.00}
        ],
        currency="USD"
    )

    print(f"\nProcessing Invoice: {sample_invoice.invoice_number}")
    print(f"Vendor: {sample_invoice.vendor_name}")
    print(f"Amount: ${sample_invoice.total_amount}\n")

    # Process invoice
    decision = agent.process_invoice(sample_invoice)

    # Display results
    print("\n" + "="*60)
    print("AGENT DECISION")
    print("="*60)
    print(f"\nDecision: {decision.decision.upper()}")
    print(f"Confidence: {decision.confidence:.2%}")
    print(f"\nReasoning:\n{decision.reasoning}")
    print(f"\nRecommended Action: {decision.recommended_action}")
    print("\n" + "="*60 + "\n")

    # Summary
    summary = agent.get_processing_summary()
    print("Processing Summary:")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
