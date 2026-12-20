# CouponHub AI roadmap

This is a proposed development plan, not a release promise or evidence of adoption. Priorities may change after feedback and maintainer review.

| Milestone | Scope | Completion criteria |
| --- | --- | --- |
| Open-source foundation | MIT licensing for owned code, contribution and security policies, templates, agent instructions | Maintainer reviews licensing boundaries and merges documentation PR |
| Reproducible demo | Synthetic coupon catalog, streamlined setup, verified demo | New contributor can run core flows without an AI key |
| Reliability | Validate .NET 10 LTS upgrade, dependency maintenance, coverage and integration tests | Both CI jobs pass; migration and compatibility risks documented |
| Recommendation quality | Improve bounded candidate retrieval, add ranking evaluation fixtures | Measurable offline relevance and fallback behavior |
| Release readiness | Versioned changelog, real-device smoke tests, deployment and privacy guidance | Maintainer publishes a reviewed initial release |
| Community feedback | Good first issues, onboarding and genuine feedback | Track reported bugs and actionable suggestions; no artificial engagement |

## Existing capabilities

The README documents private coupon imports, OCR, optional AI extraction and ranking, wallet, search, reminders and cross-app capture. See [delivery status](docs/DELIVERY_STATUS.md) for historical verification and [Phase 2](docs/PHASE_2_CAPTURE.md) for capture constraints.

## Non-goals

No unauthorized scraping, silent screen capture, background clipboard surveillance or bypass of Android privacy protections. Prefer a maintainable modular architecture before adding distributed infrastructure. Do not claim users, merchants, benchmarks or releases without evidence.
