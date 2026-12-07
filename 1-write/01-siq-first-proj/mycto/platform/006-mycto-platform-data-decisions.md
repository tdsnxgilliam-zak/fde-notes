---
tags:
  - fde
  - mycto
  - data-reqs
source: https://claude.ai/artifact/LrcJ6HcVw9sCtLR9LwrTb5
artifact-type: slides
artifact-title: "MyCTO: Platform, Data and the Decisions Ahead"
slides: 16
updated: 2026-12-02
---
> Overview of the Claude deck [MyCTO: Platform, Data and the Decisions Ahead](https://claude.ai/artifact/LrcJ6HcVw9sCtLR9LwrTb5). It combines [[005-mycto-cis-vs-foundry-comparison]] with [[004-mycto-data-requirements]] and ends with the asks. Hub: [[000-mycto-index]].

# MyCTO: Platform, Data and the Decisions Ahead

**Lesson:** The platform changes what we build. It doesn't change what we need to know.
- **Changes with the platform:** the machinery (case state, workflow, audit, separation, ops screens). That is about 500–700 h on CIS and is built in on Foundry.
- **Same on both platforms:** the data (17 needs) and the decisions (buying account, consent, payment, approval limits, resale rights).

## Data inventory: 17 needs (9 ready, 2 to extend, 6 to build)
- **Ready:** account and credit, tenant link and GDAP, M365 users and licences, subscriptions, catalog and price, quotes, orders, shipments, invoices and payments.
- **Extend:**
  - Seat activity: CLOUD-28062, 80–120 h, scored Red. Naming idle users needs a Graph sign-in route.
  - End-customer record: depends on the buying account decision.
  - GDAP: needs a role template with no Global Admin.
  - Stellr writes: need a read-back after every write, because 5 tools falsely reported success in UAT.
- **Build:**
  - Approvers and limits table
  - Bundle allow-list
  - Consent records
  - Case history and memory
  - **Consented meeting transcripts** (the signal for Maria's hiring intent)
  - Devices (Intune, deferred)

## Readiness per journey
| Journey | Ready today? |
|---|---|
| Sam: unused seats | Partly: only seats that are unassigned |
| Maria: new hires | Partly: no allow-list or consent terms |
| Billing | No: payment method undecided |
| Approvals | No: table and owner missing |

Every new customer starts with no data. Onboarding has to do three things in order: create the CIS end-customer record, get GDAP accepted, and record consent.

## Three asks (owner → needed by)
1. **Buying account.** Venture team. Needed before Sprint 1.
2. **Consent and retention.** Legal/Privacy. Terms needed before Sprint 3 (transcripts start there); retention before go-live.
3. **Payment method.** Venture, Finance, Credit. Needed before Sprint 5; start now because it has the longest lead time.

**Also this week:**
- Name owners for the approvers table and the allow-list.
- Request two GDAP-linked UAT tenants.
- Check CLOUD-28062 by hand.

## Relevance to the 2026-12-04 follow-ups
- **Transcripts are the input for Maria's journey.** Whether end users will send their meetings ([[002-eu-questionnaire-meeting-data]]) and whether micro-SMBs record conversations at all ([[002-conversation-maturity-and-capture]]) decide whether Slice 2 works as designed. If not, HRIS/payroll new-hire events are a candidate substitute ([[004-hris-payroll-integrations-adp-gusto]]).
