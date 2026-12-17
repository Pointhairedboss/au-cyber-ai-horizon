#!/usr/bin/env python3
"""Verify live HTTP(S) URLs referenced in register/, overlays/, and Markdown docs.

Designed to run locally or in GitHub Actions (unrestricted outbound HTTPS).
Never bypasses auth, paywalls, or CAPTCHAs; reports HTTP status and final URL
honestly so broken or redirect-only links are caught early.

Usage:
  python scripts/verify_urls.py               # Markdown summary table
  python scripts/verify_urls.py --json        # JSON report
  python scripts/verify_urls.py --strict      # exit non-zero if any URL is broken or forbidden redirect
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN_HOSTS = ("vertexaisearch.cloud.google.com",)
URL_RE = re.compile(r"https?://[^\s<>)\]`\"']+")
USER_AGENT = "au-cyber-ai-horizon-url-check/1.0 (+https://github.com/Pointhairedboss/au-cyber-ai-horizon)"


def collect_urls() -> list[dict[str, Any]]:
    found: dict[str, set[str]] = {}

    def add(url: str, source: str) -> None:
        cleaned = url.rstrip(".,;:")
        found.setdefault(cleaned, set()).add(source)

    for folder in ("register", "overlays"):
        d = REPO_ROOT / folder
        if not d.exists():
            continue
        for p in sorted(d.rglob("*.yml")):
            if p.name == "meta.yml":
                continue
            data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
            rel = p.relative_to(REPO_ROOT).as_posix()
            for s in data.get("sources") or []:
                if isinstance(s, dict) and s.get("url"):
                    add(str(s["url"]), rel)
            for a in data.get("additions") or []:
                if isinstance(a, dict):
                    for s in a.get("sources") or []:
                        if isinstance(s, dict) and s.get("url"):
                            add(str(s["url"]), rel)

    for p in sorted(REPO_ROOT.rglob("*.md")):
        if ".git" in p.parts or "out" in p.parts:
            continue
        rel = p.relative_to(REPO_ROOT).as_posix()
        in_fence = False
        for ln in p.read_text(encoding="utf-8").splitlines():
            if ln.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            for m in URL_RE.finditer(ln):
                u = m.group(0)
                if "img.shields.io" in u:
                    continue
                add(u, rel)

    return [{"url": u, "refs": sorted(refs)} for u, refs in sorted(found.items())]


def check_one(url: str, timeout: int) -> dict[str, Any]:
    if any(h in url for h in FORBIDDEN_HOSTS):
        return {"url": url, "state": "forbidden-redirect", "status": None, "final_url": None, "ms": 0}

    t0 = time.monotonic()
    for method in ("HEAD", "GET"):
        req = urllib.request.Request(url, method=method, headers={"User-Agent": USER_AGENT, "Accept": "text/html,*/*"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                code = resp.getcode()
                final_url = resp.geturl()
                ms = int((time.monotonic() - t0) * 1000)
                if 200 <= code < 400:
                    state = "ok"
                else:
                    state = "broken"
                return {"url": url, "state": state, "status": code, "final_url": final_url, "ms": ms}
        except urllib.error.HTTPError as exc:
            if method == "HEAD" and exc.code in (403, 405, 429):
                continue
            ms = int((time.monotonic() - t0) * 1000)
            state = "blocked-or-paywalled" if exc.code in (401, 403, 429) else "broken"
            return {"url": url, "state": state, "status": exc.code, "final_url": exc.geturl(), "ms": ms}
        except Exception as exc:  # noqa: BLE001
            ms = int((time.monotonic() - t0) * 1000)
            return {"url": url, "state": "error", "status": None, "final_url": str(exc), "ms": ms}
    return {"url": url, "state": "error", "status": None, "final_url": "unreachable", "ms": 0}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--timeout", type=int, default=15)
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--strict", action="store_true", help="Exit 1 on broken or forbidden-redirect URLs.")
    args = ap.parse_args()

    entries = collect_urls()
    results = []
    for entry in entries:
        res = check_one(entry["url"], args.timeout)
        res["refs"] = entry["refs"]
        results.append(res)

    if args.json:
        print(json.dumps({"checked": len(results), "results": results}, indent=2))
    else:
        print(f"### URL Verification Report ({len(results)} unique URLs)\n")
        print("| State | HTTP | ms | URL | Referenced In |")
        print("| :--- | :---: | :---: | :--- | :--- |")
        for r in results:
            code = str(r["status"]) if r["status"] is not None else "—"
            refs = ", ".join(f"`{x}`" for x in r["refs"][:3])
            if len(r["refs"]) > 3:
                refs += f" (+{len(r['refs'])-3})"
            print(f"| `{r['state']}` | {code} | {r['ms']} | {r['url']} | {refs} |")

    if args.strict and any(r["state"] in ("broken", "forbidden-redirect") for r in results):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
