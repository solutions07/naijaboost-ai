import os
import json
import requests
from dotenv import load_dotenv

load_dotenv()

TIER_ONE_PROVIDERS = {
    "smmmain": {
        "url": "https://smmmain.com/api/v2",
        "key": os.environ.get("SMMMAIN_API_KEY", "")
    },
    "smmkings": {
        "url": "https://smmkings.com/api/v2",
        "key": os.environ.get("SMMKINGS_API_KEY", "")
    },
    "justanotherpanel": {
        "url": "https://justanotherpanel.com/api/v2",
        "key": os.environ.get("JUSTANOTHERPANEL_API_KEY", "")
    },
    "bulqfollowers": {
        "url": "https://bulqfollowers.com/api/v2",
        "key": os.environ.get("BULQFOLLOWERS_API_KEY", "")
    },
    "secser": {
        "url": "https://secsers.com/api/v2",
        "key": os.environ.get("SECSER_API_KEY", "")
    }
}

CATALOG_FILE = "service_catalog.json"

def sync_catalog():
    # Load existing catalog if present
    if os.path.exists(CATALOG_FILE):
        try:
            with open(CATALOG_FILE, "r") as f:
                catalog = json.load(f)
        except:
            catalog = {}
    else:
        catalog = {}

    for pid, pdata in TIER_ONE_PROVIDERS.items():
        if not pdata["key"]:
            print(f"[!] Warning: Missing API key for {pid}. Skipping sync.")
            continue
        
        print(f"[*] Syncing catalog for {pid}...")
        try:
            resp = requests.post(pdata["url"], data={"key": pdata["key"], "action": "services"}, timeout=15)
        except Exception as e:
            print(f"[-] Network Error fetching {pid}: {e}")
            continue

        if resp.status_code != 200:
            print(f"[-] HTTP Error fetching {pid}: HTTP {resp.status_code}")
            continue
        
        try:
            services = resp.json()
            if isinstance(services, dict) and "error" in services:
                print(f"[-] API Error for {pid}: {services['error']}")
                continue
        except ValueError:
            print(f"[-] Invalid JSON from {pid}")
            continue

        if not isinstance(services, list):
            print(f"[-] Unexpected format from {pid}")
            continue

        if pid not in catalog:
            catalog[pid] = {}

        inserted = 0
        for srv in services:
            try:
                sid = str(srv.get("service"))
                catalog[pid][sid] = {
                    "name": srv.get("name", ""),
                    "type": srv.get("type", ""),
                    "category": srv.get("category", ""),
                    "rate": float(srv.get("rate", 0)),
                    "min": int(srv.get("min", 0)),
                    "max": int(srv.get("max", 0)),
                    "dripfeed": bool(srv.get("dripfeed", False)),
                    "refill": bool(srv.get("refill", False)),
                }
                inserted += 1
            except Exception as e:
                print(f"Error parsing service {srv.get('service')} for {pid}: {e}")
        
        print(f"[+] Successfully synced {inserted} services for {pid}.")
    
    with open(CATALOG_FILE, "w") as f:
        json.dump(catalog, f, indent=4)
        
    print("Catalog sync complete. Saved to service_catalog.json.")

if __name__ == "__main__":
    sync_catalog()
