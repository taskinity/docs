#!/usr/bin/env bash
set -euo pipefail

MODE="${1:-plan}" # plan | apply
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
VENV_PY="/home/tom/github/urirun-connectors/urirun-connector-plesk/.venv/bin/python"

if [ -x "${VENV_PY}" ]; then
  PY_BIN="${VENV_PY}"
else
  PY_BIN="python3"
fi

case "${MODE}" in
  plan)
    exec "${PY_BIN}" "${SCRIPT_DIR}/deploy-uri.py"
    ;;
  apply)
    exec "${PY_BIN}" "${SCRIPT_DIR}/deploy-uri.py" --apply
    ;;
  *)
    echo "Usage: $0 [plan|apply]" >&2
    exit 2
    ;;
esac
