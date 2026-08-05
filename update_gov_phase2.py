import os
from datetime import datetime

base_dir = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/GOVERNANCE"
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def append_to_file(filename, content):
    path = os.path.join(base_dir, filename)
    if os.path.exists(path):
        with open(path, "a") as f:
            f.write(content)
            
append_to_file("CHANGELOG.md", f"\n## [{timestamp}] Dashboard Phase 2 Completed\n- Replaced greeting with static 'Welcome to NaijaBoost AI'.\n- Restored and enhanced hamburger menu for global screens.\n- Added Conversation History and New Chat client-side logic to sidebar.\n")

append_to_file("IMPLEMENTATION_HISTORY.md", f"\n### {timestamp} - Dashboard Phase 2 Completed\n- **Actions:** Modified `templates/index.html` and `templates/components/base/ai_dashboard_styles.html`. Updated greeting and established conversation history scaffolding.\n- **Status:** Deployed to production.\n")

append_to_file("OPEN_TASKS.md", f"\n- [x] Complete Dashboard Phase 2 (Greeting, Hamburger, History, UI Stability). ({timestamp})\n")

def update_status(filename):
    path = os.path.join(base_dir, filename)
    if os.path.exists(path):
        with open(path, "r") as f:
            content = f.read()
        if "Completed: Dashboard Phase 1 Certified" in content:
            content = content.replace("Completed: Dashboard Phase 1 Certified", "Completed: Dashboard Phase 2 Certified")
        else:
            content += f"\n- Dashboard Phase 2: Completed ({timestamp})"
        with open(path, "w") as f:
            f.write(content)

update_status("PROJECT_STATUS.md")
update_status("PHASE_PROGRESS.md")

print("Governance files updated successfully for Phase 2.")
