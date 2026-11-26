import urllib.request
import json
import time
import argparse
import sys

BACK = "https://giftcode-token-eyo95im.soda-aur-cra-8956.chatgpt.site"
ORIGIN = "https://guide.forest-gifts-portal.workers.dev"

def fetch_token(code, prefix):
    uid = prefix + "00000" # pad karke 10 digit ka banaya
    body = json.dumps({"uid": uid, "giftCode": code}).encode()
    req = urllib.request.Request(
        BACK + "/api/generate", data=body,
        headers={"Content-Type": "application/json", "Origin": ORIGIN},
        method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            res = json.loads(r.read())
            return res.get("token")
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
    print(f"Harvesting {args.code} from {args.start} to {args.end}...")
    
    for i in range(args.start, args.end + 1):
        prefix = f"{i:04d}"
        token = fetch_token(args.code, prefix)
        if token:
            results[prefix] = token
        
        # Rate limit safe: 3.2 seconds per request (18 req/min)
        time.sleep(3.2)

        if i % 100 == 0:
            print(f"Progress: {i} ({len(results)} found)")

    with open(args.out, "w") as f:
        json.dump(results, f, indent=2)
    print(f"Saved to {args.out}")

if __name__ == "__main__":
    main()
