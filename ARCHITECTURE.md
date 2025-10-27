# Invoice Processing Specialist Agent - Architecture

## System Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    INVOICE RECEIPT LAYER                         │
│  Email | Portal | API | Scanned Documents                       │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│                  DATA EXTRACTION LAYER                           │
│  OCR | Form Recognition | UiPath Document Understanding         │
└────────────────────┬────────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────────┐
│         🤖 INVOICE PROCESSING SPECIALIST AGENT 🤖                │
│━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━│
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              Google Gemini 2.0 Flash (FREE!)             │  │
│  │              LangChain ReAct Agent Pattern               │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                   5 VALIDATION TOOLS                      │  │
│  │                                                           │  │
│  │  1️⃣  validate_vendor                                      │  │
│  │      ├─ Check against 22 approved vendors                │  │
│  │      └─ Return: OK / WARNING                             │  │
│  │                                                           │  │
│  │  2️⃣  check_duplicate                                      │  │
│  │      ├─ Search invoice history                           │  │
│  │      └─ Return: OK / ALERT                               │  │
│  │                                                           │  │
│  │  3️⃣  validate_amount                                      │  │
│  │      ├─ Compare total vs line items                      │  │
│  │      └─ Return: OK / ERROR                               │  │
│  │                                                           │  │
│  │  4️⃣  check_business_rules                                 │  │
│  │      ├─ Verify thresholds, due dates                     │  │
│  │      └─ Return: OK / CRITICAL / Warnings                 │  │
│  │                                                           │  │
│  │  5️⃣  calculate_risk_score                                 │  │
│  │      ├─ Assess multiple risk factors                     │  │
│  │      └─ Return: LOW / MEDIUM / HIGH (0.0-1.0)            │  │
│  │                                                           │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                  DECISION ENGINE                          │  │
│  │                                                           │  │
│  │  Input: All validation results                           │  │
│  │  Process: Reasoning with confidence scoring              │  │
│  │  Output: APPROVE | ESCALATE | REJECT                     │  │
│  │                                                           │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │              STRUCTURED OUTPUT                            │  │
│  │                                                           │  │
│  │  • Decision: approve / escalate / reject                 │  │
│  │  • Confidence: 0.0 - 1.0 (0% - 100%)                     │  │
│  │  • Reasoning: Detailed explanation                       │  │
│  │  • Flags: List of concerns                               │  │
│  │  • Recommended Action: Next steps                        │  │
│  │                                                           │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
└────────────────────┬────────────────────────────────────────────┘
                     │
        ┌────────────┼────────────┐
        │            │            │
        ▼            ▼            ▼
    APPROVE      ESCALATE      REJECT
        │            │            │
        ▼            ▼            ▼
┌──────────┐  ┌──────────┐  ┌──────────┐
│ Payment  │  │  Human   │  │  Vendor  │
│Processing│  │  Review  │  │  Notice  │
│  Queue   │  │  Queue   │  │  & Fix   │
└──────────┘  └──────────┘  └──────────┘
```

## Data Flow

### Input: InvoiceData Object
```python
{
    "invoice_number": "INV-2024-001",
    "vendor_name": "Acme Corp",
    "invoice_date": "2024-01-15",
    "due_date": "2024-02-15",
    "total_amount": 3500.00,
    "tax_amount": 350.00,
    "line_items": [...],
    "currency": "USD"
}
```

### Processing Steps

1. **Agent Receives Context**
   - Formats invoice data
   - Calculates derived metrics (days until due)
   - Prepares validation context

2. **Tool Execution (Autonomous)**
   - Agent decides which tools to use
   - Executes tools in logical order
   - Collects all validation results

3. **Reasoning Phase**
   - Analyzes all tool outputs
   - Applies decision criteria
   - Determines confidence level
   - Generates explanation

4. **Decision Output**
   - Structured InvoiceDecision object
   - Ready for downstream processing

### Output: InvoiceDecision Object
```python
{
    "decision": "approve",
    "confidence": 0.95,
    "reasoning": "All validations passed...",
    "flags": [],
    "recommended_action": "Process for payment"
}
```

## Technology Stack

### Core Components

| Component | Technology | Purpose |
|-----------|-----------|---------|
| AI Model | Google Gemini 2.0 Flash | Reasoning & decision-making |
| Framework | LangChain | Agent orchestration |
| Pattern | ReAct | Tool-based reasoning |
| Language | Python 3.9+ | Implementation |
| Validation | Pydantic | Type safety |
| Config | python-dotenv | Environment management |

### UiPath Integration Points

| Feature | Implementation |
|---------|---------------|
| Context Grounding | Access to org data (vendors, policies) |
| Storage | Invoice history for duplicate detection |
| Tools | Connect to UiPath activities |
| Monitoring | Agent traces in Orchestrator |

## Decision Logic

### Approval Path (AUTO-APPROVE)
```
ALL conditions must be TRUE:
├─ Amount ≤ $5,000 ✓
├─ Vendor approved ✓
├─ No duplicates ✓
├─ Amount matches line items ✓
├─ Business rules pass ✓
└─ Risk score < 0.2 (LOW) ✓
   → APPROVE (Confidence: 90-100%)
```

### Escalation Path
```
ANY condition is TRUE:
├─ Amount > $5,000 but < $10,000
├─ Vendor not approved
├─ Validation warnings
├─ Risk score 0.2-0.5 (MEDIUM)
├─ Due date < 3 days (urgent)
└─ Confidence < 0.8 (uncertain)
   → ESCALATE (Confidence: 70-90%)
```

### Rejection Path
```
ANY critical condition is TRUE:
├─ Duplicate invoice detected
├─ Amount > $10,000 (out of scope)
├─ Invalid data (negative, missing)
├─ Risk score > 0.5 (HIGH)
└─ Fraud indicators present
   → REJECT (Confidence: 80-100%)
```

## Risk Scoring Algorithm

```python
risk_score = 0.0

# Amount risk
if amount > $10,000:
    risk_score += 0.3
elif amount > $5,000:
    risk_score += 0.15

# Vendor risk
if vendor not approved:
    risk_score += 0.4

# Duplicate risk
if duplicate detected:
    risk_score += 0.5

# Classification
if risk_score > 0.5:
    return "HIGH"
elif risk_score > 0.2:
    return "MEDIUM"
else:
    return "LOW"
```

## Scalability

### Current Performance
- Processing time: <1 second per invoice
- Concurrent capacity: 10+ invoices
- Memory usage: ~200MB
- Accuracy: 85-100% (scenario dependent)

### Production Scaling
- Can handle: 5,000+ invoices/month
- Horizontal scaling: Multiple agent instances
- Async processing: Queue-based architecture
- Monitoring: UiPath Orchestrator integration

## Security & Compliance

### Data Protection
- No PII storage in agent
- API keys in environment variables
- Audit trails for all decisions
- Configurable retention policies

### Compliance Features
- Explainable decisions (SOX, GDPR)
- Confidence scoring for risk assessment
- Full validation trails
- Human-in-the-loop for critical cases

## Future Enhancements

### Phase 2 (Production)
1. OCR integration for PDF invoices
2. Multi-currency support
3. ML-based fraud detection
4. Email integration
5. ERP direct posting

### Phase 3 (Advanced)
1. Learning from human decisions
2. Predictive risk modeling
3. Automated vendor onboarding
4. Advanced anomaly detection
5. Real-time dashboards

---

**Architecture designed for:**
- ✅ Reliability
- ✅ Scalability
- ✅ Maintainability
- ✅ Explainability
- ✅ Production readiness
