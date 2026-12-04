---
tags:
  - fde
  - mycto
source: https://claude.ai/artifact/FRWqjNJUa6msRXEHqNbXUN
updated: 2026-12-01
---
# MyCTO in CIS: Executive Summary

2026-12-01 · Zak

MyCTO can be built on CIS. It is 1,850–2,900 hours of work, about 1.2–1.8 engineer-years, and most of it extends platform pieces that already exist. What holds it back is five business decisions, not technology.

## The work

There are 39 components across six areas. Only 4 need a ground-up build; 28 extend something CIS already runs.

| Area | Hours | What gets built |
|---|---|---|
| AI Core | 504–808 | The MyCTO agent, the workflow that runs every job, and 9 task agents on the CIS AI platform |
| Integration | 332–532 | Connectors to the customer's Microsoft 365 and to TD SYNNEX ordering, plus a manual fallback |
| Governance | 328–498 | A consent register and a decision audit trail (both new); sign-in, secrets, AI safety filters and approval rules (all existing) |
| Channels | 286–440 | A new customer web portal, a Teams app, approval emails and an internal ops console |
| Context Engine | 260–406 | The customer profile, memory and the layer that keeps each customer's data separate |
| External | 138–218 | Payment, tax, Microsoft access and vendor agreements |
| **Total** | **1,848–2,902** | |

All estimates are medium-to-low confidence. Jira couldn't be checked, so in-flight work that might shrink them was not counted.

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

CIS has nothing for these today. Most are built into the hours above; four depend on other teams.

| Gap | Plan |
|---|---|
| No customer consent register | Build one (included in Governance hours) |
| No single audit trail of agent decisions | Build one that links the existing logs (included in Governance hours) |
| No portal for micro-SMB owners | Build one on existing sign-in and chat parts; needs architecture approval for a new customer-facing app |
| AI filters block unsafe input but don't fact-check answers | Add a check that every fact cites its source and every price matches the quote |
| No way to read devices or per-user activity from a customer's Microsoft 365 | New Microsoft routes from the API team; until then, no device inventory and no "unused seats" signal |
| No documented way to install a Teams app in a customer's own Teams | Portal and email work without it; the Digital Bridge team to advise |
| Some Microsoft licence write actions reported success without making the change in testing | Read back every change to confirm it |
| Memory can't be deleted on request (Knowledge Service has no delete) | Knowledge Service team to add one before personal data goes live |
| No dispatch system for on-site work; no zero-touch laptop setup | Manual hand-off to TD SYNNEX Services for MVP |

Full assessment, with every component, source and estimate: [[001-mycto-cis-build-assessment|MyCTO CIS Build Assessment]].
