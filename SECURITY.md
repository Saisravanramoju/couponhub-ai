# Security policy

CouponHub AI is under active development; there are currently no published supported release versions. Security fixes are prioritized for the main development branch. Do not assume development builds are production-ready.

## Report a vulnerability privately

Use the repository's [Security tab](https://github.com/Saisravanramoju/couponhub-ai/security) and **Report a vulnerability** if private vulnerability reporting is enabled. Otherwise contact the maintainer privately through a contact method listed on the [maintainer's GitHub profile](https://github.com/Saisravanramoju), if available. Do not publish exploitable details in an issue; if no private route is available, ask for a private reporting channel without including vulnerability details.

Include affected commit/version, impact, reproducible steps in a local test environment and suggested remediation if known. Redact tokens, passwords, private coupons and personal information. Do not test against other users or production systems without permission. Response times are best effort; no fixed SLA is promised.

## Security and privacy boundaries

- Keep API keys server-side; never commit .env or real credentials.
- Enforce account ownership, administrator authorization and session revocation on the server.
- Treat OCR text and model output as untrusted; do not bypass explicit consent.
- Never upload source screenshots to the AI provider; use synthetic test data.
- Use HTTPS, managed secrets, persistent data-protection keys, database backups and monitored rate limits for production.
- Review dependencies and keep existing third-party license notices.

See [architecture](docs/ARCHITECTURE.md) and [production notes](README.md#production-notes).
