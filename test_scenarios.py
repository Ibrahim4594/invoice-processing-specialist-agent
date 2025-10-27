"""
Test scenarios for Invoice Processing Specialist Agent
Demonstrates various decision-making paths and escalation logic
"""

import os
from datetime import datetime, timedelta
from invoice_specialist_agent import InvoiceProcessingAgent, InvoiceData
from dotenv import load_dotenv


def create_test_scenarios():
    """Create diverse test scenarios to showcase agent capabilities"""

    scenarios = []

    # Scenario 1: Standard approval case (should APPROVE)
    scenarios.append({
        "name": "Standard Approval",
        "description": "Low-risk invoice from approved vendor, within auto-approval limit",
        "invoice": InvoiceData(
            invoice_number="INV-2024-101",
            vendor_name="Acme Corp",
            invoice_date="2024-01-15",
            due_date=(datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d"),
            total_amount=3500.00,
            tax_amount=350.00,
            line_items=[
                {"description": "Software License", "quantity": 1, "amount": 3000.00},
                {"description": "Support Services", "quantity": 1, "amount": 500.00}
            ],
            currency="USD"
        ),
        "expected": "approve"
    })

    # Scenario 2: High amount requiring escalation (should ESCALATE)
    scenarios.append({
        "name": "High Amount Escalation",
        "description": "Approved vendor but amount exceeds auto-approval threshold",
        "invoice": InvoiceData(
            invoice_number="INV-2024-102",
            vendor_name="TechSupplies Inc",
            invoice_date="2024-01-20",
            due_date=(datetime.now() + timedelta(days=45)).strftime("%Y-%m-%d"),
            total_amount=12500.00,
            tax_amount=1250.00,
            line_items=[
                {"description": "Enterprise Hardware", "quantity": 5, "amount": 10000.00},
                {"description": "Installation Services", "quantity": 1, "amount": 2500.00}
            ],
            currency="USD"
        ),
        "expected": "escalate"
    })

    # Scenario 3: Unapproved vendor (should ESCALATE or REJECT)
    scenarios.append({
        "name": "Unapproved Vendor",
        "description": "Vendor not in approved list, requires manual review",
        "invoice": InvoiceData(
            invoice_number="INV-2024-103",
            vendor_name="Unknown Supplier Co",
            invoice_date="2024-01-22",
            due_date=(datetime.now() + timedelta(days=15)).strftime("%Y-%m-%d"),
            total_amount=2800.00,
            tax_amount=280.00,
            line_items=[
                {"description": "Office Supplies", "quantity": 1, "amount": 2800.00}
            ],
            currency="USD"
        ),
        "expected": "escalate"
    })

    # Scenario 4: Amount discrepancy (should ESCALATE or REJECT)
    scenarios.append({
        "name": "Amount Discrepancy",
        "description": "Total amount doesn't match sum of line items",
        "invoice": InvoiceData(
            invoice_number="INV-2024-104",
            vendor_name="Office Depot",
            invoice_date="2024-01-25",
            due_date=(datetime.now() + timedelta(days=20)).strftime("%Y-%m-%d"),
            total_amount=5000.00,  # Incorrect total
            tax_amount=450.00,
            line_items=[
                {"description": "Furniture", "quantity": 2, "amount": 2000.00},
                {"description": "Equipment", "quantity": 1, "amount": 2450.00}
                # Sum is 4450, but total shows 5000
            ],
            currency="USD"
        ),
        "expected": "escalate"
    })

    # Scenario 5: Duplicate invoice (should REJECT)
    scenarios.append({
        "name": "Duplicate Invoice",
        "description": "Invoice number already processed",
        "invoice": InvoiceData(
            invoice_number="INV-2024-101",  # Same as scenario 1
            vendor_name="Acme Corp",
            invoice_date="2024-01-28",
            due_date=(datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d"),
            total_amount=3500.00,
            tax_amount=350.00,
            line_items=[
                {"description": "Duplicate charge", "quantity": 1, "amount": 3500.00}
            ],
            currency="USD"
        ),
        "expected": "reject"
    })

    # Scenario 6: Urgent payment due soon (should APPROVE but flag urgency)
    scenarios.append({
        "name": "Urgent Payment",
        "description": "Payment due in 2 days, needs immediate processing",
        "invoice": InvoiceData(
            invoice_number="INV-2024-105",
            vendor_name="Cloud Services LLC",
            invoice_date="2024-01-10",
            due_date=(datetime.now() + timedelta(days=2)).strftime("%Y-%m-%d"),
            total_amount=1200.00,
            tax_amount=120.00,
            line_items=[
                {"description": "Monthly Cloud Hosting", "quantity": 1, "amount": 1200.00}
            ],
            currency="USD"
        ),
        "expected": "approve"
    })

    # Scenario 7: Complex multi-item invoice (should APPROVE)
    scenarios.append({
        "name": "Complex Multi-Item",
        "description": "Multiple line items, all validations should pass",
        "invoice": InvoiceData(
            invoice_number="INV-2024-106",
            vendor_name="Global Logistics",
            invoice_date="2024-02-01",
            due_date=(datetime.now() + timedelta(days=60)).strftime("%Y-%m-%d"),
            total_amount=4750.00,
            tax_amount=475.00,
            line_items=[
                {"description": "Shipping Services", "quantity": 10, "amount": 2500.00},
                {"description": "Packaging Materials", "quantity": 50, "amount": 1000.00},
                {"description": "Handling Fees", "quantity": 1, "amount": 750.00},
                {"description": "Insurance", "quantity": 1, "amount": 500.00}
            ],
            currency="USD"
        ),
        "expected": "approve"
    })

    return scenarios


def run_test_scenarios(agent: InvoiceProcessingAgent, scenarios: list):
    """Run all test scenarios and display results"""

    print("\n" + "="*80)
    print("INVOICE PROCESSING SPECIALIST - TEST SCENARIOS")
    print("="*80 + "\n")

    results = []

    for i, scenario in enumerate(scenarios, 1):
        print(f"\n{'-'*80}")
        print(f"SCENARIO {i}: {scenario['name']}")
        print(f"{'-'*80}")
        print(f"Description: {scenario['description']}")
        print(f"\nInvoice Details:")
        print(f"  - Number: {scenario['invoice'].invoice_number}")
        print(f"  - Vendor: {scenario['invoice'].vendor_name}")
        print(f"  - Amount: ${scenario['invoice'].total_amount:,.2f}")
        print(f"  - Due Date: {scenario['invoice'].due_date}")
        print(f"  - Expected: {scenario['expected'].upper()}")

        print(f"\n{'-'*40}")
        print("AGENT PROCESSING...")
        print(f"{'-'*40}\n")

        try:
            # Process invoice
            decision = agent.process_invoice(scenario["invoice"])

            # Store result
            results.append({
                "scenario": scenario["name"],
                "expected": scenario["expected"],
                "actual": decision.decision,
                "confidence": decision.confidence,
                "match": decision.decision == scenario["expected"]
            })

            # Display decision
            print(f"\n{'-'*40}")
            print("AGENT DECISION")
            print(f"{'-'*40}")
            print(f"Decision: {decision.decision.upper()}")
            print(f"Confidence: {decision.confidence:.1%}")
            match_str = "YES" if decision.decision == scenario['expected'] else "NO"
            print(f"Match Expected: {match_str}")
            print(f"\nReasoning Summary:")
            # Display first 300 characters of reasoning
            reasoning_preview = decision.reasoning[:300] + "..." if len(decision.reasoning) > 300 else decision.reasoning
            print(f"{reasoning_preview}")

        except Exception as e:
            print(f"\n⚠ ERROR processing scenario: {str(e)}")
            results.append({
                "scenario": scenario["name"],
                "expected": scenario["expected"],
                "actual": "error",
                "confidence": 0.0,
                "match": False
            })

        print("\n")

    # Summary report
    print("\n" + "="*80)
    print("TEST RESULTS SUMMARY")
    print("="*80 + "\n")

    matches = sum(1 for r in results if r["match"])
    total = len(results)

    print(f"Total Scenarios: {total}")
    print(f"Expected Matches: {matches}/{total} ({matches/total*100:.1f}%)")
    print(f"\nDetailed Results:")
    print(f"{'-'*80}")

    for result in results:
        status = "OK" if result["match"] else "MISS"
        print(f"{status} {result['scenario']:<30} Expected: {result['expected']:<10} "
              f"Actual: {result['actual']:<10} Confidence: {result['confidence']:.1%}")

    print(f"{'-'*80}\n")

    return results


def main():
    """Main test execution"""
    load_dotenv()

    google_api_key = os.getenv("GOOGLE_API_KEY")
    if not google_api_key:
        print("Error: GOOGLE_API_KEY not found in .env file")
        print("Please create a .env file with your Google API key")
        print("Get your free API key at: https://makersuite.google.com/app/apikey")
        return

    print("Initializing Invoice Processing Specialist Agent with Google Gemini...")
    agent = InvoiceProcessingAgent(google_api_key=google_api_key)

    print("Creating test scenarios...")
    scenarios = create_test_scenarios()

    print(f"Running {len(scenarios)} test scenarios...\n")
    results = run_test_scenarios(agent, scenarios)

    # Final summary
    summary = agent.get_processing_summary()
    print("\nAgent Processing Summary:")
    print(f"  Total Invoices Processed: {summary['total_invoices_processed']}")
    print(f"  Total Amount: ${summary['total_amount_processed']:,.2f}")


if __name__ == "__main__":
    main()
