# Isolated synthetic demo

All offers are fictional, non-redeemable examples. This is an opt-in local demo, not a merchant feed. No production data, external AI calls or real merchant assets are required. The default Compose stack is unchanged.

## Start

From the repository root on macOS/Linux with Docker Compose and Python 3:

```bash
read -r -s -p 'New demo DB password (letters/numbers only): ' COUPONHUB_DEMO_DB_PASSWORD
echo
export COUPONHUB_DEMO_DB_PASSWORD
docker compose -p couponhub-demo -f compose.demo.yaml config --quiet
docker compose -p couponhub-demo -f compose.demo.yaml up --build -d
docker compose -p couponhub-demo -f compose.demo.yaml ps -a
curl http://127.0.0.1:8081/health/ready
```

Use a fresh strong demo password; never reuse production credentials. Keep the same demo DB password on subsequent runs against the same volume. The migration service must exit successfully. Port 8081 must be free. No database port is exposed. Do not combine the standalone file with compose.yaml or select another Compose project name.

Create a separate demo administrator using the existing admin command (the demo database starts empty):

```bash
export COUPONHUB_ADMIN_EMAIL=admin@example.test
read -r -s -p 'New demo admin password (12–128 characters): ' COUPONHUB_ADMIN_PASSWORD
echo
export COUPONHUB_ADMIN_PASSWORD
docker compose -p couponhub-demo -f compose.demo.yaml run --rm --no-deps -e COUPONHUB_ADMIN_EMAIL -e COUPONHUB_ADMIN_PASSWORD api --create-admin
unset COUPONHUB_ADMIN_PASSWORD
python3 scripts/seed-demo.py
```

On reruns, skip admin creation if the demo admin exists. The script prompts for credentials and requires explicit confirmation; it uses authenticated API calls on loopback only, skips existing offer codes and does not delete or overwrite offers. If publishing is interrupted after creation, the private offer may remain; sign in as the demo administrator and publish it explicitly via Swagger if desired.

## Explore

Open http://127.0.0.1:8081/swagger/index.html, register a separate regular demo account, and authorize with its session token. Search for CouponHub Demo; try Food recommendations with orderAmount 600, useAi false, save a coupon, and verify the wallet. Try useAi true to observe rules-fallback without a provider key. None of the offers can be redeemed.

Android emulator: from android/ run `./gradlew :app:installDebug -PAPI_BASE_URL=http://10.0.2.2:8081/`. USB device: run `adb reverse tcp:8081 tcp:8081` and use `-PAPI_BASE_URL=http://localhost:8081/`. Use a separate emulator/device or sign out of existing accounts first; the debug app may replace an existing debug installation. Restore the normal debug endpoint after the demo.

## Stop

```bash
docker compose -p couponhub-demo -f compose.demo.yaml down
unset COUPONHUB_DEMO_DB_PASSWORD
```

This preserves the demo volume. To intentionally erase only demo data, use the same explicit project and file with `down -v` while the demo password is still set. Never run that command on the regular project. The demo does not start automatically or affect the regular port 8080.

## Validation

Before merging, run the regular CI and CodeQL checks plus the demo smoke test in a disposable local environment. Verify all four fictional coupons are public, a second seed does not duplicate them, a regular user cannot publish offers, search/recommendations work without AI, and normal Compose data and configuration are unaffected. The guide does not imply that these checks have already passed.
