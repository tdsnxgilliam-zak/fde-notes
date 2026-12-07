---
tags:
  - fde
  - mycto
  - redteam
model: sol
group: G1
updated: 2026-12-07
---
# Sol capability red team: G1

## Section 1: Component assessments

Scope: 011's proposed portal-and-email pilot governs the MVP verdicts; broader HTML claims are assessed explicitly. Cited means captured locally, not re-verified. Percentages are reviewer estimates of usable shared coverage today, not effort percentages. Shared estimates below are conditional planning ranges, not additive across A-items and component rows.

### G1-01 Web portal
- **Claimed:** shared capability "External web hosting, login portal, chat widget, UI components (A7)" · status Needs extension · A-item A7.
- **Required capability:**
  - Approved external hosting and server-bound routes for Sam's status and Maria's intake/chat (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Direct owner sign-up, step-up for exact-offer decisions, and consent-gated upload if retained (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
- **Named CIS component(s):** New external app behind login-portal (GSSO) → Fit: Partial; useful shell and identity primitives, not a supported direct-owner app pattern.
- **Exists:**
  - Login portal, GSSO and web chat components (Cited: [C54][C55][C68][C70]).
  - LEAP external offer-page precedent and file storage, not a reusable approval or upload policy (Cited: [C71][C72][K11]).
- **Missing / unproven:**
  - Unproven: supported P1 external landing zone and direct-owner account lifecycle; LEAP was a non-P1 exception (Local doc: `_evidence/common.md#Problems`, P-30/P-42; Cited: [C54][C71]).
  - Unproven: consented external upload controls; storage is not evidence of policy or quarantine (Local doc: `_evidence/g1.md#Region: Channels`; Cited storage only: [K11]).
- **End-user-direct covered:** Partial; external reach does not establish an owner account or authority.
- **Status verdict:** Confirmed Needs extension; proof needed on the hosting/release and identity integration path.
- **% present:** 40%
- **Extension:** S · 20–36h · builder both: External Hosting/Identity 14–24h, MyCTO pod 6–12h (landing-zone and signed-in ingress proof; exclude BFF session contract and upload work).
- **Foundry delta:** OSDK/hosting changes the UI deployment path, not TD SYNNEX direct-owner identity or approval authority (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Needs extension / 011 New MyCTO / CBA New / A7 → flag: 011/CBA label the app build; A7 names a reusable pattern, not a ready direct app. 011 narrows upload out of initial scope; P7/CBA include it.
- **Confidence:** H

### G1-02 Microsoft Teams app
- **Claimed:** shared capability "Bot runtime and publishing" · status Needs extension · A-item not explicit (011 A1/A7).
- **Required capability:**
  - If reinstated, customer-tenant installation and operator chat via the common BFF (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Bind the operator to the same direct customer account; route offer links to the portal, never take decisions in Teams (`diagrams/P7v2_cis_architecture_spec.md#Connections`).
- **Named CIS component(s):** AgentForge Teams bot → Fit: Partial; bot integration is relevant, customer distribution and identity binding are unproved.
- **Exists:**
  - AgentForge bot, Notification Center Teams channel and internal/custom-upload app precedent (Cited: [C68][C67][K20][C46][C69]).
- **Missing / unproven:**
  - Unproven: repeatable customer-tenant registration/admin installation and direct identity mapping (Cited: [K21][C69]; Local doc: `_evidence/common.md#Problems`, P-38/P-39).
- **End-user-direct covered:** No; reseller custom upload does not establish availability or onboarding for a micro-SMB.
- **Status verdict:** Change to External / deferred; 011 defers Teams. Outside the pilot this is Needs extension, proof needed, not store-ready publishing.
- **% present:** 30% (broader deferred capability)
- **Extension:** None · 0–0h · builder none in pilot; if reinstated, indicative S–M 30–45h shared (Identity/GSSO + AgentForge/Digital Bridge) before venture app work.
- **Foundry delta:** Teams via Copilot Studio is also later; a different bot front end does not resolve customer deployment or binding (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Needs extension / 011 Defer (New MyCTO if selected) / CBA Extend / A1+A7 in allocation only → flag: pilot scope differs; CBA budgets in-card decisions forbidden by HTML/P7.
- **Confidence:** H

### G1-03 Email / mobile push
- **Claimed:** shared capability "Notification service" · status Exists · A-item not explicit (011 A3/A7).
- **Required capability:**
  - Deliver minimal case and approval notices to Sam/Maria with approved sender, external recipient and traceability (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Open a view-only/signed-in portal route, with the decision made there; native push is deferred (`diagrams/P7v2_cis_architecture_spec.md#Connections`).
- **Named CIS component(s):** Notification Center → Fit: Partial; mail is the right primitive, MOBILE is Raptor-specific and external pilot sender/delivery is not proven.
- **Exists:**
  - MAIL topics, recipients and traces; LEAP external email/capture-inbox precedent (Cited: [C67][K20][C71]).
  - Exempt-login and code mechanisms, not proof of this pilot's authorization (Cited: [C72][C73][C74]).
- **Missing / unproven:**
  - Unproven: approved MyCTO sender/domain and real external recipient delivery, with test-routing isolation (Local doc: `_evidence/common.md#Problems`, P-40; Cited precedent only: [C71]).
  - Missing: native MyCTO push from documented MOBILE channel (Cited: [C67]; Local doc: `_evidence/common.md#Problems`, P-41); Teams mobile is not a fallback if Teams is deferred.
- **End-user-direct covered:** Partial; external precedent exists, not MyCTO sender and audience proof.
- **Status verdict:** Change to Needs extension; proof needed for mail-only pilot; promote to Exists if topic/sender/recipient checks are configuration-only.
- **% present:** 70% (pilot mail, not native push)
- **Extension:** S · 8–16h · builder both: Notification Center/Security 6–12h, MyCTO pod 2–4h (topic, sender and external trace proof; link/step-up in A7, templates in venture).
- **Foundry delta:** Automate can sequence notices; use an approved external delivery path rather than treating automation history as customer-visible (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Exists / 011 Configure + New MyCTO templates / CBA Extend / A3+A7 allocation → flag: CBA bundles token links and channels outside the narrowed pilot; HTML implies readiness absent sender proof.
- **Confidence:** M

### G1-04 Channel gateway (BFF)
- **Claimed:** shared capability "Edge gateway and session binding (A7)" · status Needs extension · A-item A7.
- **Required capability:**
  - Route chat, decisions and status through one edge, deriving direct-customer scope from a trusted session (`diagrams/P7v2_cis_architecture_spec.md#Connections`).
  - Verify owner step-up for offer decisions and keep product endpoints/messages separate from the reusable edge policy (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
- **Named CIS component(s):** Aggregate Service, external scope (CIS only) → Fit: Partial; the execution surface is relevant but does not prove identity propagation or case authorization.
- **Exists:**
  - Aggregate scripts and External access scope, login session primitives (Cited: [C32][C33][C54][C55]).
  - Identity-aware Aggregate policy precedent, not direct-owner binding (Cited: [C31]).
- **Missing / unproven:**
  - Unproven: authenticated direct-owner-to-tenant scope, step-up propagation and cross-tenant denial across external routes (Local doc: `_evidence/common.md#Decisions`, D-23/D-30; Cited reseller limitation: [C54]).
  - Missing: documented ready-made MyCTO-facing BFF; N-11 is explicitly new (Local doc: `_evidence/g1.md#Region: Channels`).
- **End-user-direct covered:** No; external exposure is not direct-customer authorization.
- **Status verdict:** Confirmed Needs extension; proof needed for shared edge behavior, while N-11 handlers are New MyCTO.
- **% present:** 30%
- **Extension:** M · 44–68h · builder both: Architecture/Aggregate Service/Identity 32–48h, MyCTO pod 12–20h (reference binding, step-up and deny-case proof; exclude portal provisioning and app handlers).
- **Foundry delta:** No separate CIS N-11 equivalent is named in the HTML; preserve the same trusted identity enforcement if the edge is hosted elsewhere (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Needs extension / 011 no standalone disposition (New MyCTO under portal N-11) / CBA New N-11 API, no standalone card / A7 → flag: shared edge work is unpriced separately in source rows; do not count N-11 again as another portal build.
- **Confidence:** M

### G1-05 Ops / Specialist Console
- **Claimed:** shared capability "Case queue and views, Human Task" · status Exists · A-item not explicit.
- **Required capability:**
  - Staff-only work queue and staff identity for exceptions from both journeys (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Host scoped case views and disposition actions; accept MyCTO-provided context and record actions through its orchestrator (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
- **Named CIS component(s):** AMIS / MyCIS pages → Fit: Right; the audience is staff, even when the case is for an end customer.
- **Exists:**
  - AMIS page/queue framework, Human Task inbox, staff SSO and a deployed console precedent (Cited: [C48][C49][C13][C54][C46]).
- **Missing / unproven:**
  - Missing: MyCTO views, case-level access integration, disposition rules and timeline wiring; no owner change for basic queue/UI is indicated (Local doc: `_evidence/g1.md#Region: Channels`, Ops card; `_evidence/common.md#Decisions`, D-36).
  - Unproven: staffed fallback ownership/SLA; not a queue feature (Local doc: `_evidence/common.md#Problems`, P-29).
- **End-user-direct covered:** N/A; no customer UI or access is required here.
- **Status verdict:** Confirmed Exists for the shared staff UI/task primitives; not for a ready-to-use MyCTO console.
- **% present:** 100%
- **Extension:** None · 0–0h · builder none; MyCTO pod configures the queue and builds its views/actions outside shared effort.
- **Foundry delta:** Workshop is an alternative staff UI; MyCTO still needs case views, restricted access and disposition integration (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Exists / 011 New MyCTO / CBA Extend / no explicit A-item → flag: product AMIS views are not an AMIS extension; A2/A8 are dependencies for handoff and audit, not duplicate UI work.
- **Confidence:** H

### G1-06 Live meeting agent (Future)
- **Claimed:** shared capability "–" · status External / deferred · A-item not explicit (011 future A4/A5/A7).
- **Required capability:**
  - None for the narrowed pilot; Maria can initiate the hiring flow through the portal (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - If reinstated, require approved live capture, use-specific consent and tenant-scoped handoff; async transcript upload is a separate path (`diagrams/P7v2_cis_architecture_spec.md#Cards`; `_evidence/common.md#Decisions`, D-35).
- **Named CIS component(s):** Not in MVP → Fit: Unclear; there is no named reusable service to assess.
- **Exists:**
  - Teams media-bot prototype only, not a service (Cited: [C75]).
- **Missing / unproven:**
  - Unproven: owned live media service, external meeting access and capture/consent policy (Cited prototype only: [C75]; Local doc: `_evidence/g1.md#Region: Channels`, Live meeting card).
- **End-user-direct covered:** N/A; deferred.
- **Status verdict:** Confirmed External / deferred; leave capture and consent work out of pilot.
- **% present:** 0% (deferred service; prototype does not count as usable coverage)
- **Extension:** None · 0–0h · builder none in pilot; 011's 2–4h is a MyCTO documentation allowance.
- **Foundry delta:** same.
- **Consistency:** HTML External / deferred / 011 Defer / CBA Gap (deferred) / no HTML mapping, future A4+A5+A7 only → consistent; do not convert documentation into build scope.
- **Confidence:** H

### G1-07 Shared LLM
- **Claimed:** shared capability "Model access, budgets, Prompt Shield (A5)" · status Exists · A-item A5.
- **Required capability:**
  - Approved model access, budget and input filtering for customer-facing intent and explanations in both journeys (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Enforce processing/retention and logging terms for direct-customer data under the chosen runtime and workload identity (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`; `_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)`).
- **Named CIS component(s):** AI Gateway approved models → Fit: Right; the gateway is the right control point, with customer-data approval and identity proof outstanding.
- **Exists:**
  - Model gateway, client budget/approval process, prompt shielding and rule modes (Cited: [C10][C11][C12][C62]).
- **Missing / unproven:**
  - Unproven: selected model/runtime/environment matrix and accepted customer-data processing, retention and trace visibility (Cited constraints: [C4][C11][C62]; Local doc: `_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)`).
  - Unproven: per-workload/per-agent clients; D-06 proposes what P-04 still asks owners to confirm (Cited: [C1][C9]; Local doc: `_evidence/common.md#Problems`).
- **End-user-direct covered:** Partial; model access is real, production data terms and policy assurance remain open.
- **Status verdict:** Change to Needs extension; proof needed, with Exists appropriate only after the client/model/data-policy matrix is shown to be configuration-only.
- **% present:** 70%
- **Extension:** S · 12–24h · builder both: AI Gateway/Security 10–20h, MyCTO pod 2–4h (entitlement and policy proof; shared identity changes, if needed, sized in A5).
- **Foundry delta:** AIP/BYOM changes model provisioning and controls; it does not establish approved data terms or workload-specific controls (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Exists / 011 Configure with proofs / CBA Reuse / A5 → flag: provisional configuration labels assume per-agent controls and approved data terms. A5 is broader than model access.
- **Confidence:** H

### G1-08 Compute
- **Claimed:** shared capability "Hosting and deployment" · status Exists · A-item not explicit (011 A5/A9).
- **Required capability:**
  - Supported agent engine plus worker deployments for orchestration and connectors (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Repeatable environments and promotion with supported secrets, private downstream access and recovery during in-flight cases (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`; `_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)`).
- **Named CIS component(s):** Kubernetes via Dev Studio / OneTool NDP → Fit: Right; the platform and deployment mechanism match the need, but the full landing zone is conditional.
- **Exists:**
  - DP/DO and NDP bindings, Agent Builder engine and tenant provisioning, deployment history (Cited: [C23][C25][C1][C8]).
- **Missing / unproven:**
  - Unproven: supported engine/worker combination, environment approval, private egress, and deployed-case rollback and recovery (Local doc: `_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)`; `_evidence/common.md#Problems`, P-05).
- **End-user-direct covered:** N/A; this row is runtime hosting, not external ingress.
- **Status verdict:** Change to Needs extension; proof needed for the full landing zone; basic infrastructure alone merits Exists.
- **% present:** 80%
- **Extension:** S · 12–24h · builder both: Dev Studio/SRE 8–16h, MyCTO pod 4–8h (landing-zone deployment and recovery proof; durable case replay mechanics belong in A2).
- **Foundry delta:** Functions changes the worker deployment model; do not equate function hosting to the complete external app and in-flight recovery plan (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Exists / 011 Configure if supported, otherwise Extend shared / CBA Reuse / A5+A9 allocation → flag: CBA's 4–8h covers project/tenant setup, not conditional release and recovery proof.
- **Confidence:** M

### G1-09 MyCTO Agent (router)
- **Claimed:** shared capability "Conversational agent runtime" · status Exists · A-item not explicit (011 A1/A5/A9).
- **Required capability:**
  - Run a scoped conversation, classify intent and emit a validated intent event, without creating cases or using business writes (`diagrams/P7v2_cis_architecture_spec.md#Conventions`).
  - Return the correct reply to Sam/Maria's authorized tenant, conversation and turn, including late or duplicate results (`diagrams/P7v2_cis_architecture_spec.md#Conventions`).
- **Named CIS component(s):** Agent Builder agent + Skills → Fit: Partial; relevant conversation runtime, not the proved external intent/reply contract.
- **Exists:**
  - Router JSON pattern, Redis memory precedent, agent runtimes and Skills (Cited: [C2][C3][C8]).
- **Missing / unproven:**
  - Unproven: scoped external conversation and end-to-end correlated results/timeout behavior across the selected runtime (Local doc: `diagrams/P7v2_cis_architecture_spec.md#Conventions`, OPEN 24; `_evidence/common.md#Problems`, P-03/P-05).
  - Missing: the product intent taxonomy and golden conversations; not a shared engine deficiency (Local doc: `_evidence/g1.md#5. 011 dispositions per component`).
- **End-user-direct covered:** Partial; conversation primitives exist, external identity/scope and correlated response do not have pilot proof.
- **Status verdict:** Change to Needs extension; proof needed for the external runtime contract; persona and intent taxonomy remain New MyCTO.
- **% present:** 60%
- **Extension:** S · 12–24h · builder both: AI Platform/Workflow owners 8–16h, MyCTO pod 4–8h (runtime handoff/reply conformance using A2 correlation and A5 identities; no second implementation).
- **Foundry delta:** AIP Chatbot substitutes for the conversational runtime, not for the case-free correlated handoff contract (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Exists / 011 New MyCTO / CBA Extend / A1+A5+A9 allocation → flag: CBA Extend is mostly product workflow; CBA N-01 grants case creation to router against P7 sole writer. Add explicit dependency on A2 reply correlation.
- **Confidence:** M

### G1-10 Workflow Orchestrator
- **Claimed:** shared capability "Agent orchestration and routing, durable workflow, dedupe, timeouts, sole writer (A2)" · status Needs extension · A-item A2.
- **Required capability:**
  - Dispatch an intent to the right agent or deterministic workflow; agents propose and only the orchestrator writes (`diagrams/P7v2_cis_architecture_spec.md#Conventions`).
  - Persist long-running gates and operations for Sam's renewal and Maria's order; reconcile outcomes, handle duplicate events and resume after restart (`diagrams/P7v2_cis_architecture_spec.md#Cards`; `_evidence/g1.md#3. 011 definitions of the A-items`).
- **Named CIS component(s):** Dev Studio Workflow + Schedule + Decision Rules → Fit: Partial; workflow primitives are appropriate, not proof of cross-service durable execution.
- **Exists:**
  - BPM, Human Task, schedules, events and workflow-to-AgentForge calls (Cited: [C6][C13][C15][C16][C17][C18]).
  - MySQL outbox/idempotent consumer guidance and Agent Bridge UAT approval/outbox precedent (Cited: CIS Event Driven Guide and NDP-8311, `_evidence/g1.md#5. 011 dispositions per component`).
- **Missing / unproven:**
  - Missing: generic case/orchestration API in captured search; N-01/N-02 are new (Cited: [K7]; Local doc: `_evidence/g1.md#Region: AI Core`).
  - Unproven: restart/replay, late or duplicate callbacks, approval-state upgrades and uncertain external outcomes; do not park long waits as Human Tasks (Cited: [C14]; Local doc: `_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)`).
- **End-user-direct covered:** N/A; internal execution primitive, dependent on trusted owner approval from A1/A3/A7.
- **Status verdict:** Confirmed Needs extension; proof needed for reusable execution controls; journey state/gates and sole-writer configuration are venture implementation.
- **% present:** 50%
- **Extension:** M · 80–120h · builder both: Architecture/Workflow/Event Platform 60–90h, MyCTO pod 20–30h (A2 reference implementation and restart proof allocation, counted once in A2).
- **Foundry delta:** Automate/Actions/Functions substitute execution services, not the durable ledger, provider reconciliation or approval semantics (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Needs extension / 011 New MyCTO plus conditional shared primitives / CBA Extend + New N-01/N-02 / A2 (011 also A3) → flag: routing is neither the whole A2 deliverable nor a second router; gate policy belongs to A3.
- **Confidence:** H

### G1-11 Exception Resolution agent
- **Claimed:** shared capability "Exception classification, escalation, resume" · status Exists · A-item not explicit (011 A2/A8).
- **Required capability:**
  - Route unresolved credit, order or renewal cases to authorized operators with bounded case evidence (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Resume only after recorded clearance and reconciliation; an agent must not independently retry a side effect (`diagrams/P7v2_cis_architecture_spec.md#Conventions`; `_evidence/g1.md#3. 011 definitions of the A-items`).
- **Named CIS component(s):** AI Workflow classifier + Human Task → Fit: Partial; classification and task handoff are viable, but are not safe resume/retry semantics.
- **Exists:**
  - Routing/classifier precedents and Human Task create/complete mechanics (Cited: [C1][C2][C15][C24]).
- **Missing / unproven:**
  - Unproven: task clearance to durable case resume and verified read-back before ambiguous retries (Local doc: `_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)`).
  - Missing: MyCTO failure taxonomy, gate roster and staffed SLA; these are product/operations inputs (Local doc: `_evidence/g1.md#Region: AI Core`, Exception card; `_evidence/common.md#Problems`, P-29/P-33).
- **End-user-direct covered:** N/A; staff resolution path, customer sees only scoped status.
- **Status verdict:** Change to Needs extension; proof needed for shared resume control, not a second classifier or task service.
- **% present:** 60%
- **Extension:** S · 16–28h · builder both: Workflow/Event Platform/Ops 10–18h, MyCTO pod 6–10h (A2 handoff and recovery proof allocation; not additive to A2; product rules/queue UI excluded).
- **Foundry delta:** AIP Logic and Workshop replace classification/front-end pieces; retain the explicit clearance and reconciliation boundary (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Exists / 011 New MyCTO / CBA Extend / A2+A8 allocation → flag: HTML combines reusable task mechanics, venture classification rules and unproved resume; CBA's task-create wording must not bypass sole-writer control.
- **Confidence:** H

### G1-12 Onboarding & Discovery agent
- **Claimed:** shared capability "Agent skill runtime; M365 discovery reads" · status Exists · A-item not explicit (011 A1/A7; provider dependency A6).
- **Required capability:**
  - Link a signed-in direct owner to the correct customer record, then verify customer-admin GDAP and use-specific consent (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Read scoped M365 users/licences for Sam and intake inventory for Maria; return a proposal, not profile writes (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
- **Named CIS component(s):** Agent Builder Skill → Fit: Partial; competent skill runtime, not customer lifecycle or a provider discovery contract.
- **Exists:**
  - Skills/templates and scoped tool binding, plus Stellr user/licence/group and GDAP primitives in captured UAT evidence (Cited: [C8][C44][C45][C76][C77]).
- **Missing / unproven:**
  - Unproven: direct owner create/link/recovery, customer record under the selected commerce account, and correct consent/role binding (Cited reseller linkage: [C54][C44]; Local doc: `_evidence/common.md#Problems`, P-03/P-24/P-30/P-47).
  - Missing: Intune device route in captured paths; do not imply full device inventory (Cited: [C39][K14]; Local doc: `_evidence/common.md#Problems`, P-23).
- **End-user-direct covered:** No; an SMB tenant's ability to accept GDAP does not prove direct-account entitlement and link.
- **Status verdict:** Change to Needs extension; proof needed for direct owner/customer/GDAP composition; MyCTO intake remains venture-only work.
- **% present:** 40%
- **Extension:** S · 20–36h · builder both: Identity/GSSO, Customer Master and Stellr 14–26h, MyCTO pod 6–10h (prove direct account-link and consented read; allocate to A1/A6/A7, exclude Intune and intake UX).
- **Foundry delta:** OSDK/Functions change the app/runtime only; they don't remove the approved CSP/GDAP or direct-account dependency (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Exists / 011 New MyCTO with conditional Extend shared / CBA Extend / A1+A7 allocation → flag: HTML conflates runtime and scoped discovery; CBA's proposed consent-record tool conflicts with D-18 read-only MCP.
- **Confidence:** H

### G1-13 Advisor & Configure agent
- **Claimed:** shared capability "Catalog and pricing reads; recommendation runtime" · status Exists · A-item not explicit (011 A4/A5/A6).
- **Required capability:**
  - Read approved products and direct-customer sell price for Maria's bundle; keep reseller buy price internal (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Produce a sourced, read-only recommendation for Maria's bundle or Sam's seat adjustment; expose only confirmed commercial facts (`diagrams/P7v2_cis_architecture_spec.md#Cards`; `diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`).
- **Named CIS component(s):** Agent Builder Skill → Fit: Partial; the skill hosts recommendation logic, not the authoritative direct price or rights decision.
- **Exists:**
  - Skills and product-search/disambiguation precedent; captured registry lists MDM/Digital Bridge in PROD and price MCP in UAT (Cited: [C3][C8][C9][C1]).
- **Missing / unproven:**
  - Unproven: authorized PROD sell-price reads for the direct account and separation from buy price (Cited UAT registration: [C9]; Local doc: `_evidence/g1.md#Region: AI Core`, Advisor card; `_evidence/common.md#Problems`, P-21).
  - Missing: captured resale-rights API/list; owner-approved narrow SKU allow-list is the MVP substitute, not a generic entitlement service (Cited: [K25]; Local doc: `_evidence/common.md#Decisions`, D-40).
- **End-user-direct covered:** No; reseller product discovery/quote precedent does not prove direct sell price or direct-sale rights.
- **Status verdict:** Change to Needs extension; proof needed for trusted production direct-price reads; bundle rules and explanations are New MyCTO.
- **% present:** 50%
- **Extension:** S · 20–36h · builder both: Catalog/Pricing and AI/MCP Gateway 14–26h, MyCTO pod 6–10h (direct read contract/proof via A6 and A5; vendor determination and MyCTO recommendation rules excluded).
- **Foundry delta:** AIP Logic/Functions change the recommendation runtime, not provider entitlement, authorized sell price or commercial rights (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Exists / 011 New MyCTO / CBA Extend / A4+A5+A6 allocation → flag: CBA feasibility assumes price MCP reaches PROD; no A-item alignment turns UAT reseller pricing into direct production coverage.
- **Confidence:** H

### G1-14 Transact
- **Claimed:** shared capability "Deterministic workflow step; quote and order APIs" · status Exists · A-item not explicit (011 A2/A3/A6).
- **Required capability:**
  - Use an authorized direct-account rail for Maria's hardware/cloud offer and Sam's renewal change; distinguish draft from release (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Submit deterministically through the orchestrator and adapter after exact-offer approval, with read-back before retry on uncertain outcomes (`diagrams/P7v2_cis_architecture_spec.md#Cards`; `_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)`).
- **Named CIS component(s):** Dev Studio Workflow (deterministic) → Fit: Partial; appropriate workflow engine, not evidence of the commercial write contract.
- **Exists:**
  - Workflow, order create/validate, CPO and Stellr submission primitives, approval precedent (Cited: [C13][K4][K13][C44][C3][C22]).
- **Missing / unproven:**
  - Unproven: direct account and application write authority, draft that cannot release, and a verified outcome lookup for each selected rail (Cited: [C44][C45][K13]; Local doc: `_evidence/common.md#Problems`, P-21/P-22/P-28).
  - Missing: evidence that generic order/renewal APIs alone bind a MyCTO owner decision to the exact change (None for an existing cross-rail contract; Local doc: `_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)` describes required proof).
- **End-user-direct covered:** No; existing reseller-scoped commerce cannot establish direct billing/account authority.
- **Status verdict:** Change to Needs extension; proof needed for the owner-supported direct rail and write/read-back contract; the deterministic product binding is New MyCTO.
- **% present:** 40%
- **Extension:** M · 44–76h · builder both: Commerce/CPO/Stellr 32–56h, MyCTO pod 12–20h (shared adapter proof allocation in A6; no duplicate A2 retry or A3 approval work; assumes viable rail exists).
- **Foundry delta:** Functions change the execution host only; direct rail and gate/read-back requirements carry over (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Exists / 011 New MyCTO conditional on supported commands / CBA Extend / A2+A3+A6 allocation → flag: CBA card proposes N-03 write tools despite D-08/D-17/D-18 and P7; route all writes via orchestrator to N-08. If CPO can auto-convert, prove draft-only behavior before approving pilot exposure.
- **Confidence:** H

### G1-15 Proactive Monitor
- **Claimed:** shared capability "Scheduled detection and rules" · status Exists · A-item not explicit (011 A1/A2/A6).
- **Required capability:**
  - Schedule fresh, tenant-scoped acquired-versus-assigned seat reads for Sam, not person-level inactivity (`diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Raise at most one actionable case per signal and route a scoped owner nudge; Maria initiates hiring through intake, not an inferred background signal (`diagrams/P7v2_cis_architecture_spec.md#Connections`; `_evidence/g1.md#5. 011 dispositions per component`).
- **Named CIS component(s):** Dev Studio Schedule + Decision Rules → Fit: Partial; effective scheduler/rules, but not the direct background identity or scope contract.
- **Exists:**
  - Scheduled workflows, rules and alert governance; Stellr user/licence/assignment reads (Cited: [C18][C58][C44]).
- **Missing / unproven:**
  - Unproven: direct-customer scheduled identity, authorized Stellr scope and reliable fresh acquired/assigned counts through the pilot path (Cited provider scope: [C44]; Local doc: `_evidence/common.md#Problems`, P-17/P-21).
  - Missing: per-user last-activity route in captured CIS APIs and defined hiring-intent feed (Cited: [C39][C44]; Local doc: `_evidence/common.md#Problems`, P-10/P-26); neither is required for the narrowed pilot.
- **End-user-direct covered:** Partial; read/schedule primitives exist, not the end-customer binding and delivery chain.
- **Status verdict:** Change to Needs extension; proof needed for background scope and fresh reads. Revert to Exists for the scheduler alone; seat detection/cadence is New MyCTO.
- **% present:** 60%
- **Extension:** S · 12–24h · builder both: Dev Studio/Identity and Stellr 8–16h, MyCTO pod 4–8h (background-scope and freshness proof; allocate to A1/A6, reuse A2 dedupe and G1-03 delivery, exclude activity routes).
- **Foundry delta:** Automate/Functions replace scheduler/workers; provider grant, scope and freshness still need proof (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML Exists / 011 New MyCTO plus Conditional activity connector / CBA Extend / A1+A2+A6 allocation → flag: CBA's no-sign-in and hiring heuristics exceed P7/011; unassigned is not assigned-but-inactive.
- **Confidence:** H

## Section 2: A-item assessments

### A2 Durable AI workflow execution
- **Claimed:** shared capability "Durable AI workflow execution: agent orchestration and routing" · status not stated in HTML A-table · A-item A2.
- **Required capability:**
  - Package the supported workflow/outbox pattern with versioned events, consumer dedupe, durable operation records, timeouts, controlled replay, handoff and deployment recovery (`_evidence/g1.md#3. 011 definitions of the A-items`).
  - Define outcome reconciliation before retry; prove a restarted renewal resumes once despite a duplicate or missing callback (`_evidence/g1.md#3. 011 definitions of the A-items`).
- **Named CIS component(s):** HTML A2 does not name a runtime; mapped G1-10 runs on Dev Studio Workflow + Schedule + Decision Rules; CIS Events is supporting → Fit: Partial; engine and outbox precedent do not prove durable business transitions.
- **Exists:**
  - Workflow, events, tasks and outbox guidance; Agent Bridge approval/outbox precedent in UAT (Cited: [C13][C16][C17] and CIS Event Driven Guide/NDP-8311 in `_evidence/g1.md#5. 011 dispositions per component`).
- **Missing / unproven:**
  - Unproven: a supported packaged ledger/replay/recovery pattern, including version changes, authenticated case handoff and provider read-back on unknown outcomes (Local doc: `_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)`; Cited absent API search: [K7]).
- **End-user-direct covered:** N/A; shared execution is internal; A3/A7 prove owner decisions, A6 proves rail outcome semantics.
- **Status verdict:** Needs extension (new rating); proof needed for the reference pattern, not just dispatch.
- **% present:** 40%
- **Extension:** M · 80–120h · builder both: Architecture/Workflow/Event Platform 60–90h, MyCTO pod 20–30h (one reusable ledger/outbox/replay pattern and restart/handoff proof; includes G1-10 and its exception/reply suballocations; excludes provider APIs and journey states).
- **Foundry delta:** Automate/Actions/Functions replace some primitives; no cross-service exactly-once guarantee is established here (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)` shows mapping only).
- **Consistency:** HTML no status / 011 shared standard and proof, workflow card New MyCTO / CBA mapped Extend + New N-01/N-02, no A2 card / A2 → flag: HTML description reduces recoverable operations to routing; N-01/N-02 product contracts are not the whole shared pattern.
- **Confidence:** H

### A5 AI runtime, model and tool control
- **Claimed:** shared capability "AI runtime, model and tool control" · status not stated in HTML A-table · A-item A5.
- **Required capability:**
  - Standardize runtime provisioning and environment/model entitlements, workload tool allow-lists, read/write boundaries, approved secrets and budgets (`_evidence/g1.md#3. 011 definitions of the A-items`).
  - Enforce processing constraints across input paths; prove the router cannot reach unapproved tools or other customer data under real workload identities (`_evidence/g1.md#3. 011 definitions of the A-items`).
- **Named CIS component(s):** HTML A5 lists owners, not a single runtime; mapped AI Gateway approved models and MCP Framework + MCP Gateway, with Dev Studio/Agent Builder → Fit: Partial; workable primitives, no demonstrated unified policy envelope.
- **Exists:**
  - Agent Builder tenants/Skills and tool selection; model gateway, budgets and guardrails; token-derived `custNo` parameter binding and Vault precedent (Cited: [C5][C8][C9][C10][C11][C12][C56][C62]).
- **Missing / unproven:**
  - Unproven: workload-level clients and end-customer claim propagation, distinct from current tenant/reseller context (Cited: [C1][C9][C44]; Local doc: `_evidence/common.md#Problems`, P-03/P-04/P-21).
  - Unproven: consistent model/tools/secret and input/logging policy on interactive, uploaded and scheduled paths, with real-identity deny checks (Cited constraints: [C62][C56]; Local doc: `_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)`).
- **End-user-direct covered:** Partial; token-derived binding exists, end-customer-level applicability has not been established.
- **Status verdict:** Needs extension (new rating); proof needed for the chosen workload policies and processing envelopes; extend owner contracts if the proof fails.
- **% present:** 50%
- **Extension:** M · 64–112h · builder both: AI/MCP Gateway, Dev Studio and Security 48–80h, MyCTO pod 16–32h (one provisioned runtime/model/tool/secret matrix and conformance proof; includes G1-07 and router workload-policy portions, excludes A1 identity source, A9 release and venture prompts).
- **Foundry delta:** AIP and BYOM replace model access primitives; require equivalent workload, tool, processing and audit proof (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML no status / 011 shared standard and proof, LLM Configure and router New MyCTO / CBA mapped Reuse and Extend, no A5 card / A5 → flag: per-call customer binding in HTML A5 is not discharged by two gateway client requests or an allow-list; separate A1 claim source from A5 enforcement.
- **Confidence:** H

### A7 External AI ingress and notifications
- **Claimed:** shared capability "External AI ingress and notifications" · status not stated in HTML A-table · A-item A7.
- **Required capability:**
  - Reference portal/BFF edge, session binding, signed-in step-up and safe notice links for external owners (`_evidence/g1.md#3. 011 definitions of the A-items`).
  - Reusable file ingress policy, external messaging approvals and tenant-aware channel integration; prove email-notify/portal-decide first (`_evidence/g1.md#3. 011 definitions of the A-items`).
- **Named CIS component(s):** HTML A7 lists owners; mapped login-portal/GSSO, External Aggregate Service and Notification Center → Fit: Partial; separate primitives and an exception deployment, not an approved ingress standard.
- **Exists:**
  - External Aggregate scope, OAuth/OIDC login, WbChat, file storage, notification topics/traces and external link precedent (Cited: [C32][C54][C55][C68][C71][C72][C67][K11][K20]).
- **Missing / unproven:**
  - Unproven: supported hosting and direct signup/session/step-up binding across BFF and notice links, including real external-recipient approval (Cited limitations: [C54][C71]; Local doc: `_evidence/common.md#Problems`, P-30/P-40/P-42).
  - Unproven: approved consent-gated external file ingress and Teams customer-tenant distribution if added later (Cited storage/install only: [K11][C69][K21]; Local doc: `_evidence/g1.md#Region: Channels`).
- **End-user-direct covered:** Partial; evidence of external primitives, no end-to-end direct owner flow.
- **Status verdict:** Needs extension (new rating); proof needed for reference ingress; do portal and email first, then separately decide uploads and Teams.
- **% present:** 40%
- **Extension:** M · 72–120h · builder both: Architecture, External Hosting/Identity, Aggregate Service, Notification Center/Security 52–84h, MyCTO pod 20–36h (sum of G1-01/G1-03/G1-04 shared slices, counted once; excludes deferred upload/Teams extensions and A1 account creation).
- **Foundry delta:** OSDK and Automate alter hosting/delivery wiring, not trusted direct sessions, email approval policy, or attachment handling (Local doc: `_evidence/g1.md#1. Claims under review (HTML C array rows)`).
- **Consistency:** HTML no status / 011 shared standard and proof, portal New MyCTO, email Configure, Teams Defer / CBA mapped New/Extend, no A7 card / A7 → flag: the HTML A7 row includes upload and sign-up while 011 narrows the initial app; add explicit A1/A3 prerequisites rather than budgeting them again.
- **Confidence:** H

## Section 3: Summary table

| ID | Component | HTML status | Your status | Fit | % present | Size | Hours | Builder | EU-direct | Conf |
|---|---|---|---|---|---|---|---|---|---|---|
| G1-01 | Web portal | Needs extension | Needs extension | Partial | 40% | S | 20–36 | Hosting/Identity + pod | Partial | H |
| G1-02 | Microsoft Teams app | Needs extension | External / deferred | Partial | 30% | None | 0–0 | None in pilot | No | H |
| G1-03 | Email / mobile push | Exists | Needs extension | Partial | 70% | S | 8–16 | Notification Center/Security + pod | Partial | M |
| G1-04 | Channel gateway (BFF) | Needs extension | Needs extension | Partial | 30% | M | 44–68 | Architecture/Aggregate/Identity + pod | No | M |
| G1-05 | Ops / Specialist Console | Exists | Exists | Right | 100% | None | 0–0 | No shared build | N/A | H |
| G1-06 | Live meeting agent (Future) | External / deferred | External / deferred | Unclear | 0% | None | 0–0 | None in pilot | N/A | H |
| G1-07 | Shared LLM | Exists | Needs extension | Right | 70% | S | 12–24 | AI Gateway/Security + pod | Partial | H |
| G1-08 | Compute | Exists | Needs extension | Right | 80% | S | 12–24 | Dev Studio/SRE + pod | N/A | M |
| G1-09 | MyCTO Agent (router) | Exists | Needs extension | Partial | 60% | S | 12–24 | AI Platform/Workflow + pod | Partial | M |
| G1-10 | Workflow Orchestrator | Needs extension | Needs extension | Partial | 50% | M | 80–120 | Architecture/Workflow/Event + pod | N/A | H |
| G1-11 | Exception Resolution agent | Exists | Needs extension | Partial | 60% | S | 16–28 | Workflow/Event/Ops + pod | N/A | H |
| G1-12 | Onboarding & Discovery agent | Exists | Needs extension | Partial | 40% | S | 20–36 | Identity/Customer Master/Stellr + pod | No | H |
| G1-13 | Advisor & Configure agent | Exists | Needs extension | Partial | 50% | S | 20–36 | Catalog/Pricing/AI-MCP Gateway + pod | No | H |
| G1-14 | Transact | Exists | Needs extension | Partial | 40% | M | 44–76 | Commerce/CPO/Stellr + pod | No | H |
| G1-15 | Proactive Monitor | Exists | Needs extension | Partial | 60% | S | 12–24 | Dev Studio/Identity/Stellr + pod | Partial | H |
| A2 | Durable AI workflow execution | Not stated | Needs extension | Partial | 40% | M | 80–120 | Architecture/Workflow/Event + pod | N/A | H |
| A5 | AI runtime, model and tool control | Not stated | Needs extension | Partial | 50% | M | 64–112 | AI/MCP Gateway/Dev Studio/Security + pod | Partial | H |
| A7 | External AI ingress and notifications | Not stated | Needs extension | Partial | 40% | M | 72–120 | Architecture/Hosting/Identity/Aggregate/Notification Center/Security + pod | Partial | H |

Components: 1 Exists, 12 Needs extension, 2 External / deferred, 0 New shared build, 0 Venture-only. Ten changed vs HTML: nine Exists to Needs extension, one Needs extension to External / deferred. Fit: 3 Right, 11 Partial, 0 Wrong, 1 Unclear.

A-items: 3 Needs extension, 0 in each other status; all 3 are newly rated, with no HTML status to compare. Fit: 3 Partial, 0 in each other category.

## Section 4: Cross-cutting findings

- **Misleading capability descriptions:** Split channel product UI from reusable ingress; bot runtime is not external publishing; mail is not native MyCTO push; an External Aggregate scope is not direct-customer authorization. Split agent execution from direct-account reads/writes. A2 is durable execution and recovery, not dispatch; A5 is runtime/tool/data policy, not model access alone. (`_evidence/g1.md#1. Claims under review (HTML C array rows)`; `_evidence/g1.md#3. 011 definitions of the A-items`.)
- **Missing inventory rows:** The HTML groups Eligibility & Credit, Quote & Order Validation, Fulfilment Tracking, and Billing & Settlement under the Commerce Backbone, although 011/CBA give them individual cards. Add subrows or a linked readiness matrix so stub credit, draft/release validation, delivery proof and remittance matching do not inherit blanket Exists. Within Channels, HTML includes BFF but 011/CBA do not have a standalone shared BFF estimate; inside Onboarding, expose end-customer create/link as a separately owned dependency, not an agent feature. (Local doc: `MyCTO Venture Components and Data Exposure.html`, component inventory; `_evidence/g1.md#Region: AI Core`; `_evidence/g1.md#Region: Channels`.)
- **Count independently owned work once:** A7 owns the reference edge and link/step-up integration; A1 supplies trusted account and membership, A3 owns bound approval semantics, and product N-11 owns routes. Do not sum the A7 total with G1-01/03/04 or add the same link tests under regional security. A2 owns the durable ledger/event/reply/replay pattern, A3 owns gate evidence, A6 owns provider operation identifiers and outcome lookup, A8 owns the audit service, and A9 owns general release/eval. Shared model and tool enforcement in A5 is one rollout, not one rollout per agent plus LLM/MCP/guardrails. (`_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)`; `_evidence/g1.md#6. 011 ownership allocation (rows matching this group)`.)
- **Exists is systematically overstated:** Nine of the ten component rows labeled Exists lack a required proof or owner-supported contract at the described capability boundary. This is not evidence that nine new services are needed. Reclassify to Exists when the named proof shows the path is configuration-only; keep the MyCTO build budget for workflows, screens and decision rules separate. Unresolved account and owner authority are pilot go/no-go decisions, not implementation-hour estimates. (`_evidence/common.md#Problems`, P-03/P-21/P-30/P-47; `_evidence/g1.md#5. 011 dispositions per component`.)
- **Scope and authority drift:** Use email notice and signed-in portal decisions; defer Teams/live capture/production transcript ingest unless explicitly approved. Treat the router as intent-only and the orchestrator as sole writer, with read-only N-03 and N-08 for approved writes. Sam's signal is acquired minus assigned seats; do not require per-user activity or infer Maria's hiring intent. (`diagrams/P7v2_cis_architecture_spec.md#Conventions`; `diagrams/P7v2_cis_architecture_spec.md#Cards`; `_evidence/common.md#Decisions`, D-08/D-17/D-18/D-35.)

**Claims that hold up**

1. AMIS/MyCIS and Human Task are the right staff UI/queue primitives; no customer access is needed (Cited: [C48][C49][C13][C54]).
2. Live meeting capture is correctly deferred; the media-bot note is prototype evidence only (Local doc: `_evidence/common.md#Decisions`, D-35; Cited: [C75]).
3. Notification Center is a credible mail and delivery-trace primitive, not a native MyCTO push service (Cited: [C67][K20]).
4. AgentForge Teams integration exists; the Digital Bridge install is a precedent rather than proof of customer rollout (Cited: [C68][C69]).
5. AI Gateway is the right model access/budget/Prompt Shield control point (Cited: [C10][C11][C12][C62]).
6. Dev Studio/OneTool is the appropriate base deployment mechanism, with landing-zone approval outstanding (Cited: [C23][C25]; Local doc: `_evidence/g1.md#4. 011 platform gaps (rows relevant to this group)`).
7. Workflow/Event/Human Task are relevant orchestration primitives; do not use Human Task to park multi-day workflows (Cited: [C13][C14][C16][C17]).
8. Stellr provides relevant seat/assignment and GDAP primitives; reseller scope and UAT evidence do not prove the direct pilot (Cited: [C44][C45][C76][C77]).