---
tags:
  - fde
  - mycto
source: https://claude.ai/artifact/FRWqjNJUa6msRXEHqNbXUN
updated: 2026-12-01
---
# MyCTO in CIS: Executive Summary

2026-12-01 · Zak

The reconciled CIS estimate is **740–1,200 h for the audited core scope** and **1,410–2,270 h for all six regions**, about **34–36%** and **22–24%** below the respective original baselines. These are low-confidence engineering allowances. Account policy, customer and workload authorization, approval recovery, provider read-back and release queues can all affect the calendar. [Reconciliation and estimate basis](https://chatgpt.com/space/page_f0d68c65a26c81918fdd90ff2cdf6f9f)

## Original six-region breakdown

The original inventory labelled 39 components across six areas, including 4 New and 28 Extend. Those labels count components. The reconciled 20-capability rubric finds 40% with reusable primitives, 25% with a release or target-use proof due, and 35% needing new shared or application work.

| Area | Hours | What gets built |
|---|---|---|
| AI Core | 504–808 | The MyCTO agent, the workflow that runs every job, and 9 task agents on the CIS AI platform |
| Integration | 332–532 | Connectors to the customer's Microsoft 365 and to TD SYNNEX ordering, plus a manual fallback |
| Governance | 328–498 | A consent register and a decision audit trail (both new); sign-in, secrets, AI safety filters and approval rules (all existing) |
| Channels | 286–440 | A new customer web portal, a Teams app, approval emails and an internal ops console |
| Context Engine | 260–406 | The customer profile, memory and the layer that keeps each customer's data separate |
| External | 138–218 | Payment, tax, Microsoft access and vendor agreements |
| **Total** | **1,848–2,902** | |

The table retains the December 1 breakdown. The reconciliation incorporates live Jira and distinguishes deployed features, work in progress and target-environment proofs.

## Decisions that block the build

These five need business answers before the related build can finish. The first one blocks the most.

| Decision | What it blocks | Owner |
|---|---|---|
| Which account a micro-SMB buys under: a TD SYNNEX house reseller account or a direct customer account | Sign-in, ordering, credit, invoicing and Microsoft licence purchases | Venture team |
| How customers pay: card on file, invoice terms or both | The payment connection and the terms shown at approval | Venture team, Finance, Credit |
| Which Dell, Lenovo, Apple and Microsoft products TD SYNNEX may sell directly to an end customer | What goes into the MVP bundle | Vendor management |
| Approval limits and approvers: margin floor, credit policy, refund threshold, signing authority | The approval rules behind every exception | Finance, Sales management |
| What customers consent to, and how long records are kept | Taking in meeting transcripts and keeping long-term memory and audit records | Legal / Privacy |

## Technical gaps

Existing CIS primitives cover portions of these requirements. The remaining work includes integration, platform proofs and product behavior.

| Gap | Plan |
|---|---|
| No customer consent register | Build one (included in Governance hours) |
| No single audit trail of agent decisions | Build one that links the existing logs (included in Governance hours) |
| External customer portal | Reuse the Stellr storefront and WebChat where supported. Prove session scope and approval authority for this app. |
| AI filters block unsafe input but don't fact-check answers | Add a check that every fact cites its source and every price matches the quote |
| Microsoft devices and per-user activity | Validate and extend the relevant routes if needed. Stellr inventory already supports purchased-minus-assigned seats. |
| External Teams distribution and tenant identity | Jira has in-progress channel and store work. Prove target-tenant installation and mapping. Portal and email are the controlled alternative. |
| Verification of asynchronous licence writes | Earlier UAT failures had passing retests. Verify terminal status and read-back per operation, with recovery for an unknown outcome. |
| Personal memory lifecycle | The audit cites a Knowledge Service deletion route. Prove authorization, granularity and erasure across in-scope copies before retaining personal memory. |
| Device setup and on-site dispatch | Reuse the US Autopilot form catalog for supervised work. Staff and verify the handoff. |

Full assessment, with every component, source and estimate: [[001-mycto-cis-build-assessment|MyCTO CIS Build Assessment]].
