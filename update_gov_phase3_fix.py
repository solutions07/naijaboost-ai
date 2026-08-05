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
append_to_file(os.path.join(base_dir, "CHANGELOG.md"), f"\n## [{timestamp}] Dashboard Phase 3 Repairs Completed\n- Fixed Showcase item text clipping on mobile by forcing nowrap.\n- Fixed broken brand icons by upgrading FontAwesome to v6.5.2 and utilizing official Clearbit SVGs for edge cases.\n- Replaced choppy Javascript marquee with a seamless, pure CSS infinite looping architecture.\n")

append_to_file(os.path.join(base_dir, "IMPLEMENTATION_HISTORY.md"), f"\n### {timestamp} - Dashboard Phase 3 Repairs\n- **Actions:** Adjusted flexbox rules in `.showcase-item`. Upgraded FontAwesome CDN. Restructured `index.html` to duplicate categorical tracks for a continuous CSS `transform: translateX` marquee.\n- **Status:** Deployed to production. Awaiting final CEO verification.\n")

# Re-affirm Phase 3 completion
def append_if_not_present(path, search_str, content):
    if os.path.exists(path):
        with open(path, "r") as f:
            existing = f.read()
        if search_str not in existing:
            with open(path, "a") as f:
                f.write(content)

append_if_not_present(os.path.join(base_dir, "OPEN_TASKS.md"), "Dashboard Phase 3 Repairs", f"\n- [x] Complete Dashboard Phase 3 Repairs (Icons, Marquee, Text Visibility). ({timestamp})\n")

def update_blueprint(path):
    if os.path.exists(path):
        with open(path, "r") as f:
            content = f.read()
        if "Phase 3 Bug Fixes" not in content:
            content += f"\n\n## Phase 3 Bug Fixes ({timestamp})\nResolved text clipping, missing icons, and marquee judder to certify Dashboard Phase 3 production standard."
        with open(path, "w") as f:
            f.write(content)

update_blueprint(os.path.join(base_dir, "MASTER_BLUEPRINT.md"))
update_blueprint(os.path.join(memory_dir, "10_QUICK_SYNC.md"))
update_blueprint(os.path.join(memory_dir, "00_READ_FIRST.md"))

print("Governance and Memory files updated successfully for Phase 3 Fixes.")
