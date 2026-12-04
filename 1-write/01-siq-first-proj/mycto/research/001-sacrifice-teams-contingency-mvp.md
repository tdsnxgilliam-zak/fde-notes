---
tags:
  - fde
  - mycto
  - research
  - scope
created: 2026-12-04
status: draft
priority: P0
---
# What MyCTO can still include if we sacrifice Teams

From [[003-mycto-venture-owner-review-2026-12-04]] (marked IMPORTANT). Plan: [[000-mycto-research-plan]].

## Where Teams appears in the current design
"Teams" means four different things in the artifacts. Dropping one does not mean dropping all four.

| # | Teams dependency | Where it shows up | Used for | If dropped |
|---|---|---|---|---|
| T1 | **Teams app as a channel** in the customer's tenant | CIS Channels region (P-38 distribution, a CIS "first"); Foundry already moves it to a later phase | Owner chats with MyCTO inside Teams | Use portal + email (Foundry's MVP already does). **Low impact.** |
| T2 | **Teams meeting transcripts** (consented) | Data reqs "Consented meeting transcripts"; live meeting agent deferred (Gap) | Signal for **Maria's hiring intent** (Slice 2 trigger) | Slice 2 needs another trigger. **High impact.** See below. |
| T3 | **Teams/M365 activity data** (Graph sign-ins, Partner Center Insights) | Seat activity, CLOUD-28062 (Red, 80–120 h) | Spotting idle seats in **Sam's journey** | This is M365 licence activity, not the Teams app. It survives a "no Teams" decision unless all of Microsoft Graph is dropped. Fallback already planned: seats bought but never assigned (Stellr). |
| T4 | **Teams chat as a tier 2 integration** | [[007-smb-communication-platforms]] | Reaching legal and accounting firms where they chat | Only matters if legal/accounting is the launch vertical. |

## What stays without Teams (T1 + T2 dropped)
- **Slice 1, Sam's unused seats: intact.** It runs on Stellr subscriptions, assigned licences and GDAP, plus the Graph sign-in route when it lands.
- **Commerce and billing: intact.** acpop quote/order, Stellr subscriptions, payment and tax do not involve Teams.
- **Channels:** web portal, email (approval emails), ops console.
- **Microsoft 365 tenant integration: intact.** Users, licences, subscriptions, seat writes.

## What breaks: Slice 2's trigger
Maria's journey currently starts when MyCTO hears hiring intent in a meeting transcript. Candidate replacements, roughly best first:

| Trigger | Source | Effort / maturity | Notes |
|---|---|---|---|
| **New hire created in payroll/HRIS** | Gusto webhooks (`employee.created`, `employee.onboarded`); ADP RUN Worker Management notifications / Applicant Onboard | New integration category | The hire is a record before IT hears about it. It is how [[003-electric-ai]] already triggers IT onboarding. See [[004-hris-payroll-integrations-adp-gusto]]. |
| **Owner tells MyCTO** (portal form, email reply, "I'm hiring 2 people") | Portal / email | Already in scope | Reactive, not proactive, but needs zero integrations. Good as an MVP floor. |
| **New user created in M365 / Google directory** | Graph users (Stellr `list_cloud_microsoft_users`) | Exists | Comes too late (after the hire), but still catches the licence, device and bundle need. |
| **Transcripts from another source** (Zoom, Google Meet, uploaded file) | Upload or vendor API | Unknown | Same consent questions as Teams; see [[002-eu-questionnaire-meeting-data]]. |
| **Calendar or email signals** (interviews scheduled, offer letters) | Graph / Gmail | Sensitive | High privacy cost; probably not MVP. |

## Contingency MVP (draft for Jonathan)
> **Slice 1 as planned, plus Slice 2 triggered by the owner or by payroll, with no Teams anywhere.**

1. Sam: unused seats from Stellr (unassigned now, idle once CLOUD-28062 lands).
2. Maria: the hire comes from (a) the owner telling MyCTO through portal/email, then (b) a payroll new-hire event once one payroll integration is chosen.
3. Channels: portal + email + ops console.
4. Transcripts: deferred until consent terms and the end-user questionnaire say owners will share them.

Effect on the plans:
- **Foundry:** almost none. Teams is already out of the MVP. Removing the transcript feed removes one "build" data item and its consent purpose.
- **CIS:** it removes the Teams-app "first" (P-38) and its share of the Channels hours (286–440 h region). **Hours not yet estimated.**

## Open questions
- What does "sacrifice Teams" mean to the owners: T1, T2, or all Microsoft collaboration data? **Ask Jonathan.**
- Does dropping transcripts weaken the "proactive" pitch enough to matter? Payroll is still proactive from IT's point of view.
- Hours removed on CIS if T1 + T2 are dropped: re-run against [[001-mycto-cis-build-assessment]].
