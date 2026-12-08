---
tags:
  - Capabilities
---
## Meeting Context
---
**Updated review agenda.** Review customer and workload authority, durable execution and approval evidence, and downstream contracts and the change cycle. Apply the same UAT criteria to both platforms. [CIS and Foundry Architecture Reconciliation](https://chatgpt.com/space/page_f0d68c65a26c81918fdd90ff2cdf6f9f)

There is a meeting with CIS owners and developers that will review our architecture review of CIS. They are essentially reviewing what the estimated effort is to align on feasibility for this venture to be built in CIS at extreme velocity as required from an FDE. 

## Presentation approach
---
**Angle: run a joint feasibility check, not a pitch.** Don't argue that CIS is infeasible. Ask the CIS team to check whether it meets a bar they agreed to, and let them supply the answers. Never put the conclusion (Foundry) on a slide.

**The mechanic: let the room apply the labels.** Our component report labelled 19 of 40 components "Exists." When three red-team models applied a strict definition, only 2 stayed "Exists": the Ops console and the manual fallback. Don't show that result. Show the definitions, get the room to agree to them, then ask the room to label each piece. If the definitions are fair, the room will downgrade the labels itself, and nobody can say we did it to them.

**Format: build two presentations**
1. **White-labeled:** no mention of EU direct, but it still covers the most crucial components. This is the default for the meeting.
2. **EU direct:** the same deck, plus the high-priority EU direct problems added under the area they belong to (see [[#EU direct version additions]]). Use it only if EU direct has to come up.

**Instructions**
1. **Agree the bar first.** Slide 1 defines "feasible at FDE speed" and the room edits it. For example: the first journey runs in UAT with real identities within [N] weeks; the pod's core path never waits on another team's release window; every dependency has a named owner and date; anything relied on has been shown working, not just documented. Every later slide is measured against their bar.
2. **Agree the labels second.** Slide 2 defines the five status labels (see "How we'll label each piece" under Slide content). The test that matters is whether an owning team has to change their contract, route, claim, API or behavior. If they do, it isn't "Exists."
3. **Present capabilities, not venture logic.** For each primary component, separate the underlying platform capability from the venture-specific logic that extends it. Discuss the capability; the venture logic is pod-owned work that's the same on any platform.
4. **Walk each focus area; the room labels and sizes it.** Break each area into subcomponents (see the slide pattern below). For each one, the room gives the label, the owner and the effort. The CIS team sizes it, not us. This is also the honest position: our estimates were produced from documentation, and no owning team has validated them.
5. **Turn every "CIS can do that" into a commitment.** Follow up with: who owns it, is there a ticket, what's the earliest date, and has it been shown working anywhere? Infeasibility should come from the chain of owners, release windows and untested pieces, not from a technical "no."
6. **Settle the "extends" definition with TRDC.** The "extends" breakdown is the five-label scale on Slide 2. Before the meeting, confirm with TRDC \____ that their meaning of "extend" matches "Needs extension": an owning team adds or changes something, or a proof is still needed. If TRDC uses "extend" to mean "configure," the whole labelling exercise means something different, so agree it first.
7. **Credit CIS early and accurately.** The red team confirmed CIS has the right engines; what's missing is the customer-level contract on top of them. Say that out loud. It's true, and it puts the gaps where they belong.
8. **Keep a running scorecard on a whiteboard:** how many pieces the room labelled Exists / Needs extension / New shared build, plus "no owner" and "no date." Don't comment on it during the meeting; show it at the end.
9. **End with open questions, not an answer:** "What would a platform have to provide out of the box for us to hit the bar?" and "What has to stay in CIS no matter what?" Their list should describe Foundry, and CIS keeps the system of record, APIs and write-back, so the outcome is CIS + Foundry.

**Before the meeting**
- **Re-verify the "exists" evidence.** Every citation in our notes was captured on 2026-11-30 or 2026-12-01 and hasn't been re-checked. Re-open these in Confluence or the KB so nobody can catch a stale claim:
	- NDP-7270, NDP-8148, NDP-7993
	- NDP-8311
	- the Event Driven Guide outbox
	- the acpop `CREATE_PO` lock
	- the Digital Bridge zero-success page and its later retests (C45)
- **De-duplicate the hours.** The red team found the same pattern priced in many places. Retry, idempotency and read-back alone appear in up to 7 cards (162–244h). Tenant checks, GDAP and ingress are also counted more than once. Treat the A1–A9 items as roll-ups. Never add them to the component hours.

**Don't**
- Mention EU direct unless it's necessary.
- Show our own status labels before the room has labelled. Show the red-team counts only if someone insists that a piece "exists."
- Lead with the 1,848–2,902h total or the CIS vs Foundry comparison deck. Keep the narrowed-pilot numbers (688–1,112h plus 112–208h of validation, with shared platform work not estimated) for when someone says "just narrow the scope." See [[011-mycto-cis-build-validation-and-ownership]].
- Present the historical 70% or preliminary 50–65% Foundry savings as decision figures. The reconciled comparison requires a matched production slice and a measured change cycle.
- Imply that another platform solves customer identity or isolation. The red team found the account model, end-customer isolation and external owner identity are unproven on **both** platforms. The CIS-specific case rests on how many teams own the pieces, their lead times, and who builds the shared foundation.
- Claim that Stellr writes "falsely report success." The later retests passed, and one review misread a read as a write. Ask for evidence per operation instead.
- Add up shared-hour ranges on a slide. They double count.
- Say "CIS can't," or mention Foundry before they do.
- Spend time on pod-owned work (portal, ops console, templates). It's the same on any platform and doesn't test whether CIS is feasible.
- Push past real evidence. If they show a credible path, take it, then ask whether the narrowed version still serves the venture.

## Focus areas, in order
---
If time is short, cover these three in this order and skip everything else. All three are shared platform capabilities (A1, A2/A3 and A6 in [[011-mycto-cis-build-validation-and-ownership]]), each depends on owners outside the pod, and 011 says A1–A3 must be in place before any live change. Area 1 also contains the one decision that gates the other two.

Suggested time for a 60-minute meeting:

| Segment                                       | Minutes |
| --------------------------------------------- | ------: |
| The bar and the labels                        |      12 |
| Area 1: customer identity and isolation       |      15 |
| Area 2: durable execution and bound approvals |      13 |
| Area 3: safe downstream operations            |      10 |
| Close                                         |      10 |

1. **Customer identity and isolation:** who is acting, and for which customer.
2. **Durable execution and bound approvals:** an approved change happens exactly once.
3. **Safe downstream operations:** commerce and Microsoft writes are verifiable and safe to retry.

**Left out on purpose** (not crucial for the pilot, or not well-defined yet):
- Teams app: deferred in the proposed pilot.
- Personal memory and transcripts: defer until scoped deletion and lifecycle proof. The architecture audit cites a Knowledge Service deletion route, and the production knowledge-base deployment fix is UATReady in Jira.
- Per-user activity, device and Intune routes: not in the pilot. The pilot's seat signal (purchased minus assigned) needs no new routes.
- Google, HRIS, on-site dispatch: scope not approved.
- Audit, AI guardrails, consent, monitoring, release and evaluation: real gaps, but they don't decide feasibility.
- Portal, email and ops console: pod-owned work.
- Payment, remittance matching and fraud screening: EU direct only, and not yet defined.

**Slide pattern for each focus area**
1. **The capability in plain terms.** Ask: "Would any multi-customer AI product on CIS need this?" A yes makes it a platform capability, not venture logic.
2. **What CIS already provides.** Ask: "What did we miss?"
3. **Label each piece.** One row per subcomponent, with blank columns filled in live: Label (room's call) / Shown working where? / Owner / Effort (owner's estimate).
4. **The proof scenario.** Ask: "Has any CIS service passed this test? If we ran it next week, where would it fail first?"
5. **Who changes what.** One row per piece not labelled Exists, with blank columns: owning team / ticket or roadmap item / NDP or release window? / earliest date / can the pod build on top of it before it's done?
6. **Sequencing.** Ask: "What's the earliest date the pod can start building on top?" and "Against the bar on Slide 1, where does this land?" Then stop talking.

## Slide content
---
### Opening
**Slide: What "feasible" means for this review**
- First customer journey live in UAT with real identities within [N] weeks of kickoff
- The pod's core path doesn't wait on another team's release window
- Every dependency has a named owner, a ticket or roadmap item, and a date
- Anything we rely on has been shown working somewhere, not just documented
- *Ask: "Is this the right bar? What would you add or remove?"*

**Slide: How we'll label each piece**
- **Exists:** usable with access and configuration only. Roughly two days of shared-side work at most, and no owning team changes their contract.
- **Needs extension:** the capability is there, but an owning team must add or change a contract, route, claim, API or behavior. It also covers "probably works, but nobody has proved it."
- **New shared build:** nothing adequate exists. Build it once, for every project.
- **Venture-only:** there's no real shared capability underneath; it's product code.
- **External / deferred:** outside our build or outside the pilot. Mark it "MVP dependency" if the pilot still needs it.
- *Ask: "Are these fair? Is this what 'extend' means to you?"*

**Slide: What we're reviewing today**
- Three shared capabilities that any customer-facing AI product on CIS needs
	- Customer identity and isolation
	- Durable execution and bound approvals
	- Safe downstream operations
- For each one: what exists, what label the room gives it, who owns it, and when
- Product-specific logic (journeys, screens, rules) is out of scope today

### 1 · Customer identity and isolation
**Slide 1.1: The capability**
- Many customers sit under one parent account
- Each customer's users, jobs and AI agents reach only that customer's records
- It holds on every path: portal session, scheduled job, agent tool call, staff console
- Revoking a user or grant blocks their next action, including work already in progress
- *Ask: "Would any multi-customer AI product on CIS need this?"*

**Slide 1.2: What CIS provides today**
- login-portal OAuth/OIDC with token rotation and revocation (NDP-7993); GSSO external accounts; staff SSO and SPY roles
- User and tenant claims from the token in an MCP release (NDP-7270)
- Token audience and downstream permissions (NDP-8148)
- MCP injects the customer number from the caller's token
- AI Gateway customer-data rule and per-owner log isolation; company and region namespaces in the stores
- *Ask: "What did we miss? Is any of this further along than the docs say?"*

**Slide 1.3: The decision underneath**
- Which key separates two customers: a customer number for each customer, or one shared parent number with something below it?
- Every rail keys on the parent today: GSSO accounts, MCP injection, Stellr, the Partner API, CPO pricing and store namespaces
- This decision changes the work. If each customer gets its own number, existing scoping mostly applies. If they share one, isolation is a new build.
- *Ask: "Who owns this decision, and when can it be made?"* (No component owns it today.)

**Slide 1.4: Label each piece** (columns: Label / Shown working where? / Owner / Effort)
- **External user identity.** There's no account type for a customer's owner or operator below the parent in GSSO/login-portal. MCP OAuth for external users is still in development.
- **Identity for work with no user session.** Scheduled jobs, sync, status polling and retries run on service tokens scoped to the parent account, or to nothing. This is most of the system's traffic.
- **Agent and tool caller identity.** AI Gateway/MCP client IDs are issued per team today. The caller carries the parent account, and the agent supplies the record ID as a parameter.
- **Per-customer enforcement.** There's no shared check below the parent account, and no cross-customer test suite.
- **Enforcement in the pod's own stores.** Generated CRUD queries filter on any column, so customer scoping has to be enforced where reads and writes happen.
- **Revocation reaching work in progress.**

**Slide 1.5: Proof scenario**
- Two customers under the same parent account, plus a staff user and a scheduled job
- Each acts through the portal, a job and an agent; anything outside its scope is denied and logged without customer content
- Revoke one user mid-case; their next action fails on every path
- *Ask: "Has any CIS service passed this? If we ran it next week, where would it fail first?"*

**Slide 1.6: Who changes what** (columns: ticket or roadmap? / NDP or release window? / earliest date / can the pod build before it lands?)
- Customer key and account mapping: Customer Master + CIS Architecture
- External identity type and ingress: IT Service API team (login-portal/GSSO) + CIS Architecture
- Workload and agent identity: MCP Gateway, AI Gateway, Agent Builder
- Per-customer enforcement: CIS Architecture + MCP/AI Gateway + each data-service owner

**Slide 1.7: Sequencing**
- *Ask: "What's the earliest date the pod can build journeys on top of this?"*
- *Ask: "Areas 2 and 3 both need this answer. Can anything start before it lands?"*
- *Ask: "Against the bar, where does this land?"*

**Back pocket (don't show)**

| Piece | Our report said | Red team | Share usable today | Shared-side hours |
|---|---|---|---:|---:|
| A1, the roll-up | n/a | New shared build (3/3) | 30% | 120–224h |
| Identity & SSO | Needs extension | Needs extension (3/3), and it may become a new build if GSSO can't host these accounts | 50% | 48–96h |
| Tenant isolation | New shared build | New shared build (3/3); drops to Needs extension if each customer gets its own number | 20% | 40–68h |

- 011 assumed less work: Identity/SSO 34–54h and tenant isolation 28–42h on the original cards, and 24–40h of validation for the pilot.
- Sources:
	- Capability red team: G3-01, G3-03 and A1 ([[003-synthesis-g3]])
	- Deep red team: RT-01, RT-06 ([[010-mycto-cis-deep-red-team]])
	- Platform synthesis: PLAT-08, PLAT-09, PLAT-24, PLAT-25 ([[002-synthesis-platform]])

### 2 · Durable execution and bound approvals
**Slide 2.1: The capability**
- A customer-approved change takes effect exactly once
- It survives a lost downstream response, duplicate or out-of-order events, and a restart or deploy
- It can wait days for an external approver without holding resources
- The approval covers the exact set of operations; a change in price, terms or affected users needs a new approval
- *Ask: "Would any AI workflow that changes money or access need this?"*

**Slide 2.2: What CIS provides today**
- Dev Studio Workflow, Events, Schedule and Decision Rules: the right engines
- The Event Driven Guide's MySQL outbox and idempotent consumers
- Human Task for staff work; Decision Rules with tiers and SPY approver lookup
- Agent Bridge durable quote outcomes, versioning and outcome outbox (NDP-8311, UAT)
- Design choices the red team confirmed: the workflow is the only writer, approvals happen only in a signed-in session, and email links are view-only
- *Ask: "What did we miss?"*

**Slide 2.3: Label each piece** (columns: Label / Shown working where? / Owner / Effort)
- **Case and operation store.** CIS has no case or operation ledger today.
- **Long waits.** Governance warns against parked Human Tasks (more than 10,000 pending). An owner approval has to resume on an event instead, with a policy for approvals nobody answers.
- **Reconcile before retry.** The outbox gives at-least-once publishing. When a provider commits and then times out, the workflow must find out what happened before it retries. *(One pattern, shared with Area 3, counted once.)*
- **Resume after deploy or restart.** A case in progress survives a new workflow version.
- **One approval, many operations.** One approval covers about ten operations over several days. That needs one hashed plan with a single-use grant for each operation, and denial at commit if anything changed.
- **Workflow-to-agent dispatch.** A workflow calls an agent and gets a correlated reply, a bounded wait, a timeout, and safe handling of late replies.

**Slide 2.4: Proof scenario**
- Approve a renewal, then send duplicate and out-of-order callbacks
- Kill the process right after the provider commits, then redeploy
- Change the price before execution
- Expected: one effect, a reconciled state with evidence after restart, and the approval rejected once the offer changed
- *Ask: "Has any CIS workflow passed this? Where would it fail first?"*

**Slide 2.5: Who changes what** (same blank columns as 1.6)
- Case execution, operation records and replay: Dev Studio Workflow/Event platform + CIS Architecture
- Approval evidence and outcomes: Agent Bridge + Workflow + Security
- Long-wait pattern: Human Task governance
- Agent dispatch: AgentForge / Agent Builder

**Slide 2.6: Sequencing** (same questions as 1.7)

**Back pocket (don't show)**

| Piece | Our report said | Red team | Share usable today | Shared-side hours |
|---|---|---|---:|---:|
| A2, the roll-up | n/a | Needs extension, proof needed (2/3; one model says New shared build) | 40% | 100–144h |
| A3, the roll-up | n/a | Needs extension, proof needed (3/3) | 40% | 44–84h |
| Workflow orchestrator | Needs extension | Needs extension, proof needed (3/3); borders on New shared build | 40% | 84–116h |
| Policy & approvals | Needs extension | Needs extension, proof needed (3/3) | 40% | 36–72h |

- The original orchestrator card is 116–168h; the red team calls it under-sized at 160–240h. The pilot's workflow package (104–160h) assumes an approved shared outbox template that doesn't exist yet.
- Sources:
	- Capability red team: G1-10 and A2 ([[001-synthesis-g1]]); G3-05 and A3 ([[003-synthesis-g3]])
	- Deep red team: RT-03, RT-04 ([[010-mycto-cis-deep-red-team]])
	- Platform synthesis: PLAT-10, PLAT-14 ([[002-synthesis-platform]])
	- Estimates synthesis: EST-39 ([[003-synthesis-estimates]])

### 3 · Safe downstream operations
**Slide 3.1: The capability**
- The pod calls supported operations: read subscriptions, change seats, place an order, check status, read an invoice
- One request has one effect, even on retry
- Every change is confirmed by reading it back; "accepted" is not "done"
- *Ask: "Would any agent that changes orders or licences need this?"*

**Slide 3.2: What CIS provides today**
- Stellr subscriptions (create, change seats, renew), with asynchronous operation status; GDAP; user and licence management
- Partner API order status and invoice reads
- CPO quote create (`create/flow`), which is idempotent under a `CREATE_PO` lock, and convert (`poToSo`)
- order-service, tracking, invoice-service and tax-service
- Events and Schedule for polling
- *Ask: "What did we miss?"*

**Slide 3.3: Label each piece** (columns: Label / Shown working where? / Owner / Effort)
- **Published semantics for each operation.** For every operation: errors, async status, retry rule and read-back. Today these are documented one service at a time, and the evidence is from UAT baselines.
- **Dedupe beyond CPO.** CPO create has a lock. Stellr and Partner API submits have no documented idempotency key.
- **Recovery after timeout.** Quote create can return `NEED_RETRY`, convert runs asynchronously with different retry behavior, and `operationId` is only a status handle. *(Pairs with "reconcile before retry" in Area 2.)*
- **Consistent read-back.** The CPO route and the Partner API read-back must see the same account, order and line IDs.
- **Caller and account entitlement.** Every rail authenticates as the parent account. This depends on the Area 1 decision.
- **Status feeds.** There are no webhooks, and purchase-order lookups only cover 14 days. Nobody has estimated the pollers or assigned an owner.

**Slide 3.4: Proof scenario**
- One authorized seat change on a UAT account pair
- Drop the response after the provider commits, then reconcile: no second change
- Read back the effective count before reporting success
- An identical retry does nothing; an intentional re-quote needs a new approval
- *Ask: "Which operations have passed this today?"*

**Slide 3.5: Who changes what** (same blank columns as 1.6)
- Stellr operations and semantics: Digital Bridge / Stellr
- Quote and order: CPO (acpop) owners
- Order, invoice and status feeds: Commerce + Workflow/Event platform
- Account entitlement: Customer Master + Commerce + Finance
- Shared conformance kit: CIS Architecture

**Slide 3.6: Sequencing** (same questions as 1.7)

**Back pocket (don't show)**

| Piece | Our report said | Red team | Share usable today | Shared-side hours |
|---|---|---|---:|---:|
| A6, the roll-up | n/a | Needs extension (3/3) | 50% | 148–240h |
| Commerce adapter | Needs extension | Needs extension (3/3) | 50% | 52–88h (one model: 120–240h with account enablement) |
| Stellr (Digital Bridge) | Exists | Needs extension, proof needed (3/3) | 60% | 28–56h |
| Commerce backbone (Q2C) | Exists | Needs extension, proof needed (3/3) | 60% | 36–76h |
| Events & data ingestion | Exists | Needs extension, proof needed (2/3) | 50% | 20–36h, with the pollers unestimated |

- The original cards are the commerce adapter (96–156h) and the Microsoft connector (112–176h). The pilot's Stellr adapter package is 136–216h, assuming supported UAT operations. The validation allowance is 24–48h.
- Sources:
	- Capability red team: G2-08, G2-10 and A6 ([[002-synthesis-g2]]); G3-10, G3-11 ([[003-synthesis-g3]])
	- Platform synthesis: PLAT-21, PLAT-23, PLAT-27 ([[002-synthesis-platform]])
	- Integration findings ([[009-mycto-cis-architecture-red-team]])

### Closing
**Slide: The scorecard** (filled in from the whiteboard)
- How many pieces the room labelled: Exists / Needs extension / New shared build
- How many have no owner, and how many have no date
- *Ask: "Against the bar on Slide 1, what does this tell us?"*

**Slide: Who builds the foundation?** (columns: owning team / estimate by the owning team / date / needed before the pod starts?)
- Customer identity and isolation (A1), plus the customer-key decision
- Durable execution (A2)
- Bound approvals (A3)
- Safe connector contracts (A6)
- *Ask: "Do these land before the pod starts, or does the pod build them?"*

**Slide: Open questions** (blank, filled in live)
- *"What would a platform have to provide out of the box for us to hit the bar?"*
- *"What has to stay in CIS no matter what?"*

**Back pocket (don't show)**
- **Status counts:** our report labelled 19 of 40 components Exists. After the capability red team, 2 still are. No component's status went up.
- **Shared-side hours (raw consensus, double counted, don't present as a total):** about 936–1,696h across all 40 rows. For Governance and External alone, 390–760h against roughly 235–360h of Architecture time assumed in 011.
- **What 011 says:** A1–A3 have to be standardized before any live change. The 800–1,320h pilot doesn't include building them (EST-11).
- **RT-24 (010):** about 75% of component hours are shared-foundation work that other AI projects would also use, but it's estimated as pod work.
- **E-4 and E-5:** about 25 teams and functions touch the build, and no owning team has validated the estimates.

## EU direct version additions
---
Add these only to the EU direct deck, under the matching area. The capability red team found the end-user-direct model is the common gap: no shared component fully covers it (No for 17 components, Partial for 13), because every rail keys on the reseller.

- **Area 1: account model.** Choose a house reseller account or a direct customer account (P-21, P-47). It's a go/no-go decision, not an hours line, and no row owns it.
	- **House reseller account:** every customer shares one customer number, so tenant isolation is a new shared build (RT-01).
	- **Direct customer account:** every customer becomes a self-service Customer Master record with credit, tax and invoicing, and existing customer-number scoping mostly applies.
- **Area 1: no non-reseller account type in GSSO** (C54).
- **Area 3: end-customer pricing.** Every price is reseller-scoped, and the price MCP isn't in PROD yet.
- **Area 3: house-account enablement** across CPO, Stellr, credit and AR. One model sizes the commerce adapter at 120–240h once this is included.
- **Area 3: payment rail.** Card capture, PCI ownership, refunds, and `creditCustomer` not being safe to retry (PLAT-15, RT-10).
- **Area 3: resale rights.** Marked "External / deferred," but they block the hardware bundle in the MVP (P-44). Being in the catalog doesn't mean we're allowed to resell to an end customer.
- **Area 3: customer GDAP acceptance.** Marked "External / deferred," but it blocks the seat journey in the MVP (P-24, P-47).
- **Area 3: fraud, KYC and denied-party screening** for direct buyers has no owner (RT-07).
- **Area 3: credit gate.** It will fire on nearly every first order (RT-08).
