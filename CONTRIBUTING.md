# Contributing

Contributions from practitioners, engineers, IT managers, risk/legal reviewers, and open-source maintainers are welcome.

## The Editorial Bar

To keep this useful and avoid turning into a daily news feed, every addition is weighed against one question:

> **Does this change what an organisation starting tomorrow should read, ask its board, or do in the next 90, 180, or 360 days?**

All contributions must also follow six ground rules:

1. **Public sources only:** Do not include confidential briefings, NDA/Chatham House content, non-public internal incident details, or personal contact data.
2. **Distinguish confidence honestly:** Never state a *claimed* extortion listing, *unconfirmed* attribution, or *proposed* bill as settled fact. Use exact `confidence` labels (`confirmed`, `claimed`, `proposed`, `forecast`).
3. **Cross-sector & internal-IT first:** Assume internal IT/security teams lead delivery (treat MSPs/MDR as optional). Avoid single-industry assumptions unless clearly framed as an example or statutory carve-in.
4. **Vendor-neutral & calm:** No product pitches, affiliate links, or alarmist prose.
5. **No fabricated URLs:** Link only to verified URLs you have checked (set `url_status: verified`). Otherwise set `url: null`, `url_status: domain-only`, and cite the exact issuing body, title, Act number, date, and verified domain. Never commit search-redirect URLs.
6. **Flat ontology & ADSR decay:** Use only tags and `decay_profile` values defined in [ontology.yml](./ontology.yml). See [methodology/README.md](./methodology/README.md) for the exact decay formula, `when:` predicate semantics (`unsure = include`), [bet protocol](./methodology/bet-protocol.md), and [refresh runbook](./methodology/refresh-runbook.md).

---

## Contributing Without Git

- **Suggest an update:** Open one of the structured forms at [Issues → New Issue](https://github.com/Pointhairedboss/au-cyber-ai-horizon/issues/new/choose).
- **Discuss trade-offs or share adaptations:** Use [GitHub Discussions](https://github.com/Pointhairedboss/au-cyber-ai-horizon/discussions).
- **Quick typo or wording fix:** Click the pencil icon (Edit) on any Markdown or YAML file directly on GitHub to propose a pull request.

---

## Editing the Rolling Register (`register/`)

Each record is one YAML file at `register/<domain>/<id>.yml`, where `<domain>` is `law`, `incidents`, `ai`, or `controls` and `<id>` is lowercase kebab-case matching the filename. Tag `tracks` with `cyber`, `ai-governance`, or both — shared items are edited once and rendered into the unified horizon plus each matching track's `HORIZON.md`.

```yaml
id: example-item
title: "Short, factual title"
domain: law                   # law | incidents | ai | controls
tracks: [cyber, ai-governance]# non-empty subset of: cyber, ai-governance
decay_profile: dated-milestone# see ontology.yml decay_profiles (ADSR envelope)
status: active                # active | watch | retired | superseded | scored
confidence: confirmed         # confirmed | claimed | proposed | forecast
audience: [board, all]        # subset of: board, all, code
delivery: [internal-it, legal]# optional: board, internal-it, msp, vendor, engineering, legal
jurisdiction: "AU-Cth"        # optional
plan_ref: cyber/infrastructure-plan.md#6-australian-accountability--reporting-frameworks-and-board-kpis
target_date: 2027-06-30       # YYYY-MM-DD (set either target_date OR horizon, not both)
horizon: null                 # 14 | 90 | 180 | 360 | watch
date_label: null              # optional display override
added_in: v2027.03
last_verified: 2027-03-25     # YYYY-MM-DD — anchor for ADSR decay calculation
review_by: 2027-07-15         # optional stricter override (min with last_verified + review_days)
# when:                       # optional profile predicate (omit = applies to all; unsure = include)
#   jurisdictions: [AU-WA]
summary: "Plain-text context (no backslash-escaping needed for $ inside YAML)."
action: "Concrete, plain-English recommended action."
sources:
  - label: "Issuing body, title, date (domain.gov.au)"
    url: null                 # verified https:// URL or null
    url_status: domain-only   # verified | domain-only | unverified | paywalled | broken
    verified_at: 2027-03-25
```

Do **not** edit `HORIZON.md`, `horizon/`, `cyber/HORIZON.md`, `cyber/horizon/`, `ai-governance/HORIZON.md`, or `ai-governance/horizon/` directly — they are generated from `register/`.

### Local Validation

```bash
pip install -r scripts/requirements.txt
python scripts/build_horizon.py
python scripts/check_repo.py
python scripts/build_profile.py profile.example.yml --check-only
```

*Markdown formatting note:* Use LF line endings. In hand-written Markdown files, escape literal dollar signs in prose (e.g., `A\$3M`) so math renderers do not misparse currency pairs, and leave `$` bare inside backticks. Never wrap `https://` URLs in backticks.

---

## Cutting a New Release (Maintainers)

1. Update `version`, `as_of`, `previous_version`, and `next_scheduled_review` in `register/meta.yml`.
2. Regenerate views and delta against the prior tag:
   ```bash
   python scripts/build_horizon.py --since v2026.12
   python scripts/check_repo.py
   ```
3. Update `CHANGELOG.md` (and `Snapshot:` lines on any revised core docs).
4. Commit to `main`, verify CI is green, then create an **immutable** tag and GitHub Release (`vYYYY.MM`). Never move a tag once published.

*Review turnaround:* The maintainer reviews PRs and issues on a best-effort basis (targeting 5–7 days).
