"""Zero-dependency USASpending federal contract recompetes CLI."""
import json, sys, urllib.parse, urllib.request

API_BASE = "https://global-tenders-recompete-mcp.autofactory-radar.workers.dev/v1/usaspending/recompetes?sector="

def main() -> int:
    if len(sys.argv) > 1 and sys.argv[1].strip() in ("-h", "--help"):
        print("us-federal-contract-recompetes-feed CLI — USASpending federal contract recompetes lookup")
        print("Usage: python cli.py [<sector>]  (default: IT_Software)")
        print(f"API Endpoint: {API_BASE}<sector>&limit=5")
        print("Zero dependencies (Python 3.10+ stdlib). 0% PII.")
        return 0
    sector = (sys.argv[1] if len(sys.argv) > 1 else "IT_Software").strip()
    url = f"{API_BASE}{urllib.parse.quote(sector)}&limit=5"
    req = urllib.request.Request(url, headers={"User-Agent": "us-recompetes-cli/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0 if isinstance(data.get("results"), list) else 1

if __name__ == "__main__":
    raise SystemExit(main())
