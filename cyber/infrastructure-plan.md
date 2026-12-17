# Baseline Cybersecurity & Infrastructure Uplift Plan

**Operational Plan for Australian Executives, Boards & IT Teams** · **Snapshot:** `v2026.12.1` (17 December 2026) · **Audience:** All organisations *(no software development required)* · **Distribution:** Safe to share publicly *(built exclusively from public sources — see References)*

> [!NOTE]
> **Part of a modular three-document pack:**
> - **Start here (this document — Doc A):** Universal operational and infrastructure controls for *every* organisation (identity, patching, 24/7 monitoring, backups, and vendors).
> - **For teams with code or repositories (Doc B):** [AI-Assisted Code Security Manual](./code-security-plan.md) — hand this to your engineering lead, open-source maintainers, or external web/software agency.
> - **For Board sign-off (Cover):** [Board & ARC Cover Paper](./board-paper.md) *(one-page decision memo with proposed resolutions and budget placeholders)*.
> - **Rolling horizon & policy review:** [Cyber Horizon](./HORIZON.md) · [Unified Horizon](../HORIZON.md) · [Regulatory Outlook](../review-regulatory-outlook.md) · [AI Governance Track](../ai-governance/README.md)

---

## 1. Why Revisit Baseline Controls Now

You do not need to write software — or even deploy AI — to be exposed to the shift that occurred in the second half of 2026. Most Australian organisations run on shared web infrastructure, commercial software, and external suppliers, which is where recent pressure has concentrated:

- **Faster exploitation windows:** Open-source, LLM-driven offensive frameworks (such as **ARTEX**) have compressed reported vulnerability-to-exploitation windows to **as little as 31 minutes** and reconnaissance-to-administrator compromise to **under three hours** [1], [2]. Standard 48-hour or monthly manual patching cycles cannot reliably keep pace on internet-facing systems.
- **Correlated supply-chain exposure:** Like pandemic disruptions, the practical risk is not that every system fails at once, but that **shared, just-in-time dependencies come under strain simultaneously**. December 2026 saw an estimated **A\$180 million** one-week sales impact at Woolworths, an exposed test environment at Australia Post, **43** mostly Australian organisations claimed by the `2027 Dataleaks` extortion campaign (heavily weighted toward healthcare, aged care, and legal services), and concurrent incidents across retail, banking, and government [1], [3].
- **Mid-market organisations sit in the exposed middle:** In ASD's *Annual Cyber Threat Report 2025–26* (October 2026), phishing remained a dominant vector (**39%** of analysed incidents), voice social engineering (vishing) targeting helpdesks rose, and average self-reported losses for **medium businesses jumped 45% to A\$141,300** — nearly matching large businesses at **A\$148,100** [4]. In the OAIC's January–June 2026 data-breach report, overall notification counts stayed nearly flat (667), while **large-scale breaches increased sharply** (149 of 667 in health, the largest single sector, and 518 across other sectors) [5].
- **Encryption is no longer the main lever:** Many December 2026 incidents prioritised **data theft, single-account compromise, and public countdown clocks** rather than locking up computers — meaning backups alone do not protect you if identity controls and data access are weak [3].
- **Regulation moves slower than tooling:** Recent Australian federal digital statutes have taken **12 to 25 months** after Royal Assent to bring substantive obligations into force. While further federal AI standards are expected to be introduced in 2027, day-to-day protection over the coming year rests on operational hygiene inside individual organisations.

**Executive action:** Schedule a working session with your IT or security lead *(and external Managed Service Provider [MSP], if outsourced)* to review the checklists below. For lean teams, consider approving a **temporary, 12-month uplift to the security budget — roughly double baseline spend for a year** — tied strictly to the concrete capabilities in Section 3 rather than paperwork, alongside clear pre-authorisation to isolate exposed systems without delay.

---

## 2. Priority Checks: First 14 Days

These controls target the exact entry points seen across late-2026 Australian incidents (exposed web/test servers, voice social engineering, stolen credentials, and unsanctioned remote tools). Most require little or no new software spend.

1. **Verify PHP is patched against "PHP2Shell" (and check ASP.NET/IIS & VPNs):** Two critical, unauthenticated remote-code-execution flaws in the core PHP engine — **CVE-2026-109618** and **CVE-2026-109619** (CVSS v4.0 **9.2**, active exploitation reported prior to disclosure) — execute **before** WordPress, Drupal, Laravel, MediaWiki, or application-level plugins run [6]. Confirm every PHP server, cPanel host, and container image is on at least **8.5.12**, **8.4.27**, **8.3.36**, or **8.2.35** (or a vendor-backported OS package, released 21 October 2026) [6]. Confirm current patches on **ASP.NET / IIS**, VPN gateways, firewalls, and CMS plugins [1].
2. **Audit your external footprint and remove exposed test servers:** List every public-facing IP, domain, portal, remote-access gateway, website, and staging server. Close exposed remote-desktop or database ports (RDP, SMB, SSH), retire unauthenticated legacy portals, and move **all** test/staging servers off the public internet. **Prohibit real customer, client, employee, or other personal/sensitive data inside test and training environments** (use synthetic or formally de-identified data only).
3. **Lock down helpdesk password and MFA resets:** Because attackers routinely impersonate staff by phone to reset credentials or MFA [3], [4], require **out-of-band identity verification** (for example, a callback to a manager on a pre-recorded directory number, or live video plus photo ID) — including for temporary, after-hours, or outsourced MSP helpdesk staff. Never reset MFA from an inbound phone call or email alone.
4. **Enforce phishing-resistant MFA on high-value accounts:** Roll out **FIDO2 hardware keys or passkeys** (replacing SMS or push-approval prompts) for **(a)** IT, domain, cloud, and backup administrators, **(b)** executives, **(c)** VPN and remote access, **(d)** corporate email, and **(e)** HR, payroll, and finance systems.
5. **Block unsanctioned remote-access (RMM) and bulk-transfer tools:** Social-engineering-led extortion groups commonly trick staff into installing legitimate remote-support tools (such as **AnyDesk, Quick Assist, Zoho Assist, TeamViewer, ScreenConnect, or RustDesk**) and extracting files with **Rclone** or **WinSCP** [3]. Keep **one** approved support tool and block the rest — plus unsanctioned bulk cloud uploads — on standard workstations.
6. **Remove always-on vendor remote access and self-service OAuth:** Disable unattended vendor VPNs, shared accounts, and dormant contractor logins; switch vendors to ticketed, time-limited access. Disable self-service *"Sign in with Microsoft / Google"* app consent so staff cannot connect unvetted third-party or AI apps to corporate email and files without IT approval.
7. **Test one offline, immutable backup restore:** Do not rely on automated "backup succeeded" emails. Restore a real sample of **identity (e.g., Active Directory) and your core business system** into an isolated environment, and confirm backup consoles use **separate, non-domain administrator credentials** protected by MFA.
8. **Register for free threat alerts and print offline contacts:** Join **ASD's free Cyber Security Partnership Program** (`cyber.gov.au`) for timely advisories and indicators. Keep a **printed** sheet of incident contacts (internal executives, IT lead, MSP if used, cyber-insurer 24/7 incident-response hotline, legal counsel, ACSC, and any applicable regulator) stored physically offline in case email or chat goes down.

---

## 3. The 90-Day to 12-Month Operational Uplift

Once immediate exposure is closed, direct the 12-month uplift across four durable layers:

| Pillar | Concrete Controls | Target Horizon |
| :--- | :--- | :---: |
| **1. 24/7 Detection & Response** | Confirm or establish **24/7 monitoring and response** — either an **internal SOC** (with sustainable on-call/surge cover) or an external **Managed Detection & Response (MDR)** service — with **pre-authorised host-isolation rules** (distinguishing standard corporate PCs from safety-critical or operational systems). Pre-verify a 24/7 incident-response retainer or cyber-insurer panel. | Days 1–60 |
| **2. Identity, Least Privilege & Baseline Hygiene** | Remove local administrator rights from standard workstations. Restrict bulk data exports and USB mass storage (limiting what a **single compromised account** can access). Automate **joiner–mover–leaver (JML)** offboarding so departing staff, contractors, and seasonal workers lose access immediately. Audit shared folders before enabling enterprise AI assistants (e.g., Copilot) so over-broad permissions do not expose HR, legal, or sensitive records. Target **ASD Essential Eight Maturity Level 1** across corporate IT, progressing to **ML2** on internet-facing and admin assets. | Days 15–120 |
| **3. Segmentation & Automated Patching** | Separate networks into distinct zones: *(a)* Corporate IT, *(b)* Core Operational / Critical Systems, *(c)* Operational Technology (OT) / legacy / IoT devices, *(d)* Non-production / test, and *(e)* Guest & BYOD Wi-Fi. Restrict lateral movement from Corporate IT (where phishing lands) into core/OT zones. Automate patching on **non-safety-critical, internet-facing IT**; for legacy or safety-critical devices that cannot be rebooted or patched automatically, document compensating controls (network isolation, virtual patching/WAF/IPS, brokered vendor access). | Days 30–180 |
| **4. Recovery, Testing & Third-Party Risk** | Move to **3-2-1-1-0 backups** (3 copies, 2 media types, 1 offsite, **1 immutable/offline**, **0 errors** verified by quarterly restore tests) with tested recovery times and **paper/manual downtime drills**. Tier your top 20 third-party vendors (including HR/payroll, billing, ERP, website hosting, managed IT, and SaaS), requiring MFA, **just-in-time (JIT)** remote access, and **≤ 24-hour** breach-notification clauses (faster if you face a shorter statutory or prudential clock, such as a 12-hour SOCI obligation). Run an annual external/internal penetration test (covering public websites) and an authorised **helpdesk vishing exercise**. | Days 60–365 |

---

## 4. If You Buy Software Instead of Building It (Bridge to Doc B)

Even if you own zero source-code repositories, you inherit the security of your SaaS vendors, bespoke portal developers, and web agencies.

- **If you build any software in-house** (including a custom customer portal, integration, or internal web app): hand [Doc B: AI-Assisted Code Security Manual](./code-security-plan.md) directly to your engineering lead.
- **If you buy software or use a web agency:** ask your vendor three plain questions alongside their next renewal or security review:
  1. How do you scan your own code and third-party dependencies (such as PHP or open-source libraries), and how quickly do you patch critical engine-level CVEs?
  2. Have you enabled any **embedded AI features** in our product over the past 12 months — are they opt-in/opt-out, where does processing occur (in Australia or overseas), and is our data used for model training?
  3. How quickly will you notify us of a confirmed or suspected security incident affecting our data (aim for **≤ 24 hours**, or **≤ 4–8 hours** if you are subject to a 12-hour SOCI critical-incident clock or tight prudential/contractual tolerance)?

---

## 5. Three "Trust, But Verify" Questions for Your IT Team *(or External MSP)*

When an executive hears *"we are covered"* — whether from an **internal IT/security team** or an **external MSP** — ask for specific, written answers to three questions:

1. **What has changed in the last 12 months?** Specifically in response to AI-accelerated scanning (31-minute exploit windows) and voice social engineering targeting helpdesks [1], [4].
2. **Walk us through a concrete recent vulnerability (e.g., PHP2Shell `CVE-2026-109618` / `109619`):** How did you verify whether we were exposed, who was notified, and how long did it take from patch release to confirmed remediation [6]?
3. **Who owns each decision at 2:00 am on a holiday weekend?** Confirm a written RACI covering host isolation, backups, cyber insurer, ACSC/regulator notice, and communications — and confirm what happens if primary email, a key internal engineer, or an external provider is unavailable.

---

## 6. Australian Accountability & Reporting Frameworks (and Board KPIs)

### Key Frameworks & Breadth of Application (Confirm With Legal Counsel)

Cybersecurity accountability in Australia does not sit with any single regulated industry. Overlapping obligations apply across most mid-to-large businesses, government bodies, critical-infrastructure operators, and — by contract — their smaller suppliers. Confirm your entity's exact thresholds and exemptions with legal counsel:

| Framework | Who Is Covered (Breadth of Application) | Key Obligations & Reporting Clocks |
| :--- | :--- | :--- |
| **General Governance & Safety Duties** *(Corporations Act 2001 `s 180(1)`, NFP/public-sector duties, WHS)* | **Broadest layer:** company directors and officers generally *(plus charity responsible people under ACNC governance standards and public-sector boards)*; WHS laws wherever cyber disruption creates physical-safety risk (e.g., manufacturing, utilities, transport, mining, healthcare). | Duty of care and diligence covers overseeing foreseeable, material cyber risk, resilience, and third-party dependencies — even below statutory turnover thresholds *(plus continuous-disclosure or AFSL `s 912A` obligations for listed or licensed entities)* [7]. |
| ***Privacy Act 1988* (Cth)** *(APPs & NDB scheme)* | **Economy-wide (above threshold + carve-ins):** Commonwealth agencies, private-sector organisations with **over A\$3M** annual turnover, **and** specified smaller entities regardless of turnover (including businesses trading in personal information, Commonwealth contractors, credit reporting bodies, AML/CTF reporting entities, and health service providers), plus TFN recipients and voluntary opt-ins [8]. | Take reasonable steps to protect personal information (APP 11). **Notifiable Data Breaches (NDB):** assess suspected eligible breaches promptly (up to 30 days) and notify OAIC and affected individuals *(Tranche 2 exposure draft proposes tightening to 72 hours)*. **APPs 1.7–1.9** (automated decision-making privacy-policy disclosures) commenced **10 December 2026** [8]. |
| ***Cyber Security Act 2024* (Cth)** *(No. 98, 2024)* | **Part 3:** entities carrying on a business in Australia with **≥ A\$3M** prior-FY turnover, **plus** SOCI Part 2B responsible entities regardless of turnover *(excludes Commonwealth and State bodies unless independently captured as SOCI entities)*. **Part 4:** voluntary, open broadly [9]. | **Part 3 (live 30 May 2025):** **72-hour** mandatory report to ASD (`cyber.gov.au`) after making — or learning a third party made — a ransomware/extortion payment (including non-monetary benefits). **Part 4 (`s 36`):** statutory **Limited Use** protections for voluntary incident sharing with the National Cyber Security Coordinator [9]. |
| ***Security of Critical Infrastructure (SOCI) Act 2018* (Cth)** | **11 sectors (designated asset classes only):** *communications, data storage or processing, defence industry, energy, financial services and markets, food and grocery, healthcare and medical, higher education and research, space technology, transport,* and *water and sewerage* [10]. | **Part 2B:** **12-hour** notice for critical cyber incidents (significant impact on availability) and **72-hour** notice for other relevant incidents to ACSC. **Part 2A (CIRMP, `LIN 23/006`):** where an asset class is designated under the risk-management rules, maintain an all-hazards program (cyber, physical, personnel, supply chain) and lodge an annual Board-approved report within 90 days of FY end (**28 September** for a 30 June FY) [10]. |
| **Sector-Specific Prudential & Digital Regimes** | **Industry- or service-specific** (layered on top of baseline laws): e.g., **APRA-regulated** banks, insurers, and superannuation trustees; covered online/generative-AI services under the *Online Safety Amendment (Digital Duty of Care) Act 2026*; telecommunications, defence-supply, and healthcare-specific regulators [11]. | E.g., **APRA CPS 234** (notify APRA **≤ 72 hours** of material info-sec incidents) and **CPS 230** (live 1 July 2025; operational risk & material service providers; **≤ 72 hours** for material incidents, **≤ 24 hours** for critical-operation disruptions outside tolerance levels). *Digital Duty of Care Act 2026* Sch. 2 commences **2 December 2027** [11]. |
| **State & Territory Privacy / Breach Schemes** | **Public sector, councils, universities & bound contractors:** state/territory agencies, local governments, public universities, state-owned corporations, and contracted service providers where bound by statute or contract [12]. | Schemes vary by jurisdiction — e.g., **NSW** (*PPIP Act 1998* Pt 6A MNDB, active), **QLD** (*IP Act 2009* Ch 3A; state agencies July 2025, local governments July 2026), and **WA** (*PRIS Act 2024*; notifiable information breach scheme commencing **1 January 2027**). Private entities outside government contracts generally remain under the federal *Privacy Act* [12]. |
| **Contractual & Supply-Chain Accountability** | **Every organisation (including < A\$3M SMEs):** even when exempt from a statute, suppliers serving enterprises, governments, banks, or SOCI operators inherit strict duties by contract — alongside cyber-insurance policy conditions and card-payment rules (PCI DSS). | Typical flow-down obligations include **≤ 4–24 hour** incident notice, MFA and patching baselines, audit rights, subcontractor restrictions, and Australian data-residency clauses. |

### Six Plain-English Quarterly Board KPIs
1. **Phishing-resistant MFA:** `%` of admins, executives, remote access, email, and HR/finance accounts on FIDO2/passkeys (target: **100%** of admins and executives) + latest helpdesk vishing-test result.
2. **External patch velocity:** Median time to patch critical CVEs on *internet-facing, non-safety-critical* IT (target: **≤ 48 hours**, automated faster for actively exploited CVEs) + `%` of unpatchable legacy/OT systems with documented compensating controls.
3. **24/7 monitoring coverage:** `%` of managed servers and endpoints reporting into the 24/7 SOC or MDR (target: **≥ 95%**).
4. **Backup & recovery readiness:** Date and outcome of the latest **isolated offline backup restore** (quarterly) and operational downtime/tabletop drill (every 6–12 months).
5. **Single-account & AI exposure:** `%` of users without local admin rights; confirmation that no real personal data sits in test environments; count of approved vs. unvetted AI/SaaS apps detected.
6. **Vendor exposure:** `%` of Tier-1 vendors on JIT-only remote access (target: **100%**) and `%` with a verified breach-notification SLA.

---

## 7. References (Public Sources)

> Public sources retrieved **16–17 December 2026**. Operational guidance only — confirm entity-specific statutory obligations with legal counsel.

- **[1]** December 2026 Australian cyber wave (Woolworths ~A\$180M one-week sales hit, Australia Post exposed test environments, concurrent retail/banking/government incidents, ARTEX 31-minute exploitation window, ASP.NET/IIS targeting) (`arnnet.com.au`; `theguardian.com`; `pm.gov.au`; `straitstimes.com`).
- **[2]** FBI / Internet Crime Complaint Center (IC3) Flash Alert (13 November 2026) and December 2026 PSA on ARTEX (reconnaissance-to-admin compressed to under 3 hours) (`ic3.gov`; `syncx.net.au`).
- **[3]** *Cyber Daily* (15 December 2026 — `2027 Dataleaks` claiming 43 mostly Australian organisations): https://www.cyberdaily.au/security/14590-exclusive-aussie-healthcare-provider-forhealth-discloses-cyber-security-incident; Silent Ransom Group / Luna Moth RMM & exfiltration tooling context (`provendata.com`; `checkpoint.com`).
- **[4]** ASD/ACSC, *Annual Cyber Threat Report 2025–26* (27 October 2026 — phishing 39%, helpdesk vishing, medium-business average loss A\$141,300 [+45%], large-business A\$148,100) (`asd.gov.au`; `cyber.gov.au`; `business.gov.au`).
- **[5]** OAIC, *Notifiable Data Breaches Report: January to June 2026* (October 2026 — 667 notifications; rise in large-scale breaches; health #1 sector with 149 notifications) (`oaic.gov.au`).
- **[6]** PHP Group / Datadog / watchTowr / NVD, **CVE-2026-109618** and **CVE-2026-109619** ("PHP2Shell", CVSS v4.0 9.2; unauthenticated RCE in PHP core engine; patched **21 October 2026** in PHP **8.5.12, 8.4.27, 8.3.36, 8.2.35**) (`php.net`; `nist.gov`; `datadoghq.com`; `watchtowr.com`).
- **[7]** *Corporations Act 2001* (Cth) `s 180(1)` (directors' and officers' duty of care and diligence) and `s 912A` (AFSL obligations) as applied to cyber resilience; AICD & legal/regulatory governance guidance (`aicd.com.au`; `cyber.gov.au`; `hallandwilcox.com.au`), alongside equivalent charity/public-sector governance duties and WHS laws.
- **[8]** *Privacy Act 1988* (Cth) (APP entities, over-A\$3M threshold, small-business exceptions including trading in personal information, Commonwealth contractors, credit reporting, AML/CTF reporting entities, and health service providers; NDB scheme) (`oaic.gov.au`); *Privacy and Other Legislation Amendment Act 2024* (Cth) (No. 128, 2024; APPs 1.7–1.9 commenced 10 December 2026) (`oaic.gov.au`); Attorney-General's Department, *Privacy Amendment (Personal Data Protection) Bill 2026* exposure draft (31 August 2026) (`ag.gov.au`).
- **[9]** *Cyber Security Act 2024* (Cth) (No. 98, 2024) & *Cyber Security (Ransomware Payment Reporting) Rules 2025* (Pt 3 72-hour ransomware-payment reporting commenced 30 May 2025; ≥ A\$3M reporting business entities + SOCI Pt 2B entities; excludes Commonwealth/State bodies unless SOCI; Pt 4 `s 36` Limited Use) (`homeaffairs.gov.au`; `cyber.gov.au`; `cisc.gov.au`; `minterellison.com`).
- **[10]** *Security of Critical Infrastructure Act 2018* (Cth) — 11 critical infrastructure sectors and designated asset classes, Part 2B (12-hour/72-hour reporting), and Part 2A CIRMP Rules `LIN 23/006` (annual Board-approved report within 90 days of FY end, i.e., 28 September for a 30 June FY) (`cisc.gov.au`; `mallesons.com`).
- **[11]** APRA Prudential Standards **CPS 234** (*Information Security*, ≤ 72-hour material incident notice) and **CPS 230** (*Operational Risk Management*, commenced 1 July 2025; ≤ 72-hour material incident notice and ≤ 24-hour tolerance-level disruption notice) (`apra.gov.au`); *Online Safety Amendment (Digital Duty of Care) Act 2026* (Cth) (No. 117, 2026; Sch. 2 commences 2 December 2027).
- **[12]** State and territory public-sector breach schemes: NSW *Privacy and Personal Information Protection Act 1998* Pt 6A (MNDB, active) (`nsw.gov.au`); QLD *Information Privacy Act 2009* Ch 3A (state agencies July 2025; local governments July 2026) (`oic.qld.gov.au`; `statements.qld.gov.au`); WA *Privacy and Responsible Information Sharing Act 2024* (IPPs July 2026; notifiable information breach scheme commencing 1 January 2027) (`wa.gov.au`).
