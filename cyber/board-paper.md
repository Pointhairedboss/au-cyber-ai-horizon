# Board & Audit and Risk Committee Cover Paper

| Field | Details |
| :--- | :--- |
| **To** | Board of Directors / Audit & Risk Committee — `[Organisation Name]` |
| **From** | `[Chief Executive Officer / Chair, Audit & Risk Committee / CIO]` |
| **Date** | 17 December 2026 *(Snapshot `v2026.12.2` — or `[Meeting Date]`)* |
| **Subject** | **Proposed 12-Month Cybersecurity Uplift & AI-Assisted Defense Posture (2026–2027)** |
| **Action Required** | **For Decision** — approval of four interim resolutions *(Section 1)* |
| **Classification** | Board-in-Confidence *(attached guides are built solely from public sources)* |
| **Attachments** | **A *(all organisations)*:** [Infrastructure Security Plan](./infrastructure-plan.md) · **B *(if maintaining code/repos)*:** [Code Security Plan](./code-security-plan.md) · *See also:* [Cyber Horizon](./HORIZON.md) · [AI Governance Track](../ai-governance/board-paper.md) |

---

## 1. Purpose & Recommended Board Resolutions

Recent shifts in automated, AI-assisted cyber exploitation — paired with December 2026's concurrent wave of breaches across Australian retail, logistics, healthcare, and government — have materially widened the gap between attacker speed and conventional corporate patching cycles.

Management requests that the Board **convene an immediate briefing with our IT / security leadership** *(plus any external Managed Service Provider [MSP], if outsourced)* and approve the following **four resolutions**:

1. **Temporary 12-Month Security Budget Surge:** Approve an uplift to the cybersecurity and resilience budget — **up to 2× baseline (`[Insert A$ current]` → `[Insert A$ proposed]`)** as a targeted, one-off 12-month surge for FY26–27 / CY2027 — strictly ring-fenced to the operational controls in Section 3 *(subject to management's itemised quote at the next ARC meeting)*.
2. **Pre-Authorised Emergency Isolation & Decommissioning:** Grant standing written authority to the CEO and CIO/IT Lead *(plus the relevant `[Operations / Safety Lead]`, where physical safety or essential-service continuity is affected)* to **immediately take exposed, non-safety-critical portals offline** and decommission unauthenticated legacy systems or exposed test environments without waiting for an out-of-session Board meeting.
3. **14-Day Baseline Exposure & Readiness Review:** Direct management to complete the initial pre-checks in Attachment A (including **PHP2Shell** patching, external attack-surface review, helpdesk callback verification, and offline backup restore test) and report back within **14 days** with written answers from our IT / security lead *(and external MSP, if applicable)* to the three questions in Section 4.
4. **Governed AI-Defense Adoption *(if applicable)* & Quarterly Oversight:** Authorise management to apply for vetted defensive AI-security programs (Attachment B, Section 1) subject to sandboxing, authorisation, and data-residency controls, and add the **six-metric cyber dashboard** (Attachment A, Section 6) to quarterly Board/ARC reporting.

---

## 2. Executive Risk Brief: Why Action Cannot Wait

- **Exploitation speed has overtaken manual patching:** Open-source, LLM-driven offensive frameworks (such as **ARTEX**) have compressed vulnerability-to-exploitation windows to **as little as 31 minutes** and reconnaissance-to-administrator compromise to **under three hours** [1], [2]. Meanwhile, two critical unauthenticated remote-code-execution flaws in core PHP (**"PHP2Shell"**, `CVE-2026-109618` and `CVE-2026-109619`, CVSS v4.0 **9.2**, patched October 2026) execute *before* application code or CMS plugins run [3].
- **Correlated supply-chain risk (the "COVID-style" failure mode):** Because Australian organisations share the same underlying open-source software, web stacks, logistics corridors, and third-party vendors, automated exploitation creates **simultaneous, correlated disruption** rather than isolated incidents. In December 2026 alone, Woolworths disclosed an estimated **A\$180 million** one-week sales hit, Australia Post reported an exposed test environment, and the `2027 Dataleaks` extortion campaign claimed **43** mostly Australian organisations across multiple sectors (including healthcare, aged care, and legal services) — alongside concurrent incidents across retail, banking, and government, and a broader OAIC rise in large-scale breaches (667 total notifications in Jan–Jun 2026) [1], [4].
- **Regulation is lagging the threat — but broad accountability already applies:** Australia's recent federal digital statutes take **12 to 25 months** after Royal Assent to bring substantive obligations into force. While upcoming 2027 federal AI-standards legislation targets frontier developers, overlapping duties already apply across most of the economy — not just one regulated industry: general directors' duties (*Corporations Act 2001* `s 180(1)`, plus equivalent charity/not-for-profit, public-sector, and WHS duties), the *Privacy Act 1988* (Commonwealth agencies, private organisations over **A\$3M** turnover, and specified smaller entities regardless of turnover; APPs 1.7–1.9 live 10 December 2026), *Cyber Security Act 2024* Part 3 ransomware-payment reporting (**≥ A\$3M** businesses and SOCI entities), designated assets across **11 sectors** under the *SOCI Act 2018* (from energy, water, communications, transport, and food/grocery to finance, data storage, defence, space, higher education/research, and healthcare), plus sectoral regimes (e.g., APRA CPS 230/234, *Digital Duty of Care Act 2026*), state/territory breach laws, and supplier contracts *(see [Attachment A, Section 6](./infrastructure-plan.md#6-australian-accountability--reporting-frameworks-and-board-kpis) for scope & citations)*.

---

## 3. Recommended Allocation of the 12-Month Surge

The proposed uplift is an **operational surge**, not a compliance-documentation exercise. *(For most mid-market organisations, doubling a lean annual security budget costs far less than a single week of forced downtime or extortion fallout.)*

| Priority Area | Concrete Deliverable | Target Window | Est. Cost (`A$`) |
| :--- | :--- | :---: | :---: |
| **1. 24/7 Monitoring & Response** | Confirm or expand **24/7 detection & response** (internal SOC or external Managed Detection & Response [MDR]) with pre-authorised host-isolation rules *(plus 24/7 IR retainer/surge cover for on-call teams)*. | Days 1–60 | `[Insert]` |
| **2. Perimeter Cleanup & Patching** | Patch **PHP2Shell** (`8.5.12` / `8.4.27` / `8.3.36` / `8.2.35`), **Cisco ASA/FTD** (`CVE-2026-131524`), **ASP.NET/IIS** (`CVE-2026-142748` / `145705`), other VPNs/firewalls, and CMS; shut down exposed test/staging servers & legacy portals. | Days 1–30 | `[Insert]` |
| **3. Identity, Vishing & RMM Controls** | Phishing-resistant MFA (FIDO2/passkeys) for admins & executives; out-of-band helpdesk reset verification; block unsanctioned RMM & bulk-export tools. | Days 1–30 | `[Insert]` |
| **4. Continuity & Recovery** | Immutable/offline **3-2-1-1-0** backups with quarterly isolated restore tests; one tabletop + operational downtime drill *(covering applicable statutory and contractual reporting clocks)*. | Days 1–90 | `[Insert]` |
| **5. AI-Assisted Code Defense *(if building software)*** | Sandboxed threat modelling, deep scanning, and token credits for internally developed/custom software (Attachment B); vendor security checks (Attachment A, Section 4). | Days 15–120 | `[Insert]` |
| **Total 12-Month Surge** | | | **`[Insert Total]`** |

---

## 4. Three Questions for Our IT / Security Lead *(or MSP)* Today

Before accepting an assurance that *"we are covered,"* the Board should request specific, documented answers to:

1. **What has changed in the last 12 months?** Specifically in response to AI-accelerated scanning (31-minute exploit windows) and voice social engineering (vishing) targeting helpdesks [1], [4].
2. **Walk us through a concrete recent vulnerability (e.g., PHP2Shell `CVE-2026-109618` / `109619`):** How did you determine whether we were exposed, whom did you notify, and how many hours elapsed from patch release to verified remediation [3]?
3. **Who owns each decision at 2:00 am on a holiday weekend?** Confirm in writing who isolates hosts, who contacts our cyber insurer / ACSC / applicable regulator / legal counsel, who declares downtime, and what happens if our primary email, a key internal engineer, or an external provider is unavailable.

---

## 5. Note on Frontier-Lab Waitlists & Data Residency

Frontier AI labs (OpenAI **Daybreak**, Anthropic **OSS Scanner / Claude Code Security**, Google **CodeMender / Gemini Titanium**) gate their strongest defensive models behind manual vetting to manage dual-use and liability risk [5]. Management should **apply in parallel across programs using our corporate entity/ABN** (to reduce KYB friction) — and **not wait passively** on restricted-tier approval, since open-source/standard tooling (`@openai/codex-security`, SAST, and baseline cyber controls) delivers immediate protection today. Any cloud-based scanning must exclude personal data, credentials, and regulated records (such as financial, government, or health data — noting overseas inference on some platforms) and run inside ASD-aligned isolated sandboxes [5].

---

## 6. Next Reporting Checkpoints

| Date | Deliverable to Board / ARC |
| :--- | :--- |
| **Day 14 (`[Date]`)** | Confirmation of PHP2Shell/perimeter check, helpdesk callback lock, FIDO2 MFA rollout, and offline backup restore test. |
| **Next ARC (`[Date]`)** | Itemised 12-month surge budget, written IT / security readiness answers (Section 4), and first 6-metric cyber/AI dashboard. |
| **Quarterly (2027)** | Dashboard update, tabletop/downtime drill findings, and tracking against any entity-specific annual obligations *(e.g., the **28 September 2027** Board-approved CIRMP report for designated SOCI assets, or APRA/sectoral resilience attestations)*. |

---

*Public source notes (retrieved 16–17 December 2026; full statutory and technical citations in Attachments A & B): **[1]** December 2026 Australian cyber wave (Woolworths ~A\$180M, Australia Post, ARTEX 31-min window; `arnnet.com.au`, `theguardian.com`, `pm.gov.au`, `straitstimes.com`). **[2]** FBI/IC3 Flash Alert (13 Nov 2026) on ARTEX (< 3-hr recon-to-admin; `ic3.gov`). **[3]** PHP2Shell `CVE-2026-109618` / `CVE-2026-109619` (CVSS v4.0 9.2; patched 21 Oct 2026; `php.net`, `nist.gov`, `datadoghq.com`). **[4]** *Cyber Daily* (15 Dec 2026 — `2027 Dataleaks` claiming 43 mostly Australian organisations): https://www.cyberdaily.au/security/14590-exclusive-aussie-healthcare-provider-forhealth-discloses-cyber-security-incident; ASD *Annual Cyber Threat Report 2025–26*, *Essentials series* (Oct 2026), ACSC Dec 2026 Critical alerts (`CVE-2026-131524`, `142748`, `145705`), & OAIC *NDB Report Jan–Jun 2026*. **[5]** OpenAI Daybreak, Anthropic OSS Scanner, Google Gemini Titanium/Fairwind, and ASD *Securing AI Testing Environments* (Nov 2026) — see Attachment B, Sections 1–2 & 8.*
