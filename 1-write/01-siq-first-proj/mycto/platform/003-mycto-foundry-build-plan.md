---
tags:
  - fde
  - mycto
  - foundry
source: https://claude.ai/artifact/SK2TknACr7nMfSJGJPEKUz
updated: 2026-12-02
---
# MyCTO on Foundry: Build Plan

2026-12-01 · Zak

The original Foundry concept below sized a portal-and-email implementation at **556–892 h**. For a production comparison, price the same channels, account rights, rails, recovery, tests and release path. The reconciled CIS allowances are **740–1,200 h for the audited core** and **1,410–2,270 h for all six regions**. A Foundry savings percentage requires a matched scope. Foundry supplies modelling, automation, evaluation and application primitives. CIS and Stellr own the commercial records and commands, including order and licence changes. [Reconciliation and estimate basis](https://chatgpt.com/space/page_f0d68c65a26c81918fdd90ff2cdf6f9f)

## Data to bring in

There are 14 data feeds. Nine come from CIS APIs, three are small tables the business maintains, and two depend on Microsoft routes that don't exist yet. Slice 1 needs only the first six.

| Data | Source | Used for | Refresh | Slice |
|---|---|---|---|---|
| Customer accounts and credit | CIS customer-service | Who the customer is; credit eligibility | Daily | 1 |
| M365 users and assigned licences | Stellr, through Digital Bridge | Tenant inventory; onboarding | Nightly and on demand | 1 |
| Subscriptions: seats bought, price, renewal date | Stellr subscriptions | Seat reductions and renewals | Nightly | 1 |
| Tenant access (GDAP) status and roles | Stellr | Whether MyCTO may act in the tenant | Daily | 1 |
| Approvers and approval limits | Business-maintained table | Who approves what, and above which amount | Manual | 1 |
| Per-user sign-in activity | Microsoft Graph reports (**new route needed**) | Spotting unused seats | Nightly | 1 |
| Product catalog, price, availability | CIS catalog and price services | Building bundles | Daily | 2 |
| Bundle templates and vendor allow-list | Business-maintained table | What MyCTO may offer | Manual | 2 |
| Quotes | CIS quote service (acpop) | Quote status and totals | Every 15 min, plus write responses | 2 |
| Orders and order lines | CIS order-service | Fulfilment status | Every 15 min | 2 |
| Shipments and tracking | CIS tracking-service | Delivered or not | Every 15 min | 2 |
| Consented meeting transcripts | Upload in the customer portal | Spotting hiring intent | On upload | 2 |
| Invoices and payments | CIS invoice-service and payment-service | Checking invoices; matching payments | Daily | 3 |
| Devices (Intune) | Microsoft Graph (**new route needed**) | Device inventory | Nightly | Later |

Ingestion runs as Python external transforms that call CIS APIs, each with its own API key, through a Foundry Data Connection agent inside the TD SYNNEX network. Foundry's REST API source can't run scheduled syncs by itself, so this part is code, not configuration. Nothing is copied out of CIS that the journeys don't use.

## What gets built in Foundry

Eleven pieces, 556–892 hours in total. Data and writeback are the biggest items. The nine journey agents on the original chart become one AIP agent plus a few AIP Logic functions, because the Ontology and Automate handle the steps around them.

```mermaid
flowchart LR
    subgraph CIS["CIS (system of record)"]
        APIs[CIS APIs and Stellr]
    end
    subgraph Foundry
        ING[Data ingestion<br/>external transforms] --> ONT[Ontology]
        ONT --> AIP[AIP agent + Logic]
        ONT --> AUTO[Automate]
        ONT --> WS[Workshop ops console]
        ONT --> OSDK[OSDK customer portal]
        AIP -->|proposes| ACT[Action types]
        OSDK -->|owner approves| ACT
        AUTO --> ACT
    end
    APIs -->|scheduled syncs| ING
    ACT -->|writeback webhook| APIs
    APIs -.->|read back to confirm| ING
```

| Piece | Foundry tool | What it covers | Hours |
|---|---|---|---|
| Data ingestion | REST API sources, Python external transforms through an agent egress policy, Pipeline Builder | The 14 feeds above, cleaned into datasets the Ontology reads | 140–220 |
| Ontology | Object and link types | Customer, Tenant, User, Licence, Subscription, Product, Bundle, Case, Recommendation, Quote, Order, Shipment, Invoice, Approval, Consent, Exception | 40–64 |
| Writeback to CIS | Action types with webhooks (one writeback webhook per action; any others run as side effects) | Create quote, submit order, change seats, assign licence; read back every change to confirm it. If the call to CIS fails, nothing changes in Foundry; but CIS can succeed while the Foundry edit fails, so the read-back stays | 60–100 |
| Business rules | Functions (TypeScript or Python) | Eligibility and credit, margin check, unused-seat detection, bundle builder | 40–64 |
| AI | AIP Chatbot Studio (formerly Agent Studio), AIP Logic, AIP Evals | One MyCTO agent that chats, explains and proposes, with every action tool set to need the user's confirmation; logic for hiring intent, recommendations and exception triage; test sets | 76–124 |
| Orchestration and approvals | Automate (runs as a dedicated service owner); action submission criteria | Nightly seat checks, status-change follow-ups, reminders; only the owner can approve, and only the exact offer | 24–40 |
| Ops console | Workshop | Exception and manual-fulfilment queue, case view, staff approvals | 24–40 |
| Customer portal | OSDK app in consumer mode, hosted on Foundry | Sign-up and consent, chat, approve or decline, status, transcript upload | 60–100 |
| Customer emails | Automate email to signed-up customers; CIS Notification Center webhook for anyone not yet signed up | Approval requests and status emails to people outside Foundry | 12–20 |
| Security and governance | Granular policies and restricted views on the customer key; markings on the backing data; action logs | Each customer sees only their own data; consent checked before use; every action audited. Row policies don't follow data downstream, so markings stay on the source | 40–60 |
| Testing and release | — | End-to-end tests on two synthetic tenants, security review, go-live | 40–60 |
| **Total** | | | **556–892** |

Foundry can reduce app-layer work through Ontology, Actions, Automate, AIP Evals and Workshop. CIS has Workflow, Events, AgentForge, logging and AMIS primitives. Both need product case semantics, tenant authority, cross-system evidence and a supported release path. The amount of reusable integration and the time to promote an app change drive the comparison.

## Delivery

The original concept assumed up to five two-week sprints with three engineers (about 180 hours a sprint). Treat the sequence as a concept plan pending external identity, connectivity and release proof.

```mermaid
gantt
    title MyCTO on Foundry: sprint plan
    dateFormat X
    axisFormat W%s
    section Build
    Sprint 1 Foundation                      :s1, 0, 2
    Sprint 2 Sam unused seats live           :crit, s2, after s1, 2
    Sprint 3 Maria new hires to approval     :s3, after s2, 2
    Sprint 4 Maria new hires to delivery     :s4, after s3, 2
    Sprint 5 Billing and go-live (if needed) :s5, after s4, 2
```

1. **Sprint 1 (weeks 1–2): foundation.** Data Connection agent and egress to CIS, the six Slice 1 feeds, the core Ontology (Customer, Tenant, User, Licence, Subscription) and per-customer security.
2. **Sprint 2 (weeks 3–4): Sam's unused seats, live.** Nightly seat check, the agent explains the saving, the owner approves in the portal, seats change in Stellr and are read back to confirm. This is the first working journey.
3. **Sprint 3 (weeks 5–6): Maria's new hires, to approval.** Catalog and bundles, hiring intent from a consented transcript, quote created in CIS, owner approves the exact offer.
4. **Sprint 4 (weeks 7–8): Maria's new hires, to delivery.** Order submitted to CIS, shipment tracking, status emails, and the ops console for exceptions and manual fulfilment.
5. **Sprint 5 (weeks 9–10), if needed: billing and go-live.** Invoice check and payment matching, AI test sets, security review, production release.

If the Microsoft sign-in activity route isn't ready by Sprint 2, unused seats start from seats bought but never assigned, which Stellr already shows, and the activity signal follows.

## What Foundry doesn't remove

These stay the same whatever the platform, and the first two can stall Sprint 1.

| Item | Why it still matters | Owner |
|---|---|---|
| Access from Foundry into CIS | The Data Connection agent needs a place inside the network and API keys for each CIS service it reads or writes | CIS API Service team |
| Which account a micro-SMB buys under | Ordering, credit, invoicing and licence purchases all depend on it | Venture team |
| Payment method, vendor resale rights, approval limits, consent terms | Each blocks a later slice, not Slice 1 | Venture team, Finance, Vendor management, Legal |
| Microsoft device and sign-in activity routes | No CIS route exists today; device inventory and the full unused-seats signal wait for them | CIS API Service team |
| Reliability of Stellr licence writes | Earlier UAT failures had passing retests. Verify terminal status and read back each supported operation. | Digital Bridge team |
| Portal access for people outside TD SYNNEX | Foundry's consumer mode supports external users; confirm the licence covers them | Palantir account team |
| Teams app | Not in this plan; the portal and email cover the MVP | Later phase |

Foundry capabilities were checked against Palantir's public documentation on 2026-12-01 (sources below). Hours are planning estimates at medium confidence and assume the team already knows Foundry.

## Sources

Palantir Foundry documentation, reached through web search on 2026-12-01:

- [REST API connector](https://www.palantir.com/docs/foundry/available-connectors/rest-apis) and [source-based external transforms](https://www.palantir.com/docs/foundry/data-connection/external-transforms-source-based)
- [Action type webhooks](https://www.palantir.com/docs/foundry/action-types/webhooks) and [action log](https://www.palantir.com/docs/foundry/action-types/action-log)
- [Agent Studio tools](https://www.palantir.com/docs/foundry/agent-studio/tools) and [AIP Evals](https://www.palantir.com/docs/foundry/aip-evals/overview)
- [Automate overview](https://www.palantir.com/docs/foundry/automate/overview) and [Automate permissions](https://www.palantir.com/docs/foundry/automate/permissions)
- [Ontology SDK](https://www.palantir.com/docs/foundry/ontology-sdk/overview) and [consumer mode](https://www.palantir.com/docs/foundry/consumer-mode/overview)
- [Restricted views](https://www.palantir.com/docs/foundry/security/restricted-views), [object security policies](https://www.palantir.com/docs/foundry/object-permissioning/object-security-policies) and [access control propagation](https://www.palantir.com/docs/foundry/security/access-control-propagation)

Related: [[001-mycto-cis-build-assessment]], [[002-mycto-cis-executive-summary]], [[004-mycto-data-requirements]].
