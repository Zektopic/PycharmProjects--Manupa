# PycharmProjects--Manupa

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![C](https://img.shields.io/badge/C-GCC-lightgrey)
![CI](https://img.shields.io/badge/CI-GitHub%20Actions-brightgreen)

A collection of Python, C, and introductory embedded coursework scripts, competitive programming exercises (Project Euler, HackerRank, IEEE Extreme), signal-processing experiments, and unit tests.

## Table of Contents

- [Overview](#overview)
- [Repository Structure](#repository-structure)
- [Key Modules & Programs](#key-modules--programs)
- [Prerequisites & Setup](#prerequisites--setup)
- [Running Scripts & Tests](#running-scripts--tests)
- [Configuration](#configuration)
- [Security](#security)
- [Contributing](#contributing)
- [License](#license)

## Overview

This repository organizes early programming exercises and university coursework across three primary areas:

- **Competitive Programming & Ciphers (`IEEE Extreme/`)**: Caesar cipher encryption/decryption in C and Python, plus an array-angle slicing problem (`pizza.py`).
- **Coursework & Algorithms (`Part-1/`)**: Project Euler solutions and templates, HackerRank exercises, basic CLI utilities (calculators, PBKDF2 password verification, car command loop), and introductory Tkinter GUI scripts.
- **Audio DSP, Backtracking & Calculators (`Learning/Part-1/`)**: WAV synthesis and FFT frequency filtering scripts (`assignment1.py`, `assi2.py`, `assi3.py`, `assign4.py`, `Plot.py`), Knight's Tour backtracking (`knight.py`), HackerRank `acmTeam` (`Q5.py`), interactive calculators, an AVR microcontroller C sketch (`main.c`), and a historical Python 3.8 Windows virtual environment.

## Repository Structure

```text
.
├── .github/
│   ├── dependabot.yml          # Weekly GitHub Actions dependency updates
│   └── workflows/ci.yml        # Automated syntax, pytest, and C test CI
├── IEEE Extreme/
│   ├── caeser.c                # Caesar cipher decrypter in C (fixed shift 12)
│   ├── caserex.py              # Interactive Python Caesar cipher decrypter
│   ├── guils.py                # Python Caesar cipher encrypter
│   ├── pizza.py                # Competitive programming pizza-slice solver (uses numpy)
│   ├── test_caeser.sh          # Bash build & test script for caeser.c
│   ├── test_caserex.py         # Unit tests for caserex.py
│   ├── test_guils.py           # Unit tests for guils.py
│   ├── test_pizza.py           # Unit tests for pizza.py
│   └── README.md               # Documentation for caeser.c
├── Learning/Part-1/
│   ├── main.c                  # AVR microcontroller sketch (external AVR/LCD headers)
│   ├── Python/                 # DSP/FFT scripts, Knight's Tour, calculators, & unit tests
│   └── Lib/site-packages/      # Historical Python 3.8 Windows virtualenv packages
├── Part-1/
│   ├── euler's project/        # Project Euler solved, template, and ongoing scripts
│   ├── Hackerrank/             # Factorial, super factorial, and starter exercises
│   └── wHATTA/
│       ├── Basics/             # Password check (PBKDF2), CLI car loop, calculators, tests
│       ├── GUI Basics/         # Introductory Tkinter window examples
│       └── KDU and stuff/      # Pattern printing and grade remark exercises
├── tests/
│   └── test_security_fixes.py  # Regression tests for SQLi, eval/exec, & input hardening
├── .env.example                # Template for APP_PASSWORD_HASH environment variable
├── SECURITY.md                 # Vulnerability reporting policy and legacy artifact notes
└── test_is_same_host2.py       # Standalone host-comparison helper test script
```

## Key Modules & Programs

- **Caesar Cipher (`IEEE Extreme/`)**:
  - `caeser.c` decrypts `stdin` with a shift of `12` and safely handles EOF. See [`IEEE Extreme/README.md`](IEEE%20Extreme/README.md).
  - `guils.py` provides `encrypt(text, s)` supporting uppercase, lowercase, and non-alphabetic pass-through.
  - `caserex.py` provides interactive lowercase decryption with integer key validation.
- **Signal Processing & Algorithms (`Learning/Part-1/Python/`)**:
  - `assignment1.py` / `assi2.py` / `assi3.py` / `assign4.py` generate `test.wav`, compute FFT spectra, and filter frequencies using `numpy` and `matplotlib`.
  - `knight.py` implements backtracking for the Knight's Tour (`isSafe`, `solveKT`, `solveKTUtil`).
  - `Q5.py` implements HackerRank's `acmTeam(topic)` bitwise topic-coverage solver.
  - `calcfinalq2.py`, `Calexpected by author.py`, `calc.test.py`, `test.py`, and `test2.py` implement arithmetic CLI calculators with zero-division handling.
- **Basics & Coursework (`Part-1/`)**:
  - `Part-1/wHATTA/Basics/Test-1.py` verifies passwords using salted PBKDF2-HMAC-SHA256 (`hash_password`, `check_password`) against `APP_PASSWORD_HASH`.
  - `Part-1/wHATTA/Basics/Test_2.py` implements an interactive command loop (`start`, `stop`, `help`, `quit`).
  - `Part-1/euler's project/` includes prime sieves, Fibonacci memoization (`fibonacci_fast.py`), and Project Euler problem solutions.

## Prerequisites & Setup

- **Python**: Python 3.8 or higher (tested in CI on Python 3.12).
- **Optional Python Packages** (only required by specific scripts):
  - `numpy` (used by `IEEE Extreme/pizza.py` and `Learning/Part-1/Python/` audio scripts)
  - `matplotlib` (used by `Learning/Part-1/Python/assi2.py`, `assi3.py`, `assign4.py`, `assignment1.py`, `Plot.py`)
  - `tkinter` (standard library GUI module, used by `Part-1/wHATTA/GUI Basics/` and `tkinter_vote.py`)
  - `pytest` (for running the automated test suite)
- **C Compiler** (for `IEEE Extreme/caeser.c`): `gcc`

Clone the repository and install test dependencies in a fresh virtual environment:

```bash
git clone https://github.com/Zektopic/PycharmProjects--Manupa.git
cd PycharmProjects--Manupa
python3 -m venv .venv
source .venv/bin/activate
pip install pytest numpy
```

## Running Scripts & Tests

Run the full test suites:

```bash
# Run tests in tests/, IEEE Extreme/, and Part-1/
python3 -m pytest -v

# Run tests inside Learning/Part-1/Python/
python3 -m pytest "Learning/Part-1/Python" -v

# Validate and run the Caesar C build & test script
bash -n "IEEE Extreme/test_caeser.sh"
bash "IEEE Extreme/test_caeser.sh"
```

Run an individual script, for example the Knight's Tour solver or Caesar cipher encrypter:

```bash
python3 "Learning/Part-1/Python/knight.py"
python3 "IEEE Extreme/guils.py"
```

## Configuration

`Part-1/wHATTA/Basics/Test-1.py` requires the `APP_PASSWORD_HASH` environment variable in `<salt_hex>:<pbkdf2_sha256_hex>` format (see [`.env.example`](.env.example)). You can generate a compatible hash with:

```bash
python3 -c 'import os; os.environ["APP_PASSWORD_HASH"]="init:init"; import importlib; m=importlib.import_module("Part-1.wHATTA.Basics.Test-1"); print(m.hash_password("your-password"))'
```

## Security

- See [`SECURITY.md`](SECURITY.md) for responsible vulnerability disclosure instructions.
- `Learning/Part-1/` contains a legacy Windows Python 3.8 virtual environment (`pip 19.0.3`, `setuptools 40.8.0`, `selenium 3.141.0`, `urllib3 1.25.9`) from the initial repository import; do not rely on those bundled packages for production use.

## Contributing

Contributions and bug fixes are welcome via pull requests against `main`. Please ensure all Python files compile cleanly and the `pytest` and `test_caeser.sh` suites pass before submitting changes.

## License

This repository does not currently include a `LICENSE` file. Contact the repository owner for usage permissions.
