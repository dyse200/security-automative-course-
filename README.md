# Python Password Strength Checker — CYB 333

An individual educational security automation project that evaluates fictional passwords locally against five configurable rules: at least 12 characters, uppercase, lowercase, digit, and special character. It reports Weak, Moderate, or Strong and lists missing rules. It does not store, transmit, or print passwords. No API keys or external dependencies are required.

## Setup and execution
Install Python 3.10 or newer. Open this folder in VS Code and open a terminal (Terminal > New Terminal). Run `python password_checker.py` (or `py password_checker.py` on Windows). Enter a fictional password; typing is hidden in a supported terminal. Run again for each sample. Examples: `abc` (Weak), `Example123` (Moderate), `Demo!Example42` (Strong). Never enter real account credentials.

## Tests
Run `python -m unittest -v` (or `py -m unittest -v`). Tests cover empty input, short input, moderate and strong examples, missing digits, whitespace and minimum length. `test_results.txt` records the automated execution in the development environment. Capture your own terminal screenshots of the interactive runs and tests.

## Design and limitations
`assess()` separates rule checking from the interactive interface. The score counts passed rules; strong requires all five, moderate requires at least three and eight characters, otherwise weak. This is an educational policy heuristic, not entropy estimation or a breach check. Predictable passwords can pass. Real authentication requires additional safeguards such as unique passwords, compromised-password screening, MFA, and secure password hashing. No persistence or network calls are performed.

## AI assistance
ChatGPT assisted with implementation, testing, README and report drafting. Review the code and document actual personal contributions before submitting.
