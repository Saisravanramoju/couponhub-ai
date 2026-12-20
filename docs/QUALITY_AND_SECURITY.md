# Automated quality and security

## Dependency maintenance

Dependabot configuration requests weekly NuGet, Gradle, Docker and GitHub Actions updates. Review proposed changes, release notes and CI before merging. EF Core and Npgsql updates are grouped to reduce incompatible provider combinations; grouping does not guarantee compatibility. Major upgrades require explicit compatibility review. No auto-merge is configured. Enable Dependabot alerts and security updates in repository settings if not already active.

## CodeQL

The CodeQL workflow analyzes C# and Java/Kotlin separately, with manual builds matching the repository's .NET 10 and Android/JDK 17 setup. It runs on pull requests targeting main, pushes to main, a weekly Monday schedule (03:23 UTC), and manual dispatch. Findings appear under Security > Code scanning when GitHub accepts the results. Review repository settings for CodeQL availability; avoid running duplicate default and advanced setups. Fork pull requests may have token restrictions; do not switch to pull_request_target to run untrusted code with elevated privileges.

## Coverage

Backend CI uses the existing Coverlet collector and produces Cobertura XML plus TRX test results. The job summary reports line and branch coverage separately for each report. The backend-coverage artifact contains raw XML. Android lint and unit tests remain in their existing job; Android coverage is not included. No minimum percentage is imposed until a real baseline is established.

Local command (after restoring and building):
```sh
dotnet test backend/CouponHub.sln -c Release --no-build --logger trx --collect "XPlat Code Coverage" --results-directory ./TestResults -- DataCollectionRunSettings.DataCollectors.DataCollector.Configuration.Format=cobertura 'DataCollectionRunSettings.DataCollectors.DataCollector.Configuration.Include=[CouponHub.*]*' 'DataCollectionRunSettings.DataCollectors.DataCollector.Configuration.Exclude=[CouponHub.Tests]*'
python3 scripts/summarize-coverage.py ./TestResults
```
Set COUPONHUB_TEST_DB and ConnectionStrings__DefaultConnection to a disposable PostgreSQL database as described in the README to include integration tests. Without that configuration integration tests skip, so coverage will differ.

## Review checklist

Confirm both existing CI jobs, both CodeQL language jobs, the coverage summary and artifact. Confirm Dependabot recognizes all four ecosystems after merge. Triage findings before release. These configurations do not themselves prove a clean vulnerability scan or a particular coverage percentage.
