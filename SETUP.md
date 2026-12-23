# Pugh Scores

Home-screen PWA for scores, standings and rankings, built around Stephen's teams and leagues
(dark score-card style; no ads, no news; all times Pacific; every game shows where to watch it).

- Live: https://pepelespokane.github.io/pugh-scores/
- Repo: github.com/pepelespokane/pugh-scores (public; no personal data in it)
- Local: `C:\Users\sfpug\Projects\personal\PughScores\`

## Tabs
- **Favorites**: Astros, Everton, Sam Houston MBB. Live / next / last game + standing; tap the team for
  full schedule. Favorites are `FAVORITES` in index.html (ESPN team ids: HOU 18, Everton 368, SHSU 2534).
- **Scores**: every league in `LEAGUES`, date arrows, college conference filter + Top 25 toggle.
  Tennis (ATP/WTA) and golf show only the majors. Friendlies are filtered to the USMNT.
- **Standings**: soccer tables (with UCL/relegation color stripes), MLB/NBA/NFL divisions,
  college conferences (one at a time).
- **Rankings**: AP polls (CFB/MBB/WBB), D1Baseball/softball/volleyball polls, ATP, WTA, OWGR.

## Data
- Live data straight from ESPN's public site API in the browser. **Use `site.web.api.espn.com`**:
  `site.api.espn.com` works in curl but browsers get no CORS header (found 12/23/26).
- `data/golf-rankings.json` (OWGR has no browser access) and `data/conferences.json` (college conference
  ids; full college standings are 6 MB) are refreshed daily by `.github/workflows/daily-data.yml`,
  which also deploys Pages. Daily commit keeps the cron alive.
- Off-season, ESPN publishes no conference data for college baseball/softball/volleyball, so their
  conference filter hides itself until the season starts.

## Where to watch
`SERVICES` in index.html maps ESPN channel names to services. "TV services" button toggles them
(saved per phone). Green = in lineup, gold = Peacock (dad's login, must-watch), gray = not in lineup.
Planned: ESPN bundle -> plain Disney+ ~3/25/27; cancel YouTube TV late May 2027.

## Install
Safari -> Share -> Add to Home Screen. Bump `CACHE_NAME` in service-worker.js on each release.
