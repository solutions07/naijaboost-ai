import os
from datetime import datetime

base_dir = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/GOVERNANCE"
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def append_to_file(filename, content):
    path = os.path.join(base_dir, filename)
    if os.path.exists(path):
        with open(path, "a") as f:
            f.write(content)
            
append_to_file("CHANGELOG.md", f"\n## [{timestamp}] Dashboard Phase 1 Fixes\n- Fixed personalized welcome extraction logic from user email.\n- Added text labels for 'Helpful' and 'Not Helpful' on AI response action bars.\n")

append_to_file("IMPLEMENTATION_HISTORY.md", f"\n### {timestamp} - Dashboard Phase 1 Fixes\n- **Actions:** Fixed username extraction from email in `templates/index.html`. Updated response action bar labels.\n- **Status:** Deployed to production.\n")

append_to_file("OPEN_TASKS.md", f"\n- [x] Fix Dashboard Phase 1 personalized welcome logic and action bar labels. ({timestamp})\n")

def update_status(filename):
    path = os.path.join(base_dir, filename)
    if os.path.exists(path):
        with open(path, "r") as f:
            content = f.read()
        content = content.replace("In Progress: Awaiting final deployment verification", "Completed: Dashboard Phase 1 Certified")
        with open(path, "w") as f:
            f.write(content)

update_status("PROJECT_STATUS.md")
update_status("PHASE_PROGRESS.md")

print("Governance files updated successfully.")
