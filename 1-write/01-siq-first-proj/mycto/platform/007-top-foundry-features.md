---
tags:
  - capabilities
  - foundry
  - fde
  - mycto
updated: 2026-12-09
---
# Top Foundry features by time-to-value (vs CIS)

> Ranked by how early each feature produces something a user can see, and how much CIS work it replaces. Evidence is from [[003-mycto-foundry-build-plan]], [[005-mycto-cis-vs-foundry-comparison]] and [[006-mycto-platform-data-decisions]]. Hours are the original concept's planning estimates (medium confidence, assume a Foundry-skilled team), not a matched-scope comparison. Do not turn them into a savings percentage.

**Claim to defend:** CIS has primitives (Workflow, Events, AgentForge, logging, AMIS). What it lacks is the *finished layer on top* that MyCTO needs: case state, approvals, audit, customer separation, ops screens (about 500–700 h to build on CIS). Foundry ships that layer.

## Ranked

| #   | Foundry feature                                                                              | Time-to-value                                                        | What CIS has instead                                                                                                                                                 | Maturity gap                                                                                          |
| --- | -------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| 1   | **Ontology + Action types** (typed objects, submission criteria, writeback webhooks)         | Core ontology in sprint 1 (40–64 h); first live journey in week 4    | Case state, workflow and approvals are all new builds (one of the "five things CIS must build")                                                                      | **Clear.** CIS has no equivalent typed object-plus-governed-action layer                              |
| 2   | **Action log** (every action recorded with who, what, inputs)                                | Free once actions exist; 10–20 h vs 130–190 h                        | Four separate logs (workflow, data change, agent, AI gateway), no single case view. The audit path is 9 steps (NDP, Config Admin, 19-point checklist, weekly window) | **Clear.** Caveat: not hash-chained, so it is not tamper-evident                                      |
| 3   | **AIP Evals + AIP Logic + Chatbot Studio** (test before deploy)                              | Days, not release cycles; agent proposals gated by user confirmation | Agents only testable after deploy, $50/month test budget per agent, test data only                                                                                   | **Clear on dev loop.** CIS can run agents; it can't iterate on them cheaply                           |
| 4   | **Workshop** (ops console, queues, case view, staff approvals)                               | 24–40 h, usable the sprint after data lands                          | Ops console is a custom build                                                                                                                                        | **Clear**                                                                                             |
| 5   | **Automate** (scheduled and event runs, reminders, status follow-ups)                        | 24–40 h; nightly seat check is the first journey's trigger           | Workflow and Events exist, but job tracking is a listed build item                                                                                                   | **Partial.** Verify against CIS Events before claiming                                                |
| 6   | **Granular security** (restricted views, object policies, markings, per-customer separation) | 40–60 h; configuration, not code                                     | Customer-level separation is one of CIS's 7 "firsts"                                                                                                                 | **Likely, needs checking.** Row policies don't follow data downstream, so markings stay on the source |
| 7   | **OSDK + consumer mode** (hosted portal for external users)                                  | 60–100 h; portal is a sprint 2 dependency                            | Micro-SMB portal is a CIS "first"                                                                                                                                    | **Unconfirmed.** Palantir licence for external users is not yet confirmed                             |

## Where Foundry is *not* ahead
- **Data ingestion is the biggest line (140–220 h).** The REST source can't schedule syncs on its own, so it is Python external transforms through a Data Connection agent. That is code, not configuration, and CIS APIs are the source either way.
- **Teams app.** Not in the Foundry MVP. It is a later phase, which is the entry point for [[001-sacrifice-teams-contingency-mvp]].
- **The business answers** (buying account, payment, resale rights, approval limits, consent) are the same on either platform.

## How sure is "for sure doesn't exist in CIS"
- **Strong (rows 1–4):** the vault documents these as things CIS must build or can't do (`005`: the five items; dev-experience limits; four logs).
- **Weaker (rows 5–7):** the vault shows them as build items or "firsts", not as confirmed absences. CIS Workflow/Events may cover part of Automate, and a customer-tenant model may exist elsewhere in AMIS. Confirm with the CIS API Service team before it goes in a deck.
- **Retired:** the 70% savings claim and the red team's 50–65% range. Prove time-to-value with a matched production slice (Sam's unused seats, week 4) and measure deploy-and-revise time on both platforms.

## Suggested demo order (fastest proof)
1. Ontology + one Action with writeback and read-back (sprint 1–2).
2. Action log view of that one decision, against the 9-step CIS audit path.
3. AIP Evals run on the seat-savings explanation, before any deploy.
4. Workshop exception queue.

IGNORING MYCTO 

Create a presentation plan as a doc artifact that goes over the following:
take an example dataset - models it in ontology, one action with write/readback
show that I can branch ontology to work with production data without messing up production
fool-proof prompt that allows me to generate some application and value-driven action from the new dataset, run action log view on that and then a sxhort AIP eva
