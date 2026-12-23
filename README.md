# Dynasty Warrior v4.3.1 — Live Data Edition

## Install
1. Back up the existing repository (Code > Download ZIP).
2. Extract this release. Upload index.html, update_rookies.py and README.md to the repository root. Upload the data folder if missing; preserve any existing published boards and snapshots.
3. Replace .github/workflows/rookies.yml with the supplied workflow (GitHub web editor accepts the full path). On Mac, Cmd+Shift+. shows hidden folders.
4. Settings > Pages > Build and deployment > Source: GitHub Actions. Settings > Actions > General: allow workflow writes if permitted by repository policy. The workflow declares contents, pages and id-token write permissions. Disable any competing Pages deployment workflow.
5. Actions > Refresh rookie boards > Run workflow (main). Inspect Refresh data, Commit data changes and Deploy steps. A failed upstream download stops deployment and retains the previously published site. Push events deploy existing data without fetching; manual and daily runs refresh data.
6. Open the site, Settings > Data sources. Check source date, retrieval date and coverage. Rankings should show four sources and no Independent or League columns. Reset weights to 25 each if needed. Check rookie year, live Sleeper sync, trade calculator and broadcast.

## Data and limitations
DynastyProcess (https://dynastyprocess.com/), https://github.com/dynastyprocess/data, FantasyPros-derived values. User confirmed redistribution is acceptable with credit. Fetches values.csv and db_playerids.csv from raw GitHub daily; actual upstream update cadence governs freshness. No API key. Other three providers retain embedded/manual data. Single-QB data; half-PPR equivalence not verified. Normalization uses maximum observed player value for DynastyProcess and prior fixed scales for other sources. Market and DWCV are now equivalent. Missing sources are renormalized. Pick values use existing mid-round proxy; exact slots not inferred. Rookie boards reflect upstream draft_year and rank, not independent eligibility verification; no combine/college feed. No live upstream schema/network verification in build environment; first workflow run is integration test. Python fixture tests and JS syntax check passed; no browser or GitHub deployment test. Retrieval date reflects the last changed published dataset, not every successful no-change check. CSV rookie import expects name,pos,rank and optional id,school,sleeper_id; select year first. JSON expects year and prospects. Valuation CSV expects existing id and one or more ktc,fc,fp,dn fields. Imports are local; published rookie data wins on reload. Do not mix legacy FP scale with automated DP values. Historical snapshots are public; no private data or secrets should be added.

## 4.3.2 FantasyCalc integration
Replace index.html, update_rookies.py, add update_fantasycalc.py, and replace .github/workflows/rookies.yml. Keep the existing data directory. The single serialized workflow checks DynastyProcess Sunday 10:23 UTC and FantasyCalc daily 11:43 UTC. Manual dispatch checks both, subject to a persisted three-hour FantasyCalc reservation. Do not delete the reservation file. Push events deploy cached data only. The current endpoint is the only FantasyCalc endpoint used. FantasyCalc upstream date is unknown; retrieval date is displayed. Rookie consensus averages within-class ranks, using explicit draftYear only; missing draft years do not imply rookie status. Live API schema not tested. Attribution is not permission to create a substitute calculator; obtain written clarification before public deployment. Historical snapshots are cached copies, subject to provider terms. 

## v4.3.3 upgrade
This package is based on the supplied v4.3.2 scripts/workflow and v4.3.2.2 HTML. It is an overlay, not a full repository backup. Preserve the existing data directory and request reservation file. Upload all files including assets/, js/, tests/ and hidden .github/ files in one commit (prefer a branch and pull request). The updated Pages workflow must be installed at the same time as the new HTML. Run `node --test tests/*.test.cjs` and `python3 -m py_compile update_rookies.py update_fantasycalc.py`. No live API request is needed to test this release. Do not deploy publicly until provider permissions are resolved. See BACKLOG.md for remaining risks.


## v4.3.4 — Data integrity increment
- Stage provider mapping before committing values; rendering rollback remains outstanding.
- Guard league identity at sync commit; warn on incompatible scoring.
- Live trade links preserve weights; immutable snapshots pending.
- Prefer local rookie boards with explicit published reset; reset mock on class change.
- Verify required deployed assets. Exact pick slots, duplicate base records, full browser regression and remaining security work pending.

## v4.3.4.1 upgrade
Overlay the ZIP on v4.3.4; preserve data and CSS. League tab includes a separate playoffs panel. Week 17 is the configured final. Alternate results use submitted scores, not reconstructed lineups.

## v4.3.4.2
Playoffs are explicitly assigned to League. Rankings show enabled-source count and normalized value spread (not a confidence probability). Export trade snapshot downloads a point-in-time JSON record; live links still recalculate. Provider IDs take precedence over names; duplicate asset IDs reject staged refreshes. Provider refresh restores previous data and selections on render failure, with best-effort UI recovery. Deploy index.html, js/app.js, js/valuation.js, tests/valuation.test.cjs, both workflows and documentation. Preserve existing data and CSS.

### v4.3.5 performance
Session-only endpoint cache: league/users 60 minutes, rosters/state/bracket 5 minutes, picks/drafts 15 minutes, older regular-season matchups 24 hours (recent weeks 5 minutes; NFL postseason 60 minutes). Playoff scores refresh every five minutes. Future weeks are skipped during automatic regular NFL season sync. Manual Sync bypasses TTLs but respects retry backoff. Existing persistent player metadata cache remains 24 hours. Failed matchup requests retain valid same-league scores where available and are reported in connection status. Session counters track network attempts, hits, shared requests, failures and deferred requests. Draft polling pauses in hidden tabs and stops at completion. Cache resets on reload. No provider refresh schedule changes.
