# Automated quality and security

## Dependency maintenance (manual only)

No scheduled version-update bot is configured. The maintainer initiates dependency changes and reviews each update in a separate PR. Keep .NET 10 LTS, EF Core/Npgsql compatibility, Android toolchain compatibility and existing package licensing requirements in mind.

To request an audit, open Actions > Manual dependency audit > Run workflow. This read-only workflow runs only on manual dispatch. It reports outdated direct NuGet packages and vulnerable direct/transitive NuGet packages, and inventories Android, Docker and GitHub Actions dependency declarations. The inventory is not an automated availability or vulnerability scan for those ecosystems; check upstream release notes and advisories separately. Download the dependency-audit artifact. No dependencies are upgraded and no commits or PRs are created by the workflow.

For an actual upgrade, choose explicit versions after reviewing compatibility, security advisories and licensing, then update dependency declarations in a dedicated branch, run build/tests and open a maintainer-reviewed PR. Never auto-merge.

In repository Settings > Code security (or Advanced Security), disable Dependabot version updates, security updates and any automatic dependency update rules if enabled. Keep Dependabot alerts enabled for vulnerability visibility without automatic PR creation. These repository settings are separate from deleting the configuration file. Triage security alerts promptly and patch manually.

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

Confirm both existing CI jobs, both CodeQL language jobs, the coverage summary and artifact. Confirm the manual dependency audit can be dispatched after merge and no automatic update rules remain enabled. Triage findings before release. These configurations do not themselves prove a clean vulnerability scan or a particular coverage percentage.
