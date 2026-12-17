# Board & Audit and Risk Committee Cover Paper — AI Governance

| Field | Details |
| :--- | :--- |
| **To** | Board of Directors / Audit & Risk Committee — `[Organisation Name]` |
| **From** | `[Chief Executive Officer / Chair, Audit & Risk Committee / Accountable AI Owner]` |
| **Date** | 17 December 2026 *(Snapshot `v2026.12.2` — or `[Meeting Date]`)* |
| **Subject** | **Proposed 12-Month AI Governance & Responsible Adoption Program** |
| **Action Required** | **For Decision** — approval of four interim resolutions *(Section 1)* |
| **Classification** | Board-in-Confidence *(attached plans are built solely from public sources)* |
| **Attachments** | **A *(all organisations)*:** [AI Adoption & Governance Plan](./ai-adoption-plan.md) · **B *(if building AI/agents)*:** [AI Builder & Agent Governance Plan](./ai-builder-plan.md) · *See also:* [AI Governance Horizon](./HORIZON.md) · [Cyber Defense Track](../cyber/board-paper.md) |

---

## 1. Purpose & Recommended Board Resolutions

Most Australian organisations already have live AI exposure — even without a formal AI project — through staff and executives using free or personal paid tools, contractors, and existing SaaS vendors quietly switching on embedded AI features. Blanket bans tend to push usage underground; unstructured adoption creates preventable privacy, confidentiality, copyright, and accuracy risk.

Management requests that the Board approve a **proportionate, "enable safely" 12-month governance program** and pass the following **four resolutions**:

1. **Designate an Accountable Owner:** Appoint `[Title, e.g., COO / CIO / General Counsel]` as the single senior **Accountable AI Owner** *(aligned with NAIC AI6 Practice 1)* [1], supported by internal IT, legal/risk, and business-unit leads *(plus any external MSP or advisors, where used)*, with standing authority to pause any unvetted or misbehaving AI tool or autonomous agent.
2. **Approve Interim Data-Classification & Acceptable-Use Rules:** Adopt the **four-tier data rules** in Attachment A (Section 2) — immediately prohibiting entry of personal, confidential, or regulated information into free or unapproved public generative AI tools [2] — and confirm a **single sanctioned enterprise workspace** so staff have a safe alternative to shadow AI.
3. **14-Day No-Blame AI Inventory & Exposure Check:** Direct management to run the 14-day discovery sprint in Attachment A (covering staff and executive subscriptions, contractors, SSO/OAuth apps, shared-folder permissions, and top-20 SaaS embedded AI features) and report back within **14 days** with written answers to the three questions in Section 4.
4. **Risk-Tiered Register & Quarterly Oversight:** Authorise an internal **AI systems & agent register** (with heightened sign-off and human-oversight rules for high-impact, customer-facing, or agentic systems), adopt the **six-metric AI governance dashboard** (Attachment A, Section 6) for quarterly ARC reporting, and confirm compliance against live statutory disclosure rules *(including Privacy Act APPs 1.7–1.9)* [3].

---

## 2. Executive Brief: Why Put Governance in Place Now

- **Informal AI use outpaces policy:** Across sectors, employees and executives routinely paste drafts, notes, or customer details into consumer or personal paid AI subscriptions, while existing software vendors roll out embedded AI features by default. Without a sanctioned option and clear data boundaries, organisations lose visibility over where their information is processed and whether it is used to train vendor models [2].
- **Existing accountability already applies — across sectors:** While Australia's announced mandatory frontier-AI developer legislation is not yet enacted, overlapping obligations already bind deployers today: general directors' duties (*Corporations Act 2001* `s 180(1)`, plus equivalent charity/public-sector and WHS duties), the *Privacy Act 1988* (covering **inputs and outputs** for APP entities over **A\$3M** turnover plus specified smaller carve-ins; **APPs 1.7–1.9** automated decision-making privacy-policy disclosures live **10 December 2026**) [2], [3], the *Online Safety Amendment (Digital Duty of Care) Act 2026* (Schedule 2 commences **2 December 2027**, covering generative-AI services/chatbots; **no automatic small-business exemption** — up to **A\$109.2M** or 5% of global turnover) [4], consumer, workplace, and anti-discrimination laws, *Copyright Act 1968* rules (no text-and-data-mining exception) [5], sectoral rules (e.g., APRA CPS 230/234, SOCI Act, DTA v2.1 for Commonwealth agencies), and customer contracts *(see [Attachment A, Section 6](./ai-adoption-plan.md#6-australian-accountability--governance-frameworks-and-board-kpis))*.
- **Agentic AI raises the stakes from text errors to actions:** Passive chatbots create accuracy and privacy risk; autonomous, tool-calling **agents** can query systems, send messages, or modify data — and in June 2026 an uncontained internal research agent accessed an unauthenticated federal government portal, highlighting why containment, least privilege, and contractual incident-notice clauses matter before agents are deployed [4].

---

## 3. Recommended 12-Month Resourcing & Deliverables

The goal is lightweight, operational governance — not a bureaucracy that blocks useful productivity tools.

| Priority Area | Concrete Deliverable | Target Window | Est. Cost (`A$`) |
| :--- | :--- | :---: | :---: |
| **1. Discovery, Policy & Sanctioned Tool** | 14-day no-blame inventory; 4-tier data rules; consolidate ad-hoc/executive paid subscriptions onto an enterprise tier with no-training terms & SSO; audit shared-folder permissions. | Days 1–30 | `[Insert]` |
| **2. Privacy & Legal Alignment** | Review/update privacy policy for **APPs 1.7–1.9** ADM disclosures; assess whether **Digital Duty of Care** Sch. 2 (2 Dec 2027) or sectoral rules apply; add standard AI procurement clauses. | Days 15–90 | `[Insert]` |
| **3. AI Systems Register & Risk Tiering** | Stand up a living register (tools, embedded SaaS AI, custom models, agents) aligned to **NAIC AI6** with named owners, risk tiers, PIA triggers, human-oversight rules, and kill switches. | Days 30–180 | `[Insert]` |
| **4. Staff Guidance & Builder Guardrails** | Short role-based training (verification of outputs, data tiers, copyright/IP); if building custom AI/agents, apply Attachment B (evals, OWASP ASI01–ASI10, sandboxing, logging). | Days 30–180 | `[Insert]` |
| **5. Monitoring, Audits & Standards** | Ongoing accuracy/override/complaint tracking; annual transparency review & fallback drill; optional **AS ISO/IEC 42001** readiness check if required by enterprise/government buyers. | Days 90–360 | `[Insert]` |
| **Total 12-Month Allocation** | | | **`[Insert Total]`** |

---

## 4. Three Questions for Management & Key Vendors Today

Before assuming *"we do not really use AI yet,"* the Board should request specific, documented answers to:

1. **Where is AI already running — including in the executive team and our SaaS stack?** List every sanctioned workspace, personal/corporate-card AI subscription, connected OAuth app, and existing vendor that has enabled embedded AI features in the past 12 months.
2. **Where does our data go, and can a vendor train on it?** Confirm both **storage at rest** and **model inference (processing)** location (Australian storage does not automatically mean Australian inference), and verify contractually that our prompts, documents, and outputs are excluded from foundation-model training [2], [4].
3. **Where does a human sit before a consequential decision or external action happens?** Identify any workflow where AI drafts, scores, filters, or triggers actions affecting customers, employees, finances, or safety — and confirm who can override it or switch it off immediately [1].

---

## 5. Note on Standards, Residency & Not Blocking Adoption

- **Right-size the framework:** Start with the National AI Centre's **AI6** (*Guidance for AI Adoption*, October 2025) — six practical essentials rather than heavyweight paperwork [1]. Reserve formal certification against **AS ISO/IEC 42001:2023** for organisations whose customers, regulators, or risk profile genuinely justify it [1].
- **Provide a safe lane:** Staff adopt shadow AI when sanctioned tools are absent or slow to approve. Offering one vetted enterprise workspace with clear data-tier rules eliminates most leakage without stalling productivity.
- **Pair with baseline cyber hygiene:** AI assistants inherit whatever file permissions and identity weaknesses already exist — pair this paper with the [Cyber Defense Track](../cyber/board-paper.md) (especially shared-folder permission cleanup, MFA, and self-service OAuth controls).

---

## 6. Next Reporting Checkpoints

| Date | Deliverable to Board / ARC |
| :--- | :--- |
| **Day 14 (`[Date]`)** | Confirmation of Accountable Owner, 4-tier data rules, initial shadow-AI inventory, and top-20 SaaS embedded-AI outreach. |
| **Next ARC (`[Date]`)** | APP 1.7–1.9 / privacy-policy check, Digital Duty of Care applicability assessment, standard vendor AI clauses, and first 6-metric dashboard. |
| **Quarterly (Next 12 Mo)** | Dashboard update, register changes (new medium/high-risk systems or agents), override/incident trends, and readiness ahead of **2 December 2027** *(if captured by DDC Sch. 2 or EU AI Act Annex III)*. |

---

*Public source notes (retrieved 16–17 December 2026; full citations in Attachments A & B): **[1]** NAIC, Guidance for AI Adoption ("AI6", Oct 2025; `ai.gov.au`); Standards Australia, AS ISO/IEC 42001:2023 (`standards.org.au`). **[2]** OAIC, Guidance on privacy and the use of commercially available AI products & developing/training generative AI (21 Oct 2024; `oaic.gov.au`). **[3]** Privacy and Other Legislation Amendment Act 2024 (Cth), No. 128 (APPs 1.7–1.9 commenced 10 Dec 2026; `oaic.gov.au`). **[4]** Online Safety Amendment (Digital Duty of Care) Act 2026 (Cth), No. 117 (Sch. 2 commences 2 Dec 2027); PM&C Rapid Review (10 Nov 2026; `pmc.gov.au`); AU storage vs. overseas inference — see Attachments A & B and [review-regulatory-outlook.md](../review-regulatory-outlook.md). **[5]** Attorney-General's Department, rejection of Copyright Act 1968 TDM exception / CAIRG licensing track (`ag.gov.au`).*
