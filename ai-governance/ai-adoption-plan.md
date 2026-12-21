# AI Adoption & Governance Plan

**Operational Plan for Australian Executives, Boards, IT & Risk Teams** · **Snapshot:** `v2026.12.2` (17 December 2026) · **Audience:** All organisations *(no machine learning or model-building required)* · **Distribution:** Safe to share publicly *(built exclusively from public sources — see References)*

> [!NOTE]
> **Part of the AI Governance Track (three-document kit):**
> - **Start here (this document — Doc A):** Universal AI adoption and governance controls for *every* organisation (shadow AI, sanctioned workspaces, data tiers, vendor procurement, accountability, and KPIs).
> - **For teams building with AI (Doc B):** [AI Builder & Agent Governance Plan](./ai-builder-plan.md) — hand this to engineers or vendors integrating LLM APIs, RAG, fine-tuning, or autonomous agents.
> - **For Board sign-off (Cover):** [Board & ARC Cover Paper](./board-paper.md) *(one-page decision memo with proposed resolutions and resourcing placeholders)*.
> - **Rolling horizon & policy review:** [AI Governance Horizon](./HORIZON.md) · [Unified Horizon](../HORIZON.md) · [Regulatory Outlook](../review-regulatory-outlook.md) · [Cyber Defense Track](../cyber/README.md)

---

## 1. Why Put Lightweight Governance in Place Now

You do not need to train a model — or run an "AI program" — to have material AI risk. Most Australian organisations already encounter AI through four everyday surfaces:

1. **Sanctioned enterprise assistants** (e.g., Microsoft 365 Copilot, Gemini for Workspace, or ChatGPT Enterprise), which surface whatever files a user already has permission to read.
2. **Individual and executive paid subscriptions** (or free public generative AI tools) expensed on corporate cards or accessed on personal accounts outside central SSO and audit logs.
3. **Embedded AI inside existing SaaS** — CRM, HR, finance, ticketing, analytics, and meeting-note tools where vendors routinely enable AI features on renewal or via silent feature flags.
4. **Contractors, agencies, and external affiliates** processing your documents or code inside their own AI tools.

Effective governance is **not** a blanket ban (which pushes usage underground and leaves leadership blind). It rests on a simple framework already tailored to Australia: the National AI Centre's ***Guidance for AI Adoption* ("AI6", October 2025)**, which replaced the 2024 10-guardrail Voluntary AI Safety Standard with **six essential practices** — plus companion policy, screening, and register templates at `ai.gov.au` [1]:

1. **Decide who is accountable** *(senior ownership plus a named owner per system).*
2. **Understand impacts and plan accordingly** *(who is affected, and how they can query or complain).*
3. **Measure and manage risks** *(proportionate screening and controls for privacy, accuracy, bias, and security).*
4. **Share essential information** *(internal register and transparent disclosures to staff and customers).*
5. **Test and monitor** *(verify before rollout and watch for drift or errors afterward).*
6. **Maintain human control** *(meaningful review, override, and fallback mechanisms on consequential decisions).*

*(Pair AI governance with baseline cyber controls — especially MFA, least privilege, and OAuth restrictions — in the [Cyber Defense Track](../cyber/infrastructure-plan.md).)*

---

## 2. First 14 Days: Visibility Without a Blanket Ban

These actions require little or no new spend and close the biggest immediate governance blind spots:

1. **Name one Accountable AI Owner:** Assign a single senior leader (e.g., COO, CIO, or General Counsel) to coordinate AI governance across IT, legal/risk, HR, and operational teams *(plus any external MSP, if outsourced)* [1].
2. **Publish four plain-English data tiers immediately:** Until a full policy is adopted *(adapt NAIC's starter template at `ai.gov.au` [1])*, give every staff member, executive, and contractor one unambiguous rule of thumb:
   - **Tier 1 — Public:** Already published information → *permitted in sanctioned tools (and public tools if no confidentiality or IP issue).*
   - **Tier 2 — Internal:** Routine non-sensitive drafts, templates, general policies → *permitted in **sanctioned enterprise tools** only (with no-training terms).*
   - **Tier 3 — Confidential / Personal:** Customer, client, employee, financial, legal, or commercially sensitive information → ***never** enter into free/public generative AI tools [2]; permitted only in approved enterprise tools with verified privacy/security controls, residency, and (where required) a Privacy Impact Assessment (PIA).*
   - **Tier 4 — Restricted / Regulated:** Credentials/secrets, privileged or legally restricted records, or data bound by strict statutory/sovereign localisation rules → ***prohibited** from external AI tools unless explicitly approved with an in-country-inference, isolated deployment and documented sign-off.*
3. **Run a 14-day no-blame AI inventory ("amnesty"):** Ask every team — explicitly including the executive branch and regular contractors — to list which AI tools they use and *what problem they solve* (promise no penalty for disclosing prior use). Cross-check against **corporate-card/expense statements** and **SSO/OAuth connected-app logs** (and review DNS/proxy logs if your internal IT or MSP captures them).
4. **Provide one sanctioned safe lane (and migrate ad-hoc subscriptions):** Pick one enterprise-tier workspace with SSO, audit logging, and contractual **no-training** terms, and move personal/executive paid accounts onto it.
5. **Stop silently connected AI apps and meeting bots:** Disable self-service *"Sign in with Microsoft / Google"* OAuth consent so unvetted third-party AI apps and note-takers cannot join meetings or read corporate mailboxes without IT approval.
6. **Audit shared-folder permissions *before* expanding enterprise assistants:** Tools like M365 Copilot retrieve across everything a signed-in user can access. Clean up over-broad `Everyone` / `All Staff` links on HR, payroll, legal, board, and confidential folders before rolling out licences.
7. **Send the three-question note to your top 20 SaaS vendors:** Ask each whether they have enabled embedded AI features, where processing runs, and whether your data is excluded from training *(Section 4)*.
8. **Check public privacy policy & notice triggers:** Confirm with legal counsel whether any existing workflow triggers **Privacy Act APPs 1.7–1.9** (automated decision-making disclosures, live **10 December 2026**) or customer-facing chatbot disclosures [2], [3].

---

## 3. The 90 to 360-Day Governance Uplift

Once immediate visibility is established, build durable governance across four layers:

| Pillar | Concrete Controls | Target Horizon |
| :--- | :--- | :---: |
| **1. Policy, Privacy & Legal Foundations** | Finalise a concise organisational AI policy (covering staff, executives, and contractors; adapting NAIC's template [1]). Embed a **PIA trigger** for any AI tool or fine-tuned model touching personal information (noting OAIC guidance covers both **inputs and outputs**, including APP 10 accuracy [2]). Confirm whether any customer-facing product is captured by the *Digital Duty of Care Act 2026* (Schedule 2 commences **2 December 2027**) [4] and check *Copyright Act 1968* compliance (no text-and-data-mining exception) [5]. | Days 15–90 |
| **2. AI Systems Register & Risk Tiering** | Maintain a single living register covering **every** sanctioned tool, embedded SaaS AI feature, custom model, and autonomous agent: named owner, purpose, risk tier (**Low / Medium / High**), data tiers handled, residency/inference location, APP 1.7–1.9 / DDC applicability, authorised tools/APIs (for agents), human-override & **kill-switch** procedure, PIA status, and next review date [1], [6], [7]. *(Low risk = owner sign-off; Medium = IT + risk/legal; High = executive/ARC + PIA + formal testing.)* | Days 30–180 |
| **3. People, Transparency & Human Control** | Deliver short, practical role-based training: checking outputs for fabrication/hallucination before sending externally, never submitting unverified AI text as formal legal/financial/safety advice, recognising bias, and respecting copyright/confidentiality. Disclose to customers and staff when they interact with AI chatbots or AI-assisted consequential processes [1], [2], [3]. Define explicit **human-in-the-loop** sign-off before AI influences hiring, performance, credit, pricing, eligibility, or safety-critical outcomes. | Days 30–180 |
| **4. Monitoring, Assurance & Standards** | Track live accuracy, human-override rates, user complaints, and vendor model changes on Medium/High-risk systems. Run an **annual** review of your privacy policy, public AI transparency statement *(required annually for Commonwealth NCEs under DTA v2.1 [6], and good practice more broadly)*, high-risk vendor attestations, and manual fallback/kill-switch drills. Evaluate **AS ISO/IEC 42001:2023** alignment only if enterprise/government buyers or risk complexity warrant a formal management system [7]. | Days 90–360 |

---

## 4. Buying AI & Managing Embedded SaaS Features

For most organisations, AI risk enters through **commercial software renewals**, not internal data-science teams.

- **If you build or customise AI in-house** (including LLM APIs, RAG, fine-tuning, or agents — or commission a software agency to do so): hand [Doc B: AI Builder & Agent Governance Plan](./ai-builder-plan.md) to your engineering lead.
- **If you buy AI or SaaS with embedded AI:** ask six concrete questions during procurement and renewal, and capture the answers in the contract:
  1. **Training & retention:** Are our prompts, uploaded files, fine-tuning data, and outputs **contractually excluded** from training or improving your (or your sub-processors') foundation models? How long are logs retained, and how are they deleted on exit?
  2. **Storage *and* inference location:** Where is data stored at rest **and** where does model inference (processing) actually run? *(Australian storage at rest does not automatically mean in-country inference — for example, some enterprise platforms store in Australia while processing inference overseas [8].)*
  3. **Opt-in toggle for embedded AI:** Can administrators disable newly released AI features by default (opt-in rather than silent opt-out) and restrict them by user group?
  4. **Sub-processors & model changes:** Which underlying foundation-model providers and sub-processors receive our data, and how much notice do we get before you swap models or locations?
  5. **Incident notice & auditability:** How quickly will you notify us of a security breach **or** a misaligned/uncontained AI incident *(aim for **≤ 24–72 hours**, or **≤ 4–8 hours** if you carry a 12-hour SOCI critical-incident clock)*, and do you provide audit logs of prompts/actions?
  6. **Accuracy, IP & liability:** Do you provide output-IP/copyright indemnity, human-review documentation, and technical disclosures we need to meet APP 1.7–1.9 or *Digital Duty of Care* obligations [3], [4]?

*Optional:* [vendor notes](./vendors.md) list factual, vendor-supplied descriptions of AI governance tooling. Entries are not endorsements; verify every claim.

---

## 5. Three "Trust, But Verify" Questions for Management & AI Vendors

When leadership hears *"we have AI under control"* — or *"we are not using AI yet"* — ask for written, evidence-backed answers to:

1. **Show us the current AI inventory — including executive accounts and embedded SaaS.** How did you verify it *(card spend, SSO/OAuth logs, vendor replies)*, and how many tools moved from unsanctioned to sanctioned or blocked?
2. **Walk through one real workflow from prompt to outcome.** What data tier goes in, which country runs inference, is training off by contract, and what happens if the tool hallucinates an incorrect commitment to a customer or employee?
3. **Who owns the kill switch?** If a vendor enables a surprise AI feature, a model update degrades accuracy, or an agent accesses the wrong record at 4:00 pm on a Friday, who is authorised to disable it and revert to the manual fallback?

---

## 6. Australian Accountability & Governance Frameworks (and Board KPIs)

### Key Frameworks & Breadth of Application (Confirm With Legal Counsel)

AI accountability in Australia does not wait for a standalone "AI Act," and it does not apply to only one industry. Overlapping rules apply across private companies, charities, government agencies, and their suppliers. Confirm your entity's exact thresholds and exemptions with legal counsel *(see also [Cyber Plan Section 6](../cyber/infrastructure-plan.md#6-australian-accountability--reporting-frameworks-and-board-kpis) for breach-reporting clocks)*:

| Framework | Who Is Covered (Breadth of Application) | Key AI Governance Obligations |
| :--- | :--- | :--- |
| **General Governance, Consumer, Workplace & Equality Laws** | **Broadest layer:** company directors/officers (*Corporations Act 2001* `s 180(1)`), charity/public-sector boards, WHS duty holders (where AI affects physical safety), businesses supplying consumers/SMEs (Australian Consumer Law), and employers (Fair Work & federal/state anti-discrimination laws). | Directors must oversee material AI risk and resilience [9]. Organisations remain legally responsible for misleading or deceptive AI outputs, unlawful bias in hiring/credit/services, workplace-consultation/surveillance rules, and safe systems of work — *"the AI wrote it"* is not a defence. |
| ***Privacy Act 1988* (Cth)** *(APPs & OAIC guidance)* | **Economy-wide (above threshold + carve-ins):** Commonwealth agencies, private organisations with **over A\$3M** annual turnover, **and** specified smaller entities regardless of turnover (e.g., trading in personal information, Commonwealth contractors, credit reporting bodies, AML/CTF reporting entities, and health service providers) [2], [3]. | Applies to **both inputs and outputs** (including inferred personal information and fine-tuning) [2]. APP 1 (privacy by design / PIAs), APP 10 (accuracy), APP 11 (security), APP 8 (cross-border disclosure). **APPs 1.7–1.9** (ADM privacy-policy disclosures) commenced **10 December 2026** [3]. |
| ***Online Safety Amendment (Digital Duty of Care) Act 2026* (Cth)** *(No. 117)* | **Covered online services** — explicitly including **generative-AI services and AI chatbots**. **No automatic small-business exemption:** the statutory test for ministerial exemption rules is *low-risk*, and the Minister must seek and consider eSafety Commissioner advice before making rules *(pending — do not assume a carve-out will arrive in time before scoping)* [4]. | Schedule 1 live **3 December 2026**; **Schedule 2 commences 2 December 2027** (proactive risk-management duties, written risk assessments, direct private right of action, civil penalties up to **A\$109.2M or 5% of global turnover**) [4]. |
| ***Copyright Act 1968* (Cth)** | **Every organisation** using, fine-tuning, or training AI in Australia (no turnover threshold). | Australia formally **rejected** a broad text-and-data-mining (TDM) exception, favouring a licensing-led approach via CAIRG [5]. Do not ingest unlicensed third-party copyright works for model training; verify vendor IP terms and output provenance. |
| **DTA *Policy for the Responsible Use of AI in Government* (v2.1)** | **Non-corporate Commonwealth entities (NCEs)** — and frequently mirrored in Commonwealth procurement and state-sector benchmarks [6]. | v2.0 effective 15 Dec 2025; **v2.1 effective 21 Oct 2026**. Requires a designated **Accountable Official**, an annually updated **public transparency statement**, an accountable owner per in-scope use case, and a use-case register shared with the DTA bi-annually [6]. |
| **Sector-Specific & Critical-Infrastructure Regimes** | **Industry- or asset-specific:** e.g., **APRA-regulated** banks, insurers, and super funds (CPS 230/234 — operational risk & material service providers); **SOCI Act 2018** (designated asset classes across **11 sectors**); telecommunications, defence-supply, education, and healthcare-specific regulators (e.g., TGA for AI medical devices) *(plus extraterritorial **EU AI Act** Reg. (EU) 2026/1744: Annex III **2 Dec 2027**, Annex I **2 Aug 2028**)* [4]. | Layered on top of baseline laws: material AI/cloud vendor oversight, 24–72h operational/incident notice (APRA), 12h/72h reporting & CIRMP (SOCI), and sector-specific clinical/product/financial-advice approvals. |
| **Voluntary Standards & Good-Practice Benchmarks** | **All organisations (voluntary — often adopted by contract):** SMEs through listed enterprises. | **NAIC AI6** (*Guidance for AI Adoption*, Oct 2025 — *Foundations* & *Implementation practices*) [1]; **AS ISO/IEC 42001:2023** (certifiable AI Management System, adopted by Standards Australia Feb 2024) [7]; **NIST AI RMF 1.0 & AI 600-1** (GenAI Profile, Jul 2024) [7]. |

### Six Plain-English Quarterly Board KPIs

1. **Register coverage:** Count of sanctioned AI tools, embedded SaaS AI features, and autonomous agents in the register — and `%` with a named owner, risk tier, and current review date (target: **100%**).
2. **Shadow-AI trend:** Count of newly discovered unsanctioned AI tools/subscriptions/OAuth apps in the quarter, and `%` consolidated, approved, or blocked.
3. **Training & permission hygiene:** `%` of staff, executives, and active contractors who completed AI data-tier guidance; confirmation that shared-folder permissions were checked prior to any enterprise-assistant rollout.
4. **Vendor & residency assurance:** `%` of in-scope AI/SaaS vendors with verified **no-training** terms, documented storage/inference location, and AI incident-notice clauses (target: **100%** of Tier 3/4-data vendors).
5. **High-risk & disclosure readiness:** `%` of Medium/High-risk use cases with a completed PIA/impact assessment, human-oversight rule, and tested kill switch; date of last **APP 1.7–1.9** / transparency-statement review.
6. **Incidents & overrides:** Count of AI-related privacy/accuracy incidents, customer/staff complaints, and human-override exceptions — plus time to resolve or pause.

---

## 7. References (Public Sources)

> Public sources retrieved **16–17 December 2026**. Operational and governance guidance only — confirm entity-specific statutory obligations with legal counsel.

- **[1]** National AI Centre (NAIC / DISR), *Guidance for AI Adoption* ("AI6" — *Foundations*, *Implementation practices*, six essential practices, and starter policy/screening/register templates; October 2025, replacing the 2024 Voluntary AI Safety Standard) (`ai.gov.au`; `industry.gov.au`; `apo.org.au`).
- **[2]** Office of the Australian Information Commissioner (OAIC), *Guidance on privacy and the use of commercially available AI products* and *Guidance on privacy and developing and training generative AI models* (21 October 2024 — inputs/outputs, public GenAI warning, fine-tuning, PIAs, APP 10 accuracy) (`oaic.gov.au`; `apo.org.au`).
- **[3]** *Privacy Act 1988* (Cth) (APP entities, over-A\$3M turnover threshold, small-business exceptions) & *Privacy and Other Legislation Amendment Act 2024* (Cth) (No. 128, 2024; APPs 1.7–1.9 commenced 10 December 2026) (`oaic.gov.au`; `legislation.gov.au`).
- **[4]** *Online Safety Amendment (Digital Duty of Care) Act 2026* (Cth) (No. 117, 2026; Sch. 1 live 3 Dec 2026, Sch. 2 commences 2 Dec 2027) (`infrastructure.gov.au`; `allens.com.au`); PM&C *Rapid Review* (10 Nov 2026; `pmc.gov.au`); Regulation (EU) 2026/1744 (*Digital Omnibus on AI*, Annex III 2 Dec 2027, Annex I 2 Aug 2028) (`europa.eu`); APRA CPS 230/234 (`apra.gov.au`); SOCI Act 2018 (`cisc.gov.au`).
- **[5]** Attorney-General's Department (Cth), *Copyright Act 1968* and AI — rejection of text-and-data-mining (TDM) exception; Copyright and AI Reference Group (CAIRG) licensing-led track (`ag.gov.au`; `hsfkramer.com`).
- **[6]** Digital Transformation Agency (DTA), *Policy for the responsible use of AI in government* (v2.0 effective 15 December 2025; v2.1 effective 21 October 2026 — Accountable Officials, annual transparency statement, use-case owners & bi-annual register) (`digital.gov.au`).
- **[7]** Standards Australia, **AS ISO/IEC 42001:2023** (*Information technology — Artificial intelligence — Management system*, adopted February 2024) (`standards.org.au`); NIST, *AI RMF 1.0* & *NIST AI 600-1: Artificial Intelligence Risk Management Framework: Generative Artificial Intelligence Profile* (July 2024) (`nist.gov`).
- **[8]** Cloud & frontier-AI Australian data residency vs. in-country inference documentation (e.g., OpenAI AU storage at rest with overseas inference vs. Azure OpenAI Australia East / Amazon Bedrock AU inference) (`openai.com`; `ausgpt.com.au`).
- **[9]** *Corporations Act 2001* (Cth) `s 180(1)` (directors' and officers' duty of care and diligence) and AICD governance guidance (`aicd.com.au`).
