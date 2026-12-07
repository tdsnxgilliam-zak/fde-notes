---
tags:
  - Capabilities
---
## Meeting Context
---
There is a meeting with CIS owners and developers that will review our architecture review of CIS. They are essentially reviewing what the estimated effort is to align on feasibility for this venture to be built in CIS at extreme velocity as required from an FDE. 

## Presentation approach
---
**Angle: run a joint feasibility check, not a pitch.** Don't argue that CIS is infeasible. Ask the CIS team to check whether it meets a bar they agreed to, and let them supply the answers. Never put the conclusion (Foundry) on a slide.

**Format: build two presentations**
1. **White-labeled:** no mention of EU direct, but it still covers the most crucial components. This is the default for the meeting.
2. **EU direct:** the same deck, plus the high-priority EU direct problems added under the area they belong to (see [EU direct additions](#eu-direct-version-additions)). Use it only if EU direct has to come up.

**Instructions**
1. **Agree the bar first.** Slide 1 defines "feasible at FDE speed" and the room edits it. For example: the first journey runs in UAT with real identities within [N] weeks; the pod's core path never waits on another team's release window; every dependency has a named owner and date; anything relied on has been shown working, not just documented. Every later slide is measured against their bar.
2. **Present capabilities, not venture logic.** For each primary component, separate the underlying platform capability from the venture-specific logic that extends it. Discuss the capability; the venture logic is pod-owned work that's the same on any platform.
3. **Walk each focus area and agree the effort.** Break it into subcomponents (see the slide pattern below) and get the room to agree on effort and owner for each. The CIS team sizes it, not us. This is also the honest position: the current estimates were produced from documentation, and no owning team has validated them.
4. **Turn every "CIS can do that" into a commitment.** Follow up with: who owns it, is there a ticket, what's the earliest date, and has it been shown working anywhere? Infeasibility should come from the chain of owners, release windows and untested pieces, not from a technical "no."
5. **Clarify the new "extends" breakdown with TRDC.** A new breakdown of "extends" was added. Find out from TRDC \____ what it means for each focus area: which "extends" are configuration, which are changes by the owning team, and which are pod-owned new builds. Each focus area below lists how our validation classified it, as a starting point.
6. **Credit CIS early and accurately.** Show what exists before the gaps, so the gaps are their findings rather than our attack.
7. **Keep a running tally on a whiteboard:** "owner outside the pod," "no date," "never demonstrated." Don't comment on it during the meeting; show it at the end.
8. **End with open questions, not an answer:** "What would a platform have to provide out of the box for us to hit the bar?" and "What has to stay in CIS no matter what?" Their list should describe Foundry, and CIS keeps the system of record, APIs and write-back, so the outcome is CIS + Foundry.

**Don't**
- Mention EU direct unless it's necessary.
- Lead with the 1,848–2,902h total or the CIS vs Foundry comparison deck. Keep the narrowed-pilot numbers (688–1,112h plus 112–208h of validation, with shared platform work not estimated) for when someone says "just narrow the scope." See [[011-mycto-cis-build-validation-and-ownership]].
- Quote "Foundry is ~70% less work." The red team found it compares different scopes; like-for-like is roughly 50–65%, low confidence. See [[000-synthesis]].
- Imply that another platform solves customer identity or isolation. The red team found the account model, end-customer isolation and external owner identity are unproven on **both** platforms. The CIS-specific case rests on how many teams own the pieces, their lead times, and who builds the shared foundation.
- Say "CIS can't," or mention Foundry before they do.
- Spend time on pod-owned work (portal, ops console, templates). It's the same on any platform and doesn't test whether CIS is feasible.
- Push past real evidence. If they show a credible path, take it, then ask whether the narrowed version still serves the venture.

## Focus areas, in order
---
If time is short, cover these three in this order and skip everything else. All three are shared platform capabilities (A1, A2/A3 and A6 in [[011-mycto-cis-build-validation-and-ownership]]), each depends on owners outside the pod, and 011 says A1–A3 must be in place before any live change. Suggested time for a 60-minute meeting: 10 min on the bar, 15 + 15 + 10 min on the three areas, 10 min to close.

1. **Customer identity and isolation:** who is acting, and for which customer.
2. **Durable execution and bound approvals:** an approved change happens exactly once.
3. **Safe downstream operations:** commerce and Microsoft writes are verifiable and safe to retry.

**Left out on purpose** (not crucial for the pilot, or not well-defined yet):
- Teams app: deferred in the proposed pilot.
- Personal memory, transcripts and retrieval: deferred until deletion exists (Knowledge Service has no delete API and only a UAT route).
- Per-user activity, device and Intune routes: not in the pilot; the pilot uses unassigned seats.
- Google, HRIS, on-site dispatch: scope not approved.
- Audit integrity, AI guardrails, monitoring: real, but they don't decide feasibility.
- Portal, email and ops console: pod-owned work.
- Payment, remittance matching and fraud screening: EU direct only, and not yet defined.

**Slide pattern for each focus area**
1. **The capability in plain terms.** Ask: "Would any multi-customer AI product on CIS need this?" A yes makes it a platform capability, not venture logic.
2. **What CIS already provides.** Ask: "What did we miss?"
3. **Walk one request end to end.** One row per subcomponent, with blank columns filled in live: Exists? / Shown working where? / Owner / Agreed effort.
4. **The proof scenario.** Ask: "Has any CIS service passed this test? If we ran it next week, where would it fail first?"
5. **Who changes what.** One row per gap, with blank columns: owning team / ticket or roadmap item / NDP or release window? / earliest date / can the pod build on top of it before it's done?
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

**Slide: What we're reviewing today**
- Three shared capabilities that any customer-facing AI product on CIS needs
	- Customer identity and isolation
	- Durable execution and bound approvals
	- Safe downstream operations
- For each one: what exists, what's missing, who owns it, and when
- Product-specific logic (journeys, screens, rules) is out of scope today

### 1 · Customer identity and isolation
**Slide 1.1: The capability**
- Many customers sit under one parent account
- Each customer's users, jobs and AI agents reach only that customer's records
- It holds on every path: portal session, scheduled job, agent tool call, staff console
- Revoking a user or grant blocks their next action, including work already in progress
- *Ask: "Would any multi-customer AI product on CIS need this?"*

**Slide 1.2: What CIS provides today**
- GSSO and login-portal sign-in; OAuth security and revocation (NDP-7993)
- User and tenant claims from the token in an MCP release (NDP-7270)
- Token audience and downstream permissions (NDP-8148)
- MCP injects the customer number from the caller's token
- Aggregate access scopes; Customer Master as the account record
- *Ask: "What did we miss? Is any of this further along than the docs say?"*

**Slide 1.3: Walk one request** (columns: Exists? / Shown working where? / Owner / Agreed effort)
- **Customer key below the parent account.** The customer number identifies the parent, so every customer under it gets the same scope at the MCP, gateway and adapter layers.
- **External user identity.** There's no account type for an external customer's owner or operator in GSSO/login-portal. External ingress exists only by exception (the LEAP precedent).
- **Identity for work with no user session.** Scheduled jobs, sync, status polling and retries run on service tokens scoped to the parent account, or to nothing. This is most of the system's traffic.
- **Agent and tool caller identity.** AI Gateway/MCP client IDs are issued per team today. The caller carries the parent account, and the agent supplies the record ID as a parameter.
- **Enforcement in the pod's own stores.** Generated CRUD queries accept expressions, so customer scoping has to be enforced where reads and writes happen.
- **Revocation reaching work in progress.**

**Slide 1.4: Proof scenario**
- Two customers under the same parent account, plus a staff user and a scheduled job
- Each acts through the portal, a job and an agent; anything outside its scope is denied and logged without customer content
- Revoke one user mid-case; their next action fails on every path
- *Ask: "Has any CIS service passed this? If we ran it next week, where would it fail first?"*

**Slide 1.5: Who changes what** (columns: ticket or roadmap? / NDP or release window? / earliest date / can the pod build before it lands?)
- Customer key and account mapping: Customer Master + CIS Architecture
- External identity type and ingress: IT Service API team (login-portal/GSSO) + CIS Architecture
- Workload and agent identity: MCP Gateway, AI Gateway, Agent Builder
- Enforcement in each backend: Digital Bridge/Stellr, CPO (acpop), AR

**Slide 1.6: Sequencing**
- *Ask: "What's the earliest date the pod can build journeys on top of this?"*
- *Ask: "Against the bar, where does this land?"*

**Back pocket (don't show)**
- Original cards: Identity/SSO 34–54h, tenant isolation 28–42h, context assembler 80–120h. Validation allowance for the pilot: 24–40h. Shared implementation isn't priced.
- Build type (011): sign-in is Configure; customer identity, claims and actor propagation are Extend shared; isolation is Conditional shared; membership UX and resource binding are New for the pod.
- Sources: RT-01, RT-06 ([[010-mycto-cis-deep-red-team]]); PLAT-08, PLAT-09, PLAT-24, PLAT-25 ([[002-synthesis-platform]]); N-06 finding ([[009-mycto-cis-architecture-red-team]]).

### 2 · Durable execution and bound approvals
**Slide 2.1: The capability**
- A customer-approved change takes effect exactly once
- It survives a lost downstream response, duplicate or out-of-order events, and a restart or deploy
- It can wait days for an external approver without holding resources
- The approval covers the exact set of operations; a change in price, terms or affected users needs a new approval
- *Ask: "Would any AI workflow that changes money or access need this?"*

**Slide 2.2: What CIS provides today**
- Workflow/BPM and Events; the Event Driven Guide's MySQL outbox and idempotent consumers
- Human Task for staff work; Decision Rules for approvers and thresholds
- Agent Bridge durable quote outcomes, versioning and outcome outbox (NDP-8311, UAT)
- Design choices that hold up: agents propose and a deterministic workflow writes; every write is read back
- *Ask: "What did we miss?"*

**Slide 2.3: Walk one request** (columns: Exists? / Shown working where? / Owner / Agreed effort)
- **Long waits.** Governance warns against parked Human Tasks (more than 10,000 pending). An owner approval has to resume on an event instead, with a policy for approvals nobody answers.
- **Durable operation record and deduplication.** The outbox gives at-least-once publishing. Consumers still need dedupe, and every external call needs a durable record.
- **Unknown outcome after commit.** A provider commits, then times out. The workflow must reconcile before any retry, never create a second order.
- **Resume after deploy or restart.** A case in progress survives a new workflow version.
- **One approval, many operations.** One approval covers about ten operations over several days. That needs one hashed plan with a single-use grant for each operation, not one token.
- **Workflow-to-agent dispatch.** A workflow calls an agent and gets a correlated reply, a bounded wait, a timeout, and safe handling of late replies.

**Slide 2.4: Proof scenario**
- Approve a renewal, then send duplicate and out-of-order callbacks
- Kill the process right after the provider commits, then redeploy
- Change the price before execution
- Expected: one effect, a reconciled state with evidence after restart, and the approval rejected once the offer changed
- *Ask: "Has any CIS workflow passed this? Where would it fail first?"*

**Slide 2.5: Who changes what** (same blank columns as 1.5)
- Case execution, outbox and replay: Dev Studio Workflow/Event platform
- Approval evidence and outcomes: Agent Bridge + Workflow + Security
- Long-wait pattern: Human Task governance
- Agent dispatch: AgentForge / Agent Builder

**Slide 2.6: Sequencing** (same questions as 1.6)

**Back pocket (don't show)**
- Original cards: Workflow orchestrator 116–168h (red team: under-sized, 160–240h), Policy and approvals 40–60h. The pilot's workflow package (104–160h) assumes an approved shared outbox template that doesn't exist yet. Validation allowance: 24–48h.
- Build type (011): Workflow/Events and Decision Rules are Configure/Extend; Agent Bridge reuse is Conditional; the case model and journey states are New for the pod.
- Sources: RT-03, RT-04 ([[010-mycto-cis-deep-red-team]]); PLAT-10, PLAT-14 ([[002-synthesis-platform]]); EST-39 ([[003-synthesis-estimates]]).

### 3 · Safe downstream operations
**Slide 3.1: The capability**
- The pod calls supported operations: read subscriptions, change seats, place an order, check status, read an invoice
- One request has one effect, even on retry
- Every change is confirmed by reading it back; "accepted" is not "done"
- *Ask: "Would any agent that changes orders or licences need this?"*

**Slide 3.2: What CIS provides today**
- Stellr reseller API: users, licences, subscriptions, GDAP
- Partner API: order status and invoices
- CPO quote create (`create/flow`, with locking and `NEED_RETRY`) and convert (`poToSo`)
- Stellr `operationId` for asynchronous status
- Digital Bridge tool and service map; MicrosoftApiProxy catalog
- *Ask: "What did we miss?"*

**Slide 3.3: Walk one operation** (columns: Exists? / Shown working where? / Owner / Agreed effort)
- **Evidence for each operation.** 12 of 53 Digital Bridge tools had no working happy path in the Sept 2 UAT baseline. Each operation needs its own evidence (request ID, account type, final observed state, retry rule).
- **Idempotency.** There's no documented idempotency key, and order submit has no dedupe guarantee.
- **Recovery after timeout.** Quote create can return `NEED_RETRY`, convert runs asynchronously with different retry behavior, and `operationId` is only a status handle.
- **Consistent read-back.** The CPO route and the Partner API read-back must see the same account, order and line IDs.
- **Caller and account entitlement.** Every rail authenticates as the parent account. Which caller and account each operation supports has to be confirmed.
- **Polling-only sources.** There are no webhooks, purchase-order lookups cover a 14-day window, and tokens last two hours.

**Slide 3.4: Proof scenario**
- One authorized seat change on a UAT account pair
- Drop the response after the provider commits, then reconcile: no second change
- Read back the effective count before reporting success
- An identical retry is a no-op; an intentional re-quote needs re-approval
- *Ask: "Which operations have passed this today?"*

**Slide 3.5: Who changes what** (same blank columns as 1.5)
- Stellr operations and reliability: Digital Bridge / Stellr
- Quote and order: CPO (acpop) owners
- New outbound routes: CIS API Service team
- Account entitlement: Commerce + Finance

**Slide 3.6: Sequencing** (same questions as 1.6)

**Back pocket (don't show)**
- Original cards: commerce adapter 96–156h, Microsoft connector 112–176h. The pilot's Stellr adapter package is 136–216h, assuming supported UAT operations. Validation allowance: 24–48h.
- Build type (011): the adapters are New for the pod; changes to provider contracts, safe retries or access are Extend shared.
- Sources: PLAT-21, PLAT-23, PLAT-27 ([[002-synthesis-platform]]); Integration findings and the zero-success page ([[009-mycto-cis-architecture-red-team]]).

### Closing
**Slide: Who builds the foundation?** (columns: owning team / estimate by the owning team / date / needed before the pod starts?)
- Customer identity and isolation (A1)
- Durable execution (A2)
- Bound approvals (A3)
- Safe connector contracts (A6)
- *Ask: "Do these land before the pod starts, or does the pod build them?"*

**Slide: Open questions** (blank, filled in live)
- *"What would a platform have to provide out of the box for us to hit the bar?"*
- *"What has to stay in CIS no matter what?"*

**Back pocket (don't show)**
- 011: A1–A3 have to be standardized before any live change. The 800–1,320h pilot doesn't include building them (EST-11).
- 010 (RT-24): about 75% of component hours are shared-foundation work that other AI projects would also use, but it's estimated as pod work.
- About 25 teams and functions touch the build, twice the number named on the cards (E-4). No owning team has validated the estimates (E-5).

## EU direct version additions
---
Add these only to the EU direct deck, under the matching area.
- **Area 1: account model.** Choose a house reseller account or a direct customer account (P-21 / PLAT-23).
	- **House reseller account:** every customer shares one customer number (RT-01).
	- **Direct customer account:** every customer becomes a self-service Customer Master record with credit, tax and invoicing.
- **Area 3: payment rail.** Card capture, PCI ownership, refunds, and `creditCustomer` not being safe to retry (PLAT-15, RT-10).
- **Area 3: resale rights.** Being in the catalog doesn't mean we're allowed to resell to an end customer; the approved list has no owner (PLAT-29).
- **Area 3: fraud, KYC and denied-party screening** for direct buyers has no owner (RT-07).
- **Area 3: credit gate.** It will fire on nearly every first order (RT-08).
