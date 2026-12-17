#!/usr/bin/env python3
"""Repository integrity checks (run locally and in GitHub Actions CI)."""

from __future__ import annotations

import os
import re
import sys
import unicodedata
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent

CORE_CITED_DOCS = (
    "review-regulatory-outlook.md",
    "cyber/board-paper.md",
    "cyber/infrastructure-plan.md",
    "cyber/code-security-plan.md",
    "ai-governance/board-paper.md",
    "ai-governance/ai-adoption-plan.md",
    "ai-governance/ai-builder-plan.md",
)

DISALLOWED_RE = re.compile(
    r"file:///|C:\\Users\\|/Users/[A-Za-z0-9._-]+/|vertexaisearch|terminal sandbox",
    re.I,
)
BT_URL_RE = re.compile(r"`https?://[^`]+`")
MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)")
HTML_ANCHOR_RE = re.compile(r'<a\s+id="([^"]+)"\s*>', re.I)


def github_slug(text: str, seen: dict[str, int]) -> str:
    """Approximate github-slugger for Markdown headings."""
    # Strip inline markdown formatting
    s = re.sub(r"`([^`]*)`", r"\1", text)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"[*_~]", "", s)
    s = s.strip().lower()
    out = []
    for ch in s:
        if ch == " " or ch == "-":
            out.append("-")
        elif ch.isalnum() or ch == "_":
            out.append(ch)
        else:
            cat = unicodedata.category(ch)
            if cat.startswith(("L", "N", "M")):
                out.append(ch)
    base = "".join(out)
    count = seen.get(base, 0)
    seen[base] = count + 1
    return base if count == 0 else f"{base}-{count}"


def collect_anchors(md_text: str) -> set[str]:
    anchors: set[str] = set()
    seen: dict[str, int] = {}
    in_fence = False
    for ln in md_text.splitlines():
        if ln.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = re.match(r"^#{1,6}\s+(.*?)\s*$", ln)
        if m:
            anchors.add(github_slug(m.group(1), seen))
        for am in HTML_ANCHOR_RE.finditer(ln):
            anchors.add(am.group(1))
    return anchors


def check_markdown_files(errors: list[str]) -> None:
    md_files = sorted(
        p for p in REPO_ROOT.rglob("*.md")
        if ".git" not in p.parts and "out" not in p.parts
    )
    texts: dict[Path, str] = {}
    anchors: dict[Path, set[str]] = {}
    for p in md_files:
        raw_bytes = p.read_bytes()
        rel = p.relative_to(REPO_ROOT).as_posix()
        if raw_bytes.startswith(b"\xef\xbb\xbf"):
            errors.append(f"{rel}: contains UTF-8 BOM")
        if b"\r" in raw_bytes:
            errors.append(f"{rel}: contains CRLF/CR line endings (use LF)")
        txt = raw_bytes.decode("utf-8")
        texts[p] = txt
        anchors[p] = collect_anchors(txt)

    for p, txt in texts.items():
        rel = p.relative_to(REPO_ROOT).as_posix()
        in_fence = False
        for i, ln in enumerate(txt.splitlines(), 1):
            if ln.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            dm = DISALLOWED_RE.search(ln)
            if dm and not rel.startswith(("scripts/", "methodology/")):
                errors.append(f"{rel}:{i}: disallowed path/string {dm.group(0)!r}")
            for bm in BT_URL_RE.finditer(ln):
                errors.append(f"{rel}:{i}: URL wrapped in backticks: {bm.group(0)}")
            # Check $ escaping outside/inside inline backticks
            for part in re.split(r"(`[^`]*`)", ln):
                if part.startswith("`") and part.endswith("`"):
                    if r"\$" in part and rel != "CONTRIBUTING.md":
                        errors.append(f"{rel}:{i}: escaped \\$ inside backticks: {part}")
                else:
                    if re.search(r"(?<!\\)\$", part):
                        errors.append(f"{rel}:{i}: unescaped $ in prose (escape as \\$)")
            # Check relative links
            for lm in MD_LINK_RE.finditer(ln):
                href = lm.group(2).strip()
                if href.startswith(("http://", "https://", "mailto:")):
                    continue
                if href.startswith("file:"):
                    errors.append(f"{rel}:{i}: local file:// link {href}")
                    continue
                path_part, _, frag = href.partition("#")
                target = p if not path_part else (p.parent / path_part).resolve()
                try:
                    target.relative_to(REPO_ROOT.resolve())
                except ValueError:
                    errors.append(f"{rel}:{i}: link escapes repo root: {href}")
                    continue
                if not target.exists():
                    errors.append(f"{rel}:{i}: broken link {href}")
                elif frag and target.is_file() and target in anchors and frag not in anchors[target]:
                    errors.append(f"{rel}:{i}: broken anchor #{frag} in {target.relative_to(REPO_ROOT).as_posix()}")


def check_citations(errors: list[str]) -> None:
    for fn in CORE_CITED_DOCS:
        p = REPO_ROOT / fn
        if not p.exists():
            errors.append(f"Missing core document: {fn}")
            continue
        lines = p.read_text(encoding="utf-8").splitlines()
        if Path(fn).name == "board-paper.md":
            body, refs = "\n".join(lines[:-1]), lines[-1]
            defined = sorted(set(int(x) for x in re.findall(r"\*\*\[(\d+)\]\*\*", refs)))
        else:
            ref_idxs = [i for i, l in enumerate(lines) if re.match(r"^## \d+\. References", l)]
            if not ref_idxs:
                errors.append(f"{fn}: missing References heading")
                continue
            si = ref_idxs[0]
            body, refs = "\n".join(lines[:si]), "\n".join(lines[si:])
            defined = sorted(set(int(x) for x in re.findall(r"- \*\*\[(\d+)\]\*\*", refs)))
        body_exp = re.sub(
            r"\[(\d+)\][–-]\[(\d+)\]",
            lambda m: " ".join(f"[{k}]" for k in range(int(m.group(1)), int(m.group(2)) + 1)),
            body,
        )
        cited_seq = [int(x) for x in re.findall(r"\[(\d+)\]", body_exp)]
        cited = sorted(set(cited_seq))
        missing = sorted(set(cited) - set(defined))
        unused = sorted(set(defined) - set(cited))
        if missing:
            errors.append(f"{fn}: cited but undefined refs: {missing}")
        if unused:
            errors.append(f"{fn}: defined but unused refs: {unused}")
        first_order = []
        for n in cited_seq:
            if n not in first_order:
                first_order.append(n)
        if first_order != list(range(1, len(defined) + 1)):
            errors.append(f"{fn}: citations not in sequential first-appearance order: {first_order[:20]}")


def check_github_yaml(errors: list[str]) -> None:
    gh_dir = REPO_ROOT / ".github"
    if not gh_dir.exists():
        return
    for p in sorted(list(gh_dir.rglob("*.yml")) + list(gh_dir.rglob("*.yaml"))):
        rel = p.relative_to(REPO_ROOT).as_posix()
        try:
            yaml.safe_load(p.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            errors.append(f"{rel}: invalid YAML: {exc}")


def check_plan_refs(errors: list[str]) -> None:
    reg_dir = REPO_ROOT / "register"
    if not reg_dir.exists():
        return
    anchor_cache: dict[Path, set[str]] = {}
    for p in sorted(reg_dir.rglob("*.yml")):
        if p.name == "meta.yml":
            continue
        rel = p.relative_to(REPO_ROOT).as_posix()
        data = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
        pref = data.get("plan_ref", "")
        if not pref:
            continue
        path_part, _, frag = pref.partition("#")
        target = (REPO_ROOT / path_part).resolve()
        if not target.is_file():
            errors.append(f"{rel}: plan_ref file missing: {pref}")
        elif frag:
            if target not in anchor_cache:
                anchor_cache[target] = collect_anchors(target.read_text(encoding="utf-8"))
            if frag not in anchor_cache[target]:
                errors.append(f"{rel}: plan_ref anchor missing: #{frag} in {path_part}")


def check_overlays_and_ontology(errors: list[str]) -> None:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import build_horizon as bh
    import build_profile as bp

    try:
        ont = bh.load_ontology()
    except Exception as exc:
        errors.append(f"ontology.yml: {exc}")
        return
    ov_dir = REPO_ROOT / "overlays"
    if ov_dir.exists():
        for p in sorted(ov_dir.glob("*.yml")):
            rel = p.relative_to(REPO_ROOT).as_posix()
            try:
                bh.validate_overlay(yaml.safe_load(p.read_text(encoding="utf-8")), rel, ont)
            except Exception as exc:
                errors.append(f"{rel}: {exc}")
    ex = REPO_ROOT / "profile.example.yml"
    if ex.exists():
        try:
            bp.validate_profile(yaml.safe_load(ex.read_text(encoding="utf-8")), ont, "profile.example.yml")
        except Exception as exc:
            errors.append(f"profile.example.yml: {exc}")


def main() -> int:
    errors: list[str] = []
    check_markdown_files(errors)
    check_citations(errors)
    check_github_yaml(errors)
    check_plan_refs(errors)
    check_overlays_and_ontology(errors)
    if errors:
        print(f"FAILED ({len(errors)} error(s)):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        return 1
    print("OK: all repository integrity checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
