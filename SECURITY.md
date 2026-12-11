# Security Policy

## Supported Scope

This repository is an educational collection of Python, C, and embedded coursework scripts. Security fixes apply to the `main` branch.

## Reporting a Vulnerability

If you discover a security issue in this repository:

1. **Do not** open a public GitHub issue with exploit details or sensitive data.
2. Report the issue privately to the repository maintainer via GitHub Security Advisories (`Security` -> `Advisories` -> `Report a vulnerability`) or direct contact with the repository owner.
3. Include a clear description of the affected file(s), steps to reproduce, and any suggested remediation.

## Known Legacy Artifacts

- `Learning/Part-1/` contains a historical Python 3.8 Windows virtual environment committed early in the repository's history (`pip 19.0.3`, `setuptools 40.8.0`, `selenium 3.141.0`, `urllib3 1.25.9`). Do **not** use those bundled packages in production environments; install supported, up-to-date versions in a fresh virtual environment instead.
- Never commit real credentials or `.env` files. Use `.env.example` as a template for `APP_PASSWORD_HASH` required by `Part-1/wHATTA/Basics/Test-1.py`.
