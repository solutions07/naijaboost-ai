import os
from datetime import datetime
import re

base_dir = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/GOVERNANCE"
memory_dir = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/AI_MEMORY"
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def append_to_file(path, content):
    if os.path.exists(path):
        with open(path, "a") as f:
            f.write(content)

def replace_in_file(path, old, new):
    if os.path.exists(path):
        with open(path, "r") as f:
            content = f.read()
        if old in content:
            content = content.replace(old, new)
        else:
            # Try to append if it's a list item
            content += f"\n- {new}"
        with open(path, "w") as f:
            f.write(content)

# Update Governance Files
append_to_file(os.path.join(base_dir, "CHANGELOG.md"), f"\n## [{timestamp}] Dashboard Phase 3 Completed\n- Implemented Intelligent Service Showcase with smooth looping animation.\n- Integrated FontAwesome for official category icons.\n- Created architecture for future clickable service items.\n")

append_to_file(os.path.join(base_dir, "IMPLEMENTATION_HISTORY.md"), f"\n### {timestamp} - Dashboard Phase 3 Completed\n- **Actions:** Added HTML/JS for infinite marquee service showcase across 3 categories in `index.html`. Prepared `handleServiceClick()` scaffolding.\n- **Status:** Deployed to production.\n")

append_to_file(os.path.join(base_dir, "OPEN_TASKS.md"), f"\n- [x] Complete Dashboard Phase 3 (Intelligent Service Showcase). ({timestamp})\n")

replace_in_file(os.path.join(base_dir, "PROJECT_STATUS.md"), "Completed: Dashboard Phase 2 Certified", "Completed: Dashboard Phase 3 Certified")
replace_in_file(os.path.join(base_dir, "PHASE_PROGRESS.md"), "Completed: Dashboard Phase 2 Certified", "Completed: Dashboard Phase 3 Certified")

# AI Memory & Blueprint Updates
def update_blueprint(path):
    if os.path.exists(path):
        with open(path, "r") as f:
            content = f.read()
        if "Dashboard Phase 3" not in content:
            content += f"\n\n## Dashboard Phase 3 Completed\nIntelligent Service Showcase integrated successfully with UI animated looping. ({timestamp})"
        with open(path, "w") as f:
            f.write(content)

update_blueprint(os.path.join(base_dir, "MASTER_BLUEPRINT.md"))
update_blueprint(os.path.join(memory_dir, "10_QUICK_SYNC.md"))
update_blueprint(os.path.join(memory_dir, "00_READ_FIRST.md"))

print("Governance and Memory files updated successfully for Phase 3.")
