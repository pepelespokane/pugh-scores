# Pugh Scores

Home-screen PWA for scores, standings and rankings, built around Stephen's teams and leagues
(dark score-card style; no ads, no news; times follow the phone's time zone; every game shows its channel).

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
Channel names only, straight from ESPN (no "is it in my lineup" labels; removed 12/26/26).

## Games (v4, 12/26/26)
- Tapping anywhere on a game opens its box score; teams open from inside the game sheet.
- Box score shows one team at a time (starts on a favorite, else the left team). Plays tab = play by play.
- `liveInfo()` builds the live line (who has the ball, last play). Football and baseball come from ESPN;
  basketball possession is worked out from the last play because ESPN doesn't publish it.
- Live games refresh every 20 seconds, including the open sheet. Pull down refreshes everything and
  picks up a new app version.
- Club flags: `scripts/fetch_clubs.py`. Clubs with no country in their ESPN slug go in `OVERRIDES`;
  the Action log prints "no country" for new ones.

## v5 (12/31/26)
- Football games have a Scoring tab: `scoringPlays` by quarter with the running score.
- Betting lines (`lineOf()`, DraftKings via ESPN) show on games that haven't started, and on a team's schedule for
  games in the next 8 days. ESPN drops the line from the scoreboard once a game is over.
- NFL and NBA standings switch between Division and Conference (seed order, playoff cut lines in `cuts`).

## Install
Safari -> Share -> Add to Home Screen. Bump `CACHE_NAME` in service-worker.js on each release.
