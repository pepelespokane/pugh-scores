"""Save each college sport's conference list (ESPN group id + name) to data/conferences.json.
The full standings files are huge (6 MB for men's basketball), so the phone app reads this small list,
filters scoreboards by team.conferenceId, and asks ESPN for one conference's standings at a time.
Off-season, ESPN lists only "NCAA Division I" for some sports (baseball, softball, volleyball); those
entries are dropped and the app hides the conference filter until real conferences appear.
Stdlib only; keeps the previous data for a sport if a fetch fails."""
import json, os, sys, urllib.request
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "conferences.json")
BASE = "https://site.web.api.espn.com/apis/v2/sports/"
SPORTS = {"cfb": "football/college-football?group=80", "mbb": "basketball/mens-college-basketball",
          "wbb": "basketball/womens-college-basketball", "cbase": "baseball/college-baseball",
          "csoft": "baseball/college-softball", "cvb": "volleyball/womens-college-volleyball"}
old = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
out = dict(old)
for key, path in SPORTS.items():
    p, _, q = path.partition("?")
    url = BASE + p + "/standings" + ("?" + q if q else "")
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=60) as r:
            d = json.loads(r.read().decode("utf-8"))
        found = []
        def walk(node):
            kids = node.get("children") or []
            if not kids and node is not d and node.get("id"):
                found.append({"id": str(node["id"]), "name": node["name"]})
            for k in kids:
                walk(k)
        walk(d)
        confs = [c for c in found if "division" not in c["name"].lower()]
        confs = sorted({c["id"]: c for c in confs}.values(), key=lambda c: c["name"])
        out[key] = confs
        print(key, len(confs))
    except Exception as e:
        print("WARN", key, e, file=sys.stderr)
os.makedirs(os.path.dirname(OUT), exist_ok=True)
json.dump(out, open(OUT, "w", encoding="utf-8"), separators=(",", ":"))
