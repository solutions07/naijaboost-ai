import re

file_path = "/Users/mac/Desktop/AMD/PROJECT NAIJABOOST AI/templates/index.html"

new_css = """    .showcase-container {
        width: 100%;
        overflow: hidden;
        position: relative;
        padding: 2rem 0; /* Prevents shadow clipping */
        margin-top: 1rem;
        display: flex;
    }
    .showcase-track {
        display: flex;
        flex-shrink: 0;
        gap: 1.5rem;
        padding-right: 1.5rem; /* Gap between track 1 and track 2 */
        animation: scrollShowcase 90s linear infinite;
        will-change: transform;
    }
    .showcase-track:hover {
        animation-play-state: paused;
    }
    .showcase-group {
        display: flex;
        gap: 1.5rem;
    }
    .service-card {
        display: flex;
        align-items: center;
        gap: 1.25rem;
        width: 260px;
        padding: 1.25rem;
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 16px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.05);
        cursor: pointer;
        transition: transform 0.3s ease, border-color 0.3s ease, background 0.3s ease;
        flex-shrink: 0; /* Prevents squishing on resize */
    }
    .service-card:hover {
        background: rgba(255, 255, 255, 0.08);
        border-color: rgba(255, 255, 255, 0.2);
        transform: translateY(-4px);
        box-shadow: 0 8px 30px rgba(0, 0, 0, 0.1);
    }
    .sc-icon {
        font-size: 1.8rem;
        display: flex;
        align-items: center;
        justify-content: center;
        color: var(--text-primary);
        width: 48px;
        height: 48px;
        background: rgba(255, 255, 255, 0.03);
        border-radius: 12px;
        flex-shrink: 0;
    }
    .sc-icon img {
        width: 26px;
        height: 26px;
        border-radius: 4px;
        object-fit: contain;
    }
    .sc-info {
        display: flex;
        flex-direction: column;
        justify-content: center;
        gap: 0.3rem;
        text-align: left;
    }
    .sc-name {
        color: var(--text-primary);
        font-size: 1.05rem;
        font-weight: 700;
        line-height: 1.1;
        white-space: nowrap; /* CRITICAL */
    }
    .sc-cat {
        color: var(--accent-orange);
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        line-height: 1;
        white-space: nowrap;
    }
    .sc-benefit {
        color: var(--text-muted);
        font-size: 0.85rem;
        font-weight: 500;
        line-height: 1.2;
        white-space: nowrap;
    }
    @keyframes scrollShowcase {
        0% { transform: translateX(0); }
        100% { transform: translateX(-100%); }
    }"""

track_content = """                                <!-- Category 1: Streaming Platforms -->
                                <div class="showcase-group">
                                    <div class="service-card" onclick="handleServiceClick('Spotify')">
                                        <div class="sc-icon"><i class="fa-brands fa-spotify" style="color:#1DB954;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Spotify</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Grow Streams</span></div>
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
                                    <div class="service-card" onclick="handleServiceClick('Boomplay')">
                                        <div class="sc-icon"><img src="https://logo.clearbit.com/boomplay.com" alt="Boomplay"></div>
                                        <div class="sc-info"><span class="sc-name">Boomplay</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Chart Top 10</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Audiomack')">
                                        <div class="sc-icon"><img src="https://logo.clearbit.com/audiomack.com" alt="Audiomack"></div>
                                        <div class="sc-info"><span class="sc-name">Audiomack</span><span class="sc-cat">Music Streaming</span><span class="sc-benefit">Trend Faster</span></div>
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
                                    <div class="service-card" onclick="handleServiceClick('Snapchat')">
                                        <div class="sc-icon"><i class="fa-brands fa-snapchat" style="color:#FFFC00;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Snapchat</span><span class="sc-cat">Social Media</span><span class="sc-benefit">Engage Youth</span></div>
                                    </div>
                                </div>
                                
                                <!-- Category 3: Business & Marketing Services -->
                                <div class="showcase-group">
                                    <div class="service-card" onclick="handleServiceClick('Google Business Profile')">
                                        <div class="sc-icon"><i class="fa-solid fa-store" style="color:#34A853;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Google Business Profile</span><span class="sc-cat">Local SEO</span><span class="sc-benefit">Increase Visibility</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('SEO')">
                                        <div class="sc-icon"><i class="fa-solid fa-magnifying-glass-chart" style="color:#EA4335;"></i></div>
                                        <div class="sc-info"><span class="sc-name">SEO</span><span class="sc-cat">Organic Growth</span><span class="sc-benefit">Top Rankings</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Email Marketing')">
                                        <div class="sc-icon"><i class="fa-solid fa-envelope-open-text"></i></div>
                                        <div class="sc-info"><span class="sc-name">Email Marketing</span><span class="sc-cat">Business Marketing</span><span class="sc-benefit">Reach Customers</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('AI Campaign Strategy')">
                                        <div class="sc-icon"><i class="fa-solid fa-robot" style="color:var(--accent-orange);"></i></div>
                                        <div class="sc-info"><span class="sc-name">AI Campaign Strategy</span><span class="sc-cat">Strategic Growth</span><span class="sc-benefit">Smart Growth</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Website')">
                                        <div class="sc-icon"><i class="fa-solid fa-globe" style="color:#FBBC05;"></i></div>
                                        <div class="sc-info"><span class="sc-name">Website</span><span class="sc-cat">Web Presence</span><span class="sc-benefit">Drive Traffic</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Branding')">
                                        <div class="sc-icon"><i class="fa-solid fa-tag"></i></div>
                                        <div class="sc-info"><span class="sc-name">Branding</span><span class="sc-cat">Identity Design</span><span class="sc-benefit">Elevate Image</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Podcast Promotion')">
                                        <div class="sc-icon"><i class="fa-solid fa-podcast"></i></div>
                                        <div class="sc-info"><span class="sc-name">Podcast Promotion</span><span class="sc-cat">Audio Marketing</span><span class="sc-benefit">Expand Audience</span></div>
                                    </div>
                                    <div class="service-card" onclick="handleServiceClick('Press Release')">
                                        <div class="sc-icon"><i class="fa-solid fa-bullhorn"></i></div>
                                        <div class="sc-info"><span class="sc-name">Press Release</span><span class="sc-cat">Public Relations</span><span class="sc-benefit">Media Coverage</span></div>
                                    </div>
                                </div>"""

new_html_block = f"""                        <!-- Phase 3: Premium Intelligent Service Showcase -->
                        <div class="showcase-container" id="showcaseContainer">
                            <div class="showcase-track">
{track_content}
                            </div>
                            <div class="showcase-track" aria-hidden="true">
{track_content}
                            </div>
                        </div>"""

with open(file_path, "r") as f:
    content = f.read()

# Replace CSS
content = re.sub(
    r'\.showcase-container \{.*?\@keyframes scrollShowcase \{\s*0% \{ transform: translateX\(0\); \}\s*100% \{ transform: translateX\(-50\%\); \}\s*\}', 
    new_css.strip(), 
    content, 
    flags=re.DOTALL
)

# Replace HTML
start_marker = "<!-- Phase 3: Intelligent Service Showcase -->"
end_marker = "                        </div>\n                    </div>\n                </div>"

# Find boundaries
html_start = content.find(start_marker)
if html_start != -1:
    # Find the end of the showcase container. It's the </div> right before the </div></div> closing the stream.
    html_end = content.find('                    </div>\n                </div>\n            </div>\n\n            <!-- Prompt Area -->', html_start)
    if html_end != -1:
        # Actually it's right before </div>\n                    </div>\n                </div>\n            </div>
        # Let's search for "<!-- Prompt Area -->" and step back.
        prompt_area = content.find('<!-- Prompt Area -->')
        # We replace everything from start_marker up to the </div> that closes showcaseContainer
        # Just use regex or string indexing carefully.
        end_idx = content.find('                        </div>\n                    </div>\n                </div>', html_start)
        
        content = content[:html_start] + new_html_block + "\n" + content[end_idx:]

with open(file_path, "w") as f:
    f.write(content)

print("Updated index.html successfully.")
