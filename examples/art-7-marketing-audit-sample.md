# ⚖️ Art. 7 MiCA — Marketing Communications Audit & Redlining (Sample)

> [!NOTE]
> **Compliance Engineering Context:** Under **Article 7 of Regulation (EU) 2023/1114 (MiCA)**, marketing communications relating to an offer to the public of a crypto-asset (other than an ART or EMT) or to its admission to trading must be **clearly identifiable**, **fair, clear and not misleading**, **consistent with the published crypto-asset white paper**, and must carry the **mandatory statutory disclaimer**. Failure to control commercial messaging triggers direct civil liability for the management body (**Art. 14**) and administrative sanctions from National Competent Authorities (e.g. the **CNMV** in Spain).

---

## 📋 Audit Metadata

| Field | Value |
| :--- | :--- |
| **Document type** | Illustrative audit sample (redlining exercise) |
| **Regulatory basis** | Regulation (EU) 2023/1114 (MiCA) — Title II, Art. 7, Art. 8(3), Art. 14 |
| **National context** | Spain — CNMV as National Competent Authority (NCA) |
| **Status** | ✅ Passed — 1 of 5 assets required rewrites |
| **Issuer** | Fictional (`SuperToken` / `$SUT`) — illustrative only |
| **Last review** | 2026-12-05 |

---

![Art. 7 MiCA redline — non-compliant draft vs compliant rewrite](assets/art7_redline_visual.png)

*Figure 1 — The same commercial claim, drafted twice. Left: four provisions infringed. Right: the version that passes the gate.*

---

## 1. Historical Failure Mode (Why Art. 7 Exists)

Before MiCA harmonised the rules, crypto marketing repeatedly decoupled commercial claims from legal and technical reality. Two reference points define the gap the article is designed to close:

- **The FTX precedent (2021–2022).** Global campaigns positioned the platform as *"the safest and easiest way to buy crypto"*, backed by celebrity endorsements and no balanced risk disclosure. The claim created an illusion of institutional safety that collapsed in November 2022 — precisely the kind of decoupling that Art. 7(1)(b) now prohibits.
- **National supervisory triggers (Spain — CNMV Circular 1/2022).** Before MiCA's full application, the CNMV issued public warnings against mass social-media promotions of crypto-assets by high-profile figures, many of them without any risk disclaimer. Those warnings established the proportionality and warning standards now harmonised at EU level under Art. 7.

---

## 2. Commercial Claim Audit (Redlining Matrix)

A pre-publication audit of typical CASP marketing copy against the five cumulative requirements of Art. 7(1). The matrix is organised **by channel**, because the failure mode is usually structural (wrong format) rather than a single bad sentence.

| Channel / Format | ❌ Non-Compliant Draft | 🔍 Legal & MiCA Defect | ✅ Compliant Rewrite |
| :--- | :--- | :--- | :--- |
| **Landing page banner** | *"Earn a guaranteed 12% APY staking our token — zero risk, backed by audited smart contracts."* | **Art. 7(1)(b):** promising "guaranteed" returns or "zero risk" is inherently misleading. A smart-contract audit reduces but never eliminates zero-day or slashing risk. | *"Participate in network staking with variable protocol rewards (currently est. 12% APR). Rewards are not guaranteed; capital is exposed to market volatility, slashing and smart contract risk."* |
| **Social media / X post** | *"Our White Paper is registered with the CNMV! Fully approved under MiCA. Buy now before listing."* | **Art. 7(1)(b) & Art. 8(3):** Title II white papers are **notified**, never "approved". Competent authorities are expressly barred from requiring prior approval of white papers or marketing communications. Implying regulatory endorsement is prohibited. | *"Our MiCA Title II White Paper has been notified to the CNMV in accordance with Art. 8 of Reg. (EU) 2023/1114. Notification does not imply regulatory approval of the asset."* |
| **Influencer / video script** | *"Join the future of finance with $SUT! Super easy to use and safer than a bank."* | **Art. 7(1)(a) & Art. 7(1)(b):** the post is not identified as paid promotion (fails "clearly identifiable as such"), and the comparison to a bank implies deposit-guarantee protection the asset does not have. | *"[Paid promotion] Exploring $SUT. Crypto-assets are high-risk and are not covered by deposit guarantee schemes — you could lose all capital. Read the White Paper at [link]."* |
| **Email newsletter** | *"Presale starts tomorrow! Read our roadmap here."* — sent **5 days before** the White Paper is published. | **Art. 7(2):** where a white paper is required under Art. 4 or 5, **no marketing communications may be disseminated prior to its publication**. Market soundings are the only carve-out. | **BLOCKED.** Hold the campaign until the White Paper is published (T+0), then link to it directly and log the release date. |
| **Web footer / one-pager** | *"Read the White Paper →"* with no contact details. | **Art. 7(1)(d):** marketing communications must clearly state that a white paper has been published **and** give the website address of the offeror, **a telephone number and an email address**. A bare link is not enough. | *"A crypto-asset white paper has been published for $SUT. Offeror: SuperToken Ltd — supertoken.example — +34 900 000 000 — compliance@supertoken.example."* |

---

## 3. Mandatory Statutory Disclaimer — Art. 7(1)(e)

Every marketing communication for a Title II crypto-asset must contain the following statement **clearly and prominently**, word for word:

> *"This crypto-asset marketing communication has not been reviewed or approved by any competent authority in any Member State of the European Union. The offeror of the crypto-asset is solely responsible for the content of this crypto-asset marketing communication."*

Where the communication is prepared by the **person seeking admission to trading** or the **operator of a trading platform**, the word *"offeror"* in the final sentence is replaced accordingly.

> [!IMPORTANT]
> The disclaimer and the contact data required by **Art. 7(1)(d)** are two separate obligations. Including one does not satisfy the other. Both must be present, and both must be legible in the medium actually used (a 4-character hashtag is not a disclaimer).

---

## 4. Pre-Publication Governance Gate

Marketing cannot publish anything until it clears three gates, in this order. Each gate has a hard stop; a red light at any point returns the asset to the drafting team.

```mermaid
flowchart LR
    A["Marketing Draft<br/>(X post / Landing / Email)"]

    G1{"Gate 1 — Timing<br/>Art. 7(2)<br/>White Paper published?"}
    G2{"Gate 2 — Consistency<br/>Art. 7(1)(c)<br/>Matches Annex I Parts D–G?"}
    G3{"Gate 3 — Statutory<br/>Art. 7(1)(a),(d),(e)<br/>Identifiable · contact data · disclaimer?"}

    B1["⛔ BLOCKED<br/>Hold until T+0"]
    B2["⛔ REJECTED<br/>Redline & return"]
    B3["⛔ REJECTED<br/>Redline & return"]

    OK["✅ APPROVED FOR RELEASE<br/>Archive audit trail<br/>(CNMV / ESMA ready)"]

    A --> G1
    G1 -->|Yes| G2
    G1 -->|No| B1
    G2 -->|Yes| G3
    G2 -->|No| B2
    G3 -->|Yes| OK
    G3 -->|No| B3

    B1 -.->|after WP publication| A
    B2 -.->|after rewrite| A
    B3 -.->|after rewrite| A

    classDef gate fill:#F6E05E,stroke:#B7791F,color:#1F2328
    classDef block fill:#FFF5F5,stroke:#E53E3E,color:#E53E3E
    classDef pass fill:#F0FFF4,stroke:#38A169,color:#22543D
    classDef draft fill:#F6F8FA,stroke:#8B949E,color:#1F2328

    class A draft
    class G1,G2,G3 gate
    class B1,B2,B3 block
    class OK pass
```

**Gate 1 — Timing (Art. 7(2)).** No marketing exists before the white paper exists. If the white paper is not published, there is nothing to check consistency against and nothing to publish. Blocked, no exceptions.

**Gate 2 — Consistency (Art. 7(1)(c)).** Tokenomics, lock-ups, utility and roadmap claims must match **Annex I Parts D–G** word for word. The most common failure here is a stale marketing deck quoting figures the white paper has since revised.

**Gate 3 — Statutory (Art. 7(1)(a), (d), (e)).** Three checks in one: paid promotion labelled, the offeror's contact data present, and the Art. 7(1)(e) disclaimer reproduced verbatim.

---

## 5. Audit Log & Sign-Off

| Asset | Channel | Gate 1 | Gate 2 | Gate 3 | Outcome |
| :--- | :--- | :---: | :---: | :---: | :--- |
| `MKT-2026-018` | X post | ✅ T+3 | ❌ | ✅ | Rewritten — "approved" → "notified" |
| `MKT-2026-019` | Landing banner | ✅ T+3 | ✅ | ❌ | Rewritten — disclaimer and APR wording |
| `MKT-2026-020` | Influencer brief | ✅ T+3 | ✅ | ❌ | Rewritten — `#Ad` label added |
| `MKT-2026-021` | Email newsletter | ⛔ T−5 | — | — | Blocked until white paper publication |
| `MKT-2026-022` | Web footer | ✅ T+3 | ✅ | ❌ | Rewritten — address, phone and email added |

| Governance item | Status |
| :--- | :--- |
| **Reviewed by** | Compliance Officer |
| **Approved by** | Management body (Art. 6(3) responsibility statement) |
| **Archive location** | Compliance repository — retained for CNMV / ESMA inspection |
| **Retention** | Aligned with the entity's statutory record-keeping policy |

> [!WARNING]
> This sample is an illustration of method, not a compliance determination. An actual Art. 7 review requires the white paper in hand, the full campaign archive, and a named accountable reviewer. Nothing here constitutes legal advice.
