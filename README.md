# 📜 MiCA Whitepaper Governance Framework

> **Regulatory Compliance Guidelines, Title II Checklists & Notification Workflows under Regulation (EU) 2023/1114**

![Status](https://img.shields.io/badge/Status-Active%20Framework-blue)
![Regulation](https://img.shields.io/badge/MiCA-Title%20II%20%C2%B7%20Art.%204--15-lightgrey)
![Jurisdiction](https://img.shields.io/badge/Jurisdiction-EU%20%2F%20CNMV%20(Spain)-green)
![License](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey)

---

> [!NOTE]
> **Legal Disclaimer:** This framework is an open-source regulatory engineering resource designed for compliance structuring, internal audit, and educational purposes. It does not constitute formal legal advice. Final whitepaper filings must be reviewed by qualified legal counsel and submitted to the relevant National Competent Authority (NCA), such as the **CNMV** in Spain.

---

## 🎯 Purpose & Scope

Under **Regulation (EU) 2023/1114 (MiCA)**, offerors and persons seeking admission to trading of crypto-assets other than Asset-Referenced Tokens (ARTs) or E-Money Tokens (EMTs) must draft, notify, and publish a compliant **Crypto-Asset White Paper** (Title II, Articles 4–15, and **Annex I**).

This repository provides:

- **Structured Audit Checklists:** Granular verification of mandatory disclosures across Annex I (Parts A–J).
- **Drafting Guidelines:** Governance standards to ensure fair, clear, and non-misleading disclosures, including **ESG / Principal Adverse Impacts** on climate.
- **Visual Notification Workflows:** Step-by-step mapping of the **20-working-day** prior notification window to the NCA (e.g., CNMV) and retail withdrawal rights (Art. 13).

---

## 📋 Title II Core Requirements Summary

| MiCA Provision | Obligation | Key Compliance Threshold / Timeline |
| :--- | :--- | :--- |
| **Art. 4 & 5** | Public Offer / Admission to Trading | Mandatory legal entity status + Whitepaper unless exempt (e.g., < 150 persons/Member State, < EUR 1M/12m, or qualified investors only). |
| **Art. 6 & Annex I** | Whitepaper Content & Form | Must cover Parts A–J (Offeror, Project, Rights, Tech, Risks, and Climate/ESG impacts) in machine-readable format. |
| **Art. 7** | Marketing Communications | Must be clearly identifiable, fair, consistent with the Whitepaper, and include the mandatory MiCA disclaimer. |
| **Art. 8** | NCA Notification | Must be notified to the Competent Authority at least **20 working days** before publication (no prior *ex-ante* approval required for Title II). |
| **Art. 13** | Right of Withdrawal | **14 calendar days** withdrawal period for retail holders (unless admitted to trading prior to purchase). |
| **Art. 14** | Civil Liability | Offerors and management bodies are legally liable for incomplete, unfair, or misleading information. |

---

## 📂 Repository Structure

| File | Description |
| :--- | :--- |
| [`diagrams/authorization-flow.md`](diagrams/authorization-flow.md) | Visual Mermaid workflow for Title II exemptions, NCA notification, and publication. |
| [`checklists/mica-title-ii-checklist.md`](checklists/mica-title-ii-checklist.md) | Exhaustive Annex I (Parts A–J) and Art. 6–14 compliance verification checklist. |
| [`guidelines/whitepaper-drafting-guide.md`](guidelines/whitepaper-drafting-guide.md) | Practical drafting standards, red-flag language, and ESG disclosure rules. |
| [`examples/art-7-marketing-audit-sample.md`](examples/art-7-marketing-audit-sample.md) | Worked example: redlining a marketing campaign against Art. 7(1)(a)–(e), Art. 7(2) and Art. 8(3), with a pre-publication gate. |

---

## 🧭 How to use this framework

| If you are... | Start with |
| :--- | :--- |
| Assessing whether a white paper is required at all | [`diagrams/authorization-flow.md`](diagrams/authorization-flow.md) — exemption check (Art. 4) |
| Auditing a draft before notification | [`checklists/mica-title-ii-checklist.md`](checklists/mica-title-ii-checklist.md) — Annex I, Parts A–J |
| Writing or reviewing the document itself | [`guidelines/whitepaper-drafting-guide.md`](guidelines/whitepaper-drafting-guide.md) — principles and red-flag language |
| Auditing the campaign that goes out *after* publication | [`examples/art-7-marketing-audit-sample.md`](examples/art-7-marketing-audit-sample.md) — Art. 7 redlining matrix and pre-publication gate |

> [!TIP]
> The checklists verify that something is **present**. The drafting guide verifies that
> what is present is **defensible**. Both are needed; neither replaces legal counsel.

---

## ⚠️ Scope Boundaries

This framework covers **Title II only** — crypto-assets other than ARTs and EMTs.

| Regime | Instrument | Covered here |
| :--- | :--- | :--- |
| **Title II** | Other crypto-assets | ✅ Yes |
| **Title III** | Asset-Referenced Tokens (ARTs) | ❌ No — separate authorisation regime |
| **Title IV** | E-Money Tokens (EMTs) | ❌ No — separate authorisation regime |

<!-- TODO: Insertar referencia a los requisitos específicos de Títulos III y IV -->

> [!NOTE]
> **Evidence artefacts.** The figure in `examples/art-7-marketing-audit-sample.md`
> is generated by `scripts/make_art7_visual.py`, not drawn by hand, so the chart and
> the audit table cannot drift apart. Every provision cited in the figure was
> checked against the consolidated text of Regulation (EU) 2023/1114.

---

## 📄 License

[CC BY 4.0](LICENSE) © 2026 Federico Losada Facente — reuse and adapt with attribution.

---

## 📬 Contact

**Federico Losada Facente** — [LinkedIn](https://linkedin.com/in/losadafacentef) · [GitHub](https://github.com/losadaf)
