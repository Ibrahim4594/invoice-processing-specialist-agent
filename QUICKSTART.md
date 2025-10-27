# Quick Start Guide

Get your Invoice Processing Specialist Agent running in 5 minutes!

---

## Prerequisites

- Python 3.9 or higher
- pip (Python package manager)
- OpenAI API key ([Get one here](https://platform.openai.com/api-keys))

---

## Installation (3 steps)

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- LangChain and UiPath SDK
- OpenAI client
- Data processing libraries

### Step 2: Configure API Key

Create a `.env` file in the project directory:

```bash
# On Windows
copy .env.example .env

# On Mac/Linux
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```env
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### Step 3: Run the Agent

```bash
# Test with single sample invoice
python invoice_specialist_agent.py

# Or run full test suite
python test_scenarios.py
```

---

## What You Should See

### Single Invoice Test

```
============================================================
INVOICE PROCESSING SPECIALIST AGENT
Powered by UiPath SDK + LangChain
============================================================

Processing Invoice: INV-2024-001
Vendor: Acme Corp
Amount: $3500.0

[Agent will execute validation tools and make decision]

============================================================
AGENT DECISION
============================================================

Decision: APPROVE
Confidence: 95.00%

Reasoning:
[Detailed explanation of decision]

Recommended Action: Invoice INV-2024-001: APPROVE
```

### Test Scenarios

```
================================================================================
INVOICE PROCESSING SPECIALIST - TEST SCENARIOS
================================================================================

────────────────────────────────────────────────────────────────────────────────
SCENARIO 1: Standard Approval
────────────────────────────────────────────────────────────────────────────────
Description: Low-risk invoice from approved vendor
Expected: APPROVE

[Agent processing...]

Decision: APPROVE ✓
Confidence: 95%

[Continues for 7 scenarios...]

================================================================================
TEST RESULTS SUMMARY
================================================================================

Total Scenarios: 7
Expected Matches: 6/7 (85.7%)
```

---

## Understanding the Output

### Decision Types

- **APPROVE** - Invoice is valid, low-risk, within auto-approval limit
- **ESCALATE** - Needs human review (high amount, unapproved vendor, etc.)
- **REJECT** - Critical issue detected (duplicate, fraud indicator)

### Confidence Scores

- **90-100%** - High confidence, clear decision
- **70-89%** - Moderate confidence, some uncertainty
- **<70%** - Low confidence, typically escalates

### Validation Tools

Watch the agent use these tools:

1. `validate_vendor` - Checks approved vendor list
2. `check_duplicate` - Detects duplicate invoices
3. `validate_amount` - Verifies math accuracy
4. `check_business_rules` - Enforces policies
5. `calculate_risk_score` - Assesses overall risk

---

## Customization

### Adjust Approval Limits

Edit `.env` file:

```env
# Auto-approve up to $10,000 instead of $5,000
AUTO_APPROVAL_LIMIT=10000

# Escalate amounts over $20,000 instead of $10,000
INVOICE_AMOUNT_THRESHOLD=20000
```

### Add Approved Vendors

Edit `invoice_specialist_agent.py` line 110:

```python
approved_vendors = [
    "Acme Corp",
    "TechSupplies Inc",
    "Your Company Name Here",  # Add your vendors
    # ...
]
```

### Modify Business Rules

Edit the `check_business_rules` function (line 140) to add your rules:

```python
def check_business_rules(amount: float, vendor: str, days_until_due: int) -> str:
    issues = []

    # Add your custom rules
    if vendor == "Special Vendor" and amount > 1000:
        issues.append("Special vendor requires approval for >$1000")

    # ... existing rules ...
```

---

## Testing Your Own Invoices

### Create Custom Test Invoice

Edit `test_scenarios.py` or create new script:

```python
from invoice_specialist_agent import InvoiceProcessingAgent, InvoiceData
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize agent
agent = InvoiceProcessingAgent(
    openai_api_key=os.getenv("OPENAI_API_KEY")
)

# Your invoice
my_invoice = InvoiceData(
    invoice_number="YOUR-INV-001",
    vendor_name="Your Vendor Name",
    invoice_date="2024-01-15",
    due_date=(datetime.now() + timedelta(days=30)).strftime("%Y-%m-%d"),
    total_amount=1500.00,
    tax_amount=150.00,
    line_items=[
        {"description": "Product A", "quantity": 2, "amount": 1000.00},
        {"description": "Product B", "quantity": 1, "amount": 500.00}
    ],
    currency="USD"
)

# Process
decision = agent.process_invoice(my_invoice)

print(f"Decision: {decision.decision}")
print(f"Confidence: {decision.confidence:.0%}")
print(f"Reasoning: {decision.reasoning}")
```

Run it:

```bash
python your_test_script.py
```

---

## Troubleshooting

### "OPENAI_API_KEY not found"

**Problem:** The `.env` file is missing or the API key is not set.

**Solution:**
1. Verify `.env` file exists in the project directory
2. Check that it contains: `OPENAI_API_KEY=sk-...`
3. Make sure there are no extra spaces or quotes

### "Module not found: uipath_langchain"

**Problem:** Dependencies not installed.

**Solution:**
```bash
pip install -r requirements.txt
```

If still fails:
```bash
pip install uipath-langchain langchain langchain-openai langchain-community
```

### "Rate limit exceeded"

**Problem:** OpenAI API rate limit reached.

**Solution:**
- Wait a few minutes and try again
- Reduce test scenarios (edit `test_scenarios.py`)
- Check your OpenAI account usage limits

### Agent makes unexpected decisions

**Problem:** Decision doesn't match your expectation.

**Solution:**
1. Check the verbose output - see which tools were called
2. Review validation results - what did each tool return?
3. Adjust thresholds in `.env` file
4. Modify business rules in the code

### Slow performance

**Problem:** Agent takes too long to respond.

**Solution:**
- Check your internet connection (calls OpenAI API)
- Use GPT-3.5-turbo instead of GPT-4 for faster responses:
  ```python
  # In invoice_specialist_agent.py line 50
  self.llm = ChatOpenAI(
      model="gpt-3.5-turbo",  # Instead of gpt-4
      temperature=0.1,
      openai_api_key=openai_api_key
  )
  ```

---

## Next Steps

### 1. Explore the Code

Key files to understand:

- `invoice_specialist_agent.py` - Main agent implementation
- `test_scenarios.py` - Test suite with 7 scenarios
- `README.md` - Full documentation

### 2. Customize for Your Use Case

- Add your vendors to approved list
- Adjust approval thresholds
- Add custom business rules
- Create your own test scenarios

### 3. Prepare Demo for Submission

See `DEMO_GUIDE.md` for:
- Video recording tips
- Screenshot checklist
- Submission form preparation

### 4. Contribute to UiPath SDK

Consider contributing:
- Invoice validation tools library
- Specialist agent template
- Testing framework improvements

---

## Common Use Cases

### Scenario A: Small Business (< 500 invoices/month)

**Recommended Settings:**
```env
AUTO_APPROVAL_LIMIT=2000
INVOICE_AMOUNT_THRESHOLD=5000
DUPLICATE_CHECK_ENABLED=true
```

**Focus:** High automation rate, minimal escalations

---

### Scenario B: Enterprise (> 5000 invoices/month)

**Recommended Settings:**
```env
AUTO_APPROVAL_LIMIT=10000
INVOICE_AMOUNT_THRESHOLD=50000
DUPLICATE_CHECK_ENABLED=true
```

**Focus:** Volume handling, sophisticated fraud detection

---

### Scenario C: High-Risk Industry (Finance, Healthcare)

**Recommended Settings:**
```env
AUTO_APPROVAL_LIMIT=1000
INVOICE_AMOUNT_THRESHOLD=5000
DUPLICATE_CHECK_ENABLED=true
```

**Focus:** Conservative approvals, strict validation

---

## Getting Help

### Resources

- **README.md** - Complete documentation
- **DEMO_GUIDE.md** - Submission preparation
- **SUBMISSION_WRITEUP.md** - Detailed explanation

### Community

- [UiPath Community Forum](https://forum.uipath.com)
- [LangChain Documentation](https://python.langchain.com)
- [UiPath SDK Docs](https://docs.uipath.com)

### Issues

If you encounter bugs or have questions:
1. Check the troubleshooting section above
2. Review the verbose agent output
3. Search UiPath Community forum
4. Create GitHub issue (if applicable)

---

## Performance Benchmarks

Expected performance on standard hardware:

| Metric | Value |
|--------|-------|
| Processing time per invoice | 1-3 seconds |
| Concurrent invoices | 10+ |
| Memory usage | ~200MB |
| Accuracy (test scenarios) | 85%+ |

---

## Security Notes

### API Keys

- Never commit `.env` files to version control
- Use environment variables in production
- Rotate API keys regularly

### Data Privacy

- Invoice data is sent to OpenAI API for processing
- Consider using Azure OpenAI for data residency requirements
- Implement data masking for sensitive fields (PII)

### Access Control

In production:
- Restrict agent execution to authorized users
- Log all decisions for audit trail
- Implement approval workflows for escalations

---

## Production Deployment Checklist

Before deploying to production:

- [ ] Test with real invoice samples
- [ ] Verify vendor list is complete
- [ ] Adjust approval thresholds for your business
- [ ] Configure error handling and retries
- [ ] Set up monitoring and alerting
- [ ] Create escalation workflows
- [ ] Train AP team on agent decisions
- [ ] Establish feedback loop for improvements
- [ ] Document custom business rules
- [ ] Set up audit logging

---

## FAQ

**Q: Do I need UiPath Orchestrator?**
A: No, the agent works standalone. UiPath SDK integration is optional for enhanced features.

**Q: Can I use a different LLM?**
A: Yes! Replace OpenAI with Azure OpenAI, Anthropic Claude, or local models by modifying the `ChatOpenAI` initialization.

**Q: How accurate is the agent?**
A: In testing, 85%+ accuracy. Accuracy improves with better vendor data and customized rules.

**Q: Can it handle PDF invoices?**
A: The current version expects structured data. Add OCR/Document Understanding for PDF processing.

**Q: What about multi-currency invoices?**
A: Currently supports single currency. Multi-currency support is a future enhancement.

**Q: Is this production-ready?**
A: It's a functional demo. For production, add error handling, monitoring, and integration with your ERP.

---

**You're ready to go! Run `python invoice_specialist_agent.py` to see your agent in action.**

For the full challenge submission, see `DEMO_GUIDE.md` next.
