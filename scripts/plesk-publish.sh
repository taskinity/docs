#!/usr/bin/env bash
set -euo pipefail

MODE="${1:-plan}" # plan | apply | cert-plan | cert-apply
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
  cert-plan)
    exec python3 "${SCRIPT_DIR}/deploy-cert.py" "${@:2}"
    ;;
  cert-apply)
    exec python3 "${SCRIPT_DIR}/deploy-cert.py" --apply "${@:2}"
    ;;
  *)
    echo "Usage: $0 [plan|apply|cert-plan|cert-apply --ticket ticket-NNN]" >&2
    exit 2
    ;;
esac
