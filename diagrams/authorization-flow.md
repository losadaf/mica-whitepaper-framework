# MiCA Title II Notification & Publication Workflow

> [!IMPORTANT]
> **Key Regulatory Distinction:** Unlike ARTs (Title III) and EMTs (Title IV), **Title II crypto-asset white papers do not require prior approval** from the National Competent Authority (NCA). However, **prior notification (20 working days)** is mandatory under Article 8.

---

## End-to-End Compliance Decision Tree

```mermaid
flowchart TD
    A["Crypto-Asset Project\n(Non-ART / Non-EMT)"] --> B{"Exempt under Art. 4(2) / 4(3)?\n(<150 persons, <EUR 1M, qualified investors only)"}
    B -->|Yes| C["Exempt from Whitepaper\n(Subject to general AML & Consumer Law)"]
    B -->|No| D["Draft Whitepaper\n(Art. 6 & Annex I Parts A–J)"]
    D --> E["Prepare Marketing Comms\n(Art. 7 Consistency Check)"]
    E --> F["Notify NCA (e.g., CNMV)\n(Art. 8: >= 20 Working Days Prior)"]
    F --> G["Publish Whitepaper & Comms\n(Art. 9: Machine-Readable Format)"]
    G --> H["Enable 14-Day Retail\nWithdrawal Right (Art. 13)"]
    H --> I{"Material Change?\n(Art. 12)"}
    I -->|Yes| F
    I -->|No| J["Ongoing Governance &\nESMA Register Monitoring"]
```

<!-- TODO: Insertar notas de lectura del flujo (plazos, exenciones acumulables) -->

---

## Reading the flow

| Step | Article | Timing constraint |
| :--- | :--- | :--- |
| Exemption check | Art. 4(2) / 4(3) | Before any drafting effort |
| Draft white paper content | Art. 6 + Annex I | — |
| Marketing consistency | Art. 7 | Before publication |
| NCA notification | Art. 8 | ≥ 20 working days prior |
| Publication | Art. 9 | Machine-readable format |
| Withdrawal right | Art. 13 | 14 calendar days |
| Material change loop | Art. 12 | Re-notification of amended paper |

> [!WARNING]
> The loop back from Art. 12 to Art. 8 is the step most often missed in practice: an
> amendment to a published white paper is not an internal edit — it restarts the
> notification clock.

---

## Related Documents

- [`../README.md`](../README.md) — framework overview and requirements summary
- [`../checklists/mica-title-ii-checklist.md`](../checklists/mica-title-ii-checklist.md) — article-by-article verification
- [`../guidelines/whitepaper-drafting-guide.md`](../guidelines/whitepaper-drafting-guide.md) — drafting standards
