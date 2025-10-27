"""
Generate Invoice Processing Workflow Diagram
Creates a professional workflow visualization for the TO-BE process
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle
import matplotlib.lines as mlines

# Create figure
fig, ax = plt.subplots(1, 1, figsize=(16, 12))
ax.set_xlim(0, 10)
ax.set_ylim(0, 14)
ax.axis('off')

# Colors
color_input = '#E3F2FD'      # Light blue
color_agent = '#FFF3E0'      # Light orange
color_approve = '#E8F5E9'    # Light green
color_escalate = '#FFF9C4'   # Light yellow
color_reject = '#FFEBEE'     # Light red
color_process = '#F3E5F5'    # Light purple

# Title
ax.text(5, 13.5, 'Invoice Processing Specialist Agent - TO-BE Workflow',
        ha='center', va='top', fontsize=20, fontweight='bold')
ax.text(5, 13, 'Autonomous AI-Powered Invoice Processing with 96% Time Reduction',
        ha='center', va='top', fontsize=12, style='italic', color='#666')

# Step 1: Invoice Receipt
box1 = FancyBboxPatch((1.5, 11.5), 7, 0.8,
                       boxstyle="round,pad=0.1",
                       edgecolor='#1976D2', facecolor=color_input, linewidth=2)
ax.add_patch(box1)
ax.text(5, 11.9, '📧 INVOICE RECEIPT', ha='center', va='center', fontsize=11, fontweight='bold')
ax.text(5, 11.65, 'Email | Portal | Scan | API | ERP Integration', ha='center', va='center', fontsize=9)

# Arrow down
arrow1 = FancyArrowPatch((5, 11.5), (5, 10.8),
                        arrowstyle='->', mutation_scale=30, linewidth=2, color='#333')
ax.add_patch(arrow1)

# Step 2: Data Extraction
box2 = FancyBboxPatch((1.5, 10), 7, 0.8,
                       boxstyle="round,pad=0.1",
                       edgecolor='#1976D2', facecolor=color_input, linewidth=2)
ax.add_patch(box2)
ax.text(5, 10.4, '🔍 DATA EXTRACTION (IDP/OCR)', ha='center', va='center', fontsize=11, fontweight='bold')
ax.text(5, 10.15, 'UiPath Document Understanding | Extract: Invoice #, Vendor, Amount, Dates', ha='center', va='center', fontsize=9)

# Arrow down
arrow2 = FancyArrowPatch((5, 10), (5, 9.3),
                        arrowstyle='->', mutation_scale=30, linewidth=2, color='#333')
ax.add_patch(arrow2)

# Step 3: AI AGENT - Main Processing
agent_box = FancyBboxPatch((0.5, 5.8), 9, 3.5,
                           boxstyle="round,pad=0.15",
                           edgecolor='#FF6F00', facecolor=color_agent, linewidth=3)
ax.add_patch(agent_box)
ax.text(5, 9, '🤖 INVOICE PROCESSING SPECIALIST AGENT', ha='center', va='center',
        fontsize=13, fontweight='bold', color='#E65100')
ax.text(5, 8.7, 'Powered by Google Gemini 2.0 Flash (FREE!) | LangChain ReAct Pattern',
        ha='center', va='center', fontsize=9, style='italic')

# Agent Steps
ax.text(1, 8.3, 'STEP 1: VALIDATION TOOLS', ha='left', va='top', fontsize=10, fontweight='bold')
validation_tools = [
    '✓ Validate Vendor (22+ approved)',
    '✓ Check Duplicate (historical DB)',
    '✓ Validate Amount (totals match)',
    '✓ Check Business Rules (policies)',
    '✓ Calculate Risk Score (0.0-1.0)'
]
y_pos = 8.0
for tool in validation_tools:
    ax.text(1.2, y_pos, tool, ha='left', va='top', fontsize=8)
    y_pos -= 0.25

ax.text(5.5, 8.3, 'STEP 2: AI REASONING', ha='left', va='top', fontsize=10, fontweight='bold')
reasoning = [
    '• Analyze all validation results',
    '• Apply decision criteria',
    '• Calculate confidence (0-100%)',
    '• Generate explanation'
]
y_pos = 8.0
for reason in reasoning:
    ax.text(5.7, y_pos, reason, ha='left', va='top', fontsize=8)
    y_pos -= 0.25

ax.text(1, 6.8, 'STEP 3: STRUCTURED OUTPUT', ha='left', va='top', fontsize=10, fontweight='bold')
ax.text(1.2, 6.55, 'Decision: APPROVE | ESCALATE | REJECT', ha='left', va='top', fontsize=8)
ax.text(1.2, 6.35, 'Confidence: 0-100% | Reasoning: Clear explanation', ha='left', va='top', fontsize=8)
ax.text(1.2, 6.15, 'Processing Time: <1 second per invoice', ha='left', va='top', fontsize=8, fontweight='bold', color='#2E7D32')

# Arrows to decision boxes
arrow_approve = FancyArrowPatch((2.5, 5.8), (1.5, 4.8),
                               arrowstyle='->', mutation_scale=25, linewidth=2.5, color='#2E7D32')
ax.add_patch(arrow_approve)

arrow_escalate = FancyArrowPatch((5, 5.8), (5, 4.8),
                                arrowstyle='->', mutation_scale=25, linewidth=2.5, color='#F57F17')
ax.add_patch(arrow_escalate)

arrow_reject = FancyArrowPatch((7.5, 5.8), (8.5, 4.8),
                              arrowstyle='->', mutation_scale=25, linewidth=2.5, color='#C62828')
ax.add_patch(arrow_reject)

# Decision Boxes
# APPROVE
approve_box = FancyBboxPatch((0.2, 3.5), 2.6, 1.3,
                             boxstyle="round,pad=0.1",
                             edgecolor='#2E7D32', facecolor=color_approve, linewidth=2.5)
ax.add_patch(approve_box)
ax.text(1.5, 4.6, '✅ APPROVE', ha='center', va='center', fontsize=11, fontweight='bold', color='#1B5E20')
ax.text(1.5, 4.35, '80% of Cases', ha='center', va='center', fontsize=9, fontweight='bold')
conditions = ['• Amount ≤ $5K', '• Vendor approved', '• No duplicates', '• Risk: LOW']
y = 4.15
for cond in conditions:
    ax.text(1.5, y, cond, ha='center', va='center', fontsize=7.5)
    y -= 0.18
ax.text(1.5, 3.65, 'Confidence: 90-100%', ha='center', va='center', fontsize=8,
        fontweight='bold', color='#2E7D32')

# ESCALATE
escalate_box = FancyBboxPatch((3.7, 3.5), 2.6, 1.3,
                              boxstyle="round,pad=0.1",
                              edgecolor='#F57F17', facecolor=color_escalate, linewidth=2.5)
ax.add_patch(escalate_box)
ax.text(5, 4.6, '⚠️ ESCALATE', ha='center', va='center', fontsize=11, fontweight='bold', color='#F57F17')
ax.text(5, 4.35, '18% of Cases', ha='center', va='center', fontsize=9, fontweight='bold')
conditions = ['• Amount > $5K', '• New vendor', '• Warnings', '• Risk: MEDIUM']
y = 4.15
for cond in conditions:
    ax.text(5, y, cond, ha='center', va='center', fontsize=7.5)
    y -= 0.18
ax.text(5, 3.65, 'Confidence: 70-90%', ha='center', va='center', fontsize=8,
        fontweight='bold', color='#F57F17')

# REJECT
reject_box = FancyBboxPatch((7.2, 3.5), 2.6, 1.3,
                            boxstyle="round,pad=0.1",
                            edgecolor='#C62828', facecolor=color_reject, linewidth=2.5)
ax.add_patch(reject_box)
ax.text(8.5, 4.6, '❌ REJECT', ha='center', va='center', fontsize=11, fontweight='bold', color='#C62828')
ax.text(8.5, 4.35, '2% of Cases', ha='center', va='center', fontsize=9, fontweight='bold')
conditions = ['• Duplicate found', '• Amount > $10K', '• Invalid data', '• Risk: HIGH']
y = 4.15
for cond in conditions:
    ax.text(8.5, y, cond, ha='center', va='center', fontsize=7.5)
    y -= 0.18
ax.text(8.5, 3.65, 'Confidence: 80-100%', ha='center', va='center', fontsize=8,
        fontweight='bold', color='#C62828')

# Arrows to outcomes
arrow_approve_out = FancyArrowPatch((1.5, 3.5), (1.5, 2.8),
                                   arrowstyle='->', mutation_scale=20, linewidth=2, color='#2E7D32')
ax.add_patch(arrow_approve_out)

arrow_escalate_out = FancyArrowPatch((5, 3.5), (5, 2.8),
                                    arrowstyle='->', mutation_scale=20, linewidth=2, color='#F57F17')
ax.add_patch(arrow_escalate_out)

arrow_reject_out = FancyArrowPatch((8.5, 3.5), (8.5, 2.8),
                                  arrowstyle='->', mutation_scale=20, linewidth=2, color='#C62828')
ax.add_patch(arrow_reject_out)

# Outcome Boxes
# POST TO ERP
erp_box = FancyBboxPatch((0.2, 1.5), 2.6, 1.3,
                         boxstyle="round,pad=0.1",
                         edgecolor='#1976D2', facecolor=color_process, linewidth=2)
ax.add_patch(erp_box)
ax.text(1.5, 2.65, '📤 POST TO ERP', ha='center', va='center', fontsize=10, fontweight='bold')
outcomes = ['• SAP / Salesforce', '• Oracle / Dynamics', '• Create GL doc', '• Schedule payment']
y = 2.4
for outcome in outcomes:
    ax.text(1.5, y, outcome, ha='center', va='center', fontsize=7.5)
    y -= 0.18
ax.text(1.5, 1.65, '⏱️ Processing: 2 sec', ha='center', va='center', fontsize=7.5,
       fontweight='bold', color='#1976D2')

# HUMAN REVIEW
review_box = FancyBboxPatch((3.7, 1.5), 2.6, 1.3,
                            boxstyle="round,pad=0.1",
                            edgecolor='#F57F17', facecolor=color_escalate, linewidth=2)
ax.add_patch(review_box)
ax.text(5, 2.65, '👤 HUMAN REVIEW', ha='center', va='center', fontsize=10, fontweight='bold')
outcomes = ['• AP Manager queue', '• Dashboard alert', '• 4-hour SLA', '• Context provided']
y = 2.4
for outcome in outcomes:
    ax.text(5, y, outcome, ha='center', va='center', fontsize=7.5)
    y -= 0.18
ax.text(5, 1.65, '⏱️ Review: 4 min avg', ha='center', va='center', fontsize=7.5,
       fontweight='bold', color='#F57F17')

# VENDOR NOTIFICATION
vendor_box = FancyBboxPatch((7.2, 1.5), 2.6, 1.3,
                            boxstyle="round,pad=0.1",
                            edgecolor='#C62828', facecolor=color_reject, linewidth=2)
ax.add_patch(vendor_box)
ax.text(8.5, 2.65, '📧 VENDOR NOTIFY', ha='center', va='center', fontsize=10, fontweight='bold')
outcomes = ['• Email sent', '• Reason explained', '• Correction steps', '• Audit preserved']
y = 2.4
for outcome in outcomes:
    ax.text(8.5, y, outcome, ha='center', va='center', fontsize=7.5)
    y -= 0.18
ax.text(8.5, 1.65, '⏱️ Instant notification', ha='center', va='center', fontsize=7.5,
       fontweight='bold', color='#C62828')

# Human review loop back
arrow_review_approve = FancyArrowPatch((3.7, 2.15), (2.8, 2.15),
                                      arrowstyle='->', mutation_scale=15, linewidth=1.5,
                                      color='#2E7D32', linestyle='dashed')
ax.add_patch(arrow_review_approve)
ax.text(3.2, 2.3, 'Approved', ha='center', va='bottom', fontsize=7, color='#2E7D32')

# Final payment
arrow_payment = FancyArrowPatch((1.5, 1.5), (1.5, 0.8),
                               arrowstyle='->', mutation_scale=20, linewidth=2, color='#1976D2')
ax.add_patch(arrow_payment)

payment_box = FancyBboxPatch((0.5, 0.2), 2, 0.6,
                             boxstyle="round,pad=0.08",
                             edgecolor='#1976D2', facecolor='#E3F2FD', linewidth=2)
ax.add_patch(payment_box)
ax.text(1.5, 0.55, '💰 PAYMENT PROCESSING', ha='center', va='center', fontsize=9, fontweight='bold')
ax.text(1.5, 0.35, 'Check | Wire | ACH | Virtual Card', ha='center', va='center', fontsize=7)

# Key Metrics Box
metrics_box = FancyBboxPatch((3.2, 0.2), 6.6, 1.1,
                             boxstyle="round,pad=0.1",
                             edgecolor='#1976D2', facecolor='#E8EAF6', linewidth=2.5)
ax.add_patch(metrics_box)
ax.text(6.5, 1.15, '📊 KEY PERFORMANCE METRICS', ha='center', va='center',
        fontsize=11, fontweight='bold', color='#1A237E')

metrics = [
    '⚡ Processing Speed: 96% faster (7 min → 30 sec)',
    '💰 Annual Savings: $483,400 (ROI: Infinite)',
    '✅ Error Reduction: 97% (2-3% → <0.5%)',
    '🛡️ Duplicate Prevention: 100% (50/year → 0)',
    '📈 Scalability: Infinite (zero marginal cost)',
    '🔒 Compliance: 100% audit trail + explainable AI'
]

y_pos = 0.95
for metric in metrics:
    ax.text(3.4, y_pos, metric, ha='left', va='center', fontsize=7.5)
    y_pos -= 0.13

# Footer
ax.text(5, 0.05, '🚀 Powered by Google Gemini 2.0 (FREE!) + LangChain + UiPath SDK | Built for UiPath Specialist Agent Challenge',
        ha='center', va='bottom', fontsize=8, style='italic', color='#666')

plt.tight_layout()
plt.savefig('C:\\Users\\ibrah\\Downloads\\ui path\\workflow_diagram.png',
            dpi=300, bbox_inches='tight', facecolor='white')
print("✅ Workflow diagram saved as 'workflow_diagram.png'")
print("📊 Resolution: 300 DPI, suitable for documentation and presentations")
