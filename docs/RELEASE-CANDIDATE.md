# First public release candidate

Status: draft; not a published release.

## Changes in this candidate

- Bilingual project description and local setup instructions.
- Environment-based application secrets and administrator credential setup.
- One-time migration to password hashes for existing student accounts.
- Server-side student sessions for quiz requests.
- Removal of password display from administration screens.
- Safer rendering of user-supplied values in several interface views.
- Automated Python checks and contribution/security guidance.

## Release gates

- [ ] All tests pass on the final candidate commit.
- [ ] Review and test migration on an isolated legacy fixture.
- [ ] Review deployment configuration, backup and rollback strategy.
- [ ] Complete privacy, authorization and dependency review.
- [ ] Confirm copyright ownership and third-party rights; select an appropriate license.
- [ ] Remove or replace any school-specific branding without permission for redistribution.
- [ ] Verify a clean installation using synthetic data.
- [ ] Publish a versioned release only after the above gates are satisfied.

This document does not claim that the software is already open-source licensed, deployed, externally adopted or fully secure.
