# Changelog

All notable releases are tagged using calendar versioning (`vYYYY.MM`, with `vYYYY.MM.P` for structural/minor additions, corrections, or out-of-band urgent updates). Published tags are never moved.

- **Scheduled cadence:** Quarterly (March, June, September, December), aligned with Board/ARC cycles.
- **Out-of-band releases:** Strictly for major operational shifts (e.g., actively exploited critical engine-level CVE, statute commencing or altering a reporting clock, or major defensive-program change).

---

## [v2026.12.1] — 2026-12-17

Added a mirrored **AI Governance** track at the top level alongside **Cyber Defense**, sharing the unified rolling register and regulatory review *(see [horizon/delta.md](./horizon/delta.md) for the full register diff since `v2026.12`)*.

### Added — AI Governance Track (`ai-governance/`)
- [ai-governance/README.md](./ai-governance/README.md) — track router mirroring `cyber/`.
- [ai-governance/board-paper.md](./ai-governance/board-paper.md) — 1-page Board & ARC cover paper (accountable owner, 4-tier data rules, 14-day shadow-AI inventory, quarterly KPIs).
- [ai-governance/ai-adoption-plan.md](./ai-governance/ai-adoption-plan.md) — all-organisation adoption plan aligned to NAIC AI6 (*Guidance for AI Adoption*, Oct 2025), covering shadow AI, 4 data tiers, embedded SaaS procurement, cross-sector Australian accountability, and 6 Board KPIs.
- [ai-governance/ai-builder-plan.md](./ai-governance/ai-builder-plan.md) — technical plan for teams building LLM/RAG/fine-tuned/agentic systems (risk-tiering, copyright/no-TDM & OAIC developer hygiene, OWASP Top 10 for Agentic Applications 2026 `ASI01`–`ASI10`, 6-stage workflow, ASD containment & HITL, CI/CD, 2-hour quickstart).
- Added **17** new AI Governance register records (bringing the shared register to **48** total items: 31 in `cyber`, 30 in `ai-governance`, 13 shared across both).

### Changed — Dual-Track Layout & Tooling
- Moved the Cyber Defense documents into `cyber/` (`git mv`): [cyber/board-paper.md](./cyber/board-paper.md), [cyber/infrastructure-plan.md](./cyber/infrastructure-plan.md), and [cyber/code-security-plan.md](./cyber/code-security-plan.md), plus [cyber/README.md](./cyber/README.md).
- Kept [review-regulatory-outlook.md](./review-regulatory-outlook.md) and the unified [HORIZON.md](./HORIZON.md) shared at the root.
- Extended `register/` schema with a required `tracks` field (`[cyber]`, `[ai-governance]`, or both); updated [scripts/build_horizon.py](./scripts/build_horizon.py) to generate unified plus filtered `cyber/HORIZON.md` and `ai-governance/HORIZON.md` views (and preserve `horizon/delta.md` on shallow/template clones lacking prior tags).
- Extended [scripts/check_repo.py](./scripts/check_repo.py) to validate sequential citations across all 7 cited documents and set `fetch-depth: 0` in `.github/workflows/ci.yml`.
- Updated `README.md`, `CONTRIBUTING.md`, and `.github/ISSUE_TEMPLATE/` forms to select Cyber, AI Governance, or Both.

---

## [v2026.12] — 2026-12-17

Inaugural baseline snapshot (`as_of: 2026-12-17`) — Cyber Defense kit plus shared regulatory review *(prior to moving `board-paper.md`, `infrastructure-plan.md`, and `code-security-plan.md` under `cyber/` in `v2026.12.1`)*.

### Kit Structure & Register
- Published the four evergreen core documents (`board-paper.md`, `infrastructure-plan.md`, `code-security-plan.md`, and `review-regulatory-outlook.md`).
- Added the structured rolling-horizon register (`register/`, **31** initial records across `law`, `incidents`, `ai`, and `controls`) and generator (`scripts/build_horizon.py`) producing `HORIZON.md` and `horizon/*.md`.
- Enabled repository integrity checks (`scripts/check_repo.py`) and scheduled monthly `review_by` expiry reporting via SHA-pinned GitHub Actions.
- Published under [CC BY 4.0](./LICENSE).
