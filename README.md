# AU Cyber & AI Horizon

[![Latest Release](https://img.shields.io/github/v/release/Pointhairedboss/au-cyber-ai-horizon?label=snapshot&sort=semver)](https://github.com/Pointhairedboss/au-cyber-ai-horizon/releases/latest)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](./LICENSE)
[![Repo Checks](https://img.shields.io/github/actions/workflow/status/Pointhairedboss/au-cyber-ai-horizon/ci.yml?branch=main&label=checks)](https://github.com/Pointhairedboss/au-cyber-ai-horizon/actions/workflows/ci.yml)

> **If you needed a situation review, board recommendations, an all-organisation plan, and a technical plan for the next 12 months — starting tomorrow — what would it be?**

**AU Cyber & AI Horizon** is an open, versioned, rolling-window analysis and action kit for Australian organisations, boards, IT teams, engineers, and open-source maintainers. Every tagged release (`vYYYY.MM[.P]`) freezes a stable, citable point-in-time snapshot across **90, 180, and 360-day horizons** covering **law, incidents, AI, and controls**, forked at the top level into two mirrored tracks sharing one register and one regulatory review.

> [!TIP]
> - **Citing in a board pack?** Use the latest pinned [GitHub Release](https://github.com/Pointhairedboss/au-cyber-ai-horizon/releases/latest) *(e.g., `v2026.12.3`)* — release tags never move.
> - **Adapting privately for your organisation?** Click **Use this template → Create a new repository → Private** *(GitHub does not allow private forks of public repos; using this repo as a template gives you a private copy immediately)*.
> - **Want update alerts without noise?** Click **Watch → Custom → Releases** to be notified only when a new version is published.

---

## Choose Your Track (Mirrored "Start Tomorrow" Kits)

| Slot | Track 1: [Cyber Defense (`cyber/`)](./cyber/README.md) | Track 2: [AI Governance (`ai-governance/`)](./ai-governance/README.md) |
| :--- | :--- | :--- |
| **90 / 180 / 360-Day Map** | [cyber/HORIZON.md](./cyber/HORIZON.md) | [ai-governance/HORIZON.md](./ai-governance/HORIZON.md) |
| **Board Recommendations** *(1-page cover, 4 resolutions, budget, KPIs)* | [cyber/board-paper.md](./cyber/board-paper.md) | [ai-governance/board-paper.md](./ai-governance/board-paper.md) |
| **All-Organisation Plan *(Doc A)*** *(no coding/ML required)* | [cyber/infrastructure-plan.md](./cyber/infrastructure-plan.md) *(patching, MFA, vishing, 24/7 SOC/MDR, backups, vendors, accountability)* | [ai-governance/ai-adoption-plan.md](./ai-governance/ai-adoption-plan.md) *(shadow AI, data tiers, NAIC AI6, procurement, residency, accountability)* |
| **Technical Plan *(Doc B)*** *(for teams building/maintaining)* | [cyber/code-security-plan.md](./cyber/code-security-plan.md) *(PHP2Shell, frontier AI scanners, sandboxing, 6-stage workflow, CI/CD)* | [ai-governance/ai-builder-plan.md](./ai-governance/ai-builder-plan.md) *(LLMs/RAG/agents, copyright, OWASP ASI01–ASI10, evals, containment, HITL)* |

### Shared Foundation (Both Tracks)

| Document | Purpose |
| :--- | :--- |
| [HORIZON.md](./HORIZON.md) | **Unified 90 / 180 / 360-day map** combining both tracks (plus [horizon/delta.md](./horizon/delta.md) and [horizon/health.md](./horizon/health.md) for freshness & URL coverage). |
| [review-regulatory-outlook.md](./review-regulatory-outlook.md) | **Shared 56-citation review** of the December 2026 cyber wave, Australian legislative commencement lags, falsifiable forecast (`~3:1` subjective odds), institutional fragmentation, and anti-capture guardrails. |
| [ontology.yml](./ontology.yml) & [methodology/](./methodology/README.md) | **Flat controlled vocabulary, ADSR decay profiles & externalised rules** — lifecycle curves, URL verification rubric, `when:` fail-safe semantics, [bet protocol](./methodology/bet-protocol.md), and [refresh runbook](./methodology/refresh-runbook.md). |
| [profile.example.yml](./profile.example.yml) & [overlays/](./overlays/README.md) | **Tailored scoping generator** — copy `profile.example.yml` to `profile.yml` (gitignored) and run `python scripts/build_profile.py profile.yml --out out/` to produce a custom kit with *"why included"* traces and a *"filtered out — confirm with counsel"* appendix. |

---

## How the Rolling Register Works

Time-sensitive deadlines, threat profiles, AI programs/standards, and controls live as small, atomic YAML records under `register/` (`law/`, `incidents/`, `ai/`, `controls/`), tagged with `tracks: [cyber]`, `[ai-governance]`, or both, and anchored to [register/meta.yml](./register/meta.yml).

- **Deterministic generation:** [scripts/build_horizon.py](./scripts/build_horizon.py) computes `D+N` day counts relative to `as_of` and generates the unified root horizon plus filtered `cyber/` and `ai-governance/` horizon views (and `horizon/delta.md`).
- **No duplicate law tracking:** Shared milestones (such as *Privacy Act* APPs 1.7–1.9, *Digital Duty of Care Act* Sch. 2, *SOCI Act* CIRMP, and the Federal Budget) are edited **once** in `register/law/` and appear in both tracks automatically.
- **Expiry checks:** Every record carries a `review_by` date; a monthly GitHub Action opens or updates a single `review-due` issue for stale records.

---

## Design Principles

- **Internal IT primary, MSP optional:** Written assuming your internal IT/security team leads delivery, noting external MSPs or MDR only where outsourced.
- **Cross-sector accountability:** Both tracks cover overlapping Australian obligations — directors' and WHS duties, *Privacy Act 1988*, *Cyber Security Act 2024*, all 11 sectors of the *SOCI Act 2018*, *Digital Duty of Care Act 2026*, *Copyright Act 1968*, sectoral/prudential regimes (e.g., APRA CPS 230/234, DTA v2.1), state/territory breach schemes, and supplier contracts.
- **Public sources only & honest labels:** Zero confidential or NDA material; *confirmed* facts are strictly separated from *claimed*, *proposed*, and *forecast* entries.
- **Calm, operational, vendor-neutral:** Built to be handed directly to a board, IT lead, engineering team, web agency, or maintainer without alarmism.

---

## Contribute or Suggest a Change

You do **not** need to know Git to contribute:

- **Fill in a short form:** [Open a structured Issue](https://github.com/Pointhairedboss/au-cyber-ai-horizon/issues/new/choose) (pick Cyber, AI Governance, or Both).
- **Discuss ideas or trade-offs:** Join [GitHub Discussions](https://github.com/Pointhairedboss/au-cyber-ai-horizon/discussions).
- **Edit directly via PR:** Read [CONTRIBUTING.md](./CONTRIBUTING.md) for the editorial bar, `register/` YAML schema, and two-command local check.

---

## Disclaimer, Security & License

- **Not legal advice:** This repository provides general operational and policy information only. Thresholds, exemptions, and reporting clocks vary by entity type, turnover, sector, and jurisdiction; confirm your organisation's specific obligations with qualified legal counsel.
- **Active incidents / vulnerabilities:** Do **not** post live breaches or unpatched vulnerabilities in public issues — see [SECURITY.md](./SECURITY.md).
- **License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](./LICENSE). Free to share, copy, and adapt with attribution. See [CHANGELOG.md](./CHANGELOG.md) for release history.
