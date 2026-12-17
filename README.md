# AU Cyber & AI Horizon

[![Latest Release](https://img.shields.io/github/v/release/Pointhairedboss/au-cyber-ai-horizon?label=snapshot&sort=semver)](https://github.com/Pointhairedboss/au-cyber-ai-horizon/releases/latest)
[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](./LICENSE)
[![Repo Checks](https://github.com/Pointhairedboss/au-cyber-ai-horizon/actions/workflows/ci.yml/badge.svg)](https://github.com/Pointhairedboss/au-cyber-ai-horizon/actions/workflows/ci.yml)

> **If you needed a situation review, board recommendations, an infrastructure security plan, and a code security plan for the next 12 months — starting tomorrow — what would it be?**

**AU Cyber & AI Horizon** is an open, versioned, rolling-window analysis and action kit for Australian organisations, boards, IT teams, engineering leads, and open-source maintainers. Every tagged release (`vYYYY.MM`) freezes a stable, citable point-in-time snapshot across **90, 180, and 360-day horizons** covering **law, incidents, AI, and controls**, while `main` evolves toward the next quarterly snapshot.

> [!TIP]
> - **Citing in a board pack?** Use the latest pinned [GitHub Release](https://github.com/Pointhairedboss/au-cyber-ai-horizon/releases/latest) *(e.g., `v2026.12`)* — release tags never move.
> - **Adapting privately for your organisation?** Click **Use this template → Create a new repository → Private** *(GitHub does not allow private forks of public repos; using this repo as a template gives you a private copy immediately)*.
> - **Want update alerts without noise?** Click **Watch → Custom → Releases** to be notified only when a new version is published.

---

## The "Start Tomorrow" Kit

| Deliverable | Audience | File | What It Gives You |
| :--- | :--- | :--- | :--- |
| **90 / 180 / 360-Day Map** | Everyone | [HORIZON.md](./HORIZON.md) | Auto-generated rolling view across law, incidents, AI, and controls (with `≤ 14d` immediate triage and links to detailed views in [`horizon/`](./horizon/90-day.md)). |
| **Board Recommendations** | Boards, Executives & ARC | [board-paper.md](./board-paper.md) | One-page decision paper with bracketed placeholders, four proposed resolutions, 12-month surge budget template, three IT-readiness questions, and quarterly checkpoints. |
| **Infrastructure Security Plan** | All organisations *(no code required)* | [infrastructure-plan.md](./infrastructure-plan.md) | 14-day priority checks, 90–360 day uplift (24/7 SOC/MDR, MFA, least privilege, segmentation, backups), vendor questions, cross-sector Australian accountability table, and six Board KPIs. |
| **Code Security Plan** | Engineering teams & OSS maintainers | [code-security-plan.md](./code-security-plan.md) | Base-image checks, frontier defensive AI programs & application steps, working around waitlists, ASD-aligned sandboxing, 6-stage scan-to-patch workflow, CI/CD, 2-hour quickstart, and maintainer hygiene. |
| **Situation Review & Outlook** | Policy, Legal, Risk & Leadership | [review-regulatory-outlook.md](./review-regulatory-outlook.md) | Referenced (56-citation) review of the December 2026 cyber wave, legislative commencement lags, a falsifiable forecast, institutional fragmentation, and regulatory-capture guardrails. |

---

## How the Rolling Register Works

Instead of manually shuffling dates between prose sections every quarter, time-sensitive deadlines, threat profiles, AI programs, and controls live as small, atomic YAML records under `register/` (`law/`, `incidents/`, `ai/`, `controls/`), anchored to the snapshot date in [register/meta.yml](./register/meta.yml).

- **Deterministic bucketing:** [scripts/build_horizon.py](./scripts/build_horizon.py) computes `D+N` day counts relative to `as_of` and generates [HORIZON.md](./HORIZON.md), [horizon/90-day.md](./horizon/90-day.md), [horizon/180-day.md](./horizon/180-day.md), [horizon/360-day.md](./horizon/360-day.md), [horizon/watchlist.md](./horizon/watchlist.md), and [horizon/delta.md](./horizon/delta.md) (what entered a new window, changed, or retired since the prior tag).
- **Expiry checks:** Every record carries a `review_by` date. A monthly GitHub Action flags stale records so outdated patches do not linger as urgent.
- **No-YAML reading:** Contributors can edit one tiny file (or fill in an Issue Form) without merge conflicts; readers never have to open YAML.

---

## Design Principles

- **Internal IT primary, MSP optional:** Written assuming your internal IT or security team leads delivery, noting external Managed Service Providers (MSPs) or MDR only where outsourced.
- **Cross-sector accountability:** [infrastructure-plan.md (Section 6)](./infrastructure-plan.md#6-australian-accountability--reporting-frameworks-and-board-kpis) covers overlapping Australian duties — directors' and WHS duties, *Privacy Act 1988*, *Cyber Security Act 2024*, all 11 sectors of the *SOCI Act 2018*, sectoral/prudential regimes (e.g., APRA CPS 230/234), state/territory breach schemes, and supplier contracts.
- **Public sources only & honest labels:** Zero confidential or NDA material; *confirmed* facts are strictly separated from *claimed*, *proposed*, and *forecast* entries.
- **Calm, operational, vendor-neutral:** Built to be handed directly to a board, IT lead, web agency, or maintainer without alarmism.

---

## Contribute or Suggest a Change

You do **not** need to know Git to contribute:

- **Fill in a short form:** [Open a structured Issue](https://github.com/Pointhairedboss/au-cyber-ai-horizon/issues/new/choose) (propose an action, flag a law/deadline update, report an incident/AI-tool shift, or fix an error).
- **Discuss ideas or trade-offs:** Join [GitHub Discussions](https://github.com/Pointhairedboss/au-cyber-ai-horizon/discussions) (e.g., sharing how you adapted the board paper or debating a recommendation).
- **Edit directly via PR:** Read [CONTRIBUTING.md](./CONTRIBUTING.md) for the editorial bar, `register/` YAML schema, and two-command local check.

---

## Disclaimer, Security & License

- **Not legal advice:** This repository provides general operational and policy information only. Thresholds, exemptions, and reporting clocks vary by entity type, turnover, sector, and jurisdiction; confirm your organisation's specific obligations with qualified legal counsel.
- **Active incidents / vulnerabilities:** Do **not** post live breaches or unpatched vulnerabilities in public issues — see [SECURITY.md](./SECURITY.md).
- **License:** [Creative Commons Attribution 4.0 International (CC BY 4.0)](./LICENSE). Free to share, copy, and adapt (including for internal board packs and playbooks) with attribution. See [CHANGELOG.md](./CHANGELOG.md) for release history.
