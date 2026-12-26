"""Map each club in the Champions League, Europa League and Conference League to its country slug prefix
(e.g. "ger" from "ger.mainz") in data/clubs.json. ESPN's team endpoints have no CORS for phone browsers,
so this runs in GitHub Actions. Stdlib only."""
import json, os, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "clubs.json")
B = "https://site.api.espn.com/apis/site/v2/sports/soccer/{}/teams?limit=300"
# Clubs whose ESPN slug has no country in it (e.g. "team.viking_fk"). A new one is reported as "no country" in the Action log.
OVERRIDES = {
    "20024": "arm", "2980": "nor", "20710": "bih", "10834": "bul", "21943": "alb", "7672": "sui", "622": "hun", "20025": "geo",
    "20703": "and", "7922": "cze", "11505": "pol", "2528": "kaz", "20028": "ltu", "8169": "fin", "987": "nor", "17856": "gib",
    "20301": "swe", "3362": "svn", "617": "cyp", "22281": "cyp", "2290": "srb", "19246": "lva", "620": "nor", "21922": "aze",
    "494": "cze", "21615": "por", "5807": "bel", "8089": "rou", "510": "nor",
}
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
            code = OVERRIDES.get(str(t["id"])) or (slug.split(".")[0] if "." in slug else "")
            if len(code) == 3: clubs[str(t["id"])] = code
            else:
                clubs.pop(str(t["id"]), None)
                print("no country:", t["id"], t.get("displayName"), slug, file=sys.stderr)
    except Exception as e:
        print("failed", lg, e, file=sys.stderr)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(clubs, open(OUT, "w", encoding="utf-8"), separators=(",", ":"), sort_keys=True)
print(f"{len(clubs)} clubs")
