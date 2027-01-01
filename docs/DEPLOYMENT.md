# Deployment and migration runbook

This is a release candidate runbook, not evidence that production has been updated.

## Before deployment

1. Confirm which service currently deploys this repository and its branch. Do not enable automatic deployment of this branch against production.
2. Restrict access to the existing SQLite database. Make a consistent, encrypted backup using SQLite's backup API or an offline backup. Verify restoration on an isolated instance; never upload the database to GitHub.
3. Configure fresh ENGELYURT_SECRET_KEY and ENGELYURT_ADMIN_PASSWORD through the hosting provider's secret settings. Set ENGELYURT_DATABASE to the actual persistent database path. Do not set ENGELYURT_LOCAL_HTTP on a public service.
4. Review the existing deployment and history for exposed credentials and personal information. Rotate affected credentials and revoke old sessions; deleting a value from the latest source does not remove its history.
5. Check the dependencies and confirm rights to distribute source, branding and teaching material before publishing a licensed release.

## Staging acceptance

Use synthetic records and a separate persistent database. Install requirements and run the unit tests. Start the server with `gunicorn --bind 0.0.0.0:$PORT app:app` on a host that provides PORT. Confirm HTTPS, cookie behavior, registration/login/logout, class rankings, teacher administration, and handling of quiz errors. Validate the one-time migration against a synthetic legacy database; verify account access and that old credentials no longer work. Check all public and administrative views for authorization and accidental data exposure.

## Production rollout

Only deploy following successful staging checks, a verified backup and an agreed maintenance window. Keep the old release available for investigation, but do not expose an insecure previous version. If rollback is necessary, isolate the service and assess database compatibility before restoring; do not silently discard student work. Review logs privately and document the result without personal information.

## Remaining work

A complete privacy and security assessment, migration rehearsal, dependency review, and production verification have not been completed. Review data minimization, CSRF, rate limits, teacher permissions, retention, incident response and consent/notice requirements for a school deployment.
