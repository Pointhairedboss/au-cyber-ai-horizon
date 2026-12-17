# Sector & Jurisdiction Overlays (Opt-In)

← Back to [README](../README.md) · [ontology.yml](../ontology.yml) · [profile.example.yml](../profile.example.yml)

The core repository stays strictly cross-sector so a general reader is never distracted by obligations unique to one industry. **Overlays** are small, composable YAML add-ons that inject extra obligations, role-title substitutions, and controls *only* when matched by a user's `profile.yml` in `scripts/build_profile.py`.

## Maturity Tiers

Every overlay declares a maturity tier so readers know how heavily it has been reviewed:

- **`experimental`** — Proof-of-concept; needs a domain practitioner to review before relying on it.
- **`community`** — Reviewed by at least one domain practitioner with public citations.
- **`verified`** — Maintained by a named domain steward with verified direct-URL citations.

## Current Overlays

| File | Scope | Maturity | Owner |
| :--- | :--- | :---: | :--- |
| [sector-apra-finance.yml](./sector-apra-finance.yml) | APRA-regulated banks, insurers & superannuation trustees (or material service providers) | `experimental` | Unassigned *(help wanted)* |
| [sector-dangerous-goods-ot.yml](./sector-dangerous-goods-ot.yml) | Dangerous goods, Major Hazard Facilities & OT/SCADA environments | `experimental` | Unassigned *(help wanted)* |

## Adopt or Contribute an Overlay

Want to steward an overlay for your sector (e.g., legal/accounting AML/CTF, healthcare/hospital, state/territory public sector, higher education, transport/aviation, or energy)? Open a PR adding `overlays/<sector-or-state>-<name>.yml` (referencing only tags in [ontology.yml](../ontology.yml)) and run `python scripts/check_repo.py`.
