#!/usr/bin/env bash
# Install the ADLC plugin for one or more AI coding tools.
#   ./install.sh --host all --project /path/to/your-app
#   ./install.sh --host claude --host codex --global
# Run ./install.sh --help for every option.
set -euo pipefail
exec python3 "$(cd "$(dirname "$0")" && pwd)/plugin/scripts/install_hosts.py" "$@"
