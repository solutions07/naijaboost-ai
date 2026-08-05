import sys
file_path = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/templates/index.html"

with open(file_path, "r") as f:
    lines = f.readlines()

new_css = """    .showcase-container {
        width: 100%;
        max-width: 100%;
        overflow: hidden;
        position: relative;
        padding: 1.5rem 0;
        margin-top: 1rem;
    }
    .showcase-track {
        display: flex;
        width: max-content;
        animation: scrollShowcase 50s linear infinite;
    }
    .showcase-track:hover {
        animation-play-state: paused;
    }
    .showcase-group {
        display: flex;
        gap: 1.5rem;
        padding-right: 100vw; /* Ensure only one category scrolls at a time */
    }
    .service-card {
        display: flex;
        align-items: center;
        gap: 1rem;
        padding: 0.8rem 1.5rem;
        background: rgba(255, 255, 255, 0.04);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 12px;
        cursor: pointer;
        transition: all 0.25s ease;
        white-space: nowrap;
        flex-shrink: 0;
    }
    .service-card:hover {
        background: rgba(255, 255, 255, 0.08);
        border-color: var(--accent-orange);
        transform: translateY(-2px);
    }
    .sc-icon {
        font-size: 1.8rem;
        display: flex;
        align-items: center;
        justify-content: center;
        color: var(--text-primary);
    }
    .sc-icon img {
        width: 28px;
        height: 28px;
        border-radius: 6px;
        object-fit: contain;
    }
    .sc-info {
        display: flex;
        flex-direction: column;
        justify-content: center;
        gap: 0.2rem;
        text-align: left;
    }
    .sc-name {
        color: var(--text-primary);
        font-size: 1rem;
        font-weight: 600;
        line-height: 1;
    }
    .sc-cat {
        color: var(--accent-orange);
        font-size: 0.7rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        line-height: 1;
    }
    .sc-benefit {
        color: var(--text-muted);
        font-size: 0.85rem;
        line-height: 1;
    }
    @keyframes scrollShowcase {
        0% { transform: translateX(0); }
        100% { transform: translateX(-50%); }
    }
"""

new_html = """                                <!-- Category 1: Streaming Platforms -->
                                <div class="showcase-group">
                                    <div class="service-card" onclick="handleServiceClick('Spotify')">
                                        <div class="sc-icon"><i class="fa-brands fa-spotify" style="color:#1DB954;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Spotify</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Increase Streams</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Apple Music')">
                                        <div class="sc-icon"><i class="fa-brands fa-apple"></i></div>
                                        <div class="sc-info"><span class="sc-name">Apple Music</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Boost Listeners</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('YouTube Music')">
                                        <div class="sc-icon"><i class="fa-brands fa-youtube" style="color:#FF0000;"></i></div>
                                        <div class="sc-info"><span class="sc-name">YouTube Music</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Grow Subscribers</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Amazon Music')">
                                        <div class="sc-icon"><i class="fa-brands fa-amazon" style="color:#FF9900;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Amazon Music</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Expand Reach</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Audiomack')">
                                        <div class="sc-icon"><img src="https://logo.clearbit.com/audiomack.com" alt="Audiomack"></div>
                                        <div class="sc-info"><span class="sc-name">Audiomack</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Trend Faster</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Boomplay')">
                                        <div class="sc-icon"><img src="https://logo.clearbit.com/boomplay.com" alt="Boomplay"></div>
                                        <div class="sc-info"><span class="sc-name">Boomplay</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Chart Top 10</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('SoundCloud')">
                                        <div class="sc-icon"><i class="fa-brands fa-soundcloud" style="color:#FF5500;"></i></div>
                                        <div class="sc-info"><span class="sc-name">SoundCloud</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Gain Plays</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Deezer')">
                                        <div class="sc-icon"><i class="fa-brands fa-deezer"></i></div>
                                        <div class="sc-info"><span class="sc-name">Deezer</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Widen Audience</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('TIDAL')">
                                        <div class="sc-icon"><img src="https://logo.clearbit.com/tidal.com" alt="TIDAL"></div>
                                        <div class="sc-info"><span class="sc-name">TIDAL</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Premium Plays</span></div>
                                    </div>
                                </div>
                                
                                <!-- Category 2: Social Media Platforms -->
                                <div class="showcase-group">
                                    <div class="service-card" onclick="handleServiceClick('Instagram')">
                                        <div class="sc-icon"><i class="fa-brands fa-instagram" style="color:#E1306C;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Instagram</span><span class="sc-cat">Social Media</span><span class="sc-benefit">Grow Followers</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Facebook')">
                                        <div class="sc-icon"><i class="fa-brands fa-facebook" style="color:#1877F2;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Facebook</span><span class="sc-cat">Social Media</span><span class="sc-benefit">Increase Engagement</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('TikTok')">
                                        <div class="sc-icon"><i class="fa-brands fa-tiktok"></i></div>
                                        <div class="sc-info"><span class="sc-name">TikTok</span><span class="sc-cat">Social Media</span><span class="sc-benefit">Go Viral</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('LinkedIn')">
                                        <div class="sc-icon"><i class="fa-brands fa-linkedin" style="color:#0A66C2;"></i></div>
                                        <div class="sc-info"><span class="sc-name">LinkedIn</span><span class="sc-cat">Social Media</span><span class="sc-benefit">Build Authority</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Telegram')">
                                        <div class="sc-icon"><i class="fa-brands fa-telegram" style="color:#0088cc;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Telegram</span><span class="sc-cat">Social Media</span><span class="sc-benefit">Boost Members</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Pinterest')">
                                        <div class="sc-icon"><i class="fa-brands fa-pinterest" style="color:#E60023;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Pinterest</span><span class="sc-cat">Social Media</span><span class="sc-benefit">Drive Traffic</span></div>
                                    </div>
                                </div>
                                
                                <!-- Category 3: Business Growth Services -->
                                <div class="showcase-group">
                                    <div class="service-card" onclick="handleServiceClick('Google Business Profile')">
                                        <div class="sc-icon"><i class="fa-solid fa-store" style="color:#34A853;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Google Business Profile</span><span class="sc-cat">Business Growth</span><span class="sc-benefit">Rank Locally</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Website')">
                                        <div class="sc-icon"><i class="fa-solid fa-globe" style="color:#FBBC05;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Website</span><span class="sc-cat">Business Growth</span><span class="sc-benefit">Drive Traffic</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('SEO')">
                                        <div class="sc-icon"><i class="fa-solid fa-magnifying-glass-chart" style="color:#EA4335;"></i></div>
                                        <div class="sc-info"><span class="sc-name">SEO</span><span class="sc-cat">Business Growth</span><span class="sc-benefit">Top Rankings</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Email Marketing')">
                                        <div class="sc-icon"><i class="fa-solid fa-envelope-open-text"></i></div>
                                        <div class="sc-info"><span class="sc-name">Email Marketing</span><span class="sc-cat">Business Growth</span><span class="sc-benefit">Increase Sales</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Podcast Promotion')">
                                        <div class="sc-icon"><i class="fa-solid fa-podcast"></i></div>
                                        <div class="sc-info"><span class="sc-name">Podcast Promotion</span><span class="sc-cat">Business Growth</span><span class="sc-benefit">Gain Listeners</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Branding')">
                                        <div class="sc-icon"><i class="fa-solid fa-tag"></i></div>
                                        <div class="sc-info"><span class="sc-name">Branding</span><span class="sc-cat">Business Growth</span><span class="sc-benefit">Elevate Image</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Press Release')">
                                        <div class="sc-icon"><i class="fa-solid fa-bullhorn"></i></div>
                                        <div class="sc-info"><span class="sc-name">Press Release</span><span class="sc-cat">Business Growth</span><span class="sc-benefit">Media Coverage</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('AI Campaign Strategy')">
                                        <div class="sc-icon"><i class="fa-solid fa-robot" style="color:var(--accent-orange);"></i></div>
                                        <div class="sc-info"><span class="sc-name">AI Campaign Strategy</span><span class="sc-cat">Business Growth</span><span class="sc-benefit">Smart Growth</span></div>
                                    </div>
                                </div>
"""

# Replace CSS
css_start = -1
css_end = -1
for i, line in enumerate(lines):
    if ".showcase-container {" in line:
        css_start = i
    if "@keyframes scrollShowcase" in line:
        # find end of keyframes
        css_end = i + 3
        break

if css_start != -1 and css_end != -1:
    lines = lines[:css_start] + [new_css] + lines[css_end+1:]

# Replace HTML
html_start = -1
html_end = -1
for i, line in enumerate(lines):
    if "<!-- Category 1: Streaming Platforms -->" in line:
        if html_start == -1:
            html_start = i
    if 'id="showcaseContainer"' in line:
        pass
    if "<!-- Duplicate Set for Seamless Infinite Loop -->" in line:
        html_start_dup = i
    if "</div>" in line and html_start != -1 and i > html_start + 100:
        pass # finding the end is tricky

# Easier way: multi replace with regex or string replacement
import re
with open(file_path, "r") as f:
    content = f.read()

# Replace CSS block
content = re.sub(r'\.showcase-container \{.*?\@keyframes scrollShowcase \{\s*0% \{ transform: translateX\(0\); \}\s*100% \{ transform: translateX\(-50\%\); \}\s*\}', new_css.strip(), content, flags=re.DOTALL)

# Replace HTML block
# We know it starts at <!-- Category 1: Streaming Platforms --> and ends before </div>\n                        </div>\n                    </div>
# Let's just find the inner content of showcase-track
track_start = content.find('<div class="showcase-track">')
if track_start != -1:
    track_start += len('<div class="showcase-track">\n')
    track_end = content.find('</div>\n                        </div>\n                    </div>', track_start)
    if track_end != -1:
        # Need to insert original + duplicate
        full_new_html = new_html + "\n                                <!-- Duplicate Set for Seamless Infinite Loop -->\n" + new_html
        content = content[:track_start] + full_new_html + content[track_end:]

with open(file_path, "w") as f:
    f.write(content)
print("Updated successfully")
