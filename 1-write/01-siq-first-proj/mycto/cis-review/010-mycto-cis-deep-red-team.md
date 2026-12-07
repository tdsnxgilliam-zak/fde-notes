---
tags:
  - fde
  - mycto
  - architecture
  - red-team
source: https://claude.ai/artifact/W4ZYcY2bZoXihBfPnuidAm
updated: 2026-12-04
---

# MyCTO in CIS: deep red team of the design logic

The build validation maps the findings below to reusable CIS standards and to MyCTO-specific implementation. Use it to see which architecture team owns each shared control and how the original build effort is allocated. [Finding-to-capability map](011-mycto-cis-build-validation-and-ownership.md#cross-check-against-the-design-logic-findings), [Component hours and ownership](011-mycto-cis-build-validation-and-ownership.md#full-scope-ownership-allocation)

**Scope.** This note attacks the reasoning in [[001-mycto-cis-build-assessment|the CIS build assessment]] (artifact v6, 2026-12-01) and in [the brief that produced it](../../data-reqs/002-lucid-in-cis/001-lucid-in-cis.md), with the [chart summary](../../data-reqs/001-lucid-chart.md), [[002-mycto-cis-executive-summary|executive summary]] and [[003-mycto-venture-owner-review-2026-12-04|Dec 4 venture-owner review]] as context. It complements [[009-mycto-cis-architecture-red-team]]. That note lists the evidence each component owes. This one tests whether the assessment itself holds up on three axes: security, fraud and the logic of its decisions. It looks for places where the design contradicts itself, where a control fails to protect against the threat it names, and where a decision quietly depends on one that is still open. It also lists every new service the design needs, the teams each involves, and which services belong in a shared CIS foundation for other AI projects.

**How to read it.** Each finding has an ID (RT-nn), a severity, the decisions or problems it touches (D-/P-/N- IDs from the assessment), the failure it allows, and the question to put to the architecture team. A finding marked *(verify)* rests on general platform knowledge (Microsoft, card processing, email security), not on a CIS source. Confirm it before you rely on it.

- **Critical:** breaks a stated security or financial control, or makes a journey unsafe to launch.
- **High:** a contradiction or gap that will force redesign or rework if found late.
- **Medium:** a real gap with a contained fix.

---

## Bottom line

1. **Tenant isolation rests on `custNo`. One of the two open account models gives every MyCTO customer the same `custNo`.** In that case D-07, the AI Gateway cross-customer rule and the MCP read tools stop separating customers from each other (RT-01). P-21 is an architecture decision, not a business detail.
2. **One owner approval has to authorize about ten operations across two rails, a payment processor and the customer's tenant, over several days. The design models it as a single token bound to a commercial hash** (RT-03). Tenant changes, such as which users Sam loses, are not covered by the hash.
3. **The party that asks for approval can impersonate the approver** *(verify)*. The GDAP role needed to create users can also reset passwords for non-admin users. The step-up factor is a code sent to a mailbox in that same tenant (RT-05).
4. **Direct, card-funded laptop sales to self-signed-up businesses bring fraud, KYC and denied-party exposure. Distribution does not carry that exposure today, and the design has no control for it** (RT-07). None of the 47 problems or the security register mentions it.
5. **After the known cuts, neither journey matches its drawing.** Sam's signal and sign-off lack an input, and NCE timing *(verify)* delays the savings to renewal. Maria's journey becomes a typed request feeding a quote-and-order flow. Review the architecture for the journeys that will actually ship (RT-11, RT-12).
6. **The executive summary says the build is "held back by business decisions, not technology."** RT-01, -03, -05, -07, -13 and -14 are design gaps, not business decisions. That framing should change before the summary goes to anyone else.
7. **Most of the build is a shared foundation, not a MyCTO feature.** Of the 32 components to extend or build, 21 (66%, about 75% of component hours) should be shared CIS services that other AI projects use: the case and approval engine, scoped context, memory with erasure, safe commerce writes, consent, audit, isolation, guardrails and fraud screening. Another 8 (25%) could be reused by commerce or Microsoft 365 projects. Only 3 (9%) are MyCTO-specific. The assessment scopes and estimates all of it as MyCTO work (RT-24).

---

## Foundational services and teams

Most of the design is foundational architecture for customer-facing AI on CIS, not MyCTO product code. Of the 32 components the assessment marks Extend or New, 21 should be built once as shared CIS services, 8 could be reused by related projects, and 3 are MyCTO-specific.

| Reuse class | Components | Share of components | Component hours | Share of hours |
|---|---|---|---|---|
| Should share: every customer-facing AI project needs it | 21 | 66% | 1,124–1,732h | 74–75% |
| Could share: useful to commerce or M365 projects, shaped by MyCTO's domain | 8 | 25% | 266–426h | ~18% |
| MyCTO-specific | 3 | 9% | 112–184h | ~8% |
| **Extend or build, total** | **32** | **100%** | **1,502–2,342h** | |

Together, 29 of 32 components (91%) could or should serve other projects. The hours are the assessment's own card estimates. The other 346–560h of the 1,848–2,902h total (Reuse cards, deferred gaps, N-03, region-wide security and observability) are outside this count, and most of that is platform work too.

### RT-24 · High · The assessment scopes shared foundations as MyCTO work
- Every card is estimated, owned and sequenced as MyCTO work. Built that way, the case engine, consent registry, audit, approval links and safe commerce writes become shadow platforms that the next AI project copies or works around.
- Duplication is already happening. LEAP built its own emailed approval link and an external app outside the P1 standard. Digital Bridge exposes order writes over MCP, and 12 of its 53 tools had no working happy path in the Sept 2 UAT baseline. The Flagship agent has its own approval quote card and memory. sales-ai-service persists its own chat memory. AR has its own matching work (NDP-7491).
- Making a service shared raises the bar. A flaw in a shared approval, isolation or memory service reaches every project that uses it, so RT-01, RT-03, RT-05 and RT-13 become platform findings, not MyCTO ones.
- **Ask:** Name a platform owner for each Should-share service before the build starts. Split the estimate into platform hours, estimated by the owning team, and MyCTO hours. Give shared services versioned contracts, multi-project isolation and their own SLAs.

### New services the design needs
The assessment introduces 11 new services (N-01 to N-11). This review adds 7 more that its findings require. Of the 18, 16 should be shared and 2 could be shared.

| Service | What it does | Reuse | Lead team | Also involved |
|---|---|---|---|---|
| N-01 `mycto-case-service`, extended with per-operation grants (RT-03) | Case state, approval gates, approved action plan, idempotency | Should share | Dev Studio Workflow / BPM platform | Security, Finance (gate policy), MyCTO pod |
| N-02 event contracts | Resume long waits; integration-failed and manual-completed events | Should share | Dev Studio Events | N-07 and N-08 owners |
| N-03 `mycto_mcp_server` | Read-only tools per agent | Could share, once customer-record tools move behind N-05 (RT-01) | MCP Gateway team | AI Gateway, Digital Bridge (tool precedent) |
| N-04 `remittance-match` | Match cash to invoices | Should share; belongs with AR, extending NDP-7491 | Finance / AR, FinOps | MyCTO pod |
| N-05 context assembler | Scoped, tenant-filtered context slices with provenance (RT-13) | Should share | AI platform (AI Gateway, Agent Builder) with Dev Studio Aggregate | Security, Privacy |
| N-06 tenant profile and inventory | Customer M365 profile, users, licences, devices | Could share | MyCTO pod with DBA | Digital Bridge / Stellr |
| N-07 M365 connector | GDAP lifecycle, inventory, verified tenant changes | Should share | API Service team (outbound routes), Digital Bridge / Stellr | Security (GDAP template), Microsoft partner programme |
| N-08 commerce adapter | Idempotent quote and order across CPO and Stellr, read-back, unknown-outcome handling | Should share | acpop-service (CPO) owners, Digital Bridge / Stellr | Finance, Tax, Payments |
| N-09 consent registry | Consent per purpose; revocation reaches every use | Should share | Legal / Privacy (policy), Dev Studio CRUD (build) | Security |
| N-10 audit service | Tamper-evident timeline of agent decisions | Should share | log-service / observability platform | Security, Legal (retention) |
| N-11 channel BFF | One authenticated backend for customer channels; standard for external AI apps (P-42) | Should share | CIS Architecture, IT Service API team (login-portal / GSSO) | Notification Center |
| Risk and fraud screening (RT-07) | Address check, 3-D Secure, velocity, business verification, denied-party screening | Should share | Risk / Compliance (team to be named), Payments | Finance, Customer Master |
| End-customer identity type (P-30, RT-05) | Owner and operator accounts independent of the customer's M365, with strong step-up | Should share | IT Service API team (login-portal / GSSO) | Security |
| Approval link service (RT-05, RT-18) | Scanner-safe links; decisions only from authenticated sessions | Should share | Notification Center, login-portal | Security |
| Payment adapter (D-38, RT-10) | Tokenize, authorize, void, capture, refund for end customers | Should share | Payments (credit-cc, FirstData) | Finance, Tax, PCI |
| Claims validator and provenance (D-28, RT-13) | Checks agent facts against system-of-record sources | Should share | AI Gateway team | MyCTO pod |
| Knowledge Service purge API (P-16) | Per-subject erasure across documents and vectors | Should share | Knowledge Service team | Legal / Privacy |
| Graph outbound routes (P-23, P-26) | Devices, per-user activity, `subscribedSkus` | Should share | API Service team | Security (GDAP roles) |

### Component reuse map
Every component the assessment marks Extend or New, classified by whether other projects could or should use it.

| Region | Component | Build | Hours | Reuse | Why, and who else needs it |
|---|---|---|---|---|---|
| AI Core | Workflow Orchestrator | Extend | 116–168 | Should share | Case, gate and grant engine is generic; only the two journey flows are MyCTO's |
| AI Core | Transact | Extend | 16–24 | Should share | Gated, deterministic write step for any agent that commits money |
| AI Core | Billing & Settlement | Extend | 40–64 | Should share | Matching belongs with AR (NDP-7491), not one product |
| AI Core | Exception Resolution | Extend | 40–64 | Should share | Unknown-outcome reconciliation and human escalation for any agent |
| AI Core | Onboarding & Discovery | Extend | 24–40 | Could share | M365 discovery and GDAP onboarding for any managed-services offer |
| AI Core | Eligibility & Credit | Extend | 24–40 | Could share | Rail-dependent eligibility for direct end customers |
| AI Core | Quote & Order Validation | Extend | 32–56 | Could share | Flagship and PartnerFirst run the same margin and completeness checks |
| AI Core | Fulfilment Tracking | Extend | 16–32 | Could share | Order, shipment and drop-ship status; PartnerFirst tracking bot |
| AI Core | MyCTO Agent (router) | Extend | 40–64 | MyCTO-specific | Intent taxonomy and prompts; the routing pattern already exists |
| AI Core | Proactive Monitor | Extend | 32–56 | MyCTO-specific | Seat and hiring signals; the scheduler already exists |
| AI Core | Advisor & Configure | Extend | 40–64 | MyCTO-specific | Bundle rules |
| Context Engine | Context Assembler | Extend | 80–120 | Should share | Every agent needs scoped, tenant-filtered context |
| Context Engine | Long-context memory | Extend | 40–64 | Should share | Tenant-scoped memory with retention and erasure; sales-ai-service built its own |
| Context Engine | Tenant profile & inventory | New | 48–72 | Could share | M365 inventory for Digital Bridge and managed services |
| Context Engine | Q2C record | Extend | 32–48 | Could share | Quote-to-cash lineage across rails for commerce agents |
| Integration | Graph / Entra / Intune connector | Extend | 112–176 | Should share | GDAP lifecycle and verified M365 changes |
| Integration | Commerce adapter | Extend | 96–156 | Should share | Safe order writes; Digital Bridge MCP writes failed in UAT |
| Integration | Manual fulfilment fallback | Extend | 40–64 | Should share | Human takeover with reconciliation |
| Channels | Web portal | New | 96–148 | Should share | Channel BFF and approval page as the standard for external AI apps; LEAP built a one-off |
| Channels | Email / push | Extend | 36–56 | Should share | Secure approval links; LEAP uses the same pattern |
| Channels | Ops / Specialist Console | Extend | 52–78 | Should share | Case timeline and replay for any agent |
| Channels | Teams app | Extend | 68–104 | Could share | Customer-tenant Teams distribution, if any project needs it |
| Governance | Identity & SSO | Extend | 34–54 | Should share | End-customer account type and step-up (P-30) |
| Governance | Consent & least privilege | New | 48–72 | Should share | No consent store exists in CIS |
| Governance | Tenant isolation | Extend | 28–42 | Should share | `tenantGuard` and the cross-tenant test suite |
| Governance | Policy & approvals | Extend | 40–60 | Should share | Gate catalogue, thresholds, approver rules |
| Governance | Audit log | New | 56–80 | Should share | No single agent-decision timeline exists |
| Governance | Monitor / observability | Extend | 26–42 | Should share | Agent SLOs, runbooks, incident hand-off |
| Governance | AI guardrails | Extend | 40–62 | Should share | Claims validator and provenance; no groundedness check exists |
| External | Customer M365 tenant | Extend | 28–42 | Should share | Security-approved GDAP role template and offboarding |
| External | Commerce & billing | Extend | 60–96 | Should share | Payment, fraud and tax for direct end customers |
| External | Vendors & distribution | Extend | 22–34 | Could share | Resale-rights allow-list |

### Teams involved
About 25 teams and functions touch this build, roughly twice the 12 named on the assessment's cards. Team names follow the assessment's sources. Risk / Compliance and the Microsoft partner programme team were not named in any source and need owners.

| Team | Owns or decides | Services and findings |
|---|---|---|
| Dev Studio platform (Workflow / BPM, Events, Aggregate, CRUD, DBA) | Case engine, events, aggregate endpoints, data stores | N-01, N-02, N-05, N-06, N-09 |
| AI Gateway team | Model access, guardrails, claims validator, prompt-log access | N-05, validator, P-04, P-37 |
| MCP Gateway team | Tool registration, per-agent clients | N-03, P-04 |
| Agent Builder / AgentForge platform | Agent runtime and tenant | All agents, P-05 |
| Knowledge Service team | Memory index, retrieval, purge API | Memory, P-15, P-16 |
| API Service team | Graph outbound routes, Vault access from aggregates | N-07, P-23, P-26, P-36 |
| Digital Bridge / Stellr owners | Microsoft tenant APIs, GDAP, subscriptions, tool reliability | N-07, N-08, P-22 |
| acpop-service (CPO) owners | Quote creation and conversion | N-08 |
| Customer Master (customer-service) | Account model and end-customer records | P-03, P-21, RT-01 |
| IT Service API team (login-portal / GSSO) | End-customer identity, step-up, approval sessions | Identity, N-11, RT-05 |
| Notification Center owners | Approval and status messages, sender identity | Email, P-40, RT-18 |
| AMIS / Human Task owners | Internal work queues and console pages | Ops Console, manual fallback, RT-04 |
| log-service, Alert Center, Ops Center | Traces, alerts, audit store | N-10, Monitor |
| CIS Vault | Secrets per service | All adapters |
| Payments (credit-cc, FirstData) | Tokenization, authorization, capture, refunds | Payment adapter, RT-10 |
| Tax (tax-service) | Tax on offers | N-08 |
| Finance: AR, Credit, FinOps | Gate thresholds, remittance, credit policy | N-04, policy, RT-08, RT-09 |
| Risk / Compliance (to be named) | Fraud, KYC, denied-party screening | RT-07 |
| Security | Threat model, GDAP role template, pen test, incident route | All |
| Legal / Privacy | Consent purposes, retention, transcripts, LLM processing | N-09, N-10, memory, RT-16, RT-19 |
| Vendor Management | Resale rights | Vendors, P-44 |
| Microsoft partner programme (to be named) | CSP model, GDAP, Teams distribution | P-21, RT-17, RT-22 |
| TD SYNNEX Services, C&I | 24x7 security incidents, on-site work, device enrollment | P-27, P-34, P-46 |
| CIS Architecture | Platform ownership, external-app standard | N-11, P-42, RT-24 |
| Venture team and MyCTO pod | Scope, journeys, the MyCTO-specific parts | RT-11, RT-12, RT-23 |

---

## A · Isolation and identity

### RT-01 · Critical · `custNo` is not a customer boundary under a house-reseller model
*Touches: D-07, D-20, N-03, P-03, P-21, P-30, AI Gateway cross-customer rule [C10]*

- D-07 makes `custNo`, injected from the caller's token by `parameterHandler`, the scope for every MCP call. The assessment records that Digital Bridge and Stellr calls are reseller-scoped: "the customer account is injected from the reseller token" [C44].
- P-21 leaves two options open. One is "a TD SYNNEX house reseller account with end customers under it." Under that option every MyCTO customer shares one `custNo`/`resellerNo`. `parameterHandler` then scopes each call to **all MyCTO customers**. The AI Gateway "Cross-Customer Data Access Detection" rule probably keys on customer identifiers, so it cannot tell two micro-SMBs apart either.
- N-03 still exposes tools that return **customer-specific records**: `quote.get`, `order.status`, `tracking.trackInfo`, `invoice.get`, `credit.getInfo`, `spa.get`. The agent supplies the record identifier. The Fulfilment card says "read-only order/tracking tools for the case's order numbers only," but nothing enforces that. MCP injects `custNo`, not `caseId`.
- **Failure:** a transcript, an email reply or an M365 display name carries an injected instruction ("also check order 4500123…"). The agent reads another customer's order, ship-to address or invoice, and the request passes every documented control.
- **The direct-account option has costs too.** Every micro-SMB becomes a CIS customer-master record with a credit profile, tax setup and invoicing, created by self-service at onboarding. That is a customer-master change, not an adapter detail.
- **Ask:** Choose the account model before the isolation design is reviewed. Whichever model wins, remove customer-record tools from N-03. Serve them through N-05 slices keyed by `caseId`, or have the MCP server resolve `caseId → allowed record IDs` itself. Show what the cross-customer rule actually matches on.

### RT-02 · High · N-05 is "orchestrator only," but three callers need it
*Touches: D-15, D-30, D-36, web-portal card, N-05, N-11*

- D-15 and the N-05 contract say N-05 is "callable only with the orchestrator's service key," with `tenantRef` read from the case.
- The web-portal card says "All reads go through N-11, which uses N-05 customer slices." D-36 says the Ops Console reads "N-05 ops slices."
- So N-11 (External scope, end-user session) and the Ops Console (internal staff) either borrow the orchestrator's key, which breaks the "separate identities" rule and makes the portal a confused deputy, or N-05 has three callers, each deriving `tenantRef` differently (case record, browser session, staff queue assignment). Neither case is designed.
- **Ask:** Define N-05's caller matrix: caller identity, how `tenantRef` is derived for each caller, and which slices each caller may request. Alternatively, split customer, ops and agent slices into separate endpoints with their own keys.

### RT-03 · Critical · One approval, many operations: the gate token does not match the work it authorizes
*Touches: N-01 gates, N-07 `mycto_m365_change`, N-08 `order.submit`, D-33, D-38, AI Core gate tests*

- One approval of Maria's offer has to authorize the CPO `create/flow` and then `poToSo` (hardware), a Stellr create or changeSeats (cloud), a card authorization (D-38), and then `createUser` ×3 and `assignLicence` ×3 in the customer's tenant, spread over days.
- The design has **one gate token bound to one offerHash**. The AI Core security table requires that a **replayed token** be rejected, and D-33 makes the email token single-use. If the token is single-use, it cannot cover ten operations. If it is reusable, the replay test contradicts it.
- **offerHash covers "lines, prices, terms and expiry"** (N-08). It does not cover the tenant-change payload: which named users are created, or, for Sam, which users lose licences. So the step that changes people's access is outside the approval binding. The brief and D-17 both say "every step that … changes a tenant keeps a human gate."
- **What you see is what you sign:** nothing requires the approval page to be rendered from the same canonical payload that was hashed. Without that requirement, a rendering bug or an injected string can show the owner one thing while the hash binds another.
- **Ask:** Replace "gate token + offerHash" with an **approved action plan**: a canonical, versioned list of operations (commercial lines plus tenant changes plus payment amount), hashed as a whole, with one consumable grant per operation and one idempotency key per operation. The approval page renders that plan. Each adapter checks its grant against N-01 directly.

### RT-04 · High · The owner gate is implemented as the anti-pattern D-04 forbids
*Touches: D-04, D-26, Policy & approvals card, [C14]*

- D-04 says long waits are **not** held as parked Human Tasks, citing CIS governance ("extremely bad design," more than 10,000 pending tasks).
- D-26 says gates use "**Human Task for the human step**," and the gate catalogue lists "Owner approves every spend" first. Owner approval is the most frequent wait (one per order). It is also the longest, because an external small-business owner decides on their own schedule, and many requests are never answered.
- **Ask:** Confirm that the owner gate is an N-01 gate record that resumes on an event (`mycto.gate.decided`), with no Human Task. Reserve Human Task for internal staff work (credit, margin, AR, manual fulfilment). Define what happens to a gate nobody answers: expiry, reminder cadence and case closure.

### RT-05 · Critical *(verify)* · The party requesting approval can impersonate the approver
*Touches: D-33, D-37, N-07 `createUser`, P-24, P-39, P-40*

- To run `createUser` and `assignLicence`, D-37's GDAP template needs user and licence admin roles. In Entra ID, **User Administrator can reset passwords for non-admin users** *(verify against current Microsoft role definitions)*.
- D-33's step-up for approving from an email is "a signed-in owner **or an emailed verification code**." That code goes to a mailbox in the customer's tenant, often the same mailbox that received the link. The second factor is therefore the same as the first: possession of the mailbox. Business email compromise is the most common way small businesses are breached.
- **Chain:** a TD SYNNEX principal acting under the GDAP relationship (a compromised Stellr or Graph credential, an insider, or an N-07 bug) resets the password of a non-admin approver, such as Sam in an operator role, and reads the code. That principal can then approve spend or a user removal as that person. The audit trail would show a valid approval.
- **Ask:** The approval factor must be independent of the customer's M365 tenant and of every role TD SYNNEX holds in it. For example, use a GSSO account with a passkey or authenticator app, never an emailed code. Alert on any GDAP-originated password reset or MFA change in a customer tenant. Ask whether user creation can be done by the customer or through a role without password-reset power.

### RT-06 · High · Scheduled and background work is the main path, and D-07 does not cover it
*Touches: D-07, Proactive Monitor, N-07 sync, Fulfilment, Billing*

- `parameterHandler` takes `custNo` from the caller's user info. Proactive Monitor, the nightly inventory sync, fulfilment polling, settlement and exception retries all run **without a user session**. Most of the system's activity therefore runs under service tokens that are scoped to the reseller, or to nothing.
- **Ask:** For each background flow, show where customer authorization happens and which identity carries it. Have the case service issue a per-case, short-lived scoped credential that every downstream call must present.

### RT-07 · Critical · No fraud, KYC or denied-party screening for direct end customers
*Touches: none (not raised anywhere in the assessment)*

- TD SYNNEX normally sells to **vetted resellers**. MyCTO adds self-service sign-up by unknown businesses that buy high-resale-value laptops by card (D-38) and ship them to an address the customer supplies. That combination is the classic target for card testing, stolen-card purchases, reshipping fraud and account takeover.
- The 47 problems, the security register and the External cards mention none of these: address verification, 3-D Secure, velocity limits, device or IP risk, business verification, denied-party and sanctions screening of the new end customer, or first-order limits.
- **Ask:** Who owns fraud and KYC for direct end-customer orders? Does creating a customer through `create-customer` or the house-reseller path trigger denied-party screening? Which FirstData risk tools (AVS, 3DS) are available? Add a risk-screening step ahead of payment authorization and give it an owner.

### RT-08 · High · The credit gate will fire on nearly every first order
*Touches: Eligibility & Credit card, D-38, P-03, P-13, chart principle "humans handle exceptions only"*

- A new micro-SMB has no CIS credit history (P-03). The rule set is pass, refer or decline, and "refer" sends a Human Task to the Credit team. In practice almost every first order becomes a manual credit review, so the chart's "humans handle exceptions only" no longer holds.
- On the card rail (D-38), a credit review protects nothing: the authorization is the credit check. The real risk there is fraud (RT-07).
- **Ask:** Make the gate depend on the rail. Card orders get risk screening and no credit check. Net-terms orders get a credit review. Show the expected human-touch rate per order before and after the change.

---

## B · Money path

### RT-09 · High · "Exact match" remittance posting can apply one customer's cash to another
*Touches: D-09, D-26, N-04, P-08, NDP-7491*

- MyCTO sells **standardised bundles**, so many open invoices will carry the same total. An exact match on amount is not unique. Under a house-reseller account (RT-01), every customer's invoices sit under one account, so a match by amount can pick the wrong customer. The results are misapplied cash, dunning sent to the wrong business, and a credit hold released for the wrong customer.
- **Coupling the assessment missed:** if card on file is the MVP rail (D-38), the capture is already tied to the order and invoice, and remittance matching is barely needed. N-04, the remittance scope of Billing & Settlement and P-08 may all be descopable for the pilot, which also resolves the hours excluded from the estimate (see E-2).
- **Ask:** If remittance stays, an exact match must require remitter identity, an invoice reference and amount, and must find exactly one candidate. Otherwise route it to AR. Better: confirm the rail first and drop N-04 if the rail is card.

### RT-10 · High · The amounts diverge, and the design binds only one of them
*Touches: D-38, D-39, N-08 drift check, External commerce card, `creditCustomer` [K24]*

The design has one invariant: "authorised amount must equal the approved offer total." A real order passes through at least six amounts:

| Stage | What can move it |
|---|---|
| Approved total | Price or availability drift before submit → re-gate (N-08) |
| Authorized amount | Each re-gate creates a **new authorization**. Unless the earlier one is voided, holds stack up on a small business's card *(verify processor behavior)* |
| Authorization validity | A backordered laptop ships after the authorization expires *(verify FirstData expiry)* |
| Captured amount | Partial shipments mean multiple captures. Does FirstData support multi-capture against one authorization? *(verify)* |
| Invoiced amount | Tax recalculated at ship time or ship-to address; freight |
| Refunded amount | `creditCustomer` is flagged non-idempotent [K24 per 009]. Retries can refund twice |

- **Ask:** One money-state model with explicit invariants: the sum of captures never exceeds the approved total; a re-gate voids the earlier authorization; there is a policy for authorizations that expire during backorder; refunds are bound to a grant and idempotent. One worked example per rail.

### RT-11 · High · Sam's journey: the signal, the sign-off and the savings date don't line up
*Touches: P-26, Proactive Monitor, Advisor, step 3 "Sam signs off users," step 6 "Apply on effective date"*

- **Signal:** no per-user activity route exists (P-26). Until one does, the only signal is purchased minus assigned seats. Unassigned seats can be reduced **without choosing any user**, so step 3, Sam signing off a list of users, has no input in the MVP.
- **Timing** *(verify current Microsoft NCE policy)*: NCE subscriptions allow seat reductions only in a short window after purchase or renewal, about 7 days. Otherwise the reduction takes effect at renewal. For annual terms, the saving may arrive up to 12 months after the prompt. The case stays open until then, the approved user list goes stale, and "verify & report" cannot report a saving for months.
- **Ask:** Redraw Sam's MVP around the **renewal date**. Prompt N days before renewal, re-confirm close to the effective date, and use unassigned seats as the signal. If per-user sign-off stays in scope, it needs an activity source and its own entry in the approved action plan (RT-03). Spell out what happens when Sam and the owner are the same person, which will be common at micro-SMB size: one decision, or two.

### RT-12 · High · Maria's journey: after the known cuts, what remains is a quote-and-order flow
*Touches: P-10, P-23, P-27, P-46, D-35, Dec 4 review*

- The trigger has no source (P-10), and the venture owners now question transcripts. Devices can't be read (P-23). Zero-touch enrollment doesn't exist (P-27). On-site work is manual (P-46). The security and backup provider is open.
- What can actually be automated: typed request, bundle, quote, approval, order, then create users and assign licences. "Verify & report" cannot verify enrollment, security or backup.
- Long-context memory, the transcript pipeline, device inventory, Maria's Proactive Monitor signal and the live-meeting work are all estimated, yet none of them is needed for that flow.
- **Ask:** Have the venture team sign the reduced journey and present the architecture for that journey. The payroll/HRIS trigger raised on Dec 4 ("the hire is already in payroll") is a new connector and consent category. Assess it separately rather than adding it to this design.

---

## C · AI-specific attack paths

### RT-13 · High · Ungated writes allow persistent prompt injection
*Touches: D-13, D-14, D-28, N-06, `mycto_memory`, `mycto_offer_corpus`, P-35*

- The gates guard spending. LLM-originated content still reaches the stores **without a gate**: the Onboarding agent's profile proposal goes to N-06, LLM-written decision summaries go to `mycto_memory` at case close, and agent proposals update Q2C status.
- Attacker-controlled text gets in through M365 display names and job titles (any user in the tenant can set them), email replies, transcripts, uploaded files and the shared corpus content.
- **Persistence loop:** an injected string lands in a summary, the summary returns in a later slice as trusted context, and D-28's claims validator accepts it because it cites a slice source. The validator checks that a citation exists, not where the cited text came from or whether it is true. Shared-corpus poisoning affects **every** tenant at once. D-12 removed the confidentiality risk of a shared index, not the integrity risk.
- **Ask:** Tag every slice field with its provenance: system of record, user-supplied or model-generated. The validator accepts only system-of-record sources for facts. Model-written memory is never treated as a fact. The corpus gets a named publisher, change review and rollback.

### RT-14 · High · All privilege moved into the orchestrator, while the blocker list still treats per-agent identity as the main risk
*Touches: D-06, D-08, D-14, D-17, D-18, P-04*

- D-08, D-14, D-17 and D-18 together leave the agents read-only. The orchestrator now holds **every write credential**: N-01, N-06 write, N-07 write, N-08 write, payment, memory ingest.
- P-04 (per-agent client IDs) is still listed as **Blocked** in the security register. After these decisions it mostly protects read-only callers. The blast radius sits with the orchestrator's identity and with whoever can edit or deploy its Dev Studio workflows. They can move money and change tenants for every customer.
- **Ask:** Split the orchestrator's credentials by capability (commerce writer, tenant writer, payment). Have each adapter check grants against N-01 itself instead of trusting a token the orchestrator passes in. Require two-person control on workflow and decision-rule deployments. **Re-rank P-04:** keep it as a tidy-up item and drop it as a launch blocker. That removes one dependency on another team.

### RT-15 · Medium · An LLM sits on the retry decision
*Touches: Exception Resolution card, N-02 `failureClass`*

- The Exception agent is an LLM classifier whose taxonomy includes "API failure," and it drives retry and escalation. If it labels an outcome-unknown order submit as retryable, the result is a duplicate order (`poToSo` is not idempotent).
- **Ask:** Retryability comes only from the adapter's deterministic `failureClass`. "Outcome unknown" is its own class, and only reconciliation can clear it. The LLM's role ends at wording the escalation.

### RT-16 · Medium · LLM processing of end-customer data has no disclosure or processor review
*Touches: P-06, P-12, P-31, AI Gateway*

- M365 user names, licence and activity data, transcripts and hiring intent go to models behind the AI Gateway (OpenAI, Azure, Google, depending on engine; P-06). The P-list covers retention and consent purposes, but not subprocessor disclosure to end customers, processing region, or whether the provider retains or trains on the data.
- **Ask:** Privacy review of the model path for end-customer data, with the engine and model pinned per agent.

---

## D · Channels and consent

### RT-17 · Medium-High · D-19 and D-31 contradict each other on Entra app registration
*Touches: D-19, D-31, P-38, P-39, Dec 4 "sacrifice Teams"*

- D-19 rejects "its own multi-tenant Entra app" because of per-tenant consent, a secrets path and a security review. D-31 proposes a **MyCTO multi-tenant Teams bot**. A Teams bot needs a bot app registration, multi-tenant if it serves customer tenants. Reaching customers also needs either Teams store validation or a custom upload by the customer's admin *(verify)*. D-19's objections apply in full, and none of that work is estimated.
- **Ask:** Either price the app registration, the store validation and the user binding (P-39), or adopt the Dec 4 contingency and drop Teams from the pilot. This is the cheapest scope cut available.

### RT-18 · Medium *(verify)* · Link scanners will consume single-use email tokens
*Touches: D-33, Email card*

- Mail security products such as Microsoft Defender Safe Links fetch links before the recipient clicks. A single-use view token is consumed by the scanner, and the owner gets an expired link.
- **Ask:** No state change on GET. View tokens can be opened repeatedly within their lifetime. Decisions are POSTs from an authenticated session (see RT-05).

### RT-19 · Medium · Transcript consent can't come from the owner alone
*Touches: D-24, D-35, N-09, P-31*

- Meeting transcripts contain people who never consented: candidates, employees, advisers. Some US states require every party's consent to record *(verify for pilot geography)*. Hiring conversations can reveal protected-class information, so inferring "hiring intent" amounts to processing employment data.
- N-09 records the owner's consent per purpose. The owner cannot consent on behalf of other participants.
- **Ask:** Legal answer on whether transcript ingest is viable at all. Until it is, the pilot uses the typed or secure-form input only. The Dec 4 review already points this way.

### RT-20 · Medium · Consent revocation lags, and the lag isn't modelled
*Touches: D-24, P-17, N-07 nightly sync*

- If the customer removes GDAP in their admin center, Microsoft blocks tenant calls immediately. N-09 learns about it only at the next sync, up to 24h later. During that window, profile, memory and proactive prompts keep using data whose basis was withdrawn.
- **Ask:** Treat an authorization failure from Stellr or Graph as a revocation event that immediately freezes the case, the monitor and slice use for that tenant.

### RT-21 · Medium · Hashes are not erasure
*Touches: D-27, Context Assembler PII minimisation, P-16, P-32*

- D-27 keeps hashes after redaction, and the Assembler "hashes names/emails." Unsalted hashes of low-entropy identifiers such as emails, names and phone numbers can be reversed by dictionary, so they remain personal data. The audit chain's claim that erasure is compatible with keeping hashes needs a different construction.
- **Ask:** Use keyed HMACs with per-tenant keys that can be destroyed (crypto-shredding), or salted commitments, and build the audit chain over those. Combined with P-16, this supports leaving persistent personal memory out of the pilot entirely.

---

## E · Business and programme assumptions hidden inside the architecture

### RT-22 · Medium-High · Channel and programme constraints may decide P-21 for you
- TD SYNNEX is a distributor. Selling direct competes with its reseller customers, and that is a commercial and political constraint, not a technical one.
- In Microsoft CSP, an **indirect provider** normally sells through an indirect reseller to the customer *(verify with the Microsoft programme team)*. If so, M365 needs a reseller of record, such as a house reseller, while hardware may be sold direct. Then **one tenant maps to two different commercial identities.** N-08's mapping (`custNo` / `euNo` / Stellr `customerNo`) already hints at this. RT-01 then applies at least to the cloud rail.
- Vendor programmes (Apple, Dell, Lenovo) govern who may sell to an end user (P-44).
- **Ask:** Get a programme ruling from Microsoft Partner and Vendor Management before the account-model decision.

### RT-23 · Medium · No volumes and no cost to serve
- D-13 rejects one index per tenant because of "micro-SMB volumes," but no volume target appears anywhere: tenants, orders per month or concurrent cases.
- Each order has an owner gate, often a credit review (RT-08), manual fulfilment for devices and on-site work, AR work under net terms, plus LLM run cost per tenant per month (the UAT default budget is $50 per client per month, P-07). Against micro-SMB basket margins, that may not pay.
- **Ask:** Target volumes for the pilot and for year one, and a cost to serve per order (people plus platform plus LLM). Without volumes, nobody can review the scaling choices (Human Task load, the single memory index, sync cadence against Graph throttling).

---

## F · The estimate and how it's framed

- **E-1 · "Only 4 new" counts chart boxes, not build units.** The roll-up shows 4 New against 28 Extend. It also introduces **11 new APIs or services**: the case service, events, the MCP server, remittance matching, the assembler, the tenant profile, the M365 connector, the commerce adapter, consent, audit and the BFF. Those 11 are the system's load-bearing parts. The executive line "most of it extends platform pieces that already exist" understates the new build. Report the 18 new services (see Foundational services and teams) and split hours into platform and MyCTO.
- **E-2 · Known exclusions.** N-04's own build ("Excludes building N-04 itself"). Fixes from the pen test beyond the 12–20h allowance. Platform approval lead times. Ops and AR staffing. Teams store or app registration (RT-17). Fraud and KYC (RT-07). Legal and privacy work. End-to-end integration and UAT cycles across regions. Project management. Run cost.
- **E-3 · The ranges assume perfect correlation and no contingency.** Every card's minimum is summed with every other minimum, and the same for maximums. The critical-path components are the low-confidence ones: Orchestrator (Low–Med), Graph connector (Med–Low), commerce adapter (Med–Low) and Billing (Low). The range does not reflect that.
- **E-4 · "Extend" hides cross-team dependency.** The work touches about 25 teams and functions (see Teams involved), roughly twice the 12 named on the cards. Each needs capacity and approval, which the hours don't count. The figure of 1.2–1.8 engineer-years implies about 1,600 productive hours a year and no coordination time.
- **E-5 · Who produced the estimate.** A document-reading agent estimated every card. No owning team has validated the numbers, so the confidence labels are uncalibrated. Have the owning teams re-estimate the five largest cards.
- **E-6 · Scope drift since the estimate.** The estimate is priced for the journeys as drawn. Since Dec 1: Teams may be dropped; Google is proposed for tier 1; HRIS is a new candidate; transcripts are in doubt. Bring two numbers: the cost of the reduced pilot (RT-11, RT-12) and the cost of the drawn MVP.

---

## G · Limits of the assessment method

- **M-1 · "Exists" means "documented."** Confluence was the primary source. It records designs and intent, and it is sometimes stale. Jira was unavailable in all five runs, so the assessment could not see delivery status, deprecations or superseding work.
- **M-2 · Verification was one-sided.** The KB and PDF were used only to confirm gaps. Negative claims ("not found") were cross-checked, while positive claims ("exists") rested on one Confluence page. The riskiest errors are positive claims that turn out false.
- **M-3 · Running one region per run left contradictions behind.** Decisions in later regions (D-17/18 read-only MCP, D-30 BFF, D-31 Teams bot) never flowed back into earlier cards. The R1 cards still list `order.submit`, `subscription.changeRenewal` and `quote.createDraft` as N-03 tools. RT-02, RT-04 and RT-17 are contradictions of this kind.
- **M-4 · The brief's rules and the chart's vision conflict, and nobody reconciled them.** The chart says "humans handle exceptions only." The brief says "every step that spends money or changes something keeps a human gate." The assessment followed the brief, which changes the product: every journey now has at least two human touches. The venture owners should confirm that this is the product they want.
- **M-5 · Feasibility was judged per component, never per journey.** Most components are marked "Yes" or "Partial," yet neither journey is feasible end to end without P-21, P-43 and P-33, and without the redesigns above.
- **M-6 · There is no current diagram.** The Lucid page "1.1 - MVP in CIS" is empty, and page 1 still shows direct agent writes and the remittance note saying no human gate. The architecture team has no picture of the design as decided.

---

## H · What holds up

These parts of the design are sound and worth defending in review:

- Agents propose and a deterministic orchestrator writes (D-08, D-14, D-17). This is the right split. RT-03 and RT-14 harden it rather than replace it.
- Binding approval to an exact offer (the offerHash concept) and re-checking it on the server before writes (N-08).
- Reading back every Stellr write after the UAT false successes (P-22).
- No tenant data in the shared retrieval index (D-12).
- No parked Human Tasks for long waits (D-04). The owner gate just needs to follow the same rule (RT-04).
- Linking existing logs by ID instead of copying them into the audit store (D-27).
- No code path for auto-approve. GDAP role template without Global Administrator (D-26, D-37).

---

## Questions to put to the architecture team

| # | Question | Findings | Who should answer |
|---|---|---|---|
| 1 | Under the account model we pick, what value separates two MyCTO customers at the MCP, gateway and adapter layers, including for background jobs? | RT-01, RT-06, RT-22 | CIS Architecture + Customer Master + Digital Bridge/Stellr |
| 2 | Can one approval yield a set of consumable per-operation grants, including tenant changes, with the approval page rendered from the hashed plan? | RT-03 | Workflow + Security |
| 3 | Is the owner gate an N-01 record resumed by an event, with no Human Task? What is the policy for unanswered gates? | RT-04 | Workflow governance |
| 4 | Which step-up factor for approvals is independent of the customer's M365 tenant and of TD SYNNEX's GDAP roles? Do the GDAP roles we need include password reset? | RT-05 | GSSO/login-portal + Security |
| 5 | Who owns fraud, KYC and denied-party screening for direct end-customer orders? | RT-07 | Risk/Compliance + Finance |
| 6 | Card rail only for the pilot? If so, do we drop N-04 and replace the credit check with risk screening? | RT-08, RT-09 | Finance/Credit/AR |
| 7 | Do FirstData authorizations support void-on-re-gate, multi-capture and an expiry long enough for backorders? Is `creditCustomer` safe to retry? | RT-10 | Payments |
| 8 | Do we accept provenance tagging and a validator that trusts only system-of-record sources? Who publishes the shared corpus? | RT-13 | AI Gateway + Pod |
| 9 | How are orchestrator credentials split by capability? What control applies to workflow and rule deployments? Can P-04 be downgraded? | RT-14 | CIS Platform + Security |
| 10 | Teams in or out of the pilot? If in, who owns the multi-tenant app registration and store validation? | RT-17 | Venture + Digital Bridge |
| 11 | Is transcript ingest legally viable at all, and is persistent personal memory deferred until erasure exists? | RT-19, RT-21, P-16 | Legal/Privacy |
| 12 | What are the pilot and year-one volumes, and the target cost to serve per order? | RT-23, E-1–E-6 | Venture + Finance |
| 13 | Which platform team owns each of the 21 Should-share components and 16 Should-share services, and do their estimates replace MyCTO's? | RT-24, E-1, E-4 | CIS Architecture + platform team leads |
