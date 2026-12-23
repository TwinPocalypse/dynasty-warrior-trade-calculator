# Remediation backlog
Partial implementation, not a security certification.
- SEC-001: identified ranking sinks fixed; full dynamic sink and browser audit pending.
- SEC-002: job permissions implemented; live workflow verification pending.
- SEC-003: Dependabot added; verified SHA pins pending.
- SEC-004: CSV neutralization implemented and helper tested.
- SEC-005: strict CSP pending inline handler/style refactor.
- SEC-006: provider validation and size bounds added; full Sleeper and ingestion schema validation pending.
- SEC-007: public league snapshot privacy review pending.
- SEC-008: file and record bounds added; full malformed import regression pending.
- BUG-001–009: compatibility, atomic refresh, sharing, exact picks, mock reset, sync races, rookie imports, malformed hashes (partially addressed), duplicate records.
- INF: validation workflow, timeouts, reservation validation and restricted publication added; CodeQL, secret scanning, branch protection and snapshot retention pending.
- Next: data integrity, API caching/backoff, modularization, browser tests and CSP; then franchise intelligence, trade intelligence, draft broadcast, analytics, player profiles, league history and authorized automation.
- Provider permissions: FantasyCalc substitute-calculator restriction unresolved; obtain written permission before public deployment. Verify other providers' redistribution terms.


## v4.3.4 — Data integrity increment
- Stage provider mapping before committing values; rendering rollback remains outstanding.
- Guard league identity at sync commit; warn on incompatible scoring.
- Live trade links preserve weights; immutable snapshots pending.
- Prefer local rookie boards with explicit published reset; reset mock on class change.
- Verify required deployed assets. Exact pick slots, duplicate base records, full browser regression and remaining security work pending.

## Remaining after v4.3.4.1
Full rollback, immutable snapshots, duplicate reconciliation, confidence indicators, browser tests, configurable playoff end and tiebreakers remain open.

## Remaining after v4.3.4.2
- Browser regression and live deployment verification; snapshot viewer/share and tamper evidence; ambiguous same-name reconciliation and source freshness per asset; complete UI rollback and import transaction tests; configurable playoff end and tiebreakers.
- Next: API efficiency, then modularization/CSP. Provider permissions and remaining security findings stay open.

## v4.3.5 follow-up
Measure real browser request rates; target <=40/hour in normal browsing is not yet verified and may be exceeded during playoffs, manual refresh or retries. Persistent endpoint caching, cancellation on league switch, cross-tab deduplication, full browser tests and richer per-endpoint freshness remain pending.
