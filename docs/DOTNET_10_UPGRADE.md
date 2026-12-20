# .NET 10 LTS upgrade

## Scope
All five backend projects target net10.0. EF Core and Microsoft dependency injection packages use 10.0.16; the PostgreSQL EF provider uses 10.0.4 (requires EF Core >= 10.0.15). MVC integration testing uses 10.0.16 and the test SDK uses 18.13.0. Docker SDK/runtime and GitHub Actions use .NET 10. Android, PostgreSQL 17, API contracts, MediatR and FluentValidation are unchanged.

The unused Microsoft.AspNetCore.OpenApi package is removed: the API uses Swashbuckle, not AddOpenApi/MapOpenApi. Swashbuckle moves to 9.0.6 to retain its Microsoft.OpenApi 1.x model API and existing bearer-security configuration. A regression test checks the generated Swagger security scheme. Migration files and their historical product-version annotations are retained.

## Merge gate
- Restore, Release build and test all backend projects using the .NET 10 SDK.
- Run PostgreSQL integration tests with COUPONHUB_TEST_DB and ConnectionStrings__DefaultConnection set to a disposable PostgreSQL 17 instance as documented in README. Confirm migrations apply and no model changes are pending; do not suppress pending-model warnings.
- Run Android build, lint and tests through existing CI.
- Build and start Docker Compose with a disposable database, check the migration exit status, health endpoints, Swagger authentication, login/logout, private coupon isolation and rules-based recommendations. Repeat migration against a backed-up copy of an existing database before production rollout.
- Inspect dependency restore warnings and transitive vulnerability reports (dotnet list backend/CouponHub.sln package --vulnerable --include-transitive).

These are required verification steps, not claims of completed checks.

## Rollback
No schema change is intended. Back up the database and preserve the previously deployed image before rollout. If validation fails, do not merge/deploy. For a deployed failure, restore the previous application image and configuration, verify schema compatibility and restore from backup if necessary. Do not delete the database volume or automatically downgrade migrations.

## References
- https://learn.microsoft.com/ef/core/what-is-new/ef-core-10.0/breaking-changes
- https://www.npgsql.org/efcore/release-notes/10.0.html
- https://www.nuget.org/packages/Npgsql.EntityFrameworkCore.PostgreSQL/10.0.4
