"""Map each club in the Champions League, Europa League and Conference League to its country slug prefix
(e.g. "ger" from "ger.mainz") in data/clubs.json. ESPN's team endpoints have no CORS for phone browsers,
so this runs in GitHub Actions. Stdlib only."""
import json, os, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "clubs.json")
B = "https://site.api.espn.com/apis/site/v2/sports/soccer/{}/teams?limit=300"
clubs = {}
try:
    clubs = json.load(open(OUT, encoding="utf-8"))  # keep clubs from earlier seasons/rounds
except Exception:
    pass
for lg in ("uefa.champions", "uefa.europa", "uefa.europa.conf"):
    try:
        with urllib.request.urlopen(urllib.request.Request(B.format(lg), headers={"User-Agent": "Mozilla/5.0"}), timeout=40) as r:
            d = json.loads(r.read().decode("utf-8"))
        for t in d["sports"][0]["leagues"][0]["teams"]:
            t = t["team"]; slug = t.get("slug") or ""
            if "." in slug: clubs[str(t["id"])] = slug.split(".")[0]
    except Exception as e:
        print("failed", lg, e, file=sys.stderr)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(clubs, open(OUT, "w", encoding="utf-8"), separators=(",", ":"), sort_keys=True)
print(f"{len(clubs)} clubs")
