---
tags:
  - fde
  - mycto
  - research
  - scope
created: 2026-12-04
updated: 2026-12-09
status: researching
priority: P0
---
# Contingency MVP: sacrifice every Microsoft integration CIS can't do today

From [[003-mycto-venture-owner-review-2026-12-04]] (marked IMPORTANT). Plan: [[000-mycto-research-plan]]. This is also the answer to the "Pilot scope" P0 in [[009-mycto-cis-architecture-red-team]].

**Stance.** Sacrificing is not the preferred move. It is the fallback if the MVP has to ship on CIS. So this note does two jobs: define the floor, and say what the floor costs in product value.

## Scope: widened from "Teams" to "any Microsoft integration CIS doesn't run today"
The 2026-12-04 version only mapped Teams. The question is now: **if MyCTO keeps only the Microsoft integrations CIS already runs, and drops anything missing or heavy, is there still an MVP?**

Working rule (to confirm, see S-1): **keep what Stellr / Digital Bridge exercises in UAT today. Sacrifice what needs a new route, a new app distribution path or a new data source.**

## Inventory of Microsoft touchpoints
Status comes from [[001-mycto-cis-build-assessment]], [[004-mycto-data-requirements]], [[009-mycto-cis-architecture-red-team]] and [[011-mycto-cis-build-validation-and-ownership]].

| # | Touchpoint | Used for | CIS status today | Cost if added | Same on Foundry? | Default |
|---|---|---|---|---|---|---|
| M1 | **GDAP relationship** (Stellr create/list/terminate) | Permission to see or act in the tenant. Everything depends on it | Exists. Needs a customer Global Admin to accept (P-24). LWUM consent fix `CLOUD-29744` open | 16–24 h in N-07 | Yes | **Keep** |
| M2 | **Users + assigned licences** (Stellr `list_cloud_microsoft_users`) | Tenant inventory, onboarding | Exists | in N-07 | Yes | **Keep** |
| M3 | **Subscriptions, seats, renewal** (Stellr `get_cloud_subscriptions`, `changeSeats`) | Sam's reduction, renewals | Exists. 5 Stellr tools had zero happy-path success on 2026-09-02, passed on retest (P-22) | in N-07/N-08 | Yes | **Keep**, with read-back |
| M4 | **Create user + assign licence** (Stellr) | Maria's provisioning after the order | Exists, same reliability caveat | in N-07 | Yes | **Keep**, or run manually (S-12) |
| M5 | **Per-user activity** (idle but assigned seats) | Sam's real saving | **Missing.** Graph active-user report route, or Partner Center integration `CLOUD-28062` (80–120 h, Red) | 24–40 h (route, unproven) to 80–120 h | **Yes, same gap** (Foundry plan: "new route needed") | **Sacrifice** |
| M6 | **Aggregate activity** (Partner Center Insights via MicrosoftApiProxy) | "8 of 20 Teams seats idle", no names | Route exists, integration not built | part of `CLOUD-28062` | Yes | **Decide** (S-9) |
| M7 | **Intune devices / Autopilot enrolment** | Device inventory, zero-touch setup | **Missing.** No API; only a manual DACH service (P-23, P-27) | new routes + GDAP read role | Yes | **Sacrifice** (already deferred) |
| M8 | **Teams app as a channel** in the customer's tenant | Owner chats and approves in Teams | Partial. Bot plumbing exists; no way to distribute into small tenants (P-38, P-39) | 68–104 h | **No.** Foundry already defers it | **Sacrifice** |
| M9 | **Teams meeting transcripts / live meeting agent** | Maria's hiring-intent signal | **Missing.** Agent is deferred (D-35); consent terms undecided | 12–16 h upload, 2–4 h boundary | No (Foundry takes upload in Sprint 3) | **Sacrifice** |
| M10 | **Teams chat as a tier 2 integration** | Reaching legal and accounting firms | Not built | n/a | n/a | Only matters if legal/accounting is the launch vertical (S-14) |
| M11 | **Calendar or mail signals** (interviews, offer letters) | Alternate hiring trigger | Not planned. High privacy cost | n/a | n/a | **Out** |

Not on the list because it isn't Microsoft: owner sign-in uses login-portal / GSSO (D-23), not the customer's Entra.

### What this does to the earlier T1–T4 reading
The 2026-12-04 draft said M5 (activity data) "survives a no-Teams decision". Under the wider rule it does not: M5 is the biggest sacrifice after the Teams app, because it is the only way to name idle seats. Teams (M8, M9) is the only part that is specific to CIS. The rest is a gap on both platforms and sits with the CIS API team.

## What stays without them (M5, M7, M8, M9 dropped)
- **Microsoft footprint = Stellr only (M1–M4).** Consent, users and licences, subscriptions, seat changes.
- **Commerce and billing:** acpop quote/order, Stellr subscriptions, payment and tax. No Microsoft dependency beyond M3.
- **Channels:** portal, email (approval emails), ops console.
- **Slice 1, Sam:** unassigned seats only (purchased minus assigned). Not idle seats.
- **Slice 2, Maria:** a typed or portal request, a bundle from the allow-list, a quote, an approval, an order. Provisioning via Stellr. Devices ship unenrolled; enrolment is a manual step.

## What breaks
1. **Sam's saving shrinks.** Assigned-but-idle seats are gone. Unassigned seats are visible to the owner in the admin centre already, so this may be too thin to sell (S-8).
2. **Maria's trigger.** Nothing proactive is left. The candidates, roughly best first:

| Trigger | Source | Effort / maturity | Notes |
|---|---|---|---|
| **Owner tells MyCTO** (portal form, email reply, "I'm hiring 2 people") | Portal / email | Already in scope | Reactive, zero integrations. This is the MVP floor and matches the pilot in [[011-mycto-cis-build-validation-and-ownership]] |
| **New hire created in payroll/HRIS** | Gusto webhooks (`employee.created`, `employee.onboarded`); ADP RUN notifications | New integration category | Hire is a record before IT hears about it. [[003-electric-ai]] already does this. See [[004-hris-payroll-integrations-adp-gusto]]. New Connector Bridge connector, roughly 40–80 h, low confidence |
| **New user in M365 / Google directory** | Stellr `list_cloud_microsoft_users` | Exists | Too late (after the hire) but still catches licence and device need |
| **Transcripts from another source** (Zoom, Meet, upload) | Upload or vendor API | Unknown | Same consent questions as Teams; [[002-eu-questionnaire-meeting-data]] |
| **Calendar or email signals** | Graph / Gmail | Sensitive | Probably not MVP (M11) |

3. **"Ready on day 1" for new hires.** With no Intune or Autopilot, the laptop and the licence arrive separately.
4. **Teams-reliant owners.** If the launch vertical is legal or accounting, Teams is where they chat (51% of lawyers use it, per [[007-smb-communication-platforms]]).

## Contingency MVP (draft for Jonathan)
> **Slice 1 as planned, on unassigned seats. Slice 2 triggered by the owner, with payroll as the next trigger. Stellr is the only Microsoft integration. No Teams anywhere.**

1. Sam: unassigned seats from Stellr, gated reduction at renewal.
2. Maria: owner request via portal/email, then a payroll new-hire event once one provider is chosen.
3. Channels: portal + email + ops console.
4. Transcripts: deferred until consent terms and the questionnaire say owners will share them.
5. Idle-seat detection: deferred until M5 has a proven route.

## What the sacrifice does and doesn't buy
First pass from card line items. **Not re-run against the assessment.**

| Removed | Hours | Source line |
|---|---|---|
| Teams app (M8) | 68–104 | Channels card |
| New Graph routes: devices, SKU usage, per-user activity (M5, M7) | 24–40 | N-07 work item |
| Portal transcript upload (M9) | 12–16 | Web portal work item |
| Live meeting agent boundary (M9) | 2–4 | Channels card |
| **Total** | **~106–164 h** | about 7% of the full-scope 1,410–2,270 h |

- **It barely changes the CIS estimate.** The hours sit in case state, governance, commerce and the adapter. The sacrifice buys risk removal: P-38, P-23, P-26 and P-27 leave the critical path.
- **Keeping M5 would cost more than the route line.** `CLOUD-28062` is cited at 80–120 h, against 24–40 h for the new-route line.
- **On Foundry only M8 goes away on its own.** Foundry's plan already defers it. M5 and M7 need the CIS API team on either platform.

## Questions to answer
Ranked by how much each one changes the MVP. **Blocking** = the MVP can't be written down until it is answered.

### A. Fix the rule
| ID | Question | Why it matters | Answer from | Blocking |
|---|---|---|---|---|
| S-1 | What is the sacrifice rule: "not in CIS today", "not proven in UAT today", or "over N hours"? | Decides M5 to M9. The wording changes whether M6 stays | Jonathan | **Yes** |
| S-2 | Is the MVP Microsoft-only? Slide 10 of [[008-smb-integration-priorities]] is unrecorded | Google is 51% of 1–10 staff firms. Dropping Microsoft integrations while staying Microsoft-only narrows the market twice. See [[005-google-workspace-gap]] | Jonathan, Dara | **Yes** |
| S-3 | Is the contingency MVP the 800–1,320 h pilot in [[011-mycto-cis-build-validation-and-ownership]], or something between that and the full build? | The pilot also drops hardware quote execution, card payments, personal memory and dispatch, none of which are Microsoft. Mixing the two will confuse the owners | Zak, Jonathan | **Yes** |

### B. The Microsoft integration that stays still has preconditions
| ID | Question | Why it matters | Answer from | Blocking |
|---|---|---|---|---|
| S-4 | Which account does MyCTO transact under (P-21)? | Every Stellr path takes the reseller number. Without it M1–M4 don't run, even with every sacrifice made | Venture team, Stellr owners | **Yes** |
| S-5 | Will micro-SMB owners complete the GDAP acceptance (P-24)? A Global Admin must accept. What is the fallback (owner-entered seat counts, CSV)? | M1 is the only Microsoft integration left. If owners can't consent, there is no MVP | Test with two pilot-like owners; add to [[002-eu-questionnaire-meeting-data]] | **Yes** |
| S-6 | Are the Stellr read and write tools reliable in production? 12 of 53 Digital Bridge tools had no happy path on 2026-09-02 | Decides whether seat changes and provisioning are automated or go through the ops queue | Digital Bridge team; per-operation evidence matrix | No |
| S-7 | Does the minimum GDAP role set (users and licences, no Global Admin) return everything Slice 1 needs? | Confirms unassigned-seat logic works with no report roles | Stellr team, UAT test tenants | No |

### C. Slice 1 without activity data
| ID | Question | Why it matters | Answer from | Blocking |
|---|---|---|---|---|
| S-8 | Is "unassigned seats" a real saving? How many micro-SMB tenants have purchased > assigned, and what is that worth per year? | If the median is a few dollars, Slice 1 has no value without M5 and the first slice has to change | Data pull on existing partner tenants (ask the Stellr/CloudSolv team) | **Yes** |
| S-9 | Is aggregate activity (M6, no names) enough? "8 of 20 Teams seats idle" and the owner names them | A cheaper middle path than `CLOUD-28062`. Needs the owner to act on it | Owner test; confirm the Insights route in UAT | No |
| S-10 | Can seats be reduced mid-term at all? Annual terms often allow cuts only at renewal or in a short window (verify) | Sets whether savings are realisable now or only at renewal dates | Stellr `changeSeats` semantics for the exact SKUs | No |

### D. Slice 2 without transcripts or Teams
| ID | Question | Why it matters | Answer from | Blocking |
|---|---|---|---|---|
| S-11 | Is a reactive Maria acceptable for the MVP? With M5 and M9 gone, nothing proactive is left except unassigned seats | The "proactive" pitch is the product claim. Owners need to say whether the MVP can ship reactive | Jonathan, Dara; questionnaire | **Yes** |
| S-12 | What is the promise for a new hire's first day without Intune or Autopilot? Is user creation and licence assignment automated (gated) or a manual ops task? | Defines Maria's "done" and the ops queue size (P-29) | Venture team, C&I, ops leads | No |
| S-13 | Which payroll provider is the first trigger, and is it MVP or phase 2? | Payroll is the replacement for the sacrificed trigger and is a new connector on either platform | [[004-hris-payroll-integrations-adp-gusto]], Anthony/TRDC | No |

### E. What the sacrifice pushes onto the rest
| ID | Question | Why it matters | Answer from | Blocking |
|---|---|---|---|---|
| S-14 | What is the launch vertical? | Legal and accounting make Teams chat (M10) matter; agencies and software firms don't | Jonathan, slide 10 | No |
| S-15 | Do portal and email work alone? Portal needs architecture approval (P-42), owner identity (P-30) and a phishing-safe approval email (P-40) | Without Teams they are the only channels. They move onto the critical path | CIS architecture, IT Service API team | No |

### F. The value floor
| ID | Question | Why it matters | Answer from | Blocking |
|---|---|---|---|---|
| S-16 | After the sacrifice, what is the one claim MyCTO can still make that the Stellr or Partner Center portal doesn't? What result would count as success for a pilot owner? | This is the acceptance test for the contingency MVP. If there's no answer, the fallback isn't a product | Jonathan, Dara; positioning against [[003-electric-ai]] | **Yes** |

## How to answer, in order
1. **One conversation with Jonathan:** S-1, S-2, S-3, S-11, S-14. Bring the inventory table and the 7% figure.
2. **Data pull for S-8,** which can run while (1) is scheduled. It decides whether Slice 1 survives.
3. **Check by hand:** `CLOUD-28062` and `CLOUD-29744` in Jira (the Jira API failed in earlier runs), plus the Insights route for S-9.
4. **Fold S-5, S-9 and S-11 into the questionnaire** for Dara ([[002-eu-questionnaire-meeting-data]]).
5. **UAT checks for S-6 and S-7** on the two test tenants.
6. **Re-run the hours** against [[001-mycto-cis-build-assessment]] once S-1 and S-3 are settled. The table above is a first pass.

## Open questions carried forward
- What does "sacrifice Teams" mean to the owners: M8 only, M8 + M9, or all of M5 to M9? S-1 is the answer.
- Does dropping transcripts weaken the "proactive" pitch enough to matter? Now S-11.
