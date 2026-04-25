# Contributing

Thank you for contributing to this project.

## Development Setup

```bash
make venv
make install
```

## Before Submitting Changes

Run the quality checks:

```bash
make test
make demo
```

Then manually confirm UI behavior:

```bash
make run
```

## Code Guidelines

- Keep `app.py` focused on UI orchestration only.
- Put clinical scoring logic in `src/services/risk_rules.py`.
- Keep thresholds and configurable mappings in `src/config/settings.py`.
- Add or update tests for any rule or behavior change.
- Keep documentation up to date in `README.md`.

## Commit Guidance

- Use clear, concise commit messages describing intent.
- Prefer small, reviewable commits for independent changes.
