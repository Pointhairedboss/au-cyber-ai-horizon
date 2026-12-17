# Falsifiable Forecast & Pre-Mortem Protocol

← Back to [Methodology](./README.md) · [README](../README.md)

This protocol is model-agnostic (usable by a human analyst or any LLM) and governs every `confidence: forecast` entry added to `register/` and every pre-release audit of the repository.

---

## 1. Core Principles

1. **Read-only while scouting:** Inspect the repository, its release notes, open issues, and public external sources *before* editing anything. Separate diagnosis from edits.
2. **Audit the verifier (`N + 1`) before the document (`N`):** Ask what the repo's own green gates (`build_horizon.py --check`, `check_repo.py`, `review-due.yml`, quarterly cadence) *assume away*. Internal consistency passes even when external reality has moved.
3. **One sharp bet per slot — no hedged menus:** Commit to one falsifiable claim with an exact cutoff date/timezone and an unambiguous binary falsification condition. Name at most one runner-up in a parenthetical line.
4. **Honest rough odds, never fake precision:** Express subjective odds as rough bands (e.g., `~2:1`, `~3:1`) alongside the explicit priors/base rates that produced them. Do not present judgmental weights as a fitted statistical model.
5. **Mandatory independent reality check with URL confirmation:** Never rely solely on the repo's own narrative or an LLM's memory. Query *public, non-sensitive* sources only, resolve redirects, and verify every new `https://` URL before marking `url_status: verified`. If a direct URL cannot be verified, leave `url: null` and `url_status: domain-only` — never guess a deep slug.
6. **Self-adversarial kill filter:** Actively try to disprove your own candidate bet before keeping it. Drop trivial truisms (e.g., 99% certainties or already-deferred open items), narrow overly broad claims, and list the strongest realistic path by which the bet loses.
7. **Safety boundary:** Never name specific unbreached organisations as predicted cyberattack targets. Keep cyber bets at the level of public advisories, statutes, registries, or sector-aggregate patterns.
8. **Score publicly afterward:** Within `post_target_grace_days` (7 days for `forecast` items), update `status: scored`, record the actual outcome and source URL, and move the item to the Archive — **especially when the bet loses**.

---

## 2. The 6-Step Checklist

1. **Scope & freshness:** Confirm the target track, cutoff date (e.g., `23:59 AEDT on YYYY-MM-DD`), and note any files touched recently or open issues/deferrals.
2. **Verifier audit (`N + 1`):** List 2–3 assumptions baked into the repo's checks, KPIs, or cadence.
3. **Independent reality check:** Run public web/registry lookups (`legislation.gov.au`, `cyber.gov.au`, `pmc.gov.au`, `oaic.gov.au`, `apra.gov.au`, `esafety.gov.au`, `ai.gov.au`, `owasp.org`, vendor advisories). Record what was checked, what it showed, and any boundary that could not be checked.
4. **Kill filter & ranking:** Score surviving candidates on:
   - *Non-cheapness / surprise* (would a practitioner care and not treat it as obvious?)
   - *Time-to-score* (resolvable cleanly by the next 1–4 quarterly editions)
   - *Action leverage* (changes what the repo actually tells a board, IT lead, or engineer to do)
   - *Green-gate risk* (hidden behind a currently passing check)
5. **Record in `register/`:** Put the full `forecast:` block right inside the YAML file (`odds`, `probability_pct`, `scoring_date`, `scoring_source`, `falsification`, `priors`) so the logic is permanently inspectable in Git.
6. **Score on expiry:** On `scoring_date + <= 7 days`, flip `status: scored`, document the verified outcome, and note what (if anything) changed in the guidance.

---

## 3. Portable Output Template (for PRs, Issues, or Discussions)

```markdown
### Pick & Level
- **Target:** <file / gate / assumption>
- **Level:** <e.g., L2 -> L3: headline date -> subordinate-rule gate>
- *(Runner-up passed on: <1 line>)*

### The Bet
- **Prediction & odds:** <exact outcome, threshold, cutoff date/timezone, rough odds>
- **How I lose:** <unambiguous binary falsification condition>

### Grounded Mechanisms & Verifier Blind Spot
- <file:line + concrete mechanism>

### Reality Check
- Checked: <sources + exact verified URLs>
- Found: <confirmed / refuted>
- Unchecked boundary: <e.g., unpublished Cabinet drafts>

### Guardrails
- Root generator: <1 sentence>
- Minimal changes (not yet applied): <bullets>
```
