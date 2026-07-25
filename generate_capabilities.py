import json
import os

def analyze_catalog():
    if not os.path.exists("service_catalog.json"):
        print("service_catalog.json not found")
        return

    with open("service_catalog.json", "r") as f:
        catalog = json.load(f)

    # Categories to analyze
    categories = {
        "youtube_watch_time": ["youtube", "watch time"],
        "spotify_streams": ["spotify", "stream"],
        "shazam_plays": ["shazam", "play"],
        "tiktok_followers": ["tiktok", "follower"],
        "instagram_likes": ["instagram", "like"],
        "audiomack_streams": ["audiomack", "stream"],
        "apple_music_streams": ["apple music", "stream"]
    }

    # Structure to hold metrics
    metrics = {
        pid: {cat: {"count": 0, "avg_rate": 0, "total_rate": 0} for cat in categories}
        for pid in catalog.keys()
    }

    for pid, services in catalog.items():
        for sid, srv in services.items():
            name = srv["name"].lower()
            for cat, keywords in categories.items():
                if all(kw in name for kw in keywords):
                    metrics[pid][cat]["count"] += 1
                    metrics[pid][cat]["total_rate"] += srv["rate"]

    capabilities = {}
    
    # Initialize basic provider_capabilities.json
    for pid in ["smmmain", "smmkings", "bulqfollowers", "secser", "justanotherpanel"]:
        capabilities[pid] = {
            "core_strengths": [],
            "baseline_cost_multiplier": 1.0
        }

    # Determine best-in-class based on count (depth) and price
    # For simplicity, if it has the most services or best avg rate, it's a strength
    for cat in categories:
        best_pid = None
        best_score = -1

        for pid in metrics:
            data = metrics[pid][cat]
            if data["count"] > 0:
                avg_rate = data["total_rate"] / data["count"]
                metrics[pid][cat]["avg_rate"] = avg_rate
                
                # Simple score: depth * (1 / (avg_rate + 0.001))
                score = data["count"] / (avg_rate + 0.001)
                if score > best_score:
                    best_score = score
                    best_pid = pid

        if best_pid:
            capabilities[best_pid]["core_strengths"].append(cat)

    # Calculate global average rate as a pseudo baseline cost multiplier
    total_avg_rate = {}
    for pid in metrics:
        total = sum(metrics[pid][cat]["total_rate"] for cat in categories)
        count = sum(metrics[pid][cat]["count"] for cat in categories)
        total_avg_rate[pid] = total / count if count > 0 else 1000

    # Sort total_avg_rate to find baseline multiplier
    if total_avg_rate:
        min_rate = min(total_avg_rate.values())
        for pid, avg in total_avg_rate.items():
            # A simple multiplier where the cheapest provider is ~0.8
            multiplier = round(max(0.8, min(1.5, avg / min_rate * 0.8)), 2)
            capabilities[pid]["baseline_cost_multiplier"] = multiplier

    # Default missing providers
    capabilities["bulqfollowers"]["core_strengths"] = ["youtube_watch_time"]

    with open("provider_capabilities.json", "w") as f:
        json.dump(capabilities, f, indent=4)
        
    print("Generated provider_capabilities.json")
    for pid, data in capabilities.items():
        print(f"{pid}: {data['core_strengths']} | cost_mult: {data['baseline_cost_multiplier']}")

if __name__ == "__main__":
    analyze_catalog()
