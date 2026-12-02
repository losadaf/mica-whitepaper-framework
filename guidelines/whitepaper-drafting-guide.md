# ✍️ MiCA Whitepaper Drafting & Governance Guide

> [!IMPORTANT]
> **Civil Liability Warning (Art. 14 MiCA):** Offerors and members of their management body are civilly liable to crypto-asset holders for any loss suffered due to incomplete, unfair, unclear, or misleading information in the whitepaper.

---

## 1. Core Drafting Principles (Art. 6(2))

Every section of a Title II Whitepaper must adhere to four non-negotiable standards:

1. **Fairness & Clarity:** Avoid overly dense technical jargon without plain-language explanations. Retail holders must be able to understand the risks and rights attached to the token.
2. **Consistency:** Terminology, token supply figures, and timelines must match across the Summary, Annex I sections, and all Marketing Communications (Art. 7).
3. **No Implicit Regulatory Endorsement:** Never state or imply that the NCA (e.g., CNMV or ESMA) has "approved" or "endorsed" the crypto-asset or the whitepaper.
4. **Machine-Readability:** Structure tables, metadata, and headings cleanly to facilitate automated parsing and ESMA register ingestion.

---

## 2. Red-Flag Language to Avoid

| Prohibited / High-Risk Framing | Compliant Alternative |
| :--- | :--- |
| *"Guaranteed returns / Risk-free staking yield"* | *"Variable network rewards subject to protocol parameters and slashing risks."* |
| *"Approved by the CNMV under MiCA"* | *"Notified to the CNMV in accordance with Article 8 of Regulation (EU) 2023/1114; notification does not constitute approval."* |
| *"100% secure smart contracts"* | *"Smart contracts have undergone third-party security audits; residual technological and zero-day risks remain."* |
| *"Eco-friendly / Zero carbon footprint"* | *"Consensus mechanism energy consumption and estimated GHG metrics are disclosed in Part J per ESMA RTS."* |

<!-- TODO: Insertar ejemplos adicionales de lenguaje de alto riesgo por sección del Anexo I -->

---

## 3. ESG & Sustainability Disclosures (Annex I, Part J)

Under MiCA, environmental transparency is mandatory for all public offers:

- **Consensus Mechanism:** Clearly identify whether the underlying DLT uses Proof-of-Work (PoW), Proof-of-Stake (PoS), or a hybrid model.
- **Quantitative Indicators:** Disclose annual energy consumption (kWh) and Scope 1/2/3 GHG emissions estimates where applicable, following **ESMA Regulatory Technical Standards (RTS)**.
- **Methodology Transparency:** Cite the data sources and estimation methodologies used to calculate environmental impact.

<!-- TODO: Insertar plantilla de tabla de indicadores ambientales -->

---

## 4. Post-Publication & Modification Protocol (Art. 12)

If any **significant new factor, material mistake, or material inaccuracy** arises after publication:

1. **Immediate Drafting:** Prepare a modified crypto-asset whitepaper (and modified marketing communications if affected).
2. **Re-Notification:** Notify the NCA at least **7 working days** before publishing the modified version, explaining the reasons for the update.
3. **Holder Notification:** Publish the updated version on the offeror's website with a clear timestamp and notify known holders where applicable.

> [!NOTE]
> The 7-working-day re-notification window under Art. 12 is shorter than the 20 working
> days required for the original notification (Art. 8), but it is not optional — the
> amended document cannot be published before it elapses.

---

## 5. Related Documents

- [`../README.md`](../README.md) — framework overview and requirements summary
- [`../checklists/mica-title-ii-checklist.md`](../checklists/mica-title-ii-checklist.md) — article-by-article verification
- [`../diagrams/authorization-flow.md`](../diagrams/authorization-flow.md) — notification workflow
