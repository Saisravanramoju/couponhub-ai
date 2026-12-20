# Agent and contributor instructions

## Scope

Applies throughout CouponHub AI unless a more specific AGENTS.md exists. Read README.md and docs/ARCHITECTURE.md before editing. Consult docs/API.md and docs/PHASE_2_CAPTURE.md for API and capture behavior.

## Architecture

- backend/CouponHub.Domain: domain entities, value objects and business rules; avoid infrastructure dependencies.
- backend/CouponHub.Application: CQRS, contracts and ranking rules.
- backend/CouponHub.Infrastructure: persistence, account services and AI adapters.
- backend/CouponHub.Api: endpoints, authorization, middleware and composition.
- backend/CouponHub.Tests: ranking, AI contracts and integration tests.
- android/app: Compose UI, user-triggered capture, Room, OCR, session storage and reminders.

## Guardrails

Never commit secrets or private user data; use .env.example placeholders and synthetic fixtures. Do not embed OpenAI keys in Android. Preserve private coupon isolation, explicit AI consent, on-device OCR and manual review. Do not introduce silent screenshots, background clipboard access or accessibility-based capture. Validate model output and keep deterministic ranking fallback. Do not add dependencies or schema changes without justification; include migration and rollback considerations when applicable. Do not rewrite history, push directly to main or merge PRs without explicit authorization.

Dependency upgrades are maintainer-initiated only. Do not introduce scheduled dependency-update bots, automatic upgrade PRs or automatic merging. Use the manual dependency audit and explicit version selection, then verify compatibility and licensing in a reviewed PR.

## Validation

Run relevant checks from the root:

```sh
dotnet restore backend/CouponHub.sln
dotnet build backend/CouponHub.sln -c Release --no-restore
dotnet test backend/CouponHub.sln -c Release --no-build
./android/gradlew -p android :app:assembleDebug :app:lintDebug :app:testDebugUnitTest --no-daemon
docker compose config --quiet
```

For full integration tests use a disposable PostgreSQL database as documented in README.md. Never use a production database. If tools, credentials or dependencies are unavailable, report checks not run; do not claim passing results. Update docs and tests alongside changes and keep PRs focused.
