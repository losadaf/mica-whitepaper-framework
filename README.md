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
| Unsure whether the asset is Title II, an ART or an EMT | [Where Title III and Title IV diverge](#-where-title-iii-and-title-iv-diverge) — authorisation vs notification |
| Auditing a draft before notification | [`checklists/mica-title-ii-checklist.md`](checklists/mica-title-ii-checklist.md) — Annex I, Parts A–J |
| Writing or reviewing the document itself | [`guidelines/whitepaper-drafting-guide.md`](guidelines/whitepaper-drafting-guide.md) — principles and red-flag language |
| Auditing the campaign that goes out *after* publication | [`examples/art-7-marketing-audit-sample.md`](examples/art-7-marketing-audit-sample.md) — Art. 7 redlining matrix and pre-publication gate |

> [!TIP]
> The checklists verify that something is **present**. The drafting guide verifies that
> what is present is **defensible**. You need both, and neither one replaces a lawyer.

---

## 🔀 Where Title III and Title IV diverge

The checklists in this repository do **not** apply to ARTs or EMTs, and that is deliberate: the two regimes replace the Title II logic with an **authorisation** logic. The differences are structural, not cosmetic.

| Dimension | Title II — other crypto-assets | Title III — ARTs (Art. 16–47) | Title IV — EMTs (Art. 48–58) |
| :--- | :--- | :--- | :--- |
| **Who may offer** | Any legal person (Art. 4) | Only the **issuer**, authorised under Art. 21 — or a credit institution under Art. 17 (Art. 16) | Only a **credit institution or an e-money institution** (Art. 48(1)(a)) |
| **NCA gate** | Notification, **no prior approval** (Art. 8(3)) | **Ex-ante authorisation required** (Art. 16, 20–21) | Authorisation as CI/EMI, then notified white paper (Art. 48) |
| **White paper** | Annex I (Parts A–J) | **Annex II** (Art. 19) — adds reserve-of-assets disclosure | **Annex III** (Art. 51) — no reserve chapter |
| **Marketing** | Art. 7 (a)–(e), no prior approval | **Art. 29** — same (a)–(d), **no 7(1)(e) disclaimer**, but adds a redemption-right statement (29(2)), website publication (29(3)) and no pre-publication marketing (29(6)) | **Art. 53** — mirrors Art. 29, plus redemption **at par value** (53(2)) |
| **Backing** | None required | **Reserve of assets**, legally segregated (Art. 36–38) | Funds received exchanged 1:1, safeguarded (Art. 49, 54) |
| **Redemption** | N/A | Permanent right of redemption (Art. 39) | At any time **and at par value** (Art. 49(4)) |
| **Interest** | Permitted | **Prohibited** (Art. 40) | **Prohibited** (Art. 50) |
| **Significant-token regime** | N/A | Art. 43–45 | Art. 56–58 |

> [!IMPORTANT]
> **The most common cross-title error** is assuming Art. 7(1)(e) applies to ARTs and EMTs. It does not: Arts. 29 and 53 list their own requirements and **omit the "not reviewed or approved by any competent authority" statement**. Copying a Title II marketing disclaimer onto an ART campaign is not merely unnecessary — it is factually wrong, because an ART white paper *has* been approved.
>
> The mirror-image error is applying the Title II "no prior approval" rule to ARTs. There, approval is the whole point.

### Minimum document set per title

| Title | White paper content | Marketing rules | Authorisation dossier |
| :--- | :--- | :--- | :--- |
| **II** | Annex I | Art. 7 | — (notification only) |
| **III** | Annex II (Art. 19) | Art. 29 | Art. 18–21 |
| **IV** | Annex III (Art. 51) | Art. 53 | CI/EMI licence + Art. 48 |

> [!NOTE]
> **Scope of this repository.** The audit checklists, drafting guidelines and worked
> examples here implement **Title II**. The table above exists so a reader can
> identify quickly whether their asset belongs in this framework at all — many
> projects discover they are an ART or an EMT only after reading Art. 16 or 48.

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
