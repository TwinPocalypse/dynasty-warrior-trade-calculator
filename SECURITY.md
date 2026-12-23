# Security
Report suspected vulnerabilities privately to the repository owner using GitHub private vulnerability reporting if enabled. Do not include credentials or personal data in public issues.

This is a public static site, not an authentication boundary. Provider data and league identifiers may be public. Do not upload secrets. Current mitigations include output escaping at identified sinks, CSV formula neutralization, bounded imports and provider responses, and job-specific workflow permissions. Full sink audit, strict CSP, immutable action pins and browser regression testing remain outstanding.
