#!/bin/bash
set -euo pipefail

# Test script for caeser.c
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TMP_BIN="$(mktemp)"
trap 'rm -f "$TMP_BIN"' EXIT

# Compile the C program with strict warnings
if ! gcc -Wall -Wextra "${SCRIPT_DIR}/caeser.c" -o "$TMP_BIN"; then
    echo "FAIL: Compilation failed."
    exit 1
fi

# Define the encrypted message and the expected decrypted message
encrypted="TQXXA IADXP"
expected="HELLO WORLD"

# Run the compiled program, passing the encrypted message via a pipe
# Use printf %s to avoid adding a trailing newline, which could affect the output
decrypted=$(printf '%s' "$encrypted" | "$TMP_BIN")

if [[ "$decrypted" != "$expected" ]]; then
    echo "FAIL: Test failed."
    echo "Expected: '$expected'"
    echo "Got: '$decrypted'"
    exit 1
fi

# Verify EOF / empty input exits cleanly without output
empty_output=$(printf '' | "$TMP_BIN")
if [[ -n "$empty_output" ]]; then
    echo "FAIL: Expected empty output on EOF, got: '$empty_output'"
    exit 1
fi

echo "PASS: Test passed."
