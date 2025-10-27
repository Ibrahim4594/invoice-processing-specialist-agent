# Demo Guide for UiPath Challenge Submission

Complete guide for creating your submission materials

---

## Video Demo Script (3-5 minutes)

### Setup Before Recording

1. **Environment Check**
   ```bash
   python --version  # Should be 3.9+
   pip list | grep langchain  # Verify installations
   ```

2. **Test Run**
   ```bash
   python test_scenarios.py  # Ensure everything works
   ```

3. **Screen Recording Setup**
   - Use OBS Studio, Loom, or similar
   - Enable FaceCam in corner
   - Set resolution to 1080p minimum
   - Test audio levels

### Recommended Script

**[00:00-00:30] INTRODUCTION**

> "Hi! I'm [Your Name], and this is my submission for the UiPath Specialist Coded Agent SDK Challenge. I've built an Invoice Processing Specialist Agent that autonomously handles invoice validation and decision-making using UiPath SDK and LangChain."

**Show:** Title slide or code editor with project open

---

**[00:30-01:15] PROBLEM & SOLUTION**

> "In Accounts Payable departments, invoice processing is a major bottleneck. Teams manually review thousands of invoices, checking for duplicates, validating amounts, and verifying vendors. This agent automates that entire process."
>
> "It's a specialist agent because it focuses specifically on the invoice processing domain. It can reason about invoice validity, detect fraud, assess risk, and make autonomous approve-escalate-reject decisions."

**Show:** README overview section, architecture diagram

---

**[01:15-02:15] ARCHITECTURE & CAPABILITIES**

> "The agent uses LangChain as the orchestration framework and integrates with UiPath SDK for context grounding and storage. It has five specialized validation tools:"

Walk through code briefly:

1. `validate_vendor` - "Checks against approved vendor list"
2. `check_duplicate` - "Detects previously processed invoices"
3. `validate_amount` - "Ensures math adds up"
4. `check_business_rules` - "Validates company policies"
5. `calculate_risk_score` - "Assesses overall risk"

**Show:** `invoice_specialist_agent.py` lines 95-180 (tools section)

---

**[02:15-03:30] LIVE DEMO - THREE SCENARIOS**

**Scenario 1: Standard Approval (60s)**

> "Let's see it in action. First, a standard invoice from an approved vendor, $3,500, all validations should pass."

```bash
python test_scenarios.py
```

**Show:**
- Agent receiving invoice
- Tools being executed
- Decision reasoning
- **APPROVE** decision with confidence score

Point out:
- "Notice it checked the vendor, looked for duplicates, validated the amount"
- "High confidence, clear reasoning"

---

**Scenario 2: High Amount Escalation (45s)**

> "Now let's try a $12,500 invoice. This exceeds our auto-approval limit, so the agent should escalate responsibly."

**Show:**
- Same validation process
- **ESCALATE** decision
- Reasoning explains why (amount threshold)

Point out:
- "The agent knows its limits"
- "Provides clear reasoning for escalation"

---

**Scenario 3: Duplicate Detection (45s)**

> "Finally, let's submit the same invoice number again. Watch how it detects the duplicate."

**Show:**
- Duplicate check tool triggers
- **REJECT** decision
- Fraud prevention in action

Point out:
- "Critical for preventing duplicate payments"
- "Automatic fraud detection"

---

**[03:30-04:00] RESULTS & IMPACT**

> "In testing across seven scenarios, the agent achieves 85%+ decision accuracy. It handles standard cases autonomously while escalating edge cases responsibly. This could process 5,000+ invoices monthly, reducing manual review time by 80%."

**Show:** Test results summary from terminal

---

**[04:00-04:30] UIPATH SDK INTEGRATION**

> "The agent leverages UiPath SDK for context grounding, accessing organizational data and policies. It integrates seamlessly into the broader UiPath automation ecosystem, providing structured outputs that flow into payment processing."

**Show:** Code sections with UiPath SDK imports and integration points

---

**[04:30-05:00] CLOSING**

> "This agent demonstrates autonomous decision-making, responsible escalation, and explainable AI - all key requirements for a specialist agent. It addresses real business value in the financial operations domain. Thank you for watching, and I'm excited to contribute to the UiPath Coded Agents community!"

**Show:** Final summary or README

---

## Screenshot Checklist

Capture these 8 essential screenshots:

### 1. Project Structure
**Filename:** `01_project_structure.png`
**Show:** File explorer with all project files visible

### 2. Agent Configuration
**Filename:** `02_agent_config.png`
**Show:** `.env` file and configuration settings

### 3. Agent Architecture Code
**Filename:** `03_agent_architecture.png`
**Show:** Main agent class with tools defined (lines 90-180)

### 4. Tool Execution - Vendor Validation
**Filename:** `04_tool_vendor_validation.png`
**Show:** Terminal output showing validate_vendor tool in action

### 5. Tool Execution - Duplicate Check
**Filename:** `05_tool_duplicate_check.png`
**Show:** Terminal output showing duplicate detection

### 6. Agent Decision - Approve
**Filename:** `06_decision_approve.png`
**Show:** Full approve decision with reasoning

### 7. Agent Decision - Escalate
**Filename:** `07_decision_escalate.png`
**Show:** Escalation decision with explanation

### 8. Test Results Summary
**Filename:** `08_test_results.png`
**Show:** Complete test scenario results with success rates

### 9. UiPath Agent Traces (if available)
**Filename:** `09_uipath_traces.png`
**Show:** Agent execution traces in UiPath platform

---

## Testing Checklist

Before recording your demo, verify:

- [ ] All dependencies installed successfully
- [ ] `.env` file configured with valid API key
- [ ] Agent runs without errors on sample invoice
- [ ] Test scenarios complete successfully
- [ ] All 7 test cases produce reasonable decisions
- [ ] Terminal output is readable (good font size)
- [ ] Code is clean and well-commented

---

## Recording Tips

### Visual Quality

- **Clean your desktop** - Close unnecessary applications
- **Use dark theme** - Easier to read on video
- **Increase font size** - Terminal: 14-16pt, Editor: 12-14pt
- **Hide sensitive info** - API keys, personal data
- **Good lighting** - For FaceCam

### Audio Quality

- **Quiet environment** - No background noise
- **Quality microphone** - Built-in laptop mic is OK
- **Test audio levels** - Not too loud or quiet
- **Speak clearly** - Pace yourself, don't rush

### Engagement

- **Show enthusiasm** - You're excited about your project!
- **Point out key features** - Use cursor to highlight
- **Explain "why"** - Not just "what" but "why it matters"
- **Professional but friendly** - Smile on camera

---

## Submission Form Preparation

Before submitting, prepare these materials:

### 1. Description Write-up

**Specialist Agent Scope:**
> The Invoice Processing Specialist Agent autonomously handles invoice validation, fraud detection, and approval decisions within an Accounts Payable automation workflow. It specializes in the financial operations domain.

**Automation Context:**
> This agent fits into a larger AP automation that receives invoices from various sources (email, portal, API). The agent validates and decides on each invoice, routing approved invoices to payment processing and escalating exceptions to human reviewers.

**How It Achieves Purpose:**
> The agent uses five specialized validation tools to check vendor approval, detect duplicates, validate amounts, enforce business rules, and assess risk. It combines these validations with GPT-4 reasoning to make autonomous approve/escalate/reject decisions with explainable justification.

### 2. Relevant Sample PR

If contributing to uipath-langchain-python:

**Proposed Contribution:**
- Invoice validation tools library
- Specialist agent template
- Testing framework for scenario-based evaluation

**PR Description:**
> Adds reusable invoice processing tools and specialist agent pattern for financial automation use cases. Includes validation functions, decision logic, and test scenarios.

### 3. Demo Video Link

Upload to:
- YouTube (unlisted or public)
- Loom
- Google Drive (with public viewing access)

**Video Title:** "Invoice Processing Specialist Agent - UiPath SDK Challenge"

**Video Description:**
> Autonomous AI agent for invoice processing using UiPath SDK + LangChain. Demonstrates intelligent decision-making, fraud detection, and responsible escalation. Built for the UiPath Specialist Coded Agent SDK Challenge 2024.

### 4. GitHub Repository (Recommended)

Create public repository with:
- All project files
- README.md
- Demo guide
- License file

**Repository Name:** `uipath-invoice-specialist-agent`

**Repository Description:**
> Autonomous invoice processing specialist agent built with UiPath SDK and LangChain for the UiPath Coded Agent Challenge

---

## Submission Timeline

**Week Before Deadline:**

- [ ] Complete all code
- [ ] Run full testing suite
- [ ] Capture all screenshots
- [ ] Write submission text

**3 Days Before Deadline:**

- [ ] Record demo video
- [ ] Edit video (add titles, captions if needed)
- [ ] Upload video to platform
- [ ] Create GitHub repository

**1 Day Before Deadline:**

- [ ] Fill out submission form
- [ ] Verify all links work
- [ ] Test video playback
- [ ] Submit to forum under "Coded Agents with UiPath SDK"

**After Submission:**

- [ ] Verify submission appears on forum
- [ ] Check that all materials are accessible
- [ ] Prepare for community voting period

---

## Community Voting Tips

During the voting period (Nov 5-16):

1. **Share your submission** on social media
   - LinkedIn with #UiPath #CodedAgents
   - Twitter/X with video demo clip
   - UiPath Community forum

2. **Engage with other submissions**
   - Watch other demos
   - Provide constructive feedback
   - Build community connections

3. **Answer questions**
   - Monitor your submission thread
   - Respond to comments
   - Provide additional details if requested

---

## Judging Preparation

Be ready to explain:

### Goal Achievement (25%)
- How does your agent solve the invoice processing problem?
- What decisions can it make autonomously?
- How does it handle edge cases?

### Implementation Quality (20%)
- Why did you choose this architecture?
- How is the code maintainable and extensible?
- What error handling is implemented?

### UiPath SDK Usage (30%)
- How does it integrate with UiPath platform?
- What SDK features are leveraged?
- How could this contribute back to SDK?

### Decision-Making & Explainability (15%)
- How does the agent reason about decisions?
- What makes its decisions explainable?
- When does it escalate vs. decide autonomously?

### Integration Quality (10%)
- How does it fit into broader automation?
- What inputs does it accept?
- What outputs does it provide for downstream processes?

---

## Success Metrics

Your submission should demonstrate:

- **Autonomy** - Makes decisions without human intervention
- **Reliability** - Consistent, accurate decisions
- **Explainability** - Clear reasoning for every decision
- **Responsibility** - Knows when to escalate
- **Integration** - Fits into end-to-end workflow
- **Real-world value** - Solves actual business problem

---

## Additional Resources

### Video Examples
- [Sample demo video](https://community.uipath.com) - Reference format

### UiPath Documentation
- [UiPath SDK Docs](https://docs.uipath.com)
- [Agent Traces Guide](https://docs.uipath.com/orchestrator/automation-cloud/latest/user-guide/agent-traces)

### LangChain Resources
- [LangChain Agents Guide](https://python.langchain.com/docs/modules/agents/)
- [LangChain Tools](https://python.langchain.com/docs/modules/agents/tools/)

---

## Questions Before Submitting?

Common questions:

**Q: How long should the video be?**
A: 3-5 minutes is ideal. Max 10 minutes.

**Q: Do I need to use UiPath Orchestrator?**
A: Not required but highly recommended to show platform integration.

**Q: Can I use a public LLM API?**
A: Yes, OpenAI API is acceptable. Show SDK integration where possible.

**Q: What if my agent doesn't score 100% on test cases?**
A: That's OK! Focus on showing reasoning, explainability, and responsible escalation.

**Q: Should I include code in the video?**
A: Yes, briefly show key sections (tools, decision logic) but don't read line-by-line.

---

**Good luck with your submission! You've built something impressive - now show it off!**

---

## Post-Challenge

After winners are announced:

1. **Thank the organizers** - Regardless of outcome
2. **Share your learnings** - Blog post, forum post
3. **Continue development** - Turn this into a real product
4. **Contribute to SDK** - Submit PRs with improvements
5. **Help others** - Share knowledge with community

The journey doesn't end with the challenge. You've built valuable skills and a portfolio project!
