"""Zero-dependency USASpending federal contract recompetes CLI."""
import json, sys, urllib.parse, urllib.request

def main() -> int:
    sector = (sys.argv[1] if len(sys.argv) > 1 else "IT_Software").strip()
    url = f"https://global-tenders-recompete-mcp.autofactory-radar.workers.dev/v1/usaspending/recompetes?sector={urllib.parse.quote(sector)}&limit=5"
    req = urllib.request.Request(url, headers={"User-Agent": "us-recompetes-cli/1.0"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    print(json.dumps(data, indent=2, ensure_ascii=False))
    return 0 if isinstance(data.get("results"), list) else 1

if __name__ == "__main__":
    raise SystemExit(main())
