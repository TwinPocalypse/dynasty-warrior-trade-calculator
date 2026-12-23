# Changelog
## 4.3.3 — initial hardening
- Extract CSS and application JavaScript into separate files; isolate security helpers.
- Escape identified ranking fields, validate cached power weights and malformed navigation hashes.
- Neutralize CSV formulas, bound file imports and provider response sizes, validate provider records.
- Scope workflow permissions, add timeouts, validate reservation timestamp, publish only active data.
- Add dependency update configuration and automated syntax/helper tests.
- Preserve existing valuation model and refresh schedules.
