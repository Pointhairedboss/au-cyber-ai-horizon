# Methodology & Externalised Rules

← Back to [README](../README.md) · [ontology.yml](../ontology.yml) · [HORIZON.md](../HORIZON.md)

The goal of this folder is to keep **zero hidden logic in any single person's or AI assistant's head**. Every classification rule, decay curve, evidence standard, and forecasting step used to maintain this repository lives here as versioned, auditable documentation.

## 1. Why a *Flat* Ontology (and Not a Deep Taxonomy)

Ontologies **help** when they act as a small, flat controlled vocabulary — stopping one PR from writing `healthcare` while another writes `medical` or `health`. They **hurt** the moment you add deep inheritance hierarchies or hundreds of speculative tags nobody maintains.

Our rule in [ontology.yml](../ontology.yml):
- **Keep it flat.** One level of tags per axis (`jurisdictions`, `entity_types`, `turnover_bands`, `sectors`, `safety_flags`, `stack_tags`, `it_models`, `ai_surfaces`, `data_classes`, `supply_chain_roles`).
- **Earn every tag.** Add a tag only when at least one `register/` item or `overlays/` file actually predicates on it.
- **Composable predicates, not a branching tree.** Organisations are described by a flat `profile.yml`, and register items declare optional `when:` rules — complexity grows linearly (`O(N)`) instead of exponentially (`2^N`).

---

## 2. ADSR Lifecycle / Decay Profiles

Different cyber and AI facts rot at completely different speeds. An active CVSS 10.0 firewall CVE goes stale in weeks; an enacted statute holds for months; a baseline control holds for a year. Borrowing the **ADSR** envelope (Attack / Decay / Sustain / Release), every register item picks one named `decay_profile` from [ontology.yml](../ontology.yml) plus a `last_verified` date:

| Profile | Typical Use | `review_days` (Decay) | `stale_days` (Sustain end) | `expire_days` (Release) | Post-Target Grace |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `cve-flash` | Active CVE / zero-day | 14 | 30 | 90 | — |
| `threat-wave` | Active TTP / extortion / shadow-AI wave | 30 | 60 | 120 | — |
| `pending-law` | Unenacted bill, draft, consultation | 60 | 90 | 180 | — |
| `forecast` | Falsifiable prediction | 60 | 90 | 365 | 7d after `target_date` |
| `tool-program` | AI program, CLI/SDK, residency | 90 | 120 | 180 | — |
| `dated-milestone` | Enacted commencement / cut-off / filing | 90 | 120 | 365 | 14d after `target_date` |
| `enacted-guidance` | Published guidance, policy, standard | 180 | 270 | 365 | — |
| `evergreen-control` | Durable operational/board/code control | 180 | 270 | 540 | — |

### Freshness Calculation (Deterministic)

Given an evaluation date `d` (either `as_of` in `HORIZON.md`, or `today` in the scheduled review check):
- `effective_review_by = min(last_verified + review_days, explicit review_by)` *(and if `target_date` + `post_target_grace_days` exists, `min` with `target_date + post_target_grace_days` — provided `last_verified` is not already after `target_date`)*.
- `age = (d - last_verified).days`:
  - `age >= expire_days` → **`expired`** *(visibly flagged; do not trust without re-verification)*
  - `age >= stale_days` → **`stale`**
  - `d >= effective_review_by` → **`review-due`**
  - otherwise → **`fresh`**

Archived items (`retired`, `superseded`, `scored`) are never flagged as `review-due`. Current counts and evidence coverage are generated into [horizon/health.md](../horizon/health.md).

---

## 3. Evidence & URL Verification Rubric

We **never** fabricate deep URLs and **never** commit ephemeral search-engine redirect URLs (such as `vertexaisearch.cloud.google.com/grounding-api-redirect/...`). Every `sources[]` entry declares an explicit `url_status` and `verified_at`:

| `url_status` | Meaning |
| :--- | :--- |
| `verified` | Direct, canonical `https://` URL checked (HTTP 200 and matching content/title). |
| `domain-only` | Exact issuing body, title, Act number, date, and domain recorded (`url: null`), because a canonical deep URL has not yet been verified and pinned. |
| `unverified` | Direct URL supplied in a PR but not yet checked by `scripts/verify_urls.py`. |
| `paywalled` | Direct URL exists behind a paywall/login; confirm separately if needed. |
| `broken` | Previously working URL now returning 4xx/5xx or unreachable. |

See [horizon/health.md](../horizon/health.md) for the live ratio of `verified` vs. `domain-only` citations, and run `scripts/verify_urls.py` (or the weekly GitHub Action `.github/workflows/verify-urls.yml`) to check all live URLs.

---

## 4. Profile Predicate Semantics (`when:`) — Fail-Safe by Default

In `register/<domain>/<id>.yml` and `overlays/*.yml`, an optional `when:` block controls whether an item applies to a user's `profile.yml`:
- **Omitted `when:`** → applies to **all** organisations.
- **Keys in a dict are `AND`ed.** Every key must match.
- **List values are `OR`ed** (if the profile contains *any* of the listed tags, the clause matches).
- **`any_of: [...]` is `OR`ed** across sub-predicates (used for statutory carve-ins, e.g., the *Privacy Act* `> A$3M` threshold *or* health service provider *or* Commonwealth contractor).
- **Fail-safe rule (`unsure = include`):** If a profile sets a field to `unsure` (or `null`, or omits it, or includes `"unsure"` inside a list), **every clause referencing that field evaluates to `True`** and records `(matched via 'unsure' — confirm)` in the generated trace. False negatives (silently hiding a law that actually applies) are far riskier than false positives.
- **Mandatory exclusion audit:** `scripts/build_profile.py` always emits a **"Filtered Out — Confirm With Counsel"** table listing every excluded item and the exact clause that excluded it.

---

## Companion Protocols

- [bet-protocol.md](./bet-protocol.md) — How to construct, reality-check, and score falsifiable forecasts and adversarial pre-mortems.
- [refresh-runbook.md](./refresh-runbook.md) — Step-by-step quarterly / out-of-band refresh workflow plus a model-agnostic LLM research prompt template.
