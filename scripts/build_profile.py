#!/usr/bin/env python3
"""Evaluate a user's profile.yml against register/ and overlays/ with fail-safe matching.

Usage:
  python scripts/build_profile.py profile.example.yml --out out/
  python scripts/build_profile.py profile.example.yml --check-only
"""

from __future__ import annotations

import argparse
import datetime
import json
import sys
from pathlib import Path
from typing import Any

import yaml

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_horizon as bh  # noqa: E402

BOOL_PROFILE_KEYS = {
    "asx_listed_or_afsl",
    "apra_regulated",
    "aml_ctf_reporting_entity",
    "soci_designated_asset",
    "has_code_repos",
}
SCALAR_VOCAB_MAP = {
    "entity_type": "entity_types",
    "turnover_band": "turnover_bands",
    "it_model": "it_models",
}
LIST_VOCAB_MAP = {
    "jurisdictions": "jurisdictions",
    "sectors": "sectors",
    "safety_flags": "safety_flags",
    "stack_tags": "stack_tags",
    "ai_surfaces": "ai_surfaces",
    "data_classes": "data_classes",
    "supply_chain_roles": "supply_chain_roles",
}
ALLOWED_PROFILE_KEYS = (
    {"organisation", "tracks"}
    | BOOL_PROFILE_KEYS
    | set(SCALAR_VOCAB_MAP)
    | set(LIST_VOCAB_MAP)
)


def is_unsure(val: Any) -> bool:
    if val is None or val == "unsure":
        return True
    if isinstance(val, list) and "unsure" in val:
        return True
    return False


def validate_profile(profile: Any, ont: dict[str, Any], ctx: str) -> dict[str, Any]:
    if not isinstance(profile, dict):
        raise ValueError(f"{ctx}: profile must be a YAML mapping")
    unknown = sorted(set(profile) - ALLOWED_PROFILE_KEYS)
    if unknown:
        raise ValueError(f"{ctx}: unknown profile keys: {unknown}")
    vocab = ont["profile_vocab"]

    tracks = profile.get("tracks") or list(ont["tracks"])
    if not isinstance(tracks, list) or not set(tracks).issubset(ont["tracks"]):
        raise ValueError(f"{ctx}: tracks must be subset of {ont['tracks']}")

    for k in BOOL_PROFILE_KEYS:
        v = profile.get(k)
        if v is not None and v != "unsure" and not isinstance(v, bool):
            raise ValueError(f"{ctx}: {k} must be true, false, or 'unsure'")

    for k, vk in SCALAR_VOCAB_MAP.items():
        v = profile.get(k)
        if v is not None and v != "unsure" and v not in vocab[vk]:
            raise ValueError(f"{ctx}: {k}={v!r} not in ontology.yml profile_vocab.{vk}")

    for k, vk in LIST_VOCAB_MAP.items():
        v = profile.get(k)
        if v is None or v == "unsure":
            continue
        if not isinstance(v, list):
            raise ValueError(f"{ctx}: {k} must be a list or 'unsure'")
        for elem in v:
            if elem != "unsure" and elem not in vocab[vk]:
                raise ValueError(f"{ctx}: {k} contains unknown value {elem!r}")
    return profile


def eval_when(when: dict[str, Any] | None, profile: dict[str, Any]) -> tuple[bool, list[str], list[str]]:
    """Return (matched, matched_reasons, failed_reasons). Fail-safe: unsure -> matched."""
    if not when:
        return True, ["universal (applies to all profiles)"], []

    matched_reasons: list[str] = []
    failed_reasons: list[str] = []

    for key, expected in when.items():
        if key == "any_of":
            sub_ok_reasons: list[str] = []
            sub_fail_reasons: list[str] = []
            for sub in expected:
                ok, mr, fr = eval_when(sub, profile)
                if ok:
                    sub_ok_reasons.extend(mr)
                else:
                    sub_fail_reasons.extend(fr)
            if sub_ok_reasons:
                matched_reasons.append(" or ".join(dict.fromkeys(sub_ok_reasons[:3])))
            else:
                failed_reasons.append("none of: " + "; ".join(dict.fromkeys(sub_fail_reasons[:4])))
            continue

        actual = profile.get(key)
        if is_unsure(actual):
            matched_reasons.append(f"{key}=unsure (fail-safe include)")
            continue

        if key in BOOL_PROFILE_KEYS:
            if actual is expected:
                matched_reasons.append(f"{key}={str(actual).lower()}")
            else:
                failed_reasons.append(f"{key}={str(actual).lower()} (needs {str(expected).lower()})")
        elif key in SCALAR_VOCAB_MAP:
            exp_list = expected if isinstance(expected, list) else [expected]
            if actual in exp_list:
                matched_reasons.append(f"{key}={actual}")
            else:
                failed_reasons.append(f"{key}={actual} (needs {'/'.join(exp_list)})")
        elif key in LIST_VOCAB_MAP:
            exp_list = expected if isinstance(expected, list) else [expected]
            act_set = set(actual or [])
            overlap = [e for e in exp_list if e in act_set]
            if overlap:
                matched_reasons.append(f"{key} matches {', '.join(overlap)}")
            else:
                failed_reasons.append(f"{key} has none of [{', '.join(exp_list)}]")
        else:
            raise ValueError(f"Unsupported predicate key {key!r}")

    if failed_reasons:
        return False, matched_reasons, failed_reasons
    return True, matched_reasons, []


def load_overlays(ont: dict[str, Any]) -> list[dict[str, Any]]:
    ov_dir = REPO_ROOT / "overlays"
    if not ov_dir.exists():
        return []
    out = []
    for p in sorted(ov_dir.glob("*.yml")):
        rel = p.relative_to(REPO_ROOT).as_posix()
        data = yaml.safe_load(p.read_text(encoding="utf-8"))
        bh.validate_overlay(data, rel, ont)
        data["_rel_path"] = rel
        out.append(data)
    return out


def render_plan(
    profile: dict[str, Any],
    meta: dict[str, Any],
    ont: dict[str, Any],
    included: list[dict[str, Any]],
    excluded: list[dict[str, Any]],
    matched_overlays: list[dict[str, Any]],
    excluded_overlays: list[dict[str, Any]],
) -> str:
    org = profile.get("organisation") or {}
    org_name = org.get("name") or "[Organisation Name]"
    as_of: datetime.date = meta["as_of"]
    selected_tracks = set(profile.get("tracks") or ont["tracks"])

    has_code = profile.get("has_code_repos") in (True, "unsure", None)
    ai_surf = profile.get("ai_surfaces")
    builds_ai = is_unsure(ai_surf) or bool(
        set(ai_surf or []) & {"builds-llm-rag", "builds-agents", "trains-or-finetunes"}
    )

    lines = [
        f"# Tailored 12-Month Cyber & AI Scoping Plan — {bh.esc_md_prose(org_name)}",
        "",
        f"**Snapshot:** `{meta['version']}` ({bh.fmt_date(as_of)}) · **Tracks:** {', '.join(sorted(selected_tracks))} · "
        f"**Included items:** {len(included)} · **Filtered out:** {len(excluded)} · **Active overlays:** {len(matched_overlays)}",
        "",
        "> [!WARNING]",
        "> **Scoping draft — not a legal determination.** Any profile field left as `unsure` was **included** (fail-safe). "
        "Review the **Filtered Out — Confirm With Counsel** section at the bottom before assuming any excluded obligation does not apply.",
        "",
        "## 1. Recommended Core Documents for Your Profile",
        "",
        "- `review-regulatory-outlook.md` *(shared evidence base)*",
    ]
    if "cyber" in selected_tracks:
        lines.append("- `cyber/board-paper.md` *(Board & ARC recommendations)*")
        lines.append("- `cyber/infrastructure-plan.md` *(universal baseline controls)*")
        if has_code:
            lines.append("- `cyber/code-security-plan.md` *(included: `has_code_repos` is true/unsure)*")
        else:
            lines.append("- ~~`cyber/code-security-plan.md`~~ *(skipped: `has_code_repos: false` — hand to external web agency if applicable)*")
    if "ai-governance" in selected_tracks:
        lines.append("- `ai-governance/board-paper.md` *(AI Governance Board & ARC paper)*")
        lines.append("- `ai-governance/ai-adoption-plan.md` *(all-organisation AI adoption plan)*")
        if builds_ai:
            lines.append("- `ai-governance/ai-builder-plan.md` *(included: building/fine-tuning AI or `unsure`)*")
        else:
            lines.append("- ~~`ai-governance/ai-builder-plan.md`~~ *(skipped: no custom LLM/agent building selected)*")

    # Role substitutions from matched overlays
    role_subs: list[tuple[str, str, str]] = []
    for ov in matched_overlays:
        for src_role, dst_role in (ov.get("role_substitutions") or {}).items():
            role_subs.append((src_role, dst_role, ov["id"]))
    if role_subs:
        lines.extend(["", "### Suggested Role-Title Substitutions (from Active Overlays)", ""])
        lines.extend(["| Generic Placeholder | Suggested Sector Role | Overlay |", "| :--- | :--- | :--- |"])
        for s, d, oid in role_subs:
            lines.append(f"| `{s}` | **{bh.esc_cell(d)}** | `{oid}` |")

    # Group included items by horizon bucket
    grouped = bh.group_items([x["item"] for x in included], as_of, ont)
    reason_map = {x["item"]["id"]: x["reasons"] for x in included}

    lines.extend(["", "---", "", "## 2. Applicable Rolling Horizon Items", ""])
    for bkey, btitle, _ in bh.BUCKET_META:
        entries = grouped[bkey]
        lines.extend([f"### {btitle} ({len(entries)})", ""])
        if not entries:
            lines.append("*None for this profile.*\n")
            continue
        lines.extend([
            "| Track | Domain | Item | Timing | Freshness | Why Included |",
            "| :--- | :--- | :--- | :--- | :--- | :--- |",
        ])
        for e in entries:
            it = e["item"]
            t_lbl = " + ".join(bh.TRACK_SHORT[t] for t in it["tracks"])
            why = "; ".join(reason_map[it["id"]])
            lines.append(
                f"| {t_lbl} | {bh.DOMAIN_LABELS[it['domain']]} | **{bh.esc_cell(it['title'])}** | "
                f"{bh.esc_cell(e['timing'])} | `{e['freshness']}` | {bh.esc_cell(why)} |"
            )
        lines.append("")

    # Active overlays
    lines.extend(["---", "", f"## 3. Matched Sector / Jurisdiction Overlays ({len(matched_overlays)})", ""])
    if not matched_overlays:
        lines.append("*No sector/jurisdiction overlays matched this profile.*\n")
    for ov in matched_overlays:
        lines.extend([
            f"### {bh.esc_md_prose(ov['title'])} (`{ov['id']}` — maturity: `{ov['maturity']}`)",
            "",
            f"**Matched because:** {bh.esc_md_prose('; '.join(ov['_reasons']))} · **Owner:** {bh.esc_md_prose(ov['owner'])} · **Last verified:** `{ov['last_verified']}`",
            "",
        ])
        for note in ov.get("additions") or []:
            lines.append(f"- **{bh.esc_md_prose(note['title'])}:** {bh.esc_md_prose(note['detail'])}")
        lines.append("")

    # Mandatory exclusion appendix
    lines.extend([
        "---",
        "",
        f"## 4. Filtered Out — Confirm With Counsel ({len(excluded)} items, {len(excluded_overlays)} overlays)",
        "",
        "These items were **excluded** based strictly on the answers in your profile. Verify that each exclusion actually holds for your entity (for example, related corporate bodies, contracts, or recent changes).",
        "",
        "| ID | Item | Why Excluded |",
        "| :--- | :--- | :--- |",
    ])
    for x in sorted(excluded, key=lambda r: r["item"]["id"]):
        it = x["item"]
        lines.append(f"| `{it['id']}` | {bh.esc_cell(it['title'])} | {bh.esc_cell('; '.join(x['reasons']))} |")
    for ov in excluded_overlays:
        lines.append(f"| `overlay:{ov['id']}` | {bh.esc_cell(ov['title'])} | {bh.esc_cell('; '.join(ov['_reasons']))} |")
    lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("profile", help="Path to profile YAML file.")
    ap.add_argument("--out", default="out", help="Output directory for generated tailored plan.")
    ap.add_argument("--check-only", action="store_true", help="Validate and evaluate without writing files.")
    args = ap.parse_args()

    ont = bh.load_ontology()
    meta = bh.load_meta()
    profile_path = Path(args.profile)
    profile = validate_profile(yaml.safe_load(profile_path.read_text(encoding="utf-8")), ont, str(profile_path))
    selected_tracks = set(profile.get("tracks") or ont["tracks"])

    items = bh.load_items_from_disk(ont)
    included, excluded = [], []
    for it in items:
        if it["status"] in set(ont["archive_statuses"]):
            continue
        if not (set(it["tracks"]) & selected_tracks):
            excluded.append({"item": it, "reasons": [f"track(s) {it['tracks']} not selected"]})
            continue
        ok, mr, fr = eval_when(it.get("when"), profile)
        if ok:
            included.append({"item": it, "reasons": mr})
        else:
            excluded.append({"item": it, "reasons": fr})

    matched_ov, excluded_ov = [], []
    for ov in load_overlays(ont):
        ok, mr, fr = eval_when(ov.get("when"), profile)
        ov["_reasons"] = mr if ok else fr
        (matched_ov if ok else excluded_ov).append(ov)

    plan_md = render_plan(profile, meta, ont, included, excluded, matched_ov, excluded_ov)
    if args.check_only:
        print(f"OK: {profile_path} -> {len(included)} included, {len(excluded)} excluded, {len(matched_ov)} overlays matched.")
        return 0

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    with open(out_dir / "PLAN.md", "w", encoding="utf-8", newline="\n") as f:
        f.write(plan_md)
    summary = {
        "version": meta["version"],
        "as_of": meta["as_of"].isoformat(),
        "included_ids": sorted(x["item"]["id"] for x in included),
        "excluded_ids": sorted(x["item"]["id"] for x in excluded),
        "matched_overlays": sorted(ov["id"] for ov in matched_ov),
    }
    with open(out_dir / "profile-summary.json", "w", encoding="utf-8", newline="\n") as f:
        json.dump(summary, f, indent=2)
        f.write("\n")
    print(f"Wrote {out_dir / 'PLAN.md'} ({len(included)} included, {len(excluded)} excluded, {len(matched_ov)} overlays).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
