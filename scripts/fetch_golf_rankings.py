"""Copy the top 100 of the Official World Golf Ranking into data/golf-rankings.json.
OWGR's API can't be read from a phone browser (no CORS), so this runs in GitHub Actions. Stdlib only."""
import json, os, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "golf-rankings.json")
URL = ("https://apiweb.owgr.com/api/owgr/rankings/getRankings?pageSize=100&pageNumber=1"
       "&regionId=0&countryId=0&sortString=Rank+ASC")
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; pugh-scores/1.0)"})
try:
    with urllib.request.urlopen(req, timeout=40) as r:
        d = json.loads(r.read().decode("utf-8"))
except Exception as e:
    print("OWGR fetch failed, keeping previous file:", e, file=sys.stderr)
    sys.exit(0)
from datetime import date, timedelta
def age_of(bd):
    try:
        b = date.fromisoformat(str(bd)[:10]); t = date.today()
        return t.year - b.year - ((t.month, t.day) < (b.month, b.day))
    except Exception:
        return None
players = []
for x in d.get("rankingsList", [])[:100]:
    p = x.get("player") or {}
    c = p.get("country") or {}
    players.append({"rank": x.get("rank"), "name": p.get("fullName") or (p.get("firstName", "") + " " + p.get("lastName", "")).strip(),
                    "country": c.get("code3") or c.get("name") or "", "avg": x.get("pointsAverage"), "events": x.get("divisorActual"), "last": x.get("lastWeekRank"), "age": age_of(p.get("birthDate"))})
t = date.today(); as_of = (t - timedelta(days=(t.weekday() + 1) % 7)).isoformat()  # OWGR publishes Sundays/Mondays
if not players:
    print("No players in response; keeping previous file", file=sys.stderr); sys.exit(0)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump({"asOf": str(as_of)[:10], "players": players}, open(OUT, "w", encoding="utf-8"), separators=(",", ":"))
print(f"Wrote {len(players)} players as of {as_of}")
