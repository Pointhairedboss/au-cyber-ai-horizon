# AI Governance Vendor Notes

**Supplementary page for the AI Governance Track**

← Back to [AI Governance Track](./README.md) · [AI Adoption & Governance Plan](./ai-adoption-plan.md) · [AI Builder & Agent Governance Plan](./ai-builder-plan.md)

---

## About this page

This page lists vendors that offer tooling relevant to the controls in the AI Governance Track. It is optional and does not change any recommendation in the plans.

- Entries are **facts supplied by the vendors**, not endorsements, rankings or recommendations. Each entry carries an evidence label (`confirmed`, `claimed`, `proposed` or `forecast`, as defined in [CONTRIBUTING.md](../CONTRIBUTING.md)) and a disclosure line.
- Readers must **verify every claim** themselves, including through contract terms, independent assurance reports and a trial against their own data and systems.
- **Mapped does not mean compliant or certified.** A product that maps a framework into its settings does not make an organisation compliant with it, and does not mean any body has certified the product against it.
- Vendor-supplied entries are limited to factual descriptions. Pricing, customers, performance figures and comparisons are out of scope.

---

## Mirror Security

| Field | Details |
| :--- | :--- |
| **Evidence label** | `claimed` (supplied by the vendor; not independently verified) |
| **Disclosure** | Entry supplied by a Mirror Security employee |
| **Company** | Dublin, Ireland; founded 2024; University College Dublin spin-out |
| **Website** | https://mirrorsecurity.io |
| **Company assurance** | SOC 2 Type 1, as shown on the vendor's website; SOC 2 Type 2 in progress, as stated by the vendor |

### Products

- **VectaX:** homomorphic encryption for AI inference, retrieval, vectors and memory.
- **AgentIQ:** AI agent identity, tool controls and a Policy Engine, in which customers write rules in natural language.
- **DiscoveR:** continuous AI red teaming.

### Deployment options

SaaS, customer VPC, sovereign region or air-gapped.

### Security and AI standards

Mapped in the Policy Engine catalog:

- ISO/IEC 27001 (a product mapping, not a certification of Mirror Security)
- ISO/IEC 42001:2023
- MITRE ATLAS
- MITRE ATT&CK
- NIST AI Risk Management Framework 1.0, with the NIST AI 600-1 Generative AI Profile
- NIST Cybersecurity Framework 2.0
- OWASP Top 10 for LLM Applications 2025

Stated on the vendor's public website, but not in the catalog:

- OWASP Agentic Security Initiative
- OWASP GenAI DSGAI 2026

### Regulatory frameworks mapped in the Policy Engine catalog

- European Union: EU AI Act; GDPR
- United States: HIPAA
- Singapore: Model AI Governance Framework for Agentic AI; Model AI Governance Framework for Generative AI; PDPA; PDPC AI advisory guidelines
- India: DPDP Act 2023; DPDP Rules 2025; RBI FREE-AI (a committee report, not a regulation)
- United Arab Emirates: AI Ethics Principles and Guidelines; Personal Data Protection Law

### Australian frameworks

No Australian framework is mapped in the catalog. Customers can write custom policies that support parts of the sources below. A runtime policy can support only part of each source, and none of them is met by a tool alone. The right-hand column lists duties that stay with the organisation whatever tool it uses. Source details were checked against the issuers' pages on 17 December 2026.

| Framework (issuer, date) | What a custom runtime policy can support | What stays with the organisation |
| :--- | :--- | :--- |
| [*Agentic AI harnesses*](https://www.cyber.gov.au/publication/agentic-ai-harnesses) (ASD/ACSC, published 11 September 2026) | Least privilege, approval gates, monitoring | Approved use cases, data classification, harness selection and validation, accountability |
| [*Careful adoption of agentic AI services*](https://www.cyber.gov.au/publication/careful-adoption-of-agentic-ai-services) (ASD/ACSC and international partners, published 1 May 2026, last reviewed 11 December 2026) | Scoped agent access, monitoring | Risk assessment, threat modelling, starting with low-risk tasks, human control |
| [*AI considerations within the Essentials*](https://www.cyber.gov.au/essentials/publication/ai-considerations-within-the-essentials) (ASD/ACSC, published 15 October 2026) | Agent identity scoping, indirect prompt injection checks, data leak prevention | Executive accountability, validation of AI outputs |
| [*Policy for the responsible use of AI in government*, version 2.1](https://www.digital.gov.au/ai/ai-in-government-policy) (DTA, 21 October 2026; applies to non-corporate Commonwealth entities, with some exceptions) | An agent inventory and logs can feed the use case register | Accountable officials, transparency statements, training, impact assessments; the tool meets no mandatory requirement by itself |
| [*Guidance for AI adoption: implementation guidance*](https://www.ai.gov.au/staying-safe-and-responsible/essential-ai-practices/guidance-ai-adoption-implementation-guidance) (National AI Centre; page shows published 5 May 2026; voluntary) | Pause, guardrails, tool and system access controls, records | Accountability, impact assessment, training, decommissioning |
| [*Guidance on privacy and the use of commercially available AI products*](https://www.oaic.gov.au/privacy/privacy-guidance-for-organisations-and-government-agencies/guidance-on-privacy-and-the-use-of-commercially-available-ai-products) (OAIC, published 21 October 2024, updated 17 January 2025) | Personal data leak prevention | Privacy assessment, human oversight |
| [*Privacy Act 1988* automated decision transparency duty](https://www.oaic.gov.au/news/media-centre/new-ai-transparency-rule-gives-australians-greater-control-over-their-data) (OAIC announcement; in force from 10 December 2026) | Decision logs can help the organisation to describe its automated decisions | Writing and publishing the privacy policy content; the tool cannot meet this duty |

---

*To suggest a correction, use the [issue forms](https://github.com/Pointhairedboss/au-cyber-ai-horizon/issues/new/choose).*
