# Quarterly & Out-of-Band Refresh Runbook

← Back to [Methodology](./README.md) · [CONTRIBUTING.md](../CONTRIBUTING.md)

Use this runbook to refresh the repository for a new `vYYYY.MM` release (or an out-of-band `vYYYY.MM.P` patch) without relying on any specific chat session or proprietary tool.

---

## 1. Before You Research

1. Check the latest [horizon/health.md](../horizon/health.md) or run:
   ```bash
   python scripts/build_horizon.py --check-expiry
   ```
2. Review any open `review-due`, `2027-checkpoint`, or `triage` GitHub Issues and recent Discussions.
3. Run (or inspect the latest GitHub Actions run of) `python scripts/verify_urls.py` to spot any `broken` or redirected links.

---

## 2. Portable Research Prompt (Model-Agnostic)

Paste the prompt below into any web-enabled AI research tool (or run the same checklist manually):

```text
You are auditing the public Australian repository `au-cyber-ai-horizon` on [TODAY'S DATE].
Use ONLY publicly verifiable sources. Do NOT include confidential briefings, NDA content,
or unconfirmed claims without labelling them `claimed` or `proposed`.

STRICT URL RULE:
- For EVERY new or updated source, resolve redirects and confirm the canonical direct
  `https://` URL returns HTTP 200 and matches the cited title/date.
- NEVER output search-redirect URLs (e.g. `vertexaisearch.cloud.google.com/...`).
- NEVER guess a deep URL slug. If you cannot verify a direct URL, set `url: null` and
  `url_status: domain-only` and state why.

Tasks:
1. Check `cyber.gov.au` Critical alerts since [PREVIOUS `as_of` DATE] for actively
   exploited unauthenticated RCE / auth-bypass flaws on ubiquitous runtimes or edge
   appliances, plus any updates to ASD's Essential Eight / Essentials series or agentic
   AI guidance.
2. Check Australian legislative/regulatory updates since [PREVIOUS `as_of` DATE]:
   - Federal Register of Legislation (`legislation.gov.au`) & PM&C sitting calendar
   - *Online Safety Amendment (Digital Duty of Care) Act 2026* exemption rules / eSafety
   - *Privacy Act 1988* (APPs 1.7–1.9 enforcement & Tranche 2 bill status)
   - *Cyber Security Act 2024* (Pt 3/4, CIRB reviews) & *SOCI Act 2018*
   - Announced frontier-AI developer legislation / AISI / Office of AI / NAIC AI6 / DTA
   - *Copyright Act 1968* (CAIRG) & state/territory breach schemes (NSW, QLD, WA, etc.)
   - APRA CPS 230/234/CRS 230.0 & EU AI Act Reg. (EU) 2026/1744 (if relevant)
3. Check the following `review-due` / `stale` register IDs and report whether each should
   be `renewed` (bump `last_verified`), `updated`, `retired`, `superseded`, or `scored`:
   [PASTE IDS FROM `build_horizon.py --check-expiry`]
4. Check frontier defensive AI programs (`OpenAI Daybreak`, `@openai/codex-security`,
   `Patch the Planet`, `Anthropic OSS Scanner`, `Google CodeMender / Fairwind Beacon`)
   and Australian in-country inference status for material changes.
5. Return ONLY changes that alter what an organisation starting tomorrow should read,
   ask its board, or do in the next 90, 180, or 360 days — strictly cross-sector,
   internal-IT primary (MSP optional), calm and vendor-neutral.
```

---

## 3. Apply, Verify & Release

1. Create a feature branch (`git checkout -b release/vYYYY-MM`).
2. Edit affected `register/<domain>/<id>.yml` files (bump `last_verified`, update `review_by` if stricter than the ADSR profile default, set `url_status: verified` only for checked URLs, retire/score past items).
3. Update `register/meta.yml` (`version`, `as_of`, `previous_version`, `next_scheduled_review`), `CHANGELOG.md`, and `Snapshot:` lines on any revised core Markdown documents.
4. Run locally:
   ```bash
   python scripts/build_horizon.py --since <previous_version>
   python scripts/check_repo.py
   python scripts/build_profile.py profile.example.yml --out out/
   python scripts/verify_urls.py
   ```
5. Open a PR targeting `main`, verify **Repo Checks** passes, merge, and cut an **immutable** annotated tag and GitHub Release (`vYYYY.MM`). Never move a published tag.
