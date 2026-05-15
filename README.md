# File Integrity Checker

A Python security tool that detects file tampering using SHA-256 hashing.

## What it does

- Scans a folder and creates a cryptographic fingerprint for every file
- After mutliple runs, compares fresh hashes to the saved ones
- Reports any files that were changed, deleted, or newly added

## Why it matters

SHA-256 hashing is used in real-world security systems to detect unauthorized file modifications.

## How to run it

1. Clone the repo
2. Add files to the `test_folder` directory
3. Run the script:
   python checker.py
4. Modify a file, then run again to see changes detected

## Tech used

- Python 3
- hashlib (SHA-256)
- JSON for manifest storage
