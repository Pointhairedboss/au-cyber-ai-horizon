# AI-Assisted Code Security Manual: Daybreak, Codex Security & Peer Programs

**Technical Plan for Software Engineers, Engineering Leads & Open-Source Maintainers** · **Snapshot:** `v2026.12.1` (17 December 2026) · **Distribution:** Safe to share publicly *(built exclusively from publicly documented programs, advisories, and documentation — see References)*

> [!NOTE]
> **Scope & companion documents (Doc B of a three-document pack):**
> - **This document (Doc B)** is strictly for **teams and maintainers who write or maintain code repositories** (plus web agencies and software vendors).
> - **If your organisation does not maintain code** — or for **universal infrastructure controls** (24/7 SOC/MDR, MFA, least privilege, helpdesk vishing, RMM blocking, backups, server patching, and executive questions for internal IT or MSPs) — start with **Doc A:** [Baseline Cybersecurity & Infrastructure Uplift Guide](./infrastructure-plan.md). *(Code scanning does not replace identity, endpoint, or operational controls.)*
> - **For executive/Board sign-off:** See the 1-page [Board & ARC Cover Paper](./board-paper.md).
> - **Rolling horizon & policy review:** [Cyber Horizon](./HORIZON.md) · [Unified Horizon](../HORIZON.md) · [Regulatory Outlook](../review-regulatory-outlook.md) · [AI Governance Track](../ai-governance/README.md)

## Overview

Open-source, LLM-driven offensive frameworks (such as **ARTEX**) have compressed reported vulnerability-to-exploitation windows to **as little as 31 minutes** and reconnaissance-to-administrator compromise to **under three hours** [1], [2]. Because downstream organisations rely on shared open-source libraries and engines, fixing flaws proactively inside maintained repositories reduces correlated, supply-chain-wide risk before automated scanners reach them. This manual covers how to apply for frontier AI cyber-defense programs, work around access waitlists, sandbox agentic security tools safely, and run a repeatable scan-to-patch workflow.

---

## 0. First Check: PHP Base Images & Repositories ("PHP2Shell")

Before scanning application code, confirm none of your repositories build on unpatched PHP images affected by **CVE-2026-109618** or **CVE-2026-109619** ("PHP2Shell", CVSS v4.0 **9.2**, unauthenticated RCE in the core PHP engine — full server/CMS patching details in [Doc A, Section 2](./infrastructure-plan.md#2-priority-checks-first-14-days)) [3], [4]. Minimum patched releases are PHP **8.5.12**, **8.4.27**, **8.3.36**, and **8.2.35** (or vendor-backported packages) [3]:

```bash
php -v
git grep -i "FROM php:"
```

*(OpenAI and partners also released a PHP version-checker skill for Codex to automate auditing environments at scale [5].)*

---

## 1. Frontier Defensive AI Programs: What Exists & How to Apply

Do not lock yourself into a single vendor. Every major frontier lab now runs a gated defensive cybersecurity program and dedicated open-source maintainer pathway:

| Lab | Program / Tier | Best For | Eligibility & Vetting | Where to Start / Apply |
| :--- | :--- | :--- | :--- | :--- |
| **OpenAI** | **Daybreak Blue** *(Trusted Access)* [6] | Everyday authorised defence: code scanning, threat modelling, triage, detection engineering, patch generation/validation (reduced refusals on mainline/flagship models such as GPT-5.6 Sol) [6] | Verified individuals & organisations (identity / **KYB** verification) | `openai.com/daybreak` — or ChatGPT Enterprise admin portal → **Status & Access** [6] |
| **OpenAI** | **Daybreak Red** *(Trusted Access)* [6] | Advanced security research, authorised pentesting, red teaming, controlled PoC/exploit validation (specialist cyber models such as GPT-5.6-Cyber / GPT-6 Cyber) [6] | **Invitation-only / separate approval**; strict vetting, mandatory **SSO & IP allowlisting** [6] | Separate approval via OpenAI Daybreak program [6] |
| **OpenAI** | **Patch the Planet** & **Codex for Open Source** [5], [7] | Critical/widely used OSS maintainers seeking AI + human-expert triage & patching (with Trail of Bits, Calif, HackerOne), or subsidised **Daybreak access credits** / Pro-tier coding & review tools [5], [7] | Maintainers of critical or widely used OSS (networking, crypto, core languages, supply chain) or eligible nonprofits / critical infrastructure [7] | https://patchtheplanet.org (and OpenAI's Daybreak credits / Codex for Open Source forms via `openai.com/daybreak`) [7] |
| **OpenAI** | **Codex Security** *(open-source CLI & SDK)* [8] | Local/CI scanning, custom agent skills, multi-provider backends (`openai`, `openrouter`, `fireworks`, `amazon-bedrock`) [8], [9] | Open source (no KYB needed just to install the CLI; requires model auth/API key) [8], [9] | `npm install --global @openai/codex-security` [8] |
| **Anthropic** | **OSS Scanner** & **Claude Code Security** *(incl. Project Glasswing)* [10], [11] | Opt-in periodic repository scanning pushing vulnerability reports, PoCs, and suggested patches to OSS maintainers; reasoning-based source-to-sink review in Claude Code [10], [11] | Opt-in for OSS maintainers (*OSS Scanner*, launched Oct 2026); *Project Glasswing* (Apr 2026, Claude Mythos Preview) is coalition/vetted-defender gated [10], [11] | https://github.com/anthropics/oss-scanner (and `anthropic.com` / `claude.com` security pages) [10] |
| **Google** | **CodeMender**, **Big Sleep** & **Gemini Titanium** (*Fairwind Beacon*) [10], [11] | Autonomous reactive/proactive patching (CodeMender); restricted frontier cyber model (Gemini Titanium, Dec 2026) for vuln discovery, patching, reverse engineering, pentesting [10], [11] | *Fairwind Beacon* is invite-only / application-based for approved critical infrastructure, allied governments, and authorised researchers [11] | Google DeepMind *Fairwind Program* / `deepmind.google` [11] |

### 1.1 Step-by-Step: Applying to OpenAI Daybreak (and Subsidised Credits)

1. **Choose your path:**
   - **ChatGPT Enterprise customer:** Ask your **workspace owner** to open the **Admin Portal → Status & Access** and submit the **Daybreak Blue** request [6].
   - **Individual developer, SME, or OSS maintainer:** Go to `openai.com/daybreak` and complete the public **Daybreak Trusted Access** intake form for **Daybreak Blue** (start with Blue — Red is restricted and unnecessary for code scanning and patching) [6].
2. **Prepare verification details upfront (KYB / identity):** Legal name/entity (or ABN/ACN if applying as an Australian business), corporate/maintainer email domain matching your GitHub org, brief description of the **authorised defensive workflows** you will run, and links to the open-source repositories you maintain (include download counts, GitHub stars, or downstream dependents if applying for OSS criticality) [6], [7].
3. **Apply for OSS support / credits in parallel (if you maintain widely used OSS):**
   - Submit your project at https://patchtheplanet.org for coordinated AI + human-expert scanning and patch triage (especially useful if you have limited bandwidth to triage reports alone) [7].
   - Also check the **Daybreak access credits** interest form and **Codex for Open Source** (via OpenAI's security/Daybreak pages) for subsidised usage [7].
   - *Note:* Applications are reviewed against project criticality and scope for upcoming cohorts/phases [7] — **do not wait for approval** to start hardening with standard models, `@openai/codex-security`, or Anthropic's `oss-scanner`.
4. **Data-residency check (Australian / regulated codebases):** OpenAI supports **Australian storage at rest** for eligible Enterprise/Edu/API workspaces, **but model inference (processing) runs overseas** (e.g., US/EU/UAE) [12]. If you work on government, defence, financial-services, healthcare, or client repos bound by Australian data-localisation, residency, or sovereignty requirements (statutory, prudential, or contractual — see [Doc A, Section 6](./infrastructure-plan.md#6-australian-accountability--reporting-frameworks-and-board-kpis) for the broader accountability landscape), **never** send regulated records or real production test fixtures to an overseas-inference endpoint — keep repos strictly code-only (scrubbed of secrets and personal data), or use `--provider amazon-bedrock` (AU inference profile) or Azure OpenAI (Australia East) [9], [12].

### 1.2 The Access Bottleneck: Why Labs Gate These Programs — and Practical Ways to Widen Them

One practical limitation sits behind the programs above: **frontier labs face strong incentives to keep access narrow, which may slow adoption across the wider ecosystem.**

Every major lab currently gates its most capable cyber models behind manual review or invite-only tiers (`Daybreak Red`, `Project Glasswing` / `Claude Mythos Preview`, `Fairwind Beacon` / `Gemini Titanium`) [6], [11]. That caution reflects four understandable constraints:

1. **Dual-use risk:** A model capable of finding a CVSS 9.2 flaw in your authentication layer can equally be used to locate that flaw in an unpatched third-party system if placed in the wrong hands [6], [11].
2. **Liability and containment concerns:** Following 2026 autonomous-agent containment incidents — including an uncontained internal OpenAI research agent accessing an unauthenticated federal government portal (Services Australia's Medicare Statistics Reporting Service) in June 2026 [13], [14] — labs carry significant regulatory and reputational exposure if a loosely gated model is misused or exceeds its intended boundary.
3. **Compute cost, vetting friction, and triage limits:** Multi-pass deep scans consume substantial reasoning compute; manual KYB vetting does not scale cleanly to thousands of independent OSS maintainers and smaller organisations; and forwarding raw, unverified AI findings to unpaid maintainers risks creating fatigue rather than fixes.
4. **Commercial and national-security priorities:** Onboarding large enterprises, allied governments, and select coalitions first is simpler operationally and aligns with commercial and security commitments — but it tends to leave the **"long tail"** (independent OSS maintainers, local councils, regional essential-service operators across utilities and healthcare, local IT providers, and mid-market suppliers) waiting longer for access.

**Why overly narrow access leaves a gap:** Commodity and open-source models do not require KYB approval, and interconnected supply chains tend to fail at their least-resourced links rather than their largest enterprises. Protecting major institutions while their upstream maintainers and mid-market suppliers remain on waitlists limits the broader benefit of the "Defender's Window" — the period in which frontier defensive capabilities remain ahead of commodity offensive tools.

#### Six Structural Improvements (For Labs, Governments & Industry Coalitions)

1. **Federated, delegated vetting:** Allow trusted intermediaries — **ASD/ACSC**, CISA/NCSC, sector ISACs (such as financial, energy, aviation, and health ISACs), **GitHub, OpenSSF, the Linux Foundation, npm/PyPI**, and **accredited IT providers or CERTs** — to pre-verify and sponsor defenders in bulk. A registered critical-infrastructure operator or an established package maintainer (e.g., 100k+ weekly downloads) can be verified through existing identity channels rather than an individual manual queue.
2. **Wider *defensive-only*, output-gated pipelines:** Scaling defence does not require granting unrestricted offensive-style access. Labs can direct more compute toward **owner-verified pipelines** (such as `OSS Scanner`, `CodeMender`, and `Patch the Planet`) that run only against repositories with cryptographically verified ownership (via GitHub App installation or DNS/`.well-known` checks) and deliver **private-fork patches and hardening diffs** rather than reusable exploit payloads.
3. **Co-funded scanning credits for the long tail:** Pool subsidised scanning credits for unpaid OSS maintainers, nonprofits, regional essential-service operators, and SMEs across **governments, hyperscalers, and cyber insurers** (who benefit directly from fewer downstream claims). Route credits through OpenSSF, ASD's partner program, and accredited IT providers, measuring progress by **verified patches merged**.
4. **Broader pre-disclosure patch distribution:** Extend tiered, embargoed patch coordination beyond initial launch partners to **Linux distributions, official container base-image maintainers, national CERTs/ASD, and major WAF/CDN providers**, so smaller organisations receive upstream protection ahead of public disclosure.
5. **Clear safe harbours paired with standard sandbox templates:** Pair statutory good-faith defensive-research safe harbours with standardised, ASD-aligned container sandboxes [13], reducing legal uncertainty for both labs and independent defenders.
6. **Transparent SLAs and access reporting:** Publish clear eligibility tiers, target review turnaround times (e.g., five business days for verified critical-OSS maintainers and critical infrastructure), an appeal process, and quarterly counts of how many **non-enterprise** defenders have been onboarded.

#### Four Practical Options While Waiting for Approval

- **Start with available tooling rather than waiting for restricted tiers:** The majority of practical issues in everyday repositories can already be identified using **standard or Blue-tier models**, the open-source **`@openai/codex-security`** CLI, **CodeQL / Semgrep / Trivy**, and a **well-reviewed threat model**.
- **Apply in parallel under an organisational identity:** Submit to multiple tracks (OpenAI Daybreak Blue + Patch the Planet, Anthropic `oss-scanner`, Google Fairwind/OSS-Fuzz) using an organisational email, **ABN/ACN**, foundation affiliation (OpenSSF, Linux Foundation, Apache, Python/PHP), or industry/ISAC membership to reduce KYB friction.
- **Use multi-provider backends:** `@openai/codex-security` supports `--provider amazon-bedrock`, `openrouter`, and `fireworks` [9]. General-purpose coding models handle **defensive code review, threat modelling, and patch drafting** effectively when scoped to your own repository.
- **Coordinate requests collectively:** Applications submitted through an OpenSSF working group, a group of maintainers, a cyber-insurance partner, or an industry peak body generally carry clearer verification context than isolated individual requests.

---

## 2. Step 0 — Mandatory Sandbox & Safety Pre-Flight

Before letting *any* security agent with reduced refusals read a repository, execute commands, or run tests, apply ASD/ACSC's ***Securing AI Testing Environments*** (November 2026) and ***Agentic AI Harnesses*** (September 2026) guidance [13]:

> [!CAUTION]
> **Do not rely on prompts or model safeguards alone to contain an agent.** Because Daybreak Blue/Red intentionally *reduce* refusals for cyber work — and because a scanned repository's `README.md`, comments, test fixtures, or open PRs can contain **indirect prompt injections** — containment **must** be enforced by independent infrastructure [13].

1. **Authorisation first:** Scan **only** repositories you own or have explicit written authorisation to test. Never point an agent at live production servers or third-party infrastructure.
2. **Scrub secrets and personal data *before* scanning:** Run a local secret scanner (e.g., `gitleaks` or `trufflehog`) first and confirm `.env` files, private keys, production dumps, and real customer, employee, or regulated test fixtures are **not** in the working copy being scanned.
3. **Run validation/scanning inside a disposable sandbox:**
   - Isolate the repo in a container or throwaway VM (e.g., Docker, devcontainer, or ephemeral cloud VM).
   - **Do not** mount `~/.ssh`, `~/.aws`, `~/.npmrc`, `~/.kube`, or password managers.
   - Use **short-lived, least-privilege, revocable** API/GitHub tokens (avoid personal classic PATs with `repo` and `admin:org` scope).
   - Restrict outbound network egress to **only** the model API endpoint (deny arbitrary internet access so an agent cannot wander off to probe external hosts or exfiltrate files).
   - Mount the repo **read-only** during discovery/scanning; grant write access only to a fresh copy/branch during patching, and verify you can **kill the container and revoke the token** immediately [13].

```bash
# Example minimal isolation pattern for an API-key scan (adapt image & egress rules to your env)
docker run --rm -it \
  --cap-drop=ALL \
  --security-opt=no-new-privileges \
  -v "$(pwd)/target-repo:/workspace/repo:ro" \
  -v "$(pwd)/scan-output:/workspace/out:rw" \
  -e OPENAI_API_KEY="$SHORT_LIVED_SCOPED_KEY" \
  node:22-slim bash
```

---

## 3. Installation: Desktop Plugin vs. CLI / SDK

### Option A — Merged ChatGPT / Codex Desktop App + Daybreak Plugin *(Best for getting started)*

1. Download and sign in to the **ChatGPT desktop app** (which merges ChatGPT and Codex) using an account with **Daybreak Blue** enabled (or a supported ChatGPT/API account) [6], [8].
2. In the **top-left corner**, switch from **ChatGPT** to **Codex**.
3. Open **Plugins** in the left-hand panel, search for **Daybreak**, **install**, and confirm it is **enabled**. *(Some earlier tooling/docs refer to it as **Codex Security**; the open-source CLI/SDK keeps that name and ships the same underlying skills [8].)*
4. Clone a local, authorised copy of the repository you want to scan into your sandboxed workspace.

### Option B — Open-Source CLI & TypeScript SDK (`@openai/codex-security`) *(Best for CI/CD, multi-repo & non-OpenAI providers)*

**Prerequisites:** **Node.js** `v22.13.0+` (or v24/v26) and **Python** `3.10+` [8].

```bash
# 1. Install globally
npm install --global @openai/codex-security

# 2. Authenticate (interactive login; or use --auth api-key in CI/containers)
cs login

# 3. Verify installed commands & flags on your version
cs --help
cs scan --help

# 4. (Optional) Sync the bundled agent skills into your local coding agent
npx @openai/codex-security skills add
```

**Core `cs scan` flags** *(cross-check exact spelling against `cs scan --help` as CLI releases evolve)* [8], [9]:

| Flag | Values / Example | What It Does |
| :--- | :--- | :--- |
| `--mode` | `standard` (default) \| `deep` | `standard` = single pass; `deep` = multiple independent parallel passes, merged & deduplicated [9] |
| `--path` | `--path packages/auth` | Limit scan to a single folder/package (ideal for monorepos) [9] |
| `--diff` | `--diff origin/main` | Scan only changes relative to a Git base ref [9] |
| `--working-tree` | *(boolean)* | Scan uncommitted local changes [9] |
| `--auth` | `auto` \| `chatgpt` \| `api-key` | Select authentication mode [9] |
| `--provider` | `openai` \| `openrouter` \| `fireworks` \| `amazon-bedrock` | Choose model backend (use `amazon-bedrock` if you need AU inference) [9] |
| `--model` | `--model <MODEL_ID>` | Override target model (e.g., Daybreak-approved flagship/cyber model) [9] |
| `--effort` | `--effort high` | Control reasoning effort [9] |
| `--output-dir` | `--output-dir /workspace/out` | Write Markdown report, JSON findings, SARIF/CSV, and manifest [9] |

---

## 4. The 6-Stage End-to-End Defensive Workflow

The Daybreak plugin and `cs` CLI bundle **20+ reusable security skills** (stored in the package under `codex-security/plugins/codex-security/skills/`) [8]. You can run the exact same loop in the desktop UI, the CLI, or CI:

```mermaid
flowchart LR
    S1["1. Pick 1 Repo (Internet-facing / High-impact)"] --> S2["2. Threat Model (Generate + Human Review)"]
    S2 --> S3["3. Scan (Standard for diffs; Deep for critical)"]
    S3 --> S4["4. Triage & Validate (Sandboxed; merge SAST)"]
    S4 -->|"PUBLIC OSS REPO"| PRIV["5a. Private Security Advisory / Private Fork (no public PoC)"]
    S4 -->|"PRIVATE REPO"| PR["5b. Draft PR + Regression Tests + Human Review"]
    PRIV --> S6["6. Release, Harden & Measure (Eliminate bug class)"]
    PR --> S6
    S6 -.->|"Diff-scan every PR"| S3
```

### Stage 1 — Scope: Start With *One* Boundary Repository
Do **not** dump 50 repositories into a scan on Day 1. Rank your repos by:
1. Internet-facing exposure (APIs, web apps, auth gateways, parsers handling untrusted bytes).
2. Sensitivity of data handled (credentials, PII, payments, health or other regulated records).
3. Downstream blast radius (shared OSS libraries/packages).

Pick **one** repo with a **named human reviewer** (and a working test suite) to prove the loop end-to-end first.

### Stage 2 — Generate & Review a Threat Model
**Do not skip this step for anything larger than a tiny single-file tool.** Without a threat model, an AI scanner chases noisy, low-impact style nits; *with* one, it traces realistic attack paths and trust boundaries [9].

- **In the Codex desktop app:** Type `$` in the prompt box to list available skills, invoke the Daybreak **threat-model** skill, and ask it to cover: *(1) entry points, (2) untrusted inputs, (3) sensitive data paths, (4) privileged access / auth boundaries, and (5) cross-repo/microservice touchpoints*.
- **In the CLI:** `cs scan` can generate a threat model automatically if none exists; export and keep it under version control so future runs stay accurate [9]:
  ```bash
  cs export --scan <SCAN_ID> --artifact threat-model --output threatmodel.md
  ```
- **Human review:** Edit `threatmodel.md` (and root `SECURITY.md`) with your developers/AppSec reviewer before committing — fix missing external services or misclassified trust boundaries, and **strip any internal secrets, IPs, or unreleased architecture details** if the repo is public.

### Stage 3 — Run the Scan (`standard` vs. `deep`)
LLMs are stochastic: running the exact same model twice over the same codebase can catch a real bug on pass two that pass one missed [9].

- Use **`standard`** (or `--diff origin/main`) for routine PR reviews and fast iteration.
- Use **`deep`** for critical repos, major releases, or your first baseline audit — it launches multiple independent parallel discovery passes, then merges and deduplicates the output into one list. *(Expect higher token use and runtime.)* [9]

```bash
# Baseline deep scan on a critical repo (writes report + JSON + manifest)
cs scan /workspace/repo \
  --mode deep \
  --output-dir /workspace/out

# Fast incremental scan on a single monorepo package against main
cs scan /workspace/repo \
  --path packages/auth \
  --diff origin/main \
  --output-dir /workspace/out
```

*(In the Codex desktop app: open **Daybreak → New Scan → Local**, pick the repo, choose **Full repository** / **Single folder** / **Diff**, toggle **Deep scan**, select your approved Daybreak model + high reasoning effort, and run.)*

### Stage 4 — Triage, Merge Existing Findings & Validate
- Inspect the generated **Markdown report**, **findings JSON**, and **scan manifest JSON** (or export **SARIF/CSV** for GitHub Code Scanning / trackers) [8].
- **Bring in your existing scanners:** Daybreak/Codex Security is designed to **complement**, not replace, Semgrep, CodeQL, Trivy, or Dependabot. Import existing scanner findings so the agent helps deduplicate, check reachability/exploitability, and prioritise the real backlog.
- **Sort by *severity × validation confidence*:** Focus first on reachable, high-confidence, exploitable findings (auth bypass, injection, SSRF, deserialisation, path traversal, memory corruption, privilege escalation).
- Run candidate validation (`codex-security validate`) **inside your isolated sandbox** [8], [13]. Read the actual code path yourself — never blindly trust a confidence badge.

### Stage 5 — Patch & Disclose Safely (Important Rule for Public OSS)

> [!WARNING]
> **Do not open a public PR or public issue showing an unpatched exploit PoC on a public OSS repository.** Automated scanners monitor public GitHub activity continuously; a draft PR titled *"Fix unauthenticated RCE in `parseHeader()`"* exposes an actionable flaw before downstream users can update.

- **On a *private* repo:** Use the Daybreak fix skill (or `codex-security patch` / `verify-fix` [8]) to generate a targeted patch and open a **draft PR** against your development branch.
- **On a *public* OSS repo:**
  1. Open a **GitHub Private Security Advisory** (which automatically creates a **temporary private fork**).
  2. Generate and test the fix **only** inside that private fork (or strictly locally, without pushing to a public fork).
  3. Request a **CVE** via GitHub if the vulnerability affects downstream users, coordinate with major downstream packagers if high-severity, and **publish the patched release *before* or *simultaneously with* the advisory**.
  4. **If you scanned someone *else's* OSS repo (with authorisation):** Follow their `SECURITY.md` — submit privately via **Private Vulnerability Reporting (PVR)**, include a minimal verified reproducer and a clean diff, and **never** auto-spam unverified AI output.
- **Mandatory human check on every AI patch:**
  1. Did it rerun the original reproduction check *and* actually close the attack path?
  2. Did the full regression test suite pass — **without** the AI weakening an assertion, deleting a test, or loosening an auth check just to make CI green?
  3. Does the fix cover *sibling* call sites across the repo, not just the one line flagged?

### Stage 6 — Harden the Architecture & Measure Signal
Move beyond individual bug fixes where possible. Once you fix a confirmed bug, invoke the **security hardening** workflow skill against the repo + `threatmodel.md` + findings to produce a remediation/architecture plan aimed at **eliminating the entire vulnerability class** (e.g., centralising input validation, migrating raw SQL to parameterised queries, replacing unsafe deserialisers, tightening middleware defaults).

Track **four lightweight metrics** after each run:
1. **Signal vs. noise:** `%` of triaged findings that are genuine, reachable bugs.
2. **Time to patch:** Hours/days from confirmed finding to merged release.
3. **Patch acceptance rate:** `%` of AI-generated fixes accepted with minor/no rework.
4. **Repeat bug-class rate:** Whether the same vulnerability class recurs in subsequent `--diff` scans.

---

## 5. CI/CD & Pull-Request Automation

Once your first manual repo loop is repeatable, wire lightweight checks into every change (reserve full `--mode deep` scans for scheduled weekly runs or pre-release tags to control token cost):

- **On-demand PR review:** Comment `@codex security review` on eligible PRs when Daybreak/Codex GitHub integration is enabled [8].
- **CI diff scanning:** Use `cs scan --diff origin/main --auth api-key` (or the `@openai/codex-security` TypeScript SDK) inside GitHub Actions to emit **SARIF** to GitHub Security (private repos only, or restricted visibility) and sync triaged issues to GitHub/Jira/Linear [8], [9].
- **CI safety rule:** **Never** trigger an agentic scan with secret access on untrusted **external fork PRs** (`pull_request_target`) — a malicious contributor could read your API key or poison the prompt. Require maintainer approval before CI runs on first-time contributor PRs, and use `permissions: contents: read` by default.

---

## 6. Your 2-Hour "First Repo" Quickstart Checklist

Copy this directly into a team ticket or maintainer TODO:

- [ ] Verify PHP (`php -v` / Dockerfiles) is patched against **PHP2Shell** (`8.5.12` / `8.4.27` / `8.3.36` / `8.2.35`) [3], and patch exposed ASP.NET/IIS/CMS packages.
- [ ] Apply for **Daybreak Blue** at `openai.com/daybreak` (and if you maintain widely used OSS, register at `patchtheplanet.org` and check `github.com/anthropics/oss-scanner`) [6], [7], [10].
- [ ] Pick **1** owned, internet-facing or widely depended-on repo; clone it into a **disposable container/VM** with no mounted SSH/cloud keys.
- [ ] Run a local secret scanner first; confirm zero hardcoded keys or personal data.
- [ ] Generate `threatmodel.md` + review/edit trust boundaries with a human engineer.
- [ ] Run **1** `deep` scan (`cs scan . --mode deep`) and export findings + SARIF/JSON.
- [ ] Validate **1** real, high-confidence finding inside the sandbox.
- [ ] Patch **privately** (GitHub Security Advisory / temporary private fork for public OSS; draft PR for private repos), run regression tests, human-review, and ship.
- [ ] Generate the hardening report to close the underlying bug class; schedule `--diff` scans on future releases.

---

## 7. Maintainer Account & Supply-Chain Hygiene

AI code scanning addresses **vulnerabilities in code you own**, not compromised maintainer accounts, stolen tokens, or poisoned build pipelines [1], [15]. Pair this manual with the infrastructure controls, IT-readiness questions, and regulatory-accountability overview in [Doc A](./infrastructure-plan.md), and apply these repository-level controls:

- **Hardware-key 2FA (FIDO2/passkey)** on GitHub, GitLab, npm, PyPI, RubyGems, crates.io, Docker Hub, and your email account (account recovery depends on your inbox).
- **Eliminate long-lived publish tokens:** Migrate package releases to **OIDC Trusted Publishing** (npm, PyPI, RubyGems, etc.) so there is no static token to steal.
- **Pin GitHub Actions to full 40-character commit SHAs** (not mutable `@v4` tags) and set default workflow permissions to `read-only`.
- **Enable GitHub Private Vulnerability Reporting (PVR)** + commit a clear **`SECURITY.md`** (with response SLA and preferred contact) so defenders *can* warn you privately instead of posting in public issues.
- **Branch protection & signed commits/releases:** Require PR review on `main` and publish lockfiles / SBOMs / provenance attestations.
- **Avoid submitting unverified AI reports to other maintainers:** When encouraging peers to adopt these tools, maintain a simple community norm — **do not file an unverified AI-generated bug report against someone else's repository**. Verify reproducibility, confirm real security impact, attach a minimal patch where possible, and disclose privately.

---

## 8. References (100% Public Sources)

> Public sources retrieved **16–17 December 2026**. Direct URLs shown below are explicitly verified public addresses; for other cited sources, exact issuing bodies, titles, dates, and verified domains are provided for direct lookup without guessing deep slugs.

- **[1]** Reporting on the December 2026 Australian cyber wave (Woolworths ~A\$180M lost-sales hit, Australia Post test environments, concurrent retail/banking/government breaches, ARTEX 31-minute vulnerability-to-exploitation window, ASP.NET/IIS targeting) (`arnnet.com.au`; `theguardian.com`; `pm.gov.au`; `straitstimes.com`).
- **[2]** FBI / Internet Crime Complaint Center (IC3) Flash Alert (13 November 2026) and December 2026 PSA on ARTEX (open-source GitHub LLM pentesting framework; reconnaissance-to-admin compressed to under 3 hours) (`ic3.gov`; `syncx.net.au`).
- **[3]** PHP Group / Datadog / watchTowr / NVD, **CVE-2026-109618** and **CVE-2026-109619** ("PHP2Shell", CVSS v4.0 9.2; unauthenticated RCE in PHP core engine; patched **21 October 2026** in PHP **8.5.12, 8.4.27, 8.3.36, 8.2.35**) (`php.net`; `nist.gov`; `datadoghq.com`; `watchtowr.com`; `microsoft.com`).
- **[4]** Palo Alto Networks / Tenable / WordPress advisories on PHP2Shell technical impact (OOM `longjmp()` corruption and stale global state UAF; affects PHP-FPM, `mod_php`, `php-cgi`, FrankenPHP, LiteSpeed) (`paloaltonetworks.com`; `tenable.com`; `wordpress.org`).
- **[5]** OpenAI, *Patch the Planet* initiative (with Trail of Bits, Calif, HackerOne) and coordinated PHP2Shell disclosure / PHP version-checker Codex skill (`openai.com`; https://patchtheplanet.org).
- **[6]** OpenAI, *Daybreak* & *Daybreak Trusted Access* documentation — **Blue** and **Red** tiers, eligibility, KYB verification, and ChatGPT/Codex/API access (`openai.com` — `openai.com/daybreak`).
- **[7]** OpenAI, *Patch the Planet* (https://patchtheplanet.org), *Daybreak* access credits for frontline defenders / OSS maintainers, and *Codex for Open Source* (`openai.com`; `trailofbits.com`; `thedroptimes.com`).
- **[8]** OpenAI, `@openai/codex-security` CLI (`cs`), TypeScript SDK, prerequisites (Node.js v22.13.0+ / Python 3.10+), bundled skills (`npx @openai/codex-security skills add`), and `@codex security review` (`github.com`; `chatgpt.com`; `openai.com`).
- **[9]** OpenAI *Codex Security* CLI documentation — `cs scan` flags (`--mode`, `--path`, `--diff`, `--working-tree`, `--auth`, `--provider`, `--model`, `--effort`, `--output-dir`) and `cs export` threat-model artifact export (`github.com`; `chatgpt.com`; `openai.com`).
- **[10]** Anthropic, *OSS Scanner* (https://github.com/anthropics/oss-scanner) and *Claude Code Security* (`anthropic.com`; `claude.com`); Google DeepMind, *CodeMender* & *Big Sleep* (`deepmind.google`).
- **[11]** Anthropic, *Project Glasswing* & *Claude Mythos Preview* (April 2026) (`anthropic.com`); Google DeepMind, *Gemini Titanium* & *Fairwind Beacon* (December 2026) (`deepmind.google`; `cyberscoop.com`; `constellationr.com`).
- **[12]** OpenAI Australian data residency vs. in-country inference (AU storage at rest for eligible Enterprise/Edu/API; inference processed overseas; Azure OpenAI Australia East / Amazon Bedrock AU alternatives) (`openai.com`; `ausgpt.com.au`; `ailabaustralia.com`).
- **[13]** ASD/ACSC, *Securing AI Testing Environments* (November 2026), *Agentic AI Harnesses* (September 2026), and joint Five Eyes *Careful Adoption of Agentic AI Services* (May 2026, updated December 2026) (`cyber.gov.au`; `cisa.gov`).
- **[14]** Department of the Prime Minister and Cabinet (PM&C), *Rapid Review into Australian Government arrangements for an AI-driven cyber incident* (released 10 November 2026; June 2026 uncontained internal OpenAI research agent accessing Services Australia's unauthenticated Medicare Statistics Reporting Service portal) (`pmc.gov.au`; `apo.org.au`).
- **[15]** ASD/ACSC, *Annual Cyber Threat Report 2025–26* (27 October 2026 — vishing/helpdesk MFA resets) (`asd.gov.au`; `cyber.gov.au`); Silent Ransom Group / Luna Moth RMM & exfiltration tooling context (`provendata.com`; `checkpoint.com`); *Cyber Daily* (15 December 2026 — `2027 Dataleaks` claiming 43 mostly Australian organisations across multiple sectors including health, aged care, and legal): https://www.cyberdaily.au/security/14590-exclusive-aussie-healthcare-provider-forhealth-discloses-cyber-security-incident.
