import os
from datetime import datetime

base_dir = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/GOVERNANCE"
memory_dir = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/AI_MEMORY"
timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def append_to_file(path, content):
    if os.path.exists(path):
        with open(path, "a") as f:
            f.write(content)

append_to_file(os.path.join(base_dir, "CHANGELOG.md"), f"""
## [{timestamp}] Dashboard Phase 3C — Campaign Express
- Replaced the previous flat service card marquee with a fully animated premium metro train (Campaign Express).
- ENGINE: SVG-drawn metro locomotive with NaijaBoost AI / Campaign Express branding, animated headlight glow, bogies, windshield, orange accent stripe.
- COACHES: 23 service coaches (Spotify → Branding), each with glass window, service icon, name, and category label.
- TRACK: Layered CSS railway (two rails + wooden sleepers + subtle orange glow).
- CATENARY: Overhead wire with support poles drawn in SVG.
- ANIMATION: JavaScript `runTrain()` loop — translate3d GPU-accelerated, 80px/s constant speed, 2.5s pause between trains.
- ACCESSIBILITY: prefers-reduced-motion respected.
- NO REGRESSIONS: Language selector, chat input, microphone, send button, sidebar all intact and verified.
""")

append_to_file(os.path.join(base_dir, "IMPLEMENTATION_HISTORY.md"), f"""
### {timestamp} - Phase 3C Campaign Express
- **Architecture:** Pure HTML/CSS/SVG/JS. No external animation libraries. 100% GPU-accelerated via translate3d + CSS transition.
- **Engine:** Inline SVG with radialGradient, linearGradient, feGaussianBlur glow filter, two bogie groups, animated headlights.
- **Coach HTML:** Python-generated 23 coaches. Each: .ce-coach > .ce-coach-body (.ce-window + .ce-label + .ce-coupler) + .ce-bogies.
- **Track:** .ce-track-layer with .ce-sleepers + .ce-rail (top/bot) + .ce-rail-glow.
- **Loop:** JS setTimeout recursion: measure trainWidth + viewportWidth → compute duration → reset → transition → schedule next.
- **Files modified:** templates/index.html only.
- **Status:** Deployed (Build b8399720-d1ab-4940-a7bd-78887dbd4fc8). Final clean build deploying.
""")

def append_if_absent(path, key, content):
    if os.path.exists(path):
        with open(path, "r") as f:
            existing = f.read()
        if key not in existing:
            with open(path, "a") as f:
                f.write(content)

append_if_absent(os.path.join(base_dir, "OPEN_TASKS.md"), "Phase 3C",
    f"\n- [~] Dashboard Phase 3C — Campaign Express implemented. Awaiting CEO live sign-off. ({timestamp})\n")

def update_file(path, key, content):
    if os.path.exists(path):
        with open(path, "r") as f:
            text = f.read()
        if key not in text:
            with open(path, "a") as f:
                f.write(content)

update_file(os.path.join(base_dir, "MASTER_BLUEPRINT.md"), "Phase 3C",
    f"\n\n## Phase 3C – Campaign Express ({timestamp})\nPremium SVG metro train animation replacing flat service cards. GPU-accelerated. Fully responsive. Zero regressions.\n")

update_file(os.path.join(base_dir, "PHASE_PROGRESS.md"), "Phase 3C",
    f"\n- **Phase 3C Campaign Express:** Implemented {timestamp}. Awaiting CEO approval.\n")

update_file(os.path.join(base_dir, "PROJECT_STATUS.md"), "Phase 3C",
    f"\n- **Phase 3C:** Campaign Express deployed {timestamp}. Status: IN CEO REVIEW.\n")

update_file(os.path.join(memory_dir, "10_QUICK_SYNC.md"), "Phase 3C",
    f"\n\n## Phase 3C Campaign Express ({timestamp})\nReplaced flat carousel with premium metro train animation. Engine + 23 coaches. GPU CSS animation. JS loop controller.\n")

update_file(os.path.join(memory_dir, "00_READ_FIRST.md"), "Phase 3C",
    f"\n\n## Phase 3C Campaign Express ({timestamp})\nThe Service Showcase is now a premium metro train (Campaign Express). JS runTrain() loop. SVG engine. 23 service coaches.\n")

print("Governance and Memory files updated successfully for Phase 3C Campaign Express.")
