"""Quick test with just 2 scenarios"""
import os
from datetime import datetime, timedelta
from invoice_specialist_agent import InvoiceProcessingAgent, InvoiceData
from dotenv import load_dotenv

load_dotenv()

google_api_key = os.getenv("GOOGLE_API_KEY")
if not google_api_key:
    print("Error: GOOGLE_API_KEY not found in .env file")
    exit(1)

print("Initializing Invoice Processing Specialist Agent...")
agent = InvoiceProcessingAgent(google_api_key=google_api_key)

# Test Scenario 1: Standard Approval
print("\n" + "="*60)
print("TEST 1: Standard Approval (Should APPROVE)")
print("="*60)

invoice1 = InvoiceData(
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
)

decision1 = agent.process_invoice(invoice1)
print(f"\nDecision: {decision1.decision.upper()}")
print(f"Expected: APPROVE")
print(f"Match: {'YES' if decision1.decision == 'approve' else 'NO'}")

# Test Scenario 2: High Amount (Should ESCALATE)
print("\n" + "="*60)
print("TEST 2: High Amount (Should ESCALATE)")
print("="*60)

invoice2 = InvoiceData(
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
)

decision2 = agent.process_invoice(invoice2)
print(f"\nDecision: {decision2.decision.upper()}")
print(f"Expected: ESCALATE")
print(f"Match: {'YES' if decision2.decision == 'escalate' else 'NO'}")

print("\n" + "="*60)
print(f"RESULTS: 2 tests completed")
print("="*60)
