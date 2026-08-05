import os
from datetime import datetime

base_dir = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/GOVERNANCE"
memory_dir = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/AI_MEMORY"
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def append_to_file(path, content):
    if os.path.exists(path):
        with open(path, "a") as f:
            f.write(content)

# Update Governance Files
append_to_file(os.path.join(base_dir, "CHANGELOG.md"), f"\n## [{timestamp}] Dashboard Phase 3A QA Fixes\n- Rebuilt infinite marquee architecture from a single track to a true duplicate-track loop, eliminating 100vw visual gaps and disappearing cards.\n- Enforced `width: 260px` and `white-space: nowrap` rigidly across all cards to eliminate clipping entirely.\n- Scaled animation duration to 90 seconds for a premium, readable pacing.\n")

append_to_file(os.path.join(base_dir, "IMPLEMENTATION_HISTORY.md"), f"\n### {timestamp} - Phase 3A QA\n- **Actions:** Completely re-engineered `.showcase-track` animation math. Integrated 2-track seamless scrolling. Enhanced UI to glassmorphism standards.\n- **Status:** Deployed to production for final CEO QA.\n")

# Re-affirm Phase 3A completion
def append_if_not_present(path, search_str, content):
    if os.path.exists(path):
        with open(path, "r") as f:
            existing = f.read()
        if search_str not in existing:
            with open(path, "a") as f:
                f.write(content)

append_if_not_present(os.path.join(base_dir, "OPEN_TASKS.md"), "Dashboard Phase 3A QA", f"\n- [x] Complete Dashboard Phase 3A QA Rectification. ({timestamp})\n")

def update_blueprint(path):
    if os.path.exists(path):
        with open(path, "r") as f:
            content = f.read()
        if "Phase 3A QA" not in content:
            content += f"\n\n## Phase 3A QA Refinements ({timestamp})\nRectified visual glitches, removed empty scrolling gaps, and stabilized the premium card UI for final production standard."
        with open(path, "w") as f:
            f.write(content)

update_blueprint(os.path.join(base_dir, "MASTER_BLUEPRINT.md"))
update_blueprint(os.path.join(memory_dir, "10_QUICK_SYNC.md"))
update_blueprint(os.path.join(memory_dir, "00_READ_FIRST.md"))
update_blueprint(os.path.join(base_dir, "PHASE_PROGRESS.md"))
update_blueprint(os.path.join(base_dir, "PROJECT_STATUS.md"))

print("Governance and Memory files updated successfully for Phase 3A QA.")
