---
tags:
  - fde
links: https://lucid.app/lucidchart/042d477d-7b02-4a31-b08b-3d137e2e63ee/edit?viewport_loc=863%2C21%2C3368%2C2481%2C4C~OGuQ31f4J&invitationId=inv_cd617107-ebec-4c53-b56b-c0b5fc42d796
---
## Chart Contents
---
This chart is a build diagram for what individual components need to be built for the first FDE project on capturing MicroSMB through MyCTO agent - a proactive agent that connects uncaptured small businesses to distribution.

The primary components are all in different shaded regions.

**Multi-agent on Azure:** MyCTO converses, a deterministic orchestrator runs every workflow, agents get scoped customer context, humans handle exceptions only.

### Architecture (p1)

| Layer | Components |
|---|---|
| **AI Core (Azure)** | MyCTO Agent (router) · Workflow Orchestrator · Journey agents (Onboarding, Proactive Monitor, Advisor & Configure, Quote & Order Validation, Eligibility & Credit, Transact, Fulfilment Tracking, Billing & Settlement, Exception Resolution) · Azure OpenAI |
| **Context Engine** | Tenant profile & inventory (PostgreSQL) · Long-context memory · Retrieval index (AI Search) · Q2C record · Context Assembler |
| **Integration** | MS Graph / Entra / Intune · TD SYNNEX commerce adapter · Future connectors |
| **Channels** | Teams app · Web portal · Email/push · Ops Console |
| **Governance** | Consent · Tenant isolation · Audit log · Key Vault · Monitor · AI guardrails |
| **External** | M365 tenant · TD SYNNEX commerce & billing · Vendors (Dell, Lenovo, Apple, MS) · On-site partners |

### Workflow steps (p3-4)

| #   | Step                      | Maria: hires 3 staff      | Sam: unused licences    |
| --- | ------------------------- | ------------------------- | ----------------------- |
| 1   | Onboard / Trigger         | Capture hiring intent     | Spot unused seats       |
| 2   | Recommend                 | Bundle                    | Seat reduction          |
| 3   | Eligibility / sign-off    | Eligibility & quote       | Sam signs off users     |
| 4   | **Owner approval** (gate) | Binds exact offer         | Binds exact change      |
| 5   | Order                     | Release order             | Submit renewal change   |
| 6   | Fulfil                    | Fulfil & provision        | Apply on effective date |
| 7   | Bill & settle             | Invoice → payment matched | Invoice vs approval     |
| 8   | Verify & report           | Verify & report           | Verify & report         |

### Human gates & open items

| Exception → human | Open |
|---|---|
| Owner approves every spend · Credit → Credit team · Margin → Sales manager · API/shipment failure → manual fulfilment | Payment method · Local partners (Jake) · Live eligibility check · Zero-touch enrolment (assumption) |

*Page 2 ("1.1 - MVP in CIS") is empty.*


