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
append_to_file(os.path.join(base_dir, "CHANGELOG.md"), f"\n## [{timestamp}] Dashboard Phase 3A (Premium Carousel) Completed\n- Transitioned simple pill chips to enterprise-quality mini cards with categorised subtext and benefit drivers.\n- Removed CSS masking gradient that caused edge clipping.\n- Adjusted CSS `scrollShowcase` animation from 40s to 50s for a calmer, premium feel.\n- Implemented exactly 100vw visual gaps between distinct categories to ensure single-category viewport isolation without pausing.\n")

append_to_file(os.path.join(base_dir, "IMPLEMENTATION_HISTORY.md"), f"\n### {timestamp} - Dashboard Phase 3A Refinement\n- **Actions:** Rewrote `templates/index.html` carousel DOM into `.service-card` blocks. Removed `-webkit-mask-image`. Tuned animation speeds.\n- **Status:** Deployed to production.\n")

# Re-affirm Phase 3A completion
def append_if_not_present(path, search_str, content):
    if os.path.exists(path):
        with open(path, "r") as f:
            existing = f.read()
        if search_str not in existing:
            with open(path, "a") as f:
                f.write(content)

append_if_not_present(os.path.join(base_dir, "OPEN_TASKS.md"), "Dashboard Phase 3A", f"\n- [x] Complete Dashboard Phase 3A - Premium Smart Service Carousel Refinement. ({timestamp})\n")

def update_blueprint(path):
    if os.path.exists(path):
        with open(path, "r") as f:
            content = f.read()
        if "Phase 3A" not in content:
            content += f"\n\n## Phase 3A Premium Refinements ({timestamp})\nUpgraded the service showcase into an elegant mini-card carousel with perfectly spaced, collision-free infinite loops."
        with open(path, "w") as f:
            f.write(content)

update_blueprint(os.path.join(base_dir, "MASTER_BLUEPRINT.md"))
update_blueprint(os.path.join(memory_dir, "10_QUICK_SYNC.md"))
update_blueprint(os.path.join(memory_dir, "00_READ_FIRST.md"))
update_blueprint(os.path.join(base_dir, "PHASE_PROGRESS.md"))
update_blueprint(os.path.join(base_dir, "PROJECT_STATUS.md"))

print("Governance and Memory files updated successfully for Phase 3A.")
