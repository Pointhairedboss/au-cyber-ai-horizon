# Changelog

All notable releases are tagged using calendar versioning (`vYYYY.MM`, with `vYYYY.MM.P` for structural/minor additions, corrections, or out-of-band urgent updates). Published tags are never moved.

- **Scheduled cadence:** Quarterly (March, June, September, December), aligned with Board/ARC cycles.
- **Out-of-band releases:** Reserved for material shifts that change recommended controls, governance scope, or major active-exploitation waves *(monitor individual active CVEs continuously via `cyber.gov.au` / ASD alerts rather than waiting for quarterly tags)*.

---

## [v2026.12.3] — 2026-12-17

Externalised the repository's vocabulary, decay lifecycle, evidence-verification rubric, forecasting/refresh protocols, and profile-based tailoring engine so no logic stays hidden in chat history or local tooling.

### Added — Ontology, ADSR Decay & Health Reporting
- [ontology.yml](./ontology.yml) — single, intentionally flat controlled vocabulary (tracks, domains, statuses, 10 profile-predicate axes, URL statuses, overlay maturities) plus **8 ADSR-inspired decay profiles** (`cve-flash`, `threat-wave`, `pending-law`, `forecast`, `tool-program`, `dated-milestone`, `enacted-guidance`, `evergreen-control`).
- [horizon/health.md](./horizon/health.md) — auto-generated register health & evidence-coverage report showing freshness states (`fresh`, `review-due`, `stale`, `expired`), decay-profile counts, upcoming reviews, and the transparent count of `verified` direct URLs vs. `domain-only` entries.
- [methodology/](./methodology/README.md) — model-agnostic documentation of the flat ontology, ADSR formula, URL rubric, fail-safe `when:` semantics, [bet-protocol.md](./methodology/bet-protocol.md), and [refresh-runbook.md](./methodology/refresh-runbook.md) (with copy-paste research prompt).

### Added — Tailored Profile Engine, Overlays & Live URL Verifier
- [profile.example.yml](./profile.example.yml) & [scripts/build_profile.py](./scripts/build_profile.py) — builds a tailored scoping plan (`out/PLAN.md`, gitignored along with `profile.yml`) with per-item *"why included"* traces, a mandatory *"Filtered Out — Confirm With Counsel"* appendix, and `unsure = include` fail-safe matching.
- [overlays/](./overlays/README.md) — opt-in composable sector overlays with maturity tiers (`experimental | community | verified`), starting with two `experimental` examples: [sector-apra-finance.yml](./overlays/sector-apra-finance.yml) and [sector-dangerous-goods-ot.yml](./overlays/sector-dangerous-goods-ot.yml).
- [scripts/verify_urls.py](./scripts/verify_urls.py) & `.github/workflows/verify-urls.yml` — weekly (and on-demand) HTTP(S) link verifier running on GitHub Actions to detect broken links and forbid search-redirect hosts.

### Changed — Register & Validation
- Migrated all **49** register records to include `decay_profile`, `last_verified`, explicit `sources[].url_status` & `verified_at`, optional `when:` predicates (25 scoped, 24 universal), and a structured `forecast:` block on `frontier-ai-forecast-2027.yml` (odds, priors, falsification, scoring source).
- Updated [scripts/build_horizon.py](./scripts/build_horizon.py), [scripts/check_repo.py](./scripts/check_repo.py), `.github/workflows/ci.yml` (adds `build_profile.py --check-only` smoke test), and `.github/workflows/review-due.yml` (reports ADSR freshness states).

---

## [v2026.12.2] — 2026-12-17

Targeted accuracy and cadence updates surfaced by a post-release reality check *(see [horizon/delta.md](./horizon/delta.md) for the register diff since `v2026.12.1`)*.

### Cyber Defense (`cyber/`)
- Added `register/incidents/cisco-asa-ftd-rce.yml` covering **CVE-2026-131524** (CVSS 10.0, actively exploited unauthenticated root RCE on Cisco Secure Firewall ASA/FTD VPN web server; ACSC Critical alert 17 Dec 2026), bringing the register to **49** unique items.
- Enriched `register/incidents/aspnet-iis-edge-targeting.yml` with the named December 2026 ACSC Critical CVEs: **CVE-2026-142748** ("NemesIIS", .NET/ASP.NET, 10 Dec) and **CVE-2026-145705** ("IIS2Bleed") / **CVE-2026-105519** (IIS/`HTTP.sys`, 11 Dec).
- Added a pointer in [cyber/infrastructure-plan.md](./cyber/infrastructure-plan.md) and `register/controls/least-privilege-and-segmentation.yml` to ASD's **Essentials series** *(released October 2026: Enterprise IT, OT, and Cloud, coexisting with the Essential Eight during transition)*.
- Updated [cyber/board-paper.md](./cyber/board-paper.md) Priority 2 and source notes accordingly.

### AI Governance (`ai-governance/`)
- Clarified in [ai-governance/ai-adoption-plan.md](./ai-governance/ai-adoption-plan.md), [ai-governance/board-paper.md](./ai-governance/board-paper.md), and `register/law/digital-duty-of-care-sch2.yml` that the *Digital Duty of Care Act 2026* contains **no automatic small-business exemption** (the statutory test is *low-risk*, and the Minister must seek and consider eSafety Commissioner advice before making rules).
- Pulled `digital-duty-of-care-sch2.yml`'s `review_by` forward from `2027-06-15` to `2027-03-25`.

### Cadence
- Shifted `next_scheduled_review` in [register/meta.yml](./register/meta.yml) from `2027-03-17` to **`2027-03-25`** so `v2027.03` captures the `22–24 March 2027` Autumn parliamentary sitting week and `24 March` Senate two-thirds cut-off instead of landing 7 days beforehand.
- Clarified above that individual active CVEs should be tracked continuously via `cyber.gov.au` rather than relying on quarterly snapshot tags.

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
