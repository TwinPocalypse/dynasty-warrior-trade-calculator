# Changelog
## 4.3.3 — initial hardening
- Extract CSS and application JavaScript into separate files; isolate security helpers.
- Escape identified ranking fields, validate cached power weights and malformed navigation hashes.
- Neutralize CSV formulas, bound file imports and provider response sizes, validate provider records.
- Scope workflow permissions, add timeouts, validate reservation timestamp, publish only active data.
- Add dependency update configuration and automated syntax/helper tests.
- Preserve existing valuation model and refresh schedules.


## v4.3.4 — Data integrity increment
- Stage provider mapping before committing values; rendering rollback remains outstanding.
- Guard league identity at sync commit; warn on incompatible scoring.
- Live trade links preserve weights; immutable snapshots pending.
- Prefer local rookie boards with explicit published reset; reset mock on class change.
- Verify required deployed assets. Exact pick slots, duplicate base records, full browser regression and remaining security work pending.

## v4.3.4.1 — Season integrity
Separate regular and postseason scores, official bracket and hypothetical four-team bracket. Week 17 is the configured final; alternate seeding uses combined wins, half ties, then PF. Missing or tied playoff scores remain unresolved. Confirmed linear 10-team draft slots use exact/tier/generic/mid fallback. Remaining valuation reliability work deferred.

## v4.3.4.2
- Fix playoff tab routing; explicit tab assignment takes precedence.
- Add source evidence and trade snapshot JSON export.
- Guard provider identity and duplicate IDs; restore data on failed provider commit.
- Add four regression tests and publish valuation module.

## v4.3.5
- Endpoint-specific session caching, in-flight deduplication, exponential retry backoff and bounded Sleeper responses.
- Skip future matchup requests during automatic sync; preserve valid prior same-league scores on partial failure.
- Pause hidden draft polling and stop completed draft polling; add session API counters.
- Add five unit tests and deployment asset guard for performance.js.
