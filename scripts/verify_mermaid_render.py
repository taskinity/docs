#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Build docs with MkDocs --strict and verify Mermaid SVG rendering in headless Chrome."""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import threading
import uuid
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

REPO_ROOT = Path(__file__).resolve().parents[1]
MKDOCS_YML = REPO_ROOT / "mkdocs.yml"
FALLBACK_MKDOCS = Path("/home/tom/github/personauth/docs/.venv/bin/mkdocs")
CHROME_BIN = Path("/usr/bin/google-chrome")


def _find_mkdocs() -> str:
    found = shutil.which("mkdocs")
    if found:
        return found
    if FALLBACK_MKDOCS.is_file():
        return str(FALLBACK_MKDOCS)
    raise RuntimeError("mkdocs binary not found")


class _QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        return


def _cleanup_empty_subactor() -> None:
    for d in (REPO_ROOT / ".subactor" / "recovery", REPO_ROOT / ".subactor"):
        try:
            if d.is_dir() and not any(d.iterdir()):
                d.rmdir()
        except OSError:
            pass


def verify() -> dict:
    mkdocs_bin = _find_mkdocs()
    stage_dir = REPO_ROOT / ".subactor" / "recovery" / f"mermaid-verify-{uuid.uuid4().hex[:8]}"
    site_dir = stage_dir / "site"
    stage_dir.mkdir(parents=True, exist_ok=True)

    try:
        proc = subprocess.run(
            [mkdocs_bin, "build", "-f", str(MKDOCS_YML), "--strict", "--site-dir", str(site_dir)],
            cwd=str(REPO_ROOT),
            capture_output=True,
            text=True,
            check=False,
        )
        if proc.returncode != 0:
            raise RuntimeError(f"mkdocs build --strict failed:\n{proc.stdout}\n{proc.stderr}")

        pages = sorted(
            str(p.relative_to(site_dir))
            for p in site_dir.rglob("*.html")
            if 'class="mermaid"' in p.read_text(encoding="utf-8", errors="ignore")
        )
        if not pages:
            raise RuntimeError("No built HTML pages contain Mermaid diagrams")

        handler = partial(_QuietHandler, directory=str(site_dir))
        server = ThreadingHTTPServer(("127.0.0.1", 0), handler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()

        results = []
        try:
            with sync_playwright() as p:
                launch_kwargs: dict = {"headless": True}
                if CHROME_BIN.is_file():
                    launch_kwargs["executable_path"] = str(CHROME_BIN)
                browser = p.chromium.launch(**launch_kwargs)
                context = browser.new_context(viewport={"width": 1400, "height": 1000})
                context.route("https://api.github.com/**", lambda route: route.fulfill(status=200, content_type="application/json", body="{}"))
                context.add_init_script(
                    """
                    const origAttachShadow = Element.prototype.attachShadow;
                    Element.prototype.attachShadow = function(init) {
                        const sr = origAttachShadow.call(this, init);
                        this.__ecosysShadow = sr;
                        return sr;
                    };
                    """
                )
                for rel_page in pages:
                    page = context.new_page()
                    console_errors: list[str] = []
                    page_errors: list[str] = []
                    page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
                    page.on("pageerror", lambda err: page_errors.append(str(err)))

                    url = f"http://127.0.0.1:{server.server_port}/{rel_page}"
                    page.goto(url, wait_until="networkidle", timeout=30000)

                    page.wait_for_function(
                        """() => {
                            const nodes = Array.from(document.querySelectorAll('.mermaid'));
                            if (!nodes.length) return false;
                            return nodes.every((el) => {
                                const root = el.__ecosysShadow || el.shadowRoot || el;
                                const svg = root.querySelector('svg');
                                if (!svg) return false;
                                const rect = svg.getBoundingClientRect();
                                return rect.width > 50 && rect.height > 40;
                            });
                        }""",
                        timeout=20000,
                    )

                    diagrams = page.evaluate(
                        """() => Array.from(document.querySelectorAll('.mermaid')).map((el, idx) => {
                            const root = el.__ecosysShadow || el.shadowRoot || el;
                            const svg = root.querySelector('svg');
                            const rect = svg.getBoundingClientRect();
                            const text = svg.textContent || '';
                            return {
                                index: idx,
                                width: Math.round(rect.width),
                                height: Math.round(rect.height),
                                syntaxError: /Syntax error|Parse error/i.test(text),
                            };
                        })"""
                    )

                    if console_errors or page_errors:
                        raise RuntimeError(f"Browser errors on {rel_page}: console={console_errors}, page={page_errors}")
                    for d in diagrams:
                        if d["syntaxError"] or d["width"] <= 50 or d["height"] <= 40:
                            raise RuntimeError(f"Invalid Mermaid SVG on {rel_page}: {d}")

                    results.append({"page": rel_page, "diagrams": diagrams})
                    page.close()
                browser.close()
        finally:
            server.shutdown()
            server.server_close()
            thread.join(2)

        return {
            "ok": True,
            "pages_checked": len(results),
            "total_diagrams": sum(len(r["diagrams"]) for r in results),
            "pages": results,
        }
    finally:
        shutil.rmtree(stage_dir, ignore_errors=True)
        _cleanup_empty_subactor()


def main() -> int:
    try:
        report = verify()
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0
    except Exception as exc:
        print(f"MERMAID VERIFICATION FAILED: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
