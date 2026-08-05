import os
from datetime import datetime

gov_dir = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/GOVERNANCE"
mem_dir = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/AI_MEMORY"
ts = datetime.now().strftime('%Y-%m-%d')

def prepend_update(file_path, content):
    if os.path.exists(file_path):
        with open(file_path, 'r') as f:
            existing = f.read()
        with open(file_path, 'w') as f:
            if existing.startswith('# '):
                lines = existing.split('\n', 1)
                if len(lines) > 1:
                    f.write(lines[0] + '\n\n' + content + '\n\n' + lines[1])
                else:
                    f.write(lines[0] + '\n\n' + content + '\n\n')
            else:
                f.write(content + '\n\n' + existing)

update_str = f"""
======================================================================
GOVERNANCE UPDATE: DASHBOARD PHASE 3 (A-D) COMPLETION & 3E PLANNING
DATE: {ts}
======================================================================
✅ Dashboard Phase 1 Certified & Locked
✅ Dashboard Phase 2 Certified & Locked
✅ Dashboard Phase 3A Certified & Locked (Carousel Refinement)
✅ Dashboard Phase 3B Certified & Locked (UI Regression Fixes)
✅ Dashboard Phase 3C Certified & Locked (Campaign Express Premium Train)
✅ Dashboard Phase 3D Certified & Locked (Premium Train Refinement, Multi-train)
✅ Dashboard Phase 3E PLANNING COMPLETE 
🛑 Dashboard Phase 3E IMPLEMENTATION NOT YET STARTED (Continuous Railway System)
======================================================================
"""

files_to_prepend = [
    "MASTER_BLUEPRINT.md",
    "PHASE_PROGRESS.md",
    "PROJECT_STATUS.md",
    "DECISION_LOG.md",
]

for file in files_to_prepend:
    prepend_update(os.path.join(gov_dir, file), update_str)

prepend_update(os.path.join(gov_dir, "OPEN_TASKS.md"), update_str + """
### NEXT ACTIVE TASK: Phase 3E – Campaign Express Continuous Railway System
Remaining objectives:
- Replace slideshow behaviour with a true railway queue
- Ensure railway is never empty
- Two trains may overlap naturally
- Maintain category order (Music -> Social -> Marketing -> Business Growth -> AI Services)
- Preserve all UI (Welcome, Chat, Language Selector)
- Deploy, Manual QA, and CEO approval
""")

def append_to_file(file_path, content):
    with open(file_path, 'a') as f:
        f.write('\n\n' + content)

append_to_file(os.path.join(gov_dir, "CHANGELOG.md"), f"""
## [{ts}] Dashboard Phase 3 (A-D) Completed & 3E Planned
- Completed Phase 3A: Premium Smart Service Carousel Refinement (slower scroll, fixed clipping).
- Completed Phase 3B: Critical UI Regression Fix (restored chat interface, language selector).
- Completed Phase 3C: "The Campaign Express" (Replaced flat service card marquee with premium animated metro train using SVG/CSS/JS).
- Completed Phase 3D: Multi-train premium refinement (Splitting services into 4 specialized trains, aerodynamic SVG engine, HTML coaches).
- Planned Phase 3E: Continuous Railway System (Overlapping train queue, never-empty railway concept). Implementation not yet started.
""")

decision_str = f"""
## [{ts}] Phase 3E Continuous Railway & Priorities
- Phase 26 postponed. Dashboard prioritized.
- Continuous railway selected over slideshow for Phase 3E.
- Never-empty railway requirement established.
- Premium metro design philosophy reinforced.
- Governance-first workflow maintained.
- OpenRouter migration strategy and AI Memory synchronization strategy adopted.
"""
append_to_file(os.path.join(gov_dir, "DECISION_LOG.md"), decision_str)

# Update AI_MEMORY Files
def update_memory(filename, content):
    path = os.path.join(mem_dir, filename)
    if os.path.exists(path):
        with open(path, 'r') as f:
            existing = f.read()
        # Find ## CURRENT STATUS or similar to insert, else prepend
        if "## CURRENT STATUS" in existing:
            parts = existing.split("## CURRENT STATUS", 1)
            new_content = parts[0] + "## CURRENT STATUS\n" + content + "\n\n" + parts[1]
        else:
            new_content = content + "\n\n" + existing
        with open(path, 'w') as f:
            f.write(new_content)

memory_summary = f"""
### DASHBOARD PHASE 3 UPDATE ({ts})
- Phases 3A, 3B, 3C, and 3D are complete.
- Dashboard features "The Campaign Express": A premium multi-train SVG animation replacing the old carousel.
- Phase 3E (Continuous Railway System) planning is complete. Next agent must implement overlapping trains so the railway is never empty.
- Phase 26 remains postponed. Focus is solely on Dashboard Phase 3E.
- Strict UI preservation rules apply: Language selector, chat input, microphone, and send button must remain visible.
"""

update_memory("00_READ_FIRST.md", memory_summary)
update_memory("04_CURRENT_PROJECT_STATE.md", memory_summary)
update_memory("08_MEMORY_INDEX.md", memory_summary)
update_memory("10_QUICK_SYNC.md", memory_summary)
update_memory("DIGITAL_CEO_MEMORY.md", memory_summary)

handover_str = f"""
# AI SESSION HANDOVER - {ts}

## 1. CURRENT PROJECT STATUS
- **Phase 1, 2, 3A, 3B, 3C, 3D**: COMPLETED.
- **Phase 3E (Continuous Railway System)**: PLANNING COMPLETE. IMPLEMENTATION PENDING.
- **Phase 26**: POSTPONED.

## 2. NEXT IMPLEMENTATION OBJECTIVE (PHASE 3E)
The NEXT agent must implement Phase 3E: "Campaign Express Continuous Railway System".
- **Goal**: Modify the JS animation loop (`runTrain`) in `templates/index.html` so that before Train A fully exits the screen (e.g. at 75-85% travel), Train B begins entering. Both trains should overlap and exist simultaneously. The railway must NEVER be empty.
- **Category Sequencing**: Music -> Social -> Marketing -> Business Growth -> AI Services. Loop forever.
- **Visuals**: DO NOT modify the SVG engine, coaches, track, or colors. Purely an animation timing/queue logic update.
- **UI Preservation**: Ensure Welcome section, chat input, language pills, and buttons remain visible and unaffected.
- **Deployment**: Deploy to Cloud Run (`deploy_to_cloud_run.sh`) and await manual QA from the Digital CEO.

## 3. DESIGN PHILOSOPHY
Premium, enterprise-grade, Apple/Google Material-level quality. The Campaign Express is a signature visual identity (smooth GPU-accelerated translate3d movement, aerodynamic SVG engine, connected glassmorphism coaches).

## 4. RISKS & CONSTRAINTS
- Breaking the DOM structure: Ensure the flex layout and CSS heights (`campaign-express-wrapper` fixed at 158px) are maintained so the chat area is never pushed down.
- Over-engineering: Keep the overlapping train logic clean (likely two train container DOM nodes alternating or managing a queue of active nodes).
"""

with open(os.path.join(mem_dir, "07_SESSION_HANDOVER.md"), 'w') as f:
    f.write(handover_str)

print("AI_MEMORY and GOVERNANCE files successfully updated.")
