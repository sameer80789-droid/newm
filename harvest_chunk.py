import urllib.request
import urllib.error
import json
import time
import random
import argparse
import sys

BACK = "https://giftcode-token-eyo95im.soda-aur-cra-8956.chatgpt.site"
ORIGIN = "https://guide.forest-gifts-portal.workers.dev"

def fetch_token(code, prefix):
    uid = prefix + "00000" # Pad to 8+ digits
    body = json.dumps({"uid": uid, "giftCode": code}).encode()
    
    headers = {
        "Content-Type": "application/json",
        "Origin": ORIGIN,
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "*/*",
        "Accept-Language": "en-US,en;q=0.9",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "cross-site"
    }
    
    req = urllib.request.Request(BACK + "/api/generate", data=body, headers=headers, method="POST")
    
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            res = json.loads(r.read())
            return res.get("token")
    except urllib.error.HTTPError as e:
        if e.code == 429:
            time.sleep(60) # Wait on rate limit
            return fetch_token(code, prefix) # Retry
        return None
    except Exception:
        return None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--code", required=True)
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    results = {}
    print(f"Harvesting {args.code} from {args.start:04d} to {args.end:04d}...")
    
    for i in range(args.start, args.end + 1):
        prefix = f"{i:04d}"
        token = fetch_token(args.code, prefix)
        
        if token:
            results[prefix] = token
        
        # Rate limit safe: 3.2 to 4.0 seconds
        time.sleep(3.2 + random.uniform(0.1, 0.8))

        if i % 100 == 0:
            print(f"Progress: {i:04d} ({len(results)} found)")

    with open(args.out, "w") as f:
        json.dump(results, f, indent=2)
    print(f"Saved to {args.out}")

if __name__ == "__main__":
    main()
