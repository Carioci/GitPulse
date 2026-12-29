# GitPulse

Find hidden problems in your repository and see what to fix first.

**Status:** early version (0.1). Python projects only.

## What it checks
- Duplicate functions
- Functions that look unused
- Unpinned dependencies in `requirements*.txt`

## Run it
    pip install -e .
    python -m gitpulse path/to/project
    python -m gitpulse . --json report.json

## Roadmap
Vulnerability checks, history, web dashboard, more languages.

## Contributing
Beginners are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md).

## License
MIT
