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
append_to_file(os.path.join(base_dir, "CHANGELOG.md"), f"\n## [{timestamp}] Dashboard Phase 3B - UI Stabilization & Regression Fix\n- Restored missing AI Workspace prompt area (language pills, chat input, microphone) by removing a structurally fatal extra `</div>` tag that had expelled the container from the 100vh flex parent.\n- Substituted failing `img` Clearbit API calls with inline SVG implementations for Boomplay, Audiomack, TIDAL, and Google Business Profile to ensure absolute icon stability.\n- Synchronized service identifiers to explicitly include 'Smart Marketing' and 'Broadcast Promotion'.\n")

append_to_file(os.path.join(base_dir, "IMPLEMENTATION_HISTORY.md"), f"\n### {timestamp} - Phase 3B Regression Stabilization\n- **Actions:** Corrected HTML DOM tree closing tags in `templates/index.html`. Swapped unreliable CDN image tags for highly optimized inline SVGs to fix icon rendering. Verified UI regression elimination.\n- **Status:** Deployed to production. Awaiting CEO sign-off.\n")

# Re-affirm Phase 3B completion
def append_if_not_present(path, search_str, content):
    if os.path.exists(path):
        with open(path, "r") as f:
            existing = f.read()
        if search_str not in existing:
            with open(path, "a") as f:
                f.write(content)

append_if_not_present(os.path.join(base_dir, "OPEN_TASKS.md"), "Dashboard Phase 3B", f"\n- [x] Complete Dashboard Phase 3B UI Stabilization. ({timestamp})\n")

def update_blueprint(path):
    if os.path.exists(path):
        with open(path, "r") as f:
            content = f.read()
        if "Phase 3B" not in content:
            content += f"\n\n## Phase 3B UI Stabilization ({timestamp})\nRestored core AI Workspace chat functionality (prompt inputs, language selectors) that were previously displaced by DOM structure regressions. Stabilized SVG assets."
        with open(path, "w") as f:
            f.write(content)

update_blueprint(os.path.join(base_dir, "MASTER_BLUEPRINT.md"))
update_blueprint(os.path.join(memory_dir, "10_QUICK_SYNC.md"))
update_blueprint(os.path.join(memory_dir, "00_READ_FIRST.md"))
update_blueprint(os.path.join(base_dir, "PHASE_PROGRESS.md"))
update_blueprint(os.path.join(base_dir, "PROJECT_STATUS.md"))

print("Governance and Memory files updated successfully for Phase 3B.")
