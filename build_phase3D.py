#!/usr/bin/env python3
"""
Phase 3D — Campaign Express FINAL
Complete surgical rewrite of the showcase section.
Fixes:
  - Multiple specialized trains (4 trains, each category separate)
  - Engine SVG redesigned (aerodynamic metro nose)
  - Coaches tightly coupled (gap:0, connected couplers)
  - Continuous roof line
  - Proper wheels (SVG-drawn in bogies)
  - Premium track
  - JS multi-train queue (not a single mega-train)
  - All debug text removed (coaches JS-built, not HTML-hardcoded)
  - Language selector + chat input FULLY PRESERVED
  - Welcome section intact
"""

FILE = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/templates/index.html"

# ─── ICONS (returns HTML string) ─────────────────────────────────────────────
ICONS = {
    "Spotify":                  '<i class="fa-brands fa-spotify" style="color:#1DB954;"></i>',
    "Apple Music":              '<i class="fa-brands fa-apple" style="color:#FC3C44;"></i>',
    "YouTube Music":            '<i class="fa-brands fa-youtube" style="color:#FF0000;"></i>',
    "Amazon Music":             '<i class="fa-brands fa-amazon" style="color:#FF9900;"></i>',
    "Boomplay":                 '<svg viewBox="0 0 24 24" fill="none" stroke="#EF233C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><polygon points="5 3 19 12 5 21 5 3"/></svg>',
    "Audiomack":                '<svg viewBox="0 0 32 32" fill="#FF7700"><path d="M16 4a12 12 0 1 0 0 24A12 12 0 0 0 16 4zm0 19a7 7 0 1 1 0-14 7 7 0 0 1 0 14zm0-11a4 4 0 1 0 0 8 4 4 0 0 0 0-8zm0 5.5a1.5 1.5 0 1 1 0-3 1.5 1.5 0 0 1 0 3z"/></svg>',
    "SoundCloud":               '<i class="fa-brands fa-soundcloud" style="color:#FF5500;"></i>',
    "Deezer":                   '<i class="fa-brands fa-deezer" style="color:#A238FF;"></i>',
    "TIDAL":                    '<svg viewBox="0 0 48 48" fill="white"><path d="M24 6 L15 22 L24 38 L33 22Z" opacity="0.9"/><path d="M7 22 L15 22 L24 38 L16 38Z" opacity="0.55"/><path d="M41 22 L33 22 L24 38 L32 38Z" opacity="0.55"/></svg>',
    "Instagram":                '<i class="fa-brands fa-instagram" style="color:#E1306C;"></i>',
    "Facebook":                 '<i class="fa-brands fa-facebook" style="color:#1877F2;"></i>',
    "TikTok":                   '<i class="fa-brands fa-tiktok" style="color:#ffffff;"></i>',
    "LinkedIn":                 '<i class="fa-brands fa-linkedin" style="color:#0A66C2;"></i>',
    "Telegram":                 '<i class="fa-brands fa-telegram" style="color:#0088cc;"></i>',
    "Snapchat":                 '<i class="fa-brands fa-snapchat" style="color:#FFFC00;"></i>',
    "SEO":                      '<i class="fa-solid fa-magnifying-glass-chart" style="color:#EA4335;"></i>',
    "Website":                  '<i class="fa-solid fa-globe" style="color:#10B981;"></i>',
    "Branding":                 '<i class="fa-solid fa-tag" style="color:#EC4899;"></i>',
    "Email Marketing":          '<i class="fa-solid fa-envelope-open-text" style="color:#6C63FF;"></i>',
    "Google Business Profile":  '<i class="fa-brands fa-google" style="color:#4285F4;"></i>',
    "Podcast Promotion":        '<i class="fa-solid fa-podcast" style="color:#8B5CF6;"></i>',
    "Broadcast Promotion":      '<i class="fa-solid fa-bullhorn" style="color:#F59E0B;"></i>',
    "Smart Marketing":          '<i class="fa-solid fa-robot" style="color:#FB9129;"></i>',
    "AI Marketing":             '<i class="fa-solid fa-brain" style="color:#FB9129;"></i>',
    "Business Promotion":       '<i class="fa-solid fa-chart-line" style="color:#34D399;"></i>',
}

# 4 train definitions
TRAINS = [
    {
        "id": "train_music",
        "label": "Music Streaming",
        "accent": "#1DB954",
        "coaches": [
            ("Spotify",      "Music Streaming"),
            ("Apple Music",  "Music Streaming"),
            ("YouTube Music","Music Streaming"),
            ("Amazon Music", "Music Streaming"),
            ("Boomplay",     "Music Streaming"),
            ("Audiomack",    "Music Streaming"),
            ("SoundCloud",   "Music Streaming"),
            ("Deezer",       "Music Streaming"),
            ("TIDAL",        "Music Streaming"),
        ]
    },
    {
        "id": "train_social",
        "label": "Social Media",
        "accent": "#E1306C",
        "coaches": [
            ("Instagram",  "Social Media"),
            ("Facebook",   "Social Media"),
            ("TikTok",     "Social Media"),
            ("LinkedIn",   "Social Media"),
            ("Telegram",   "Social Media"),
            ("Snapchat",   "Social Media"),
        ]
    },
    {
        "id": "train_marketing",
        "label": "Marketing",
        "accent": "#6C63FF",
        "coaches": [
            ("SEO",                     "Digital Marketing"),
            ("Website",                 "Web Presence"),
            ("Branding",                "Brand Identity"),
            ("Email Marketing",         "Marketing"),
            ("Google Business Profile", "Local SEO"),
        ]
    },
    {
        "id": "train_growth",
        "label": "Business Growth",
        "accent": "#FB9129",
        "coaches": [
            ("Podcast Promotion",   "Business Growth"),
            ("Broadcast Promotion", "Business Growth"),
            ("Smart Marketing",     "AI Marketing"),
            ("AI Marketing",        "AI Services"),
            ("Business Promotion",  "Business Growth"),
        ]
    },
]

# ─── CSS (complete replacement) ───────────────────────────────────────────────
CSS = """
    /* ============================================================
       PHASE 3D – CAMPAIGN EXPRESS (FINAL)
       Multi-train premium metro animation system.
       GPU-accelerated. Zero regressions.
    ============================================================ */

    /* Wrapper: fixed height, flex-shrink-0 so it never collapses */
    .campaign-express-wrapper {
        width: 100%;
        height: 158px;          /* body(96) + wheel-drop(18) + pad(44) */
        position: relative;
        overflow: hidden;
        flex-shrink: 0;
        margin-top: 1.5rem;
    }
    @media (prefers-reduced-motion: reduce) {
        .ce-train { transition: none !important; }
    }

    /* ── TRACK ──────────────────────────────────────────── */
    .ce-track-layer {
        position: absolute;
        bottom: 16px;
        left: 0; right: 0;
        height: 20px;
        pointer-events: none;
        z-index: 1;
    }
    .ce-sleepers {
        position: absolute;
        inset: 0;
        background-image: repeating-linear-gradient(
            90deg,
            rgba(255,255,255,0.06) 0px,
            rgba(255,255,255,0.06) 12px,
            transparent 12px,
            transparent 26px
        );
    }
    .ce-rail {
        position: absolute;
        left: 0; right: 0;
        height: 3px;
        border-radius: 2px;
        background: linear-gradient(90deg,
            transparent 0%,
            rgba(255,255,255,0.12) 6%,
            rgba(255,255,255,0.22) 50%,
            rgba(255,255,255,0.12) 94%,
            transparent 100%
        );
        box-shadow: 0 1px 3px rgba(0,0,0,0.5);
    }
    .ce-rail.top-rail { top: 3px; }
    .ce-rail.bot-rail { bottom: 3px; }
    .ce-rail-glow {
        position: absolute;
        bottom: -6px; left: 15%; right: 15%;
        height: 10px;
        background: radial-gradient(ellipse, rgba(251,145,41,0.1) 0%, transparent 70%);
        border-radius: 50%;
    }

    /* ── CATENARY ────────────────────────────────────────── */
    .ce-catenary {
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 30px;
        pointer-events: none;
        z-index: 1;
    }

    /* ── TRAIN ───────────────────────────────────────────── */
    .ce-train {
        position: absolute;
        bottom: 16px;        /* sits on top of rails */
        left: 0;
        display: flex;
        align-items: flex-end;
        gap: 0;              /* tight coupling - no gap */
        will-change: transform;
        z-index: 2;
    }

    /* ── CATEGORY LABEL (floats above train entrance) ────── */
    .ce-train-label {
        position: absolute;
        top: 4px;
        left: 50%;
        transform: translateX(-50%);
        font-family: var(--font-heading);
        font-size: 0.68rem;
        font-weight: 700;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        color: rgba(255,255,255,0.4);
        pointer-events: none;
        white-space: nowrap;
        z-index: 5;
    }

    /* ── ENGINE ──────────────────────────────────────────── */
    .ce-engine {
        width: 170px;
        height: 96px;
        flex-shrink: 0;
        position: relative;
    }
    .ce-engine svg {
        width: 100%;
        height: 100%;
        display: block;
        overflow: visible;
    }

    /* ── COACH ───────────────────────────────────────────── */
    .ce-coach {
        width: 110px;
        height: 96px;
        flex-shrink: 0;
        position: relative;
        cursor: pointer;
    }
    /* Coach body */
    .ce-coach-body {
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 78px;
        background: linear-gradient(
            170deg,
            rgba(38, 43, 65, 0.97) 0%,
            rgba(20, 24, 40, 0.97) 100%
        );
        border: 1px solid rgba(255,255,255,0.09);
        border-radius: 0 0 4px 4px;
        box-shadow:
            0 4px 20px rgba(0,0,0,0.45),
            inset 0 1px 0 rgba(255,255,255,0.06);
        overflow: hidden;
    }
    /* Roof accent stripe */
    .ce-coach-body::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 4px;
        background: var(--ce-accent, rgba(251,145,41,0.85));
    }
    /* Metallic body sheen */
    .ce-coach-body::after {
        content: '';
        position: absolute;
        top: 4px; left: 0; right: 0;
        height: 22px;
        background: linear-gradient(180deg,
            rgba(255,255,255,0.04) 0%,
            transparent 100%
        );
    }
    /* Door outline lines */
    .ce-door {
        position: absolute;
        top: 10px;
        width: 1px;
        bottom: 10px;
        background: rgba(255,255,255,0.06);
    }
    .ce-door.left  { left: 28px; }
    .ce-door.right { right: 28px; }

    /* Window */
    .ce-window {
        position: absolute;
        top: 10px;
        left: 50%;
        transform: translateX(-50%);
        width: 50px;
        height: 38px;
        background: rgba(255,255,255,0.03);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 6px 6px 3px 3px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.25rem;
        color: var(--text-primary);
        box-shadow: inset 0 1px 0 rgba(255,255,255,0.05);
        transition: box-shadow 0.2s ease;
        overflow: hidden;
    }
    .ce-window svg { width: 22px; height: 22px; }
    /* Glass glare on window */
    .ce-window::after {
        content: '';
        position: absolute;
        top: 2px; left: 4px;
        width: 40%;
        height: 40%;
        background: linear-gradient(135deg, rgba(255,255,255,0.1), transparent);
        border-radius: 3px;
        pointer-events: none;
    }
    .ce-coach:hover .ce-window {
        box-shadow:
            inset 0 1px 0 rgba(255,255,255,0.08),
            0 0 12px rgba(251,145,41,0.08);
    }

    /* Coach label */
    .ce-label {
        position: absolute;
        bottom: 5px;
        left: 0; right: 0;
        text-align: center;
        padding: 0 3px;
        line-height: 1;
    }
    .ce-service-name {
        display: block;
        font-family: var(--font-heading);
        font-size: 0.65rem;
        font-weight: 700;
        color: rgba(255,255,255,0.9);
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
        letter-spacing: 0.2px;
    }
    .ce-service-cat {
        display: block;
        font-size: 0.54rem;
        font-weight: 700;
        color: var(--ce-accent, rgba(251,145,41,0.85));
        text-transform: uppercase;
        letter-spacing: 0.6px;
        margin-top: 2px;
        white-space: nowrap;
        overflow: hidden;
        text-overflow: ellipsis;
    }

    /* ── WHEELS / BOGIES ─────────────────────────────────── */
    .ce-bogies {
        position: absolute;
        bottom: -18px;
        left: 6px; right: 6px;
        display: flex;
        justify-content: space-between;
        pointer-events: none;
    }
    .ce-bogie {
        width: 30px;
        height: 8px;
        background: rgba(22,25,40,0.95);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 2px;
        position: relative;
    }
    .ce-bogie::before, .ce-bogie::after {
        content: '';
        position: absolute;
        bottom: -7px;
        width: 12px; height: 12px;
        border-radius: 50%;
        background:
            radial-gradient(circle at 38% 32%,
                rgba(72,76,100,1) 0%,
                rgba(22,24,38,1) 60%,
                rgba(10,12,24,1) 100%
            );
        border: 1px solid rgba(255,255,255,0.13);
        box-shadow: inset 0 1px 0 rgba(255,255,255,0.05);
    }
    .ce-bogie::before { left: 1px; }
    .ce-bogie::after  { right: 1px; }

    /* ── COUPLER ─────────────────────────────────────────── */
    .ce-coupler-bar {
        position: absolute;
        right: -4px;
        top: 40px;
        width: 4px;
        height: 8px;
        background: rgba(90,96,120,1);
        border-radius: 0 2px 2px 0;
        z-index: 3;
    }

    /* ── HEADLIGHT PULSE ─────────────────────────────────── */
    @keyframes ceHLPulse {
        0%, 100% { opacity: 0.75; }
        50%       { opacity: 1.0; }
    }
    .ce-hl { animation: ceHLPulse 2s ease-in-out infinite; }

    /* ── HOVER LIFT ──────────────────────────────────────── */
    .ce-coach:hover .ce-coach-body {
        border-color: rgba(251,145,41,0.3);
    }
"""

# ─── ENGINE SVG (aerodynamic metro design) ────────────────────────────────────
ENGINE_SVG = """<svg viewBox="0 0 170 96" xmlns="http://www.w3.org/2000/svg" overflow="visible">
  <defs>
    <linearGradient id="ceEngBody" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%"   stop-color="#2e3455"/>
      <stop offset="100%" stop-color="#161828"/>
    </linearGradient>
    <linearGradient id="ceEngNose" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%"   stop-color="#FB9129"/>
      <stop offset="100%" stop-color="#c96200"/>
    </linearGradient>
    <linearGradient id="ceWind" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%"   stop-color="rgba(140,200,255,0.14)"/>
      <stop offset="100%" stop-color="rgba(80,140,200,0.04)"/>
    </linearGradient>
    <radialGradient id="ceHL1" cx="50%" cy="50%" r="50%">
      <stop offset="0%"   stop-color="#FFFBE6"/>
      <stop offset="100%" stop-color="#FFD06A" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="ceWheel" cx="38%" cy="32%" r="60%">
      <stop offset="0%"   stop-color="#4a4e6e"/>
      <stop offset="65%"  stop-color="#1e2035"/>
      <stop offset="100%" stop-color="#0c0d18"/>
    </radialGradient>
    <filter id="ceGlow">
      <feGaussianBlur stdDeviation="2.5" result="b"/>
      <feComposite in="SourceGraphic" in2="b" operator="over"/>
    </filter>
  </defs>

  <!-- ── Main body ── -->
  <path d="M170,0 L170,78 L30,78 Q14,78 6,64 L0,48 L0,28 Q0,14 14,8 L170,0 Z"
        fill="url(#ceEngBody)"
        stroke="rgba(255,255,255,0.08)" stroke-width="0.7"/>

  <!-- ── Roof orange stripe ── -->
  <path d="M14,0 L170,0 L170,5 L14,5 Q8,5 6,9 Z"
        fill="url(#ceEngNose)"/>

  <!-- ── Aerodynamic nose accent ── -->
  <path d="M0,28 Q0,14 14,8 L14,5 Q6,5 0,22 Z"
        fill="url(#ceEngNose)" opacity="0.92"/>

  <!-- ── Windshield (driver cab) ── -->
  <path d="M35,6 L150,6 L150,46 L35,46 Q28,46 28,38 L28,14 Q28,6 35,6 Z"
        fill="url(#ceWind)"
        stroke="rgba(255,255,255,0.1)" stroke-width="0.7"/>

  <!-- Windshield top glare -->
  <path d="M36,8 L100,8 L100,16 L36,16 Z" fill="rgba(255,255,255,0.05)" rx="2"/>

  <!-- ── Headlights cluster ── -->
  <!-- Upper headlight (white) -->
  <rect x="3" y="20" width="12" height="8" rx="3"
        fill="#1e2235" stroke="rgba(255,255,255,0.08)" stroke-width="0.5"/>
  <ellipse cx="9" cy="24" rx="4" ry="3" fill="url(#ceHL1)" class="ce-hl" filter="url(#ceGlow)"/>
  <!-- Beam halo -->
  <ellipse cx="-4" cy="24" rx="9" ry="5" fill="rgba(255,251,230,0.08)" class="ce-hl"/>

  <!-- Lower accent light (orange) -->
  <rect x="3" y="31" width="12" height="6" rx="2"
        fill="#1e2235" stroke="rgba(255,255,255,0.06)" stroke-width="0.5"/>
  <ellipse cx="9" cy="34" rx="3" ry="2" fill="rgba(251,145,41,0.85)" class="ce-hl"/>

  <!-- ── NaijaBoost branding ── -->
  <text x="98" y="60" text-anchor="middle"
        font-family="Outfit,sans-serif" font-weight="800" font-size="9.5"
        fill="rgba(255,255,255,0.94)" letter-spacing="0.2">NaijaBoost AI</text>
  <text x="98" y="72" text-anchor="middle"
        font-family="Outfit,sans-serif" font-weight="600" font-size="6.5"
        fill="rgba(251,145,41,0.85)" letter-spacing="1.8">CAMPAIGN EXPRESS</text>

  <!-- ── Bogie 1 ── -->
  <rect x="18" y="78" width="40" height="8" rx="2" fill="#14162a" stroke="rgba(255,255,255,0.08)" stroke-width="0.5"/>
  <circle cx="28" cy="90" r="8" fill="url(#ceWheel)" stroke="rgba(255,255,255,0.14)" stroke-width="0.8"/>
  <circle cx="28" cy="90" r="3.5" fill="#1e2035"/>
  <circle cx="48" cy="90" r="8" fill="url(#ceWheel)" stroke="rgba(255,255,255,0.14)" stroke-width="0.8"/>
  <circle cx="48" cy="90" r="3.5" fill="#1e2035"/>

  <!-- ── Bogie 2 ── -->
  <rect x="110" y="78" width="40" height="8" rx="2" fill="#14162a" stroke="rgba(255,255,255,0.08)" stroke-width="0.5"/>
  <circle cx="120" cy="90" r="8" fill="url(#ceWheel)" stroke="rgba(255,255,255,0.14)" stroke-width="0.8"/>
  <circle cx="120" cy="90" r="3.5" fill="#1e2035"/>
  <circle cx="140" cy="90" r="8" fill="url(#ceWheel)" stroke="rgba(255,255,255,0.14)" stroke-width="0.8"/>
  <circle cx="140" cy="90" r="3.5" fill="#1e2035"/>

  <!-- ── Rear coupler ── -->
  <rect x="168" y="35" width="4" height="8" rx="1" fill="rgba(90,96,120,1)"/>
</svg>"""

# ─── HTML BLOCK ───────────────────────────────────────────────────────────────
NEW_SECTION_HTML = """                        <!-- Phase 3D: Campaign Express — Multi-Train System -->
                        <div class="campaign-express-wrapper" id="campaignExpressWrapper">

                            <!-- Category label (updated by JS) -->
                            <div class="ce-train-label" id="ceTrainLabel"></div>

                            <!-- Railway Track -->
                            <div class="ce-track-layer" aria-hidden="true">
                                <div class="ce-sleepers"></div>
                                <div class="ce-rail top-rail"></div>
                                <div class="ce-rail bot-rail"></div>
                                <div class="ce-rail-glow"></div>
                            </div>

                            <!-- Catenary Wire -->
                            <svg class="ce-catenary" aria-hidden="true" preserveAspectRatio="none" viewBox="0 0 1200 30">
                                <path d="M0,4 Q300,16 600,4 Q900,16 1200,4"
                                      fill="none" stroke="rgba(255,255,255,0.14)" stroke-width="0.8"/>
                                <line x1="120" y1="0" x2="120" y2="16" stroke="rgba(255,255,255,0.1)" stroke-width="1.2"/>
                                <line x1="360" y1="0" x2="360" y2="16" stroke="rgba(255,255,255,0.1)" stroke-width="1.2"/>
                                <line x1="600" y1="0" x2="600" y2="16" stroke="rgba(255,255,255,0.1)" stroke-width="1.2"/>
                                <line x1="840" y1="0" x2="840" y2="16" stroke="rgba(255,255,255,0.1)" stroke-width="1.2"/>
                                <line x1="1080" y1="0" x2="1080" y2="16" stroke="rgba(255,255,255,0.1)" stroke-width="1.2"/>
                            </svg>

                            <!-- Train (JS builds and animates this) -->
                            <div class="ce-train" id="ceTrain" aria-hidden="true"></div>
                        </div>"""

# ─── JS ───────────────────────────────────────────────────────────────────────
import json

trains_js_data = []
for t in TRAINS:
    coaches_data = []
    for name, cat in t["coaches"]:
        icon_html = ICONS.get(name, '<i class="fa-solid fa-star"></i>')
        coaches_data.append({
            "name": name,
            "cat": cat,
            "icon": icon_html,
            "service": name
        })
    trains_js_data.append({
        "label": t["label"],
        "accent": t["accent"],
        "coaches": coaches_data
    })

JS = """
        /* ============================================================
           CAMPAIGN EXPRESS — Multi-Train Queue Controller
           Phase 3D Final.
        ============================================================ */
        (function initCampaignExpress() {
            const trainEl   = document.getElementById('ceTrain');
            const wrapper   = document.getElementById('campaignExpressWrapper');
            const labelEl   = document.getElementById('ceTrainLabel');
            if (!trainEl || !wrapper) return;
            if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

            const TRAINS = """ + json.dumps(trains_js_data, ensure_ascii=False) + """;

            const PX_PER_SECOND = 75;  // comfortable, premium pace
            let trainIdx = 0;

            function buildEngine(accent) {
                return `<div class="ce-engine" style="--ce-accent:${accent}">""" + ENGINE_SVG.replace('\n', '') + """</div>`;
            }

            function buildCoach(c, accent) {
                const escapedService = c.service.replace(/'/g, "\\\\'");
                return `<div class="ce-coach" style="--ce-accent:${accent}" onclick="handleServiceClick('${escapedService}')" title="${c.name}">
                    <div class="ce-coach-body">
                        <div class="ce-door left"></div>
                        <div class="ce-door right"></div>
                        <div class="ce-window">${c.icon}</div>
                        <div class="ce-label">
                            <span class="ce-service-name">${c.name}</span>
                            <span class="ce-service-cat">${c.cat}</span>
                        </div>
                        <div class="ce-coupler-bar"></div>
                    </div>
                    <div class="ce-bogies">
                        <div class="ce-bogie"></div>
                        <div class="ce-bogie"></div>
                    </div>
                </div>`;
            }

            function runTrain() {
                const t      = TRAINS[trainIdx];
                trainIdx     = (trainIdx + 1) % TRAINS.length;
                const accent = t.accent;

                // Update floating label
                if (labelEl) labelEl.textContent = t.label;

                // Build train HTML
                let html = buildEngine(accent);
                t.coaches.forEach(c => { html += buildCoach(c, accent); });
                trainEl.innerHTML = html;

                // Force layout so scrollWidth is correct
                void trainEl.offsetWidth;

                const trainW = trainEl.scrollWidth;
                const viewW  = wrapper.offsetWidth || 800;
                const total  = trainW + viewW + 200;
                const dur    = Math.max(12, total / PX_PER_SECOND);

                // Position off-screen right instantly
                trainEl.style.transition = 'none';
                trainEl.style.transform  = `translate3d(${viewW + 100}px, 0, 0)`;
                void trainEl.offsetWidth; // flush

                // Animate across to off-screen left
                trainEl.style.transition = `transform ${dur}s linear`;
                trainEl.style.transform  = `translate3d(${-(trainW + 100)}px, 0, 0)`;

                // Schedule next train after this one exits + 2.5s gap
                setTimeout(runTrain, (dur + 2.5) * 1000);
            }

            // Start after everything loaded
            function kick() { setTimeout(runTrain, 500); }
            if (document.readyState === 'complete') { kick(); }
            else { window.addEventListener('load', kick, { once: true }); }
        })();
"""

# ─── APPLY TO FILE ────────────────────────────────────────────────────────────
with open(FILE, "r", encoding="utf-8") as f:
    html = f.read()

# STEP 1: Replace ALL the old CSS (everything from .showcase-container OR the
# first ce-* class declaration through the reduced-motion block)
import re

# Remove the old showcase/ce CSS block and replace with new
# Pattern: from start of .showcase-container or first .campaign-express-wrapper
# through @keyframes ceHLPulse block ends (the last ce-* rule before </style>)
css_pattern = re.compile(
    r'(\.showcase-container|\.campaign-express-wrapper)\s*\{.*?'
    r'(@media\s*\(prefers-reduced-motion[^}]+\}\s*\})',
    re.DOTALL
)
new_html = css_pattern.sub(CSS.strip(), html)
if new_html == html:
    print("WARNING: CSS pattern did not match. Trying simpler approach.")
    # Just insert the CSS right before </style>
    # But first remove old ce-* classes manually
    style_end = html.find('    </style>')
    if style_end != -1:
        # Cut everything from .showcase-container or .campaign-express-wrapper to </style>
        block_start = -1
        for marker in ['.showcase-container', '.campaign-express-wrapper']:
            idx = html.find(marker)
            if idx != -1 and idx < style_end:
                if block_start == -1 or idx < block_start:
                    block_start = idx
        if block_start != -1:
            new_html = html[:block_start] + CSS.strip() + '\n    </style>' + html[style_end+len('    </style>'):]
            print("Simpler CSS approach succeeded")
        else:
            print("ERROR: Could not find CSS block start")
            new_html = html
else:
    print("✅ CSS replaced via regex pattern")

# STEP 2: Replace the entire welcome section inner content
# From the line with the h2 welcome through the closing of ai-canvas-container
# We anchor on the known h2 welcome div start and find the prompt-area-container
welcome_start = '                    <div style="display:flex; flex-direction:column; align-items:center; justify-content:center; height:100%; color:var(--text-secondary); text-align:center; padding:2rem;">'
canvas_end_marker = '\n            </div>\n\n            <!-- Prompt Area -->'

s = new_html.find(welcome_start)
e = new_html.find(canvas_end_marker, s)

if s != -1 and e != -1:
    # Replace from welcome_start through canvas_end_marker (exclusive)
    replacement = welcome_start + """
                        <h2 id="welcomeHeadline" style="color:white; font-family:var(--font-heading); margin:0 0 0.5rem 0; font-size:1.8rem; font-weight:700;">Welcome to NaijaBoost AI.<br>Build Smarter. Grow Faster.</h2>
                        <p class="tagline" style="color:var(--accent-orange); font-size:1.1rem; font-weight:600; margin:0 0 1.5rem 0; letter-spacing:0.5px;">Work Smartly. Spend Wisely.</p>
                        <p class="assistant-intro" style="max-width:480px; line-height:1.6; font-size:1.05rem; color:var(--text-secondary);">I'm your AI Growth Strategist. Describe your business goal naturally, and I'll design, optimize, price, and launch the best campaign automatically.</p>

""" + NEW_SECTION_HTML + """

                    </div>
                </div>
            </div>"""
    new_html = new_html[:s] + replacement + new_html[e + len(canvas_end_marker):]
    # Re-insert the canvas_end_marker (we consumed it so add it back as the closing of canvas-container)
    insert_point = new_html.find('            <!-- Prompt Area -->', s)
    if insert_point != -1:
        new_html = new_html[:insert_point] + '\n' + new_html[insert_point:]
    print("✅ Welcome section HTML replaced cleanly")
else:
    print(f"ERROR: Could not find markers. s={s}, e={e}")

# STEP 3: Inject JS before the last </script> closing tag  
js_anchor = '    </script>\n</body>'
if js_anchor in new_html:
    new_html = new_html.replace(js_anchor, JS + '\n    </script>\n</body>', 1)
    print("✅ JS injected")
else:
    # Try alternate
    js_anchor2 = '    </script>'
    last_idx = new_html.rfind(js_anchor2)
    if last_idx != -1:
        new_html = new_html[:last_idx] + JS + '\n    </script>' + new_html[last_idx+len(js_anchor2):]
        print("✅ JS injected (alternate)")
    else:
        print("ERROR: Could not inject JS")

# Write output
with open(FILE, "w", encoding="utf-8") as f:
    f.write(new_html)

print(f"\n✅ Phase 3D applied. File size: {len(new_html):,} bytes")

# Quick verification
checks = [
    ("ce-train present",                      "id=\"ceTrain\"" in new_html),
    ("JS TRAINS array present",               "const TRAINS" in new_html),
    ("runTrain function present",             "function runTrain" in new_html),
    ("campaign-express-wrapper present",      "campaign-express-wrapper" in new_html),
    ("prompt-area-container present",         "prompt-area-container" in new_html),
    ("language selector present",             "languagePillsBar" in new_html),
    ("prompt-input present",                  "prompt-input" in new_html),
    ("old showcase-track NOT present",        "showcase-track" not in new_html),
    ("old service-card debug list NOT present","sc-benefit" not in new_html),
    ("welcome headline intact",               "welcomeHeadline" in new_html),
    ("Spotify in TRAINS data",                "Spotify" in new_html),
    ("Instagram in TRAINS data",              "Instagram" in new_html),
    ("Smart Marketing in TRAINS data",        "Smart Marketing" in new_html),
    ("Engine SVG present",                    "ceEngBody" in new_html),
    ("Wheel gradient present",                "ceWheel" in new_html),
    ("Category label div present",            "ceTrainLabel" in new_html),
]

all_ok = True
for label, result in checks:
    status = "✅" if result else "❌"
    if not result: all_ok = False
    print(f"  {status} {label}")

print()
print("ALL CHECKS PASSED ✅" if all_ok else "SOME CHECKS FAILED ❌")
