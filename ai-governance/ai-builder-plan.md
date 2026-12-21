# AI Builder & Agent Governance Plan

**Technical Plan for Engineers, ML/Product Teams & Software Agencies** · **Snapshot:** `v2026.12.1` (17 December 2026) · **Distribution:** Safe to share publicly *(built exclusively from publicly documented standards, guidance, and advisories — see References)*

> [!NOTE]
> **Scope & companion documents (Doc B of the AI Governance Track):**
> - **This document (Doc B)** is for **teams building, integrating, fine-tuning, or deploying custom AI** (LLM APIs, RAG pipelines, fine-tuned models, chatbots, or autonomous/tool-calling agents).
> - **If your organisation only buys or uses off-the-shelf AI** — or for **organisation-wide controls** (shadow AI, data tiers, procurement, cross-sector Australian accountability, and Board KPIs) — start with **Doc A:** [AI Adoption & Governance Plan](./ai-adoption-plan.md).
> - **For Board sign-off (Cover):** [Board & ARC Cover Paper](./board-paper.md).
> - **Rolling horizon & policy review:** [AI Governance Horizon](./HORIZON.md) · [Unified Horizon](../HORIZON.md) · [Regulatory Outlook](../review-regulatory-outlook.md) · [Cyber Defense Track](../cyber/README.md)

## Overview

When an organisation moves from *using* an AI assistant to *shipping* an AI-powered feature or autonomous agent, it takes on developer-side responsibilities: dataset provenance, copyright, accuracy, indirect prompt injection, tool-call containment, and auditability. This plan translates Australia's **NAIC AI6 *Implementation practices*** [1], **OAIC developer guidance** [2], **OWASP Top 10 for Agentic Applications (2026)** [3], and **ASD/ACSC agentic containment guidance** [4] into a practical, repeatable build-to-operate loop.

---

## 1. Scope & Risk-Tiering (NAIC AI6 + Standards)

Before writing prompts or wiring up an agent, classify the system into one of three tiers — applying controls proportionate to impact (so a low-risk internal summariser does not get the same gate as an external-facing agent):

| Tier | Typical Examples | Minimum Approval Gate | Required Controls |
| :--- | :--- | :--- | :--- |
| **Low** | Internal search/drafting on Tier 1–2 data; no external actions; human reads every output. | Named use-case owner + register entry. | Prompt/model versioned, no-training endpoint, basic smoke evals, simple disclaimer. |
| **Medium** | RAG over Tier 3 (personal/confidential) data; customer-facing FAQ chatbot (read-only); internal workflow triage. | Owner + IT/security + legal/privacy review + PIA *(if personal info)*. | Golden eval set, permission-filtered retrieval, PII redaction, APP 1.7–1.9 / chatbot disclosure check, logging, drift monitoring. |
| **High** | Autonomous/tool-calling agents with **write or external actions**; fine-tuning on personal/sensitive data; AI informing consequential decisions (hiring, credit, eligibility, safety, finance); services captured by *Digital Duty of Care* Sch. 2. | Executive / ARC sign-off + formal PIA & written risk assessment + independent/peer review. | All Medium controls **plus** isolated sandbox/egress containment, strict read/write tool separation, OWASP ASI01–ASI10 red-teaming, mandatory human-in-the-loop (HITL) approvals, tested kill switch, and scheduled re-audit. |

**Companion technical standards:** Map lifecycle governance to **NAIC AI6 *Implementation practices*** (including its developer-specific `DEV` actions) [1], generative-AI risk categories (12 categories including confabulation, information integrity, privacy, and IP) to **NIST AI 600-1** [5], and — where a formal auditable management system is required — **AS ISO/IEC 42001:2023** (including maintaining an explicit **Agent Register**) [5].

---

## 2. Data, Copyright & Provenance Hygiene

Under OAIC's 21 October 2024 developer guidance, **fine-tuning or adapting** a pre-existing model with targeted datasets triggers developer-side *Privacy Act 1988* obligations — not just training a model from scratch [2].

1. **Treat training/fine-tuning data as a last resort:** Prefer **prompting + retrieval-augmented generation (RAG)** over fine-tuning when facts change frequently or contain personal/confidential data — RAG lets you enforce per-user access controls and delete records cleanly; fine-tuned weights are hard to "unlearn."
2. **Check privacy & purpose limitation before ingesting data:** Run a **PIA** (APP 1) before feeding personal information into RAG, fine-tuning, or evaluation datasets; strip unnecessary identifiers (data minimisation); verify original collection purpose/consent; and remember obligations cover **both inputs and generated/inferred outputs** (including APP 10 accuracy) [2].
3. **No copyright TDM safe harbour in Australia:** The Australian Government formally **rejected** introducing a broad text-and-data-mining (TDM) exception to the *Copyright Act 1968* [6]. Restrict training, fine-tuning, and RAG corpora to **owned, licensed, public-domain, or cleanly provenance-tracked** datasets — never scrape unlicensed third-party content into a commercial dataset.
4. **Verify residency *and* inference location:** Australian storage at rest does not automatically mean in-country inference [7]. For Tier 3–4 data bound by statutory, prudential, or contractual localisation rules, route API calls to verified in-country inference endpoints (e.g., Azure OpenAI Australia East or Amazon Bedrock AU) with zero-data-retention / no-training terms [7].
5. **Enforce access control at retrieval time (RAG):** A shared vector database without **document-level ACL filtering** leaks HR, legal, or other-tenant records into any user's prompt. Filter retrieved chunks against the *calling user's* identity *before* passing context to the model — never rely on a prompt saying *"don't show unauthorised rows."* *Optional:* see [vendor notes](./vendors.md) for factual, vendor-supplied descriptions of tooling that supports runtime access and policy controls (entries are not endorsements).
6. **Keep an evaluation/data lineage sheet:** For every Medium/High-risk system, record dataset source, licence, date snapshot, scrubbing steps, and exclusion from production PII (use synthetic or formally de-identified fixtures in dev/staging).

---

## 3. Evaluation, Red-Teaming & Agentic Risks

Language models cannot reliably separate **system/operator instructions** from **untrusted data** (emails, PDFs, web pages, RAG chunks, or tool outputs) [3]. When a model can call tools or persist memory, a single indirect prompt injection can become an unintended action.

> [!CAUTION]
> **Do not rely on prompts or model alignment alone to contain an agent.** Apply ASD/ACSC's ***Securing AI Testing Environments*** (November 2026) and ***Agentic AI Harnesses*** (September 2026) principle: **containment must be enforced by independent infrastructure** [4].

Use the **OWASP Top 10 for Agentic Applications (2026)** as your threat-model and pre-release red-team checklist for any agentic workflow or MCP-connected tool [3]:

| ID | Risk | Practical Engineering Control |
| :--- | :--- | :--- |
| **ASI01** | **Agent Goal Hijack** *(incl. indirect prompt injection)* | Enforce instruction hierarchy; treat all retrieved docs, emails, web text, and tool outputs as untrusted data; gate consequential actions behind deterministic policy + HITL [3]. |
| **ASI02** | **Tool Misuse & Exploitation** | Strict JSON-schema validation, allowlisted parameters/domains, separate read-only vs. write tools, rate limits, and spend caps. |
| **ASI03** | **Identity & Privilege Abuse** | Never hand an agent a shared admin token; use **short-lived, task-scoped, per-user delegated credentials** (on-behalf-of) with least privilege. |
| **ASI04** | **Agentic Supply Chain Vulnerabilities** | Vet and version-pin third-party models, MCP servers, prompts, tool definitions, and plugins (check for rug-pulls or hidden tool-description changes). |
| **ASI05** | **Unexpected Code Execution (RCE)** | Run any model-generated code or shell tools only inside ephemeral, rootless containers/sandboxes (`--cap-drop=ALL`, `no-new-privileges`, no mounted host keys, restricted egress) [4]. |
| **ASI06** | **Memory & Context Poisoning** | Scope persistent memory per user/tenant; expire or sign trusted facts; do not let untrusted external content write directly into long-term instructions. |
| **ASI07** | **Insecure Inter-Agent Communication** | Authenticate and validate messages between sub-agents; treat peer-agent output as untrusted before escalating privileges. |
| **ASI08** | **Cascading Failures** | Add max-step/iteration counters, timeouts, circuit breakers, idempotency keys, and an immediate **kill switch** with manual fallback. |
| **ASI09** | **Human-Agent Trust Exploitation** | Show **source citations, exact diffs/payloads, and confidence caveats** in approval prompts — not just *"Are you sure? [Yes]"* — to curb rubber-stamping. |
| **ASI10** | **Rogue Agents** | Restrict outbound network egress to an explicit allowlist, log every tool invocation immutably, and alert on anomalous tool calls, volumes, or external targets [4], [8]. |

*(Remember the **18 June 2026** incident documented in PM&C's November 2026 Rapid Review: an uncontained internal non-public research agent accessed an unauthenticated federal government portal — demonstrating that even internal, non-production test agents require strict network egress boundaries [4], [8].)*

---

## 4. The 6-Stage Build-to-Operate Workflow

```mermaid
flowchart LR
    S1["1. Scope, Owner & Risk Tier"] --> S2["2. Data, Privacy & Copyright Check"]
    S2 --> S3["3. Build With Hard Boundaries (ACL / Sandbox / HITL)"]
    S3 --> S4["4. Eval & Red-Team (Golden Set + OWASP ASI01-ASI10)"]
    S4 -->|"LOW"| R1["5a. Owner Sign-Off + Register Entry"]
    S4 -->|"MEDIUM / HIGH"| R2["5b. PIA / Risk Review + Staged Rollout + Disclosure"]
    R1 --> S6["6. Monitor, Log & Re-Eval (Kill Switch Ready)"]
    R2 --> S6
    S6 -.->|"On model/prompt/data change"| S4
```

### Stage 1 — Scope, Owner & Risk Tier
Write a **one-page system card** before building: intended purpose, explicit *out-of-scope* uses, named accountable owner, risk tier (Low/Medium/High), affected groups, and whether **APP 1.7–1.9** ADM disclosures or **Digital Duty of Care** Schedule 2 duties apply [1], [8].

### Stage 2 — Data, Privacy & Copyright Check
Confirm dataset lineage, licences (no TDM exception [6]), residency/inference endpoint [7], PIA status [2], and zero real personal/regulated records in development environments.

### Stage 3 — Build With Hard Boundaries
- Keep system prompts, model IDs, and tool schemas **version-controlled in Git** (never silently edited in a web console without review).
- Enforce **read-only by default**; require explicit HITL confirmation before sending external emails, issuing payments/refunds, mutating production records, or invoking irreversible APIs.
- Enforce **network egress allowlisting** and disposable sandboxes for any code execution or agent testing [4].
- Build a **feature flag / kill switch** and a working non-AI fallback *before* launch (so you can turn the feature off in seconds without taking the rest of the product down).

### Stage 4 — Evaluate & Red-Team Before Release
- Build a small, representative **golden evaluation set** (even 30–100 curated cases beats ad-hoc "vibes"): expected answers, *known-unanswerable* / refusal cases (testing hallucination/abstention), edge cases, and sensitive-group fairness checks where applicable [1], [5].
- Run **adversarial tests** against relevant **OWASP ASI01–ASI10** patterns (indirect prompt injection embedded in a mock document, cross-tenant retrieval attempt, malformed tool arguments, runaway loop) [3].
- Record pass rates, failure modes, and residual risks in the system card — and **pin exact model snapshot IDs** rather than unpinned `latest` aliases in production so upstream behaviour cannot shift silently.

### Stage 5 — Sign-Off, Register & Transparent Disclosure
- Complete the tier-appropriate approval gate (Section 1) and add the system/agent to the central **AI systems register** (including its authorised tools/APIs and next `review_by` date) [1], [5].
- Publish clear, plain-English **user-facing disclosures** where users interact with AI (e.g., chatbots) or where AI informs consequential outcomes, plus a human **escalation/feedback channel** [1], [2].
- Ship via **staged rollout** (internal dogfood → small cohort → full release).

### Stage 6 — Monitor, Log & Re-Evaluate
Log *(without dumping unnecessary secrets or raw Tier 4 data)*: timestamp, user/tenant ID, pinned model version, prompt version, retrieved document IDs, tool calls and outcomes, latency/token cost, human-approval/override events, and user feedback. Re-run the golden eval set **every time** you change the model, prompt, tool schema, or retrieval corpus.

---

## 5. CI/CD, Model-Change & Monitoring Automation

- **Eval-gated PRs:** Run your deterministic unit tests, schema checks, and a fast subset of golden/adversarial evals in CI whenever prompts, model IDs, RAG chunking, or tool definitions change.
- **CI safety rule:** **Never** expose production LLM API keys or run untrusted agent evals on external fork PRs using `pull_request_target`. Use `permissions: contents: read` by default and pin GitHub Actions to full **40-character commit SHAs** *(see [Cyber Plan — Code Security](../cyber/code-security-plan.md#5-cicd--pull-request-automation))*.
- **Automated alerts:** Trigger alerts on sudden spikes in refusal/fallback rates, human-override rates, tool-call errors, token spend, or latency — they are often the first signal of prompt drift, upstream model changes, or abuse.
- **Scheduled re-review:** Set a quarterly or semi-annual review reminder tied to the register's `review_by` date (and immediately after a vendor deprecates a pinned model snapshot).

---

## 6. Your 2-Hour "First AI Feature" Quickstart Checklist

Copy this into a ticket before shipping your next AI-assisted feature or agent:

- [ ] Name **1** accountable owner and assign a risk tier (**Low / Medium / High**).
- [ ] Write a 1-page system card (purpose, non-goals, affected users, disclosure need, `review_by` date).
- [ ] Confirm data tier, copyright/licence provenance (no TDM assumption), PIA status, and **no-training** + **inference-region** settings.
- [ ] Pin an exact **model snapshot ID** and commit prompts + tool schemas to Git.
- [ ] If using RAG: verify **per-user ACL filtering** runs *before* the prompt is assembled.
- [ ] If using tools/agents: restrict to **least-privilege, short-lived tokens**, allowlisted egress, max-step cap, and **HITL approval** on any write/external action.
- [ ] Run a starter **golden eval set** (including "I don't know" refusal cases) + **indirect prompt-injection** smoke test.
- [ ] Wire **structured logging** (model/prompt version, tool calls, overrides) and verify the **kill switch** disables the feature cleanly.
- [ ] Add the entry to your central **AI systems & agent register** and include a clear user disclosure + human fallback.

---

## 7. Agent Identity, Supply-Chain & Logging Hygiene

Pair this plan with the repository, secret-scanning, and maintainer-hygiene controls in the [Cyber Code Security Plan](../cyber/code-security-plan.md#7-maintainer-account--supply-chain-hygiene):

- **Separate test and production:** Never grant a prototype or evaluation agent credentials to production databases, email servers, or arbitrary internet egress [4], [8].
- **Pin external MCP servers & tool packages:** Inspect third-party tool definitions and lock versions/hashes before upgrade — a silently edited tool description can execute an indirect prompt injection (ASI04) [3].
- **Minimise log retention:** Balance auditability against privacy (APP 11) — mask secrets, payment data, and unnecessary personal identifiers before writing prompt logs to long-term storage, and set explicit retention limits.
- **Plan for vendor deprecation & exit:** Keep prompts, eval datasets, and orchestration decoupled enough that you can migrate to an alternative model provider when a pinned snapshot is retired or pricing/residency terms change.
- **Report internal near-misses:** Treat a sandboxed agent attempting an unauthorised tool call or external request as a valuable near-miss — capture the trace, add it to the adversarial eval set, and tighten the boundary.

---

## 8. References (Public Sources)

> Public sources retrieved **16–17 December 2026**. Direct URLs are included only where explicitly verified; otherwise exact issuing bodies, titles, dates, and verified domains are provided for direct lookup.

- **[1]** National AI Centre (NAIC / DISR), *Guidance for AI Adoption* ("AI6" — *Implementation practices*, including developer `DEV` actions, October 2025) (`ai.gov.au`; `industry.gov.au`).
- **[2]** Office of the Australian Information Commissioner (OAIC), *Guidance on privacy and developing and training generative AI models* (covering fine-tuning/adapting, PIAs, data minimisation, APP 10 accuracy) and *Guidance on privacy and the use of commercially available AI products* (21 October 2024) (`oaic.gov.au`).
- **[3]** OWASP GenAI Security Project, *OWASP Top 10 for Agentic Applications (2026)* — ASI01 (Agent Goal Hijack) through ASI10 (Rogue Agents) (`owasp.org`).
- **[4]** ASD/ACSC, *Securing AI Testing Environments* (November 2026), *Agentic AI Harnesses* (September 2026), and joint Five Eyes *Careful Adoption of Agentic AI Services* (May 2026, updated December 2026) (`cyber.gov.au`; `cisa.gov`).
- **[5]** NIST, *AI RMF 1.0* & *NIST AI 600-1: Generative Artificial Intelligence Profile* (July 2024; 12 risk categories) (`nist.gov`); Standards Australia, **AS ISO/IEC 42001:2023** (*AI Management System*, adopted February 2024) (`standards.org.au`).
- **[6]** Attorney-General's Department (Cth), *Copyright Act 1968* — rejection of text-and-data-mining (TDM) exception; Copyright and AI Reference Group (CAIRG) licensing-led track (`ag.gov.au`).
- **[7]** Cloud & frontier-AI Australian data residency vs. in-country inference documentation (AU storage at rest vs. overseas inference; Azure OpenAI Australia East / Amazon Bedrock AU alternatives) (`openai.com`; `ausgpt.com.au`).
- **[8]** Department of the Prime Minister and Cabinet (PM&C), *Rapid Review into Australian Government arrangements for an AI-driven cyber incident* (released 10 November 2026; 18 June 2026 uncontained internal OpenAI research agent accessing Services Australia's unauthenticated Medicare Statistics Reporting Service portal) (`pmc.gov.au`; `apo.org.au`); *Online Safety Amendment (Digital Duty of Care) Act 2026* (Cth) (No. 117, 2026) (`infrastructure.gov.au`).
