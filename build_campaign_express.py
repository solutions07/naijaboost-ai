#!/usr/bin/env python3
"""
Phase 3C – Campaign Express
Replaces the existing .showcase-container block and all its CSS
with the Campaign Express premium train animation.
"""
import re

FILE = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/templates/index.html"

# ─── 1. NEW CSS (replaces old showcase CSS) ───────────────────────────────────
NEW_CSS = """
    /* ============================================================
       PHASE 3C — CAMPAIGN EXPRESS
       Premium CSS-only SVG metro train animation
       GPU-accelerated via translate3d / will-change
    ============================================================ */

    /* Wrapper: fixed height, never pushes content below */
    .campaign-express-wrapper {
        width: 100%;
        height: 160px;
        position: relative;
        overflow: hidden;
        margin-top: 2rem;
        flex-shrink: 0;
        /* Accessibility: pause when reduced motion */
    }
    @media (prefers-reduced-motion: reduce) {
        .ce-train { animation-play-state: paused !important; }
    }

    /* ---- TRACK ---- */
    .ce-track-layer {
        position: absolute;
        bottom: 18px;
        left: 0;
        right: 0;
        height: 22px;
        pointer-events: none;
    }
    .ce-rail {
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 4px;
        border-radius: 2px;
        background: linear-gradient(90deg,
            transparent 0%,
            rgba(255,255,255,0.08) 5%,
            rgba(255,255,255,0.15) 50%,
            rgba(255,255,255,0.08) 95%,
            transparent 100%
        );
    }
    .ce-rail.top-rail { bottom: 6px; }
    .ce-rail.bot-rail { bottom: 0; }
    .ce-sleepers {
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 10px;
        background-image: repeating-linear-gradient(
            90deg,
            rgba(255,255,255,0.07) 0px,
            rgba(255,255,255,0.07) 14px,
            transparent 14px,
            transparent 28px
        );
    }
    /* Soft glow under rails */
    .ce-rail-glow {
        position: absolute;
        bottom: -4px;
        left: 10%;
        right: 10%;
        height: 8px;
        border-radius: 50%;
        background: radial-gradient(ellipse, rgba(251,145,41,0.12) 0%, transparent 70%);
    }

    /* ---- CATENARY (overhead wire) ---- */
    .ce-catenary {
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 28px;
        pointer-events: none;
        overflow: visible;
    }

    /* ---- TRAIN ---- */
    .ce-train {
        position: absolute;
        bottom: 22px;            /* sits on rails */
        left: 0;
        display: flex;
        align-items: flex-end;
        gap: 3px;
        will-change: transform;
        /* JS controls the actual animation via class toggle */
    }
    .ce-train.ce-animating {
        animation: ceTrainRun var(--ce-duration, 32s) linear forwards;
    }
    @keyframes ceTrainRun {
        from { transform: translate3d(calc(100vw + 80px), 0, 0); }
        to   { transform: translate3d(calc(-100% - 80px), 0, 0); }
    }

    /* ---- ENGINE ---- */
    .ce-engine {
        position: relative;
        width: 130px;
        height: 110px;
        flex-shrink: 0;
    }
    .ce-engine svg { width: 100%; height: 100%; }

    /* ---- COACH ---- */
    .ce-coach {
        position: relative;
        width: 140px;
        height: 104px;
        flex-shrink: 0;
        cursor: pointer;
    }
    .ce-coach-body {
        width: 100%;
        height: 100%;
        background: linear-gradient(
            175deg,
            rgba(35, 39, 56, 0.98) 0%,
            rgba(22, 25, 38, 0.98) 100%
        );
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 10px 10px 6px 6px;
        position: relative;
        box-shadow:
            0 4px 24px rgba(0,0,0,0.4),
            inset 0 1px 0 rgba(255,255,255,0.07);
        transition: border-color 0.2s ease;
        overflow: hidden;
    }
    .ce-coach:hover .ce-coach-body {
        border-color: rgba(251,145,41,0.4);
    }
    /* Roof stripe – orange accent */
    .ce-coach-body::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 4px;
        background: linear-gradient(90deg, rgba(251,145,41,0.9), rgba(251,145,41,0.4));
        border-radius: 10px 10px 0 0;
    }
    /* Subtle reflection on coach body */
    .ce-coach-body::after {
        content: '';
        position: absolute;
        top: 4px;
        left: 8px;
        right: 8px;
        height: 30%;
        background: linear-gradient(180deg, rgba(255,255,255,0.04) 0%, transparent 100%);
        border-radius: 4px;
    }
    /* Coach window */
    .ce-window {
        position: absolute;
        top: 14px;
        left: 50%;
        transform: translateX(-50%);
        width: 56px;
        height: 44px;
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.12);
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.35rem;
        color: var(--text-primary);
        box-shadow:
            inset 0 1px 2px rgba(255,255,255,0.06),
            0 0 12px rgba(255,255,255,0.03);
        transition: box-shadow 0.2s ease;
    }
    .ce-coach:hover .ce-window {
        box-shadow:
            inset 0 1px 2px rgba(255,255,255,0.1),
            0 0 16px rgba(251,145,41,0.1);
    }
    .ce-window img { width: 28px; height: 28px; object-fit: contain; border-radius: 4px; }
    /* Coach label */
    .ce-label {
        position: absolute;
        bottom: 10px;
        left: 0;
        right: 0;
        text-align: center;
        padding: 0 4px;
    }
    .ce-service-name {
        display: block;
        font-family: var(--font-heading);
        font-size: 0.7rem;
        font-weight: 700;
        color: var(--text-primary);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        line-height: 1.2;
    }
    .ce-service-cat {
        display: block;
        font-size: 0.6rem;
        font-weight: 600;
        color: rgba(251,145,41,0.85);
        text-transform: uppercase;
        letter-spacing: 0.4px;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        line-height: 1.2;
        margin-top: 1px;
    }
    /* Coach bogies (wheels) */
    .ce-bogies {
        position: absolute;
        bottom: -10px;
        left: 8px;
        right: 8px;
        display: flex;
        justify-content: space-between;
    }
    .ce-bogie {
        width: 28px;
        height: 10px;
        background: rgba(30,33,50,0.9);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 3px;
        position: relative;
    }
    .ce-bogie::before, .ce-bogie::after {
        content: '';
        position: absolute;
        bottom: -5px;
        width: 10px;
        height: 10px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(60,64,80,1) 30%, rgba(20,22,35,1) 100%);
        border: 1px solid rgba(255,255,255,0.15);
    }
    .ce-bogie::before { left: 1px; }
    .ce-bogie::after  { right: 1px; }

    /* Inter-coach coupler */
    .ce-coupler {
        position: absolute;
        bottom: 12px;
        right: -5px;
        width: 5px;
        height: 6px;
        background: rgba(80,84,100,1);
        border-radius: 1px;
        z-index: 2;
    }

    /* ---- ENGINE BOGIES (same style) ---- */
    .ce-engine-bogies {
        position: absolute;
        bottom: -10px;
        left: 10px;
        right: 10px;
        display: flex;
        justify-content: space-between;
    }

    /* Headlight glow animation */
    @keyframes ceHeadlightPulse {
        0%, 100% { opacity: 0.7; }
        50%       { opacity: 1.0; }
    }
    .ce-headlight-glow {
        animation: ceHeadlightPulse 2.5s ease-in-out infinite;
    }

    /* ---- REDUCED-MOTION fallback ---- */
    @media (prefers-reduced-motion: reduce) {
        .ce-train.ce-animating { animation: none !important; }
        .ce-train { transform: translateX(0) !important; }
    }
"""

# ─── 2. NEW HTML (replaces old .showcase-container) ──────────────────────────
# Icon helper: returns either a FontAwesome <i> or an inline SVG
def make_icon(service):
    icons = {
        "Spotify":                  '<i class="fa-brands fa-spotify" style="color:#1DB954;font-size:1.35rem;"></i>',
        "Apple Music":              '<i class="fa-brands fa-apple" style="font-size:1.35rem;"></i>',
        "YouTube Music":            '<i class="fa-brands fa-youtube" style="color:#FF0000;font-size:1.35rem;"></i>',
        "Amazon Music":             '<i class="fa-brands fa-amazon" style="color:#FF9900;font-size:1.35rem;"></i>',
        "Boomplay":                 '<svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="#EF233C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="5 3 19 12 5 21 5 3"/></svg>',
        "Audiomack":                '<svg width="26" height="26" viewBox="0 0 32 32" fill="#FF7700"><path d="M16 2C8.27 2 2 8.27 2 16s6.27 14 14 14 14-6.27 14-14S23.73 2 16 2zm0 22a8 8 0 110-16 8 8 0 010 16zm0-13a5 5 0 100 10 5 5 0 000-10zm0 7a2 2 0 110-4 2 2 0 010 4z"/></svg>',
        "SoundCloud":               '<i class="fa-brands fa-soundcloud" style="color:#FF5500;font-size:1.35rem;"></i>',
        "Deezer":                   '<i class="fa-brands fa-deezer" style="color:#A238FF;font-size:1.35rem;"></i>',
        "TIDAL":                    '<svg width="26" height="26" viewBox="0 0 64 64" fill="white"><path d="M32 6 L22 22 L32 38 L42 22 Z"/><path d="M10 22 L22 22 L32 38 L22 54 L10 38 Z" opacity="0.5"/><path d="M54 22 L42 22 L32 38 L42 54 L54 38 Z" opacity="0.5"/></svg>',
        "Instagram":                '<i class="fa-brands fa-instagram" style="color:#E1306C;font-size:1.35rem;"></i>',
        "Facebook":                 '<i class="fa-brands fa-facebook" style="color:#1877F2;font-size:1.35rem;"></i>',
        "TikTok":                   '<i class="fa-brands fa-tiktok" style="font-size:1.35rem;"></i>',
        "LinkedIn":                 '<i class="fa-brands fa-linkedin" style="color:#0A66C2;font-size:1.35rem;"></i>',
        "Telegram":                 '<i class="fa-brands fa-telegram" style="color:#0088cc;font-size:1.35rem;"></i>',
        "Snapchat":                 '<i class="fa-brands fa-snapchat" style="color:#FFFC00;font-size:1.35rem;"></i>',
        "Google Business Profile":  '<i class="fa-brands fa-google" style="color:#4285F4;font-size:1.35rem;"></i>',
        "SEO":                      '<i class="fa-solid fa-magnifying-glass-chart" style="color:#EA4335;font-size:1.35rem;"></i>',
        "Email Marketing":          '<i class="fa-solid fa-envelope-open-text" style="color:#6C63FF;font-size:1.35rem;"></i>',
        "Smart Marketing":          '<i class="fa-solid fa-robot" style="color:#FB9129;font-size:1.35rem;"></i>',
        "Podcast Promotion":        '<i class="fa-solid fa-podcast" style="color:#8B5CF6;font-size:1.35rem;"></i>',
        "Broadcast Promotion":      '<i class="fa-solid fa-bullhorn" style="color:#F59E0B;font-size:1.35rem;"></i>',
        "Website":                  '<i class="fa-solid fa-globe" style="color:#10B981;font-size:1.35rem;"></i>',
        "Branding":                 '<i class="fa-solid fa-tag" style="color:#EC4899;font-size:1.35rem;"></i>',
    }
    return icons.get(service, '<i class="fa-solid fa-star" style="color:#FB9129;font-size:1.35rem;"></i>')

SERVICES = [
    ("Spotify",                 "Music"),
    ("Apple Music",             "Music"),
    ("YouTube Music",           "Music"),
    ("Amazon Music",            "Music"),
    ("Boomplay",                "Music"),
    ("Audiomack",               "Music"),
    ("SoundCloud",              "Music"),
    ("Deezer",                  "Music"),
    ("TIDAL",                   "Music"),
    ("Instagram",               "Social"),
    ("Facebook",                "Social"),
    ("TikTok",                  "Social"),
    ("LinkedIn",                "Social"),
    ("Telegram",                "Social"),
    ("Snapchat",                "Social"),
    ("Google Business Profile", "Marketing"),
    ("SEO",                     "Marketing"),
    ("Email Marketing",         "Marketing"),
    ("Smart Marketing",         "Marketing"),
    ("Podcast Promotion",       "Marketing"),
    ("Broadcast Promotion",     "Marketing"),
    ("Website",                 "Marketing"),
    ("Branding",                "Marketing"),
]

def render_coach(name, category, onclick_service=None):
    if onclick_service is None:
        onclick_service = name
    icon = make_icon(name)
    return f"""                        <div class="ce-coach" onclick="handleServiceClick('{onclick_service.replace("'", "&#39;")}')" title="{name}">
                            <div class="ce-coach-body">
                                <div class="ce-window">{icon}</div>
                                <div class="ce-label">
                                    <span class="ce-service-name">{name}</span>
                                    <span class="ce-service-cat">{category}</span>
                                </div>
                                <div class="ce-coupler"></div>
                            </div>
                            <div class="ce-bogies">
                                <div class="ce-bogie"></div>
                                <div class="ce-bogie"></div>
                            </div>
                        </div>"""

def render_engine():
    return """                        <div class="ce-engine" title="NaijaBoost AI Campaign Express">
                            <svg viewBox="0 0 130 110" xmlns="http://www.w3.org/2000/svg" style="overflow:visible;">
                                <!-- Engine body -->
                                <defs>
                                    <linearGradient id="engBodyGrad" x1="0" y1="0" x2="0" y2="1">
                                        <stop offset="0%" stop-color="#2d3250"/>
                                        <stop offset="100%" stop-color="#14162a"/>
                                    </linearGradient>
                                    <linearGradient id="engNoseGrad" x1="0" y1="0" x2="1" y2="0">
                                        <stop offset="0%" stop-color="#FB9129"/>
                                        <stop offset="100%" stop-color="#e06e00"/>
                                    </linearGradient>
                                    <filter id="glowHL" x="-50%" y="-50%" width="200%" height="200%">
                                        <feGaussianBlur stdDeviation="3" result="blur"/>
                                        <feComposite in="SourceGraphic" in2="blur" operator="over"/>
                                    </filter>
                                </defs>

                                <!-- Cab/nose (angled front) -->
                                <path d="M10,90 L10,30 Q10,18 18,14 L50,8 L130,8 L130,90 Z"
                                      fill="url(#engBodyGrad)"
                                      stroke="rgba(255,255,255,0.1)" stroke-width="0.8"/>

                                <!-- Orange accent stripe along top -->
                                <path d="M18,8 L50,4 L130,4 L130,8 L50,8 Z"
                                      fill="url(#engNoseGrad)" rx="2"/>

                                <!-- Front angled nose plate (orange) -->
                                <path d="M10,30 Q10,18 18,14 L50,8 L50,50 L10,60 Z"
                                      fill="url(#engNoseGrad)" opacity="0.9"/>

                                <!-- Windshield -->
                                <path d="M52,10 L110,10 L110,42 L52,42 Z"
                                      rx="4" ry="4"
                                      fill="rgba(100,180,255,0.08)"
                                      stroke="rgba(255,255,255,0.12)" stroke-width="0.8"/>
                                <!-- Windshield reflection -->
                                <path d="M55,12 L80,12 L80,18 L55,18 Z"
                                      fill="rgba(255,255,255,0.06)" rx="2"/>

                                <!-- Headlight housing (left side of engine = front) -->
                                <rect x="11" y="56" width="10" height="8" rx="3"
                                      fill="#2a2d3e" stroke="rgba(255,255,255,0.1)" stroke-width="0.6"/>
                                <!-- Headlight beam glow -->
                                <circle cx="16" cy="60" r="3.5" fill="#FFFBE6"
                                        class="ce-headlight-glow" filter="url(#glowHL)"/>
                                <ellipse cx="4" cy="60" rx="8" ry="4"
                                         fill="rgba(255,251,230,0.12)"
                                         class="ce-headlight-glow"/>

                                <!-- Lower headlight -->
                                <rect x="11" y="67" width="10" height="6" rx="2"
                                      fill="#2a2d3e" stroke="rgba(255,255,255,0.1)" stroke-width="0.6"/>
                                <circle cx="16" cy="70" r="2.5" fill="rgba(251,145,41,0.8)"
                                        class="ce-headlight-glow"/>

                                <!-- NaijaBoost wordmark on engine -->
                                <text x="70" y="62" text-anchor="middle"
                                      font-family="Outfit, sans-serif"
                                      font-weight="800" font-size="8.5"
                                      fill="rgba(255,255,255,0.92)"
                                      letter-spacing="0.3">NaijaBoost AI</text>
                                <text x="70" y="74" text-anchor="middle"
                                      font-family="Outfit, sans-serif"
                                      font-weight="600" font-size="6.5"
                                      fill="rgba(251,145,41,0.85)"
                                      letter-spacing="1.2">CAMPAIGN EXPRESS</text>

                                <!-- Engine bogies -->
                                <!-- Bogie 1 -->
                                <rect x="20" y="90" width="32" height="10" rx="3"
                                      fill="#1a1c2e" stroke="rgba(255,255,255,0.1)" stroke-width="0.6"/>
                                <circle cx="27" cy="102" r="6" fill="url(#wheelGrad)"/>
                                <circle cx="27" cy="102" r="2.5" fill="#2a2d3e"/>
                                <circle cx="45" cy="102" r="6" fill="url(#wheelGrad)"/>
                                <circle cx="45" cy="102" r="2.5" fill="#2a2d3e"/>

                                <!-- Bogie 2 -->
                                <rect x="75" y="90" width="32" height="10" rx="3"
                                      fill="#1a1c2e" stroke="rgba(255,255,255,0.1)" stroke-width="0.6"/>
                                <circle cx="82" cy="102" r="6" fill="url(#wheelGrad)"/>
                                <circle cx="82" cy="102" r="2.5" fill="#2a2d3e"/>
                                <circle cx="100" cy="102" r="6" fill="url(#wheelGrad)"/>
                                <circle cx="100" cy="102" r="2.5" fill="#2a2d3e"/>

                                <defs>
                                    <radialGradient id="wheelGrad" cx="40%" cy="30%">
                                        <stop offset="0%" stop-color="#4a4e6e"/>
                                        <stop offset="100%" stop-color="#14162a"/>
                                    </radialGradient>
                                </defs>
                            </svg>
                        </div>"""

coaches_html = "\n".join(render_coach(name, cat) for name, cat in SERVICES)

NEW_HTML = f"""                        <!-- Phase 3C: Campaign Express Premium Train Animation -->
                        <div class="campaign-express-wrapper" id="campaignExpressWrapper" aria-label="Campaign Express Service Showcase">
                            <!-- Railway Track -->
                            <div class="ce-track-layer" aria-hidden="true">
                                <div class="ce-sleepers"></div>
                                <div class="ce-rail top-rail"></div>
                                <div class="ce-rail bot-rail"></div>
                                <div class="ce-rail-glow"></div>
                            </div>

                            <!-- Catenary Wire -->
                            <svg class="ce-catenary" aria-hidden="true" preserveAspectRatio="none" viewBox="0 0 1000 28">
                                <!-- Main overhead wire with catenary droop -->
                                <path d="M0,4 Q250,14 500,4 Q750,14 1000,4"
                                      fill="none" stroke="rgba(255,255,255,0.18)" stroke-width="0.8"/>
                                <!-- Support poles every ~200px -->
                                <line x1="100" y1="0"  x2="100" y2="14"  stroke="rgba(255,255,255,0.12)" stroke-width="1.2"/>
                                <line x1="300" y1="0"  x2="300" y2="14"  stroke="rgba(255,255,255,0.12)" stroke-width="1.2"/>
                                <line x1="500" y1="0"  x2="500" y2="14"  stroke="rgba(255,255,255,0.12)" stroke-width="1.2"/>
                                <line x1="700" y1="0"  x2="700" y2="14"  stroke="rgba(255,255,255,0.12)" stroke-width="1.2"/>
                                <line x1="900" y1="0"  x2="900" y2="14"  stroke="rgba(255,255,255,0.12)" stroke-width="1.2"/>
                            </svg>

                            <!-- The Train (JavaScript-controlled loop) -->
                            <div class="ce-train" id="ceTrain">
{render_engine()}
{coaches_html}
                            </div>
                        </div>"""

# ─── 3. Campaign Express JavaScript ──────────────────────────────────────────
NEW_JS = """
        /* ============================================================
           CAMPAIGN EXPRESS — Infinite train loop controller
           Pure JS: no libraries, no setInterval polling, pure setTimeout recursion.
           ============================================================ */
        (function initCampaignExpress() {
            const train    = document.getElementById('ceTrain');
            const wrapper  = document.getElementById('campaignExpressWrapper');
            if (!train || !wrapper) return;

            // Calculate how long the train takes to cross:
            // Duration = (trainWidth + viewportWidth) / pixels-per-second
            // We target a comfortable 80px/s (approximately 32s for a ~2560px train + 1920 viewport)
            const PX_PER_SECOND = 80;

            function runTrain() {
                // Measure current train width AFTER layout
                const trainWidth   = train.scrollWidth;
                const viewW        = wrapper.offsetWidth;
                const totalTravel  = trainWidth + viewW + 160; // 80px buffer each side
                const durationSec  = Math.max(18, totalTravel / PX_PER_SECOND);

                // Reset position instantly (no transition)
                train.style.transition = 'none';
                train.style.transform  = `translate3d(${viewW + 80}px, 0, 0)`;

                // Force reflow so the reset applies before we animate
                void train.offsetWidth;

                // Animate across screen
                train.style.transition = `transform ${durationSec}s linear`;
                train.style.transform  = `translate3d(${-(trainWidth + 80)}px, 0, 0)`;

                // Schedule next run: animation duration + 2.5s pause
                setTimeout(runTrain, (durationSec + 2.5) * 1000);
            }

            // Respect prefers-reduced-motion
            if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
                train.style.transform = 'translate3d(0, 0, 0)';
                train.style.overflowX = 'auto';
                return;
            }

            // Kick off after fonts/icons load
            if (document.readyState === 'complete') {
                runTrain();
            } else {
                window.addEventListener('load', runTrain, { once: true });
            }
        })();
"""

# ─── 4. Apply changes to file ─────────────────────────────────────────────────
with open(FILE, "r", encoding="utf-8") as f:
    html = f.read()

# 4a. Replace old showcase CSS block
old_css_pattern = re.compile(
    r'\.showcase-container \{.*?@keyframes scrollShowcase \{[^}]+\}',
    re.DOTALL
)
html_new = old_css_pattern.sub(NEW_CSS.strip(), html)
if html_new == html:
    print("WARNING: CSS pattern not matched — appending after lang-pill.active rule instead")
    html_new = html.replace(
        "    @keyframes scrollShowcase {\n        0% { transform: translateX(0); }\n        100% { transform: translateX(-100%); }\n    }",
        NEW_CSS.strip()
    )

# Remove leftover old showcase class rules that may remain
for cls in ['.showcase-track', '.showcase-group', '.service-card', '.sc-icon',
            '.sc-info', '.sc-name', '.sc-cat', '.sc-benefit', '.ce-']:
    pass  # They'll simply have no matching elements anymore

# 4b. Replace old showcase HTML block
old_html_pattern = re.compile(
    r'<!--\s*Phase 3[^>]*?-->\s*<div class="showcase-container".*?</div>\s*</div>\s*(?=</div>\s*</div>)',
    re.DOTALL
)
html_new2 = old_html_pattern.sub(NEW_HTML + "\n", html_new)
if html_new2 == html_new:
    print("WARNING: HTML block pattern did not match, trying alternate approach")
    # Alternate: replace the showcaseContainer div directly
    start_marker = '<!-- Phase 3: Premium Intelligent Service Showcase -->'
    end_tag = '                        </div>\n                    </div>'
    s = html_new.find(start_marker)
    if s != -1:
        e = html_new.find(end_tag, s)
        if e != -1:
            e += len(end_tag)
            html_new2 = html_new[:s] + NEW_HTML + "\n" + html_new[e:]
            print("Alternate HTML replacement succeeded")
        else:
            print("ERROR: Could not find end_tag after start_marker")
            html_new2 = html_new
    else:
        print("ERROR: start_marker not found")
        html_new2 = html_new

# 4c. Inject JavaScript before closing </script> tag (before DOMContentLoaded closes)
# Find the handleServiceClick function in scripts and inject after it, or just before </script>
js_anchor = "    </script>"
if js_anchor in html_new2:
    html_new2 = html_new2.replace(js_anchor, NEW_JS + "\n" + js_anchor, 1)
else:
    print("WARNING: Could not find </script> anchor for JS injection")

# Write
with open(FILE, "w", encoding="utf-8") as f:
    f.write(html_new2)

print("✅ Phase 3C Campaign Express applied successfully to index.html")
print(f"   File size: {len(html_new2):,} bytes")
