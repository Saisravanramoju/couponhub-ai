# Contributing to CouponHub AI

Thanks for helping improve CouponHub AI. Bug fixes, tests, accessibility improvements, documentation and privacy-preserving features are welcome. Read the [code of conduct](CODE_OF_CONDUCT.md) and [security policy](SECURITY.md) before contributing.

## Getting started

1. Read the [README](README.md), [architecture](docs/ARCHITECTURE.md) and [roadmap](ROADMAP.md).
2. Search existing issues; open a proposal before starting a substantial change.
3. Fork the repository, clone your fork and create a focused branch from main.
4. Copy .env.example to .env, choose a local database password and follow the README Docker and Android instructions. AI is optional; do not use real user data or credentials for tests.

## Engineering expectations

- Preserve Domain, Application, Infrastructure and API dependency boundaries.
- Keep authorization and ownership checks server-side. Treat imported text and AI responses as untrusted.
- Preserve explicit user consent for AI extraction, local OCR and private coupon ownership.
- Prefer focused changes with regression tests; document API, migration, configuration and privacy changes.
- Use synthetic coupons and screenshots. Do not commit secrets, private coupons, personal information, proprietary code or generated build outputs.
- Retain third-party copyright and license notices; contribute only material you have the right to license under the project license.

## Verification

From the repository root:

```sh
dotnet restore backend/CouponHub.sln
dotnet build backend/CouponHub.sln -c Release --no-restore
dotnet test backend/CouponHub.sln -c Release --no-build
./android/gradlew -p android :app:assembleDebug :app:lintDebug :app:testDebugUnitTest --no-daemon
```

The README explains how to run PostgreSQL integration tests against a disposable database (they skip without COUPONHUB_TEST_DB). For Docker changes, run docker compose config --quiet and verify the local health endpoints. Report tests actually executed and any skipped tests or limitations.

## Pull requests

Keep PRs small, describe the problem and solution, link relevant issues, and include test evidence. For Android UI changes, attach synthetic screenshots or recordings with no personal data. Disclose AI-assisted work where relevant and review generated changes yourself. Wait for CI and maintainer review; do not merge your own change without authorization.

By submitting a contribution, you agree to license the material you have rights to contribute under the MIT license, unless a different arrangement is agreed in advance.
