#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/validate_plugin.py
python3 scripts/validate_artifacts.py
python3 -m unittest discover -s tests -p 'test_*.py'
python3 scripts/package_plugin.py
