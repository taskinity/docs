#!/usr/bin/env python3
"""Dry-run-first Plesk deployment script for docs.taskinity.com (MkDocs site/)."""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import secrets
import sys
from typing import Any

from urirun_connector_plesk import core
from urirun_connector_plesk.apply_grant import issue_apply_grant


def _load_records(root: pathlib.Path, jsonl_path: pathlib.Path) -> list[dict[str, Any]]:
    records: list[dict[str, Any]] = []
    for raw in jsonl_path.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        item = json.loads(raw)
        rel_src = str(item.get("source_dir", "site"))
        item["source_dir"] = str((root / rel_src).resolve())
        item.setdefault("host", item.get("sftp_host", "prototypowanie.pl"))
        records.append(item)
    return records


def _run_site_sync(record: dict[str, Any], *, apply: bool, plan_hash: str = "", apply_grant: str = "", actor: str = "") -> dict[str, Any]:
    return core.site_sync(
        source_dir=record["source_dir"],
        remote_path=record.get("remote_path", "/httpdocs"),
        host=record.get("host", "prototypowanie.pl"),
        sftp_host=record.get("sftp_host", record.get("host", "prototypowanie.pl")),
        domain=record.get("domain", ""),
        deployment_webspace=record.get("deployment_webspace", ""),
        exclude=record.get("exclude"),
        apply=apply,
        plan_hash=plan_hash,
        apply_grant=apply_grant,
        actor=actor,
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args(argv)

    root = pathlib.Path(__file__).resolve().parent.parent
    jsonl_path = pathlib.Path(__file__).resolve().parent / "deploy.jsonl"
    records = _load_records(root, jsonl_path)

    os.environ.setdefault("PLESK_SFTP_SSH_AGENT", "1")
    os.environ.setdefault("PLESK_SYNC_ALLOWED_SOURCES", str(root))

    dry_results = [_run_site_sync(r, apply=False) for r in records]
    if not args.apply:
        output: Any = dry_results[0] if len(dry_results) == 1 else dry_results
        print(json.dumps(output, indent=2, ensure_ascii=False))
        return 0

    if os.environ.get("PLESK_SYNC_APPLY") != "1" or os.environ.get("AUTONOMY_MUTATIONS_ENABLED") != "1":
        print("Refusing live apply: set PLESK_SYNC_APPLY=1 and AUTONOMY_MUTATIONS_ENABLED=1 explicitly.", file=sys.stderr)
        return 2

    os.environ.setdefault("APPLY_GRANT_HMAC_SECRET", secrets.token_hex(32))
    apply_results = []
    for base, dry_item in zip(records, dry_results):
        data = dry_item.get("data", dry_item) if isinstance(dry_item, dict) else {}
        domain = data.get("domain") or base.get("domain", "")
        manifest = data.get("manifest") or {}
        plan_hash = manifest.get("plan_hash") or manifest.get("source_sha256") or ""
        artifact_sha256 = manifest.get("artifact_sha256") or manifest.get("tree_sha256") or manifest.get("source_sha256") or plan_hash
        grant_res = issue_apply_grant(
            run_id=f"deploy-{domain}-{secrets.token_hex(4)}",
            actor="urirun-deploy",
            intent_pack="plesk-site-sync@1.0.0",
            plan_hash=plan_hash,
            artifact_sha256=artifact_sha256,
            target=domain,
            ttl_seconds=300,
        )
        apply_results.append(_run_site_sync(base, apply=True, plan_hash=plan_hash, apply_grant=grant_res["grant"], actor="urirun-deploy"))

    print(json.dumps(apply_results[0] if len(apply_results) == 1 else apply_results, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
