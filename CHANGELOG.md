# Changelog

All notable releases are tagged using calendar versioning (`vYYYY.MM`, with `vYYYY.MM.P` for minor corrections or out-of-band urgent updates). Entries are grouped by reader impact rather than raw commits.

- **Scheduled cadence:** Quarterly (March, June, September, December), aligned with Board/ARC cycles.
- **Out-of-band releases:** Strictly for major operational shifts (e.g., actively exploited critical engine-level CVE, statute commencing or altering a reporting clock, or major defensive-program change).

---

## [v2026.12] — 2026-12-17

Inaugural baseline snapshot (`as_of: 2026-12-17`).

### Kit Structure & Register
- Published the four evergreen core documents: [board-paper.md](./board-paper.md), [infrastructure-plan.md](./infrastructure-plan.md), [code-security-plan.md](./code-security-plan.md), and [review-regulatory-outlook.md](./review-regulatory-outlook.md).
- Added the structured rolling-horizon register (`register/`, **31** initial records across `law`, `incidents`, `ai`, and `controls`) and generator ([scripts/build_horizon.py](./scripts/build_horizon.py)) producing [HORIZON.md](./HORIZON.md) and detailed `90` / `180` / `360`-day views under `horizon/`.
- Enabled repository integrity checks ([scripts/check_repo.py](./scripts/check_repo.py)) and scheduled monthly `review_by` expiry reporting via SHA-pinned GitHub Actions.

### Key Highlights in This Snapshot
- **Immediate triage (`≤ 14 days`):** PHP2Shell (`CVE-2026-109618` / `109619`), exposed test environments, ASP.NET/IIS & edge patching, helpdesk vishing / MFA reset lockdown, FIDO2 MFA, RMM blocking, offline backup restore test, and Board surge/isolation authority.
- **Law & policy milestones:** APPs 1.7–1.9 in force (10 Dec 2026), WA PRIS breach scheme (1 Jan 2027), eSafety handover (16 Jan 2027), Autumn Senate cut-off (24 Mar 2027), Scams Prevention Framework codes (31 Mar 2027), Federal Budget (11 May 2027), Winter sittings & SA AI Royal Commission (1 Jul 2027), SOCI CIRMP annual report (28 Sep 2027), and *Digital Duty of Care Act* Sch. 2 / EU AI Act Annex III (2 Dec 2027).
- **AI & code security:** OpenAI Daybreak & `@openai/codex-security`, Patch the Planet, Anthropic OSS Scanner, Google CodeMender / Fairwind Beacon, AU residency vs. overseas inference, and ASD/ACSC agentic sandboxing guidance.
- **Licensing:** Published under [CC BY 4.0](./LICENSE).
