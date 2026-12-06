#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Thin wrapper delegating rootless SSH-CA deploy to canonical ecosys-deploy-cert CLI."""
from __future__ import annotations

import os
import pathlib
import shutil
import sys


def main() -> int:
    repo_root = pathlib.Path(__file__).resolve().parent.parent
    tool = shutil.which("ecosys-deploy-cert") or str(pathlib.Path.home() / ".local" / "bin" / "ecosys-deploy-cert")
    if not (pathlib.Path(tool).is_file() and os.access(tool, os.X_OK)):
        print("ecosys-deploy-cert not found; install taskinity/python or place it in ~/.local/bin/", file=sys.stderr)
        return 2
    os.execv(tool, [tool, "--repo-root", str(repo_root), *sys.argv[1:]])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
