# Contributing

Thanks for helping improve Lead One review.

## Run tests

1. Use Python 3.11 or later.
2. From the repository root, run the unit tests.

```sh
python3 -m unittest discover -s tests
```

3. Run the host preflight check.

```sh
sh scripts/preflight.sh
```

## Keep scripts stdlib-only

Keep `scripts/` and `tests/` on the Python standard library. Do not add third-party packages for the watcher, preflight, or unit tests.

Keep `scripts/preflight.sh` POSIX `sh`.

## Submit a pull request

1. Create a branch from `main`.
2. Make a focused change.
3. Run the tests and preflight check.
4. Open a pull request against `main`.
5. Describe the change, the test result, and any remaining limit.

Do not commit secrets, `.env` files, or watcher SQLite ledgers.

Report security issues through [SECURITY.md](SECURITY.md). Do not file a public issue for a live finding.
