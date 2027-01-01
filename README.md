# Engelyurt Math

A Flask-based educational quiz platform for school mathematics competitions, classroom leaderboards and teacher-managed questions.

[Русская документация](docs/README.ru.md)

## Features

- Student registration and authenticated quizzes
- Class leaderboards and teacher-managed question bank
- SQLite persistence and administrator dashboard

This repository is an existing school mathematics competition application, not the separate RIVALIX exam-preparation service. Adoption metrics and external deployments have not yet been verified.

## Local development

Use Python 3.11 or later. Clone the repository and create a virtual environment:

```sh
python -m venv .venv
# Activate the virtual environment for your operating system
python -m pip install -r requirements.txt
```

Set environment variables in your shell:
- ENGELYURT_SECRET_KEY: a fresh random secret, at least 32 characters.
- ENGELYURT_ADMIN_PASSWORD: a new administrator password, at least 16 characters, required on initial setup or legacy credential migration.
- ENGELYURT_DATABASE: optional path to the SQLite database.
- ENGELYURT_LOCAL_HTTP=1: local development only; never use in production.

Generate secrets locally, for example with Python's secrets.token_urlsafe(48). Do not commit them.

Run `python app.py` and open http://localhost:5000. For the administrator account use username `superadmin` and the password chosen above.

## Deployment and safety

This hardening branch requires migration testing and a private database backup before deployment. Rotate previously exposed secrets and passwords, invalidate old sessions and assess historical exposure. Never publish student databases or backups. The application still collects personal information; do not use real student data in a development environment. A privacy and authorization review remains necessary before a production rollout.

## Tests

`python -m unittest discover -s tests -v`

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Submit focused changes with tests and synthetic data only. Licensing and third-party rights must be confirmed before broad redistribution.
