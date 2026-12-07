---
tags:
  - fde
  - mycto
  - redteam
model: sol
group: G2
updated: 2026-12-07
---
# Sol capability red team: G2

## Section 1: Component assessments

Evidence basis: [C##]/[K##] and named Confluence sources are earlier captures, not re-verified. Percentages are estimates against the required shared behavior, not code reuse. Hours are shared-side only; A-item estimates include overlapping component allocations and are not additive. MVP verdicts use the pilot scope proposed in 011; departures from the architecture chart are called out explicitly. CBA = CIS Build Assessment.

### G2-01 Context Assembler
- **Claimed:** shared capability "Scoped context: field allow-lists, provenance, freshness (A4)" · status New shared build · A-item A4
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `#Connections`, routes 10–12):
  - Resolve the verified end-customer and case for signed-in work and scheduled Sam reads; make scope enforceable at each store, not just in the returned payload.
  - Return read-only slices with allowed fields, source and freshness so Sam's seat advice and Maria's offer do not use stale or unrelated facts.
- **Named CIS component(s):** New MyCTO assembler on Aggregate Service → Fit: Partial; Aggregate composes data, not end-customer authorization or minimization.
- **Exists:** Internal Aggregate execution and access scopes (Cited: [C32][C33][C34]); identity-aware aggregate precedent, not an inherited contract (Cited: [C31]); workflow context variables (Cited: [C3]).
- **Missing / unproven:** **Missing** supported slice API in the captured inventory (Cited: [K7]); **Unproven** end-customer and scheduled-service enforcement across stores, source/freshness and invalidation (Local doc: `_evidence/g2.md#4. 011 platform gaps (rows relevant to this group)`, `_evidence/common.md#Problems` P-03/P-14).
- **End-user-direct covered:** No; internal invocation does not prove the customer's authority to read the case.
- **Status verdict:** Confirmed New shared build; reusable scoped-read behavior is new, even if N-05 is implemented on an existing engine.
- **% present:** 30%
- **Extension:** M · 48–72h · builder Architecture + Data Platform and Identity/GSSO (supported enforcement, slice metadata and boundary proof; pod slice definitions excluded).
- **Foundry delta:** Functions can compose Ontology reads; workload identity and object/derived-data permissions still need proof (Model knowledge).
- **Consistency:** HTML New shared build / 011 New MyCTO / CBA Extend → flag: 011 and CBA classify the N-05 implementation; neither establishes A4's shared contract. Retain A4, with A1 as prerequisite, not another scope implementation.
- **Confidence:** H

### G2-02 Tenant profile & tech inventory
- **Claimed:** shared capability "Profile store, CRUD tooling" · status Exists · A-item none explicit (011 A1/A4)
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `#Platform controls & governance strip`):
  - Maintain a verified end-customer key and membership for the profile, independently of reseller identity.
  - Provide scoped inventory persistence, source timestamps and retention; Graph/Stellr remains authoritative for Sam's acquired/assigned seats and Maria's supported inventory.
- **Named CIS component(s):** New MyCTO profile service (MySQL) → Fit: Partial; regional MySQL and CRUD are suitable infrastructure, not a ready customer-scoped inventory service.
- **Exists:** Generated BACK-END MySQL CRUD and change logs (Cited: [C30][C34]); CIS customer master/profile, not M365 inventory (Cited: [K9]).
- **Missing / unproven:** **Missing** existing M365 inventory store in the captured sources (Cited: [K9]); **Unproven** stable customer key, supported row-level access on every route, revocation/retention and snapshot freshness (Cited: [C30] for caller-defined filters; Local doc: `_evidence/common.md#Problems` P-03/P-14/P-17/P-20).
- **End-user-direct covered:** Partial; storage is reusable, but the direct account binding and customer-level read/write controls are unproven.
- **Status verdict:** Change to Needs extension; proof needed for the shared storage and identity contract. The schema, snapshot reconciliation and UI are MyCTO work.
- **% present:** 50%
- **Extension:** S · 20–30h · builder Data/CRUD + Identity/GSSO with Architecture (verify storage controls and bind to the A1/A4 contract; no second tenant guard).
- **Foundry delta:** Ontology objects and Actions replace CRUD; end-customer permissions and lifecycle across objects and backing data remain acceptance criteria (Model knowledge).
- **Consistency:** HTML Exists / 011 New MyCTO + conditional Extend shared / CBA New → flag: Exists describes tooling alone; New describes N-06, not the reusable storage layer. Add explicit A1/A4 dependencies.
- **Confidence:** H

### G2-03 Long-context memory
- **Claimed:** shared capability "Conversation memory runtime" · status Needs extension · A-item none explicit (011 A4/A5)
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `#Open items (24)`):
  - If used, resume conversations and decisions across sessions without crossing customers or purposes.
  - Support revocation, retention and verifiable deletion or authorized retention of originals, summaries, embeddings and retained copies; pilot can resume from structured case state instead.
- **Named CIS component(s):** Redis live memory → Fit: Partial; live thread state is not durable, governed cross-session memory.
- **Exists:** Short-lived Redis precedent and current-thread AgentForge memory (Cited: [C3][C36]); chat indexing and history precedent (Cited: [C35][K8]); file-to-vector path (Cited: [C27][K11]).
- **Missing / unproven:** **Missing** documented per-document deletion path in captured Knowledge Service evidence (Cited: [C27][K12]); **Unproven** customer-isolated PROD retrieval and deletion of derived copies (Cited: [C27][C29]; Local doc: `_evidence/common.md#Problems` P-12/P-14/P-16/P-32). A purge job estimate cannot substitute for a supported purge operation.
- **End-user-direct covered:** No; Redis TTL and a chat-history precedent do not meet direct-customer erasure and isolation requirements.
- **Status verdict:** Change to External / deferred for 011's pilot; Needs extension is plausible for a later approved design, not a production commitment.
- **% present:** 30%
- **Extension:** None · 0–0h · builder none for pilot (future Knowledge/File + Privacy/Security proof under A4; do not treat 011's 30–48h as an erasure build estimate).
- **Foundry delta:** Ontology/Actions can hold structured history, not by themselves prove deletion across all derived copies (Model knowledge).
- **Consistency:** HTML Needs extension / 011 Defer / CBA Extend → flag: CBA's conditional design is treated as MVP despite the 011 deferral and P-16; A4 remains relevant for structured records, A5 for approved transient runtime policy.
- **Confidence:** H

### G2-04 Retrieval index
- **Claimed:** shared capability "Knowledge search" · status Needs extension · A-item none explicit (011 A4/A9)
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `#Open items (24)`):
  - Serve a versioned, approved non-personal corpus in PROD for Sam's licensing and Maria's bundle advice, with a supported route and source references.
  - Keep tenant inventory and staff data outside this corpus; retrieve those facts only through scoped context.
- **Named CIS component(s):** Knowledge Service (Elasticsearch) → Fit: Right; the service is the right capability for non-personal search, independent of the route proof.
- **Exists:** Hybrid search, registered knowledgeIds, PROD RAG/service precedents and a workflow KB Node (Cited: [C27][C29][C34][C37]).
- **Missing / unproven:** **Unproven** supported PROD route and entitlement for the exact caller and corpus; KB Node capture points to UAT (Cited: [C29]; Local doc: `_evidence/common.md#Problems` P-15). **Missing by design** tenant content from the proposed corpus (Local doc: `_evidence/common.md#Decisions` D-12).
- **End-user-direct covered:** N/A; the index holds shared content, while the app scopes tenant facts separately.
- **Status verdict:** Confirmed Needs extension; proof needed. Downgrade to Exists after a supported PROD read is demonstrated with configuration only; use curated catalog/rules if delayed.
- **% present:** 80%
- **Extension:** S · 8–16h · builder Knowledge Platform + AI Gateway (route and environment/entitlement proof; corpus and relevance work excluded; re-estimate if route changes are needed).
- **Foundry delta:** Ontology queries offer a structured retrieval path; validate the selected route and relevance separately rather than assume Elasticsearch parity (Model knowledge).
- **Consistency:** HTML Needs extension / 011 Configure + New MyCTO corpus/evals / CBA Reuse → flag: Configure/Reuse presume the production proof; A4 bounds data class and A9 owns environment/release proof, not corpus build.
- **Confidence:** H

### G2-05 Order & case status
- **Claimed:** shared capability "Case and state service pattern" · status Exists · A-item none explicit (011 A2/A6/A8)
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `#Connections`, routes 11–12, 17–19):
  - Carry Sam's renewal or Maria's order from approved offer to verified seat/order, shipment and settlement with stable references.
  - Show scoped, sanitized status to the right customer while preserving authoritative domain records and internal evidence separately.
- **Named CIS component(s):** New MyCTO case service → Fit: Partial; provider status is reusable, but the named case service is proposed, not an existing CIS service.
- **Exists:** Source status for orders, tracking, invoices and remittance (Cited: [K3][K4][K5][K6][K10]).
- **Missing / unproven:** **Missing** documented shared case/timeline API (Cited: [K7][K10]); **Unproven** supported end-customer lineage and provider read-back on the selected account (Local doc: `_evidence/common.md#Problems` P-03/P-19/P-21).
- **End-user-direct covered:** No; source status is not an authorized customer projection.
- **Status verdict:** Change to Venture-only for the claimed case/state service; N-01/Q2C projection is a MyCTO build. Name provider read-back as a separate reusable dependency, not an existing case service.
- **% present:** 0%
- **Extension:** None · 0–0h · builder MyCTO pod for the case projection only (no shared case-service estimate; existing 14–22h shared lineage allowance belongs under A2/A6/A8).
- **Foundry delta:** Ontology objects and Actions can host the venture projection; they are not Q2C systems of record (Model knowledge).
- **Consistency:** HTML Exists / 011 New MyCTO / CBA Extend → flag: CBA extends a proposed N-01, not an existing shared service; map A2/A6/A8 to state/evidence conventions and provider contracts, not to the projection.
- **Confidence:** H

### G2-06 M365 connector
- **Claimed:** shared capability "Stellr and Graph access; connector contracts (A6)" · status Needs extension · A-item A6
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `#Connections`, routes 15, 18, 28):
  - Bind actual Microsoft tenant, customer and GDAP roles to each authorized operation and scheduled read; verify expiry and offboarding on the approved CSP relationship.
  - Read acquired versus assigned seats for Sam and verify approved changes; support Maria's permitted user/licence provisioning, with unsupported device steps excluded or manual.
- **Named CIS component(s):** New MyCTO connector over Stellr → Fit: Partial; Stellr supports substantial Microsoft operations, not the approved MyCTO authority and full advertised inventory.
- **Exists:** Stellr user/licence/group/subscription and GDAP routes, operation status and provider-tenant lookup (Cited: [C44]); alternative Graph proxy and controlled outbound registration patterns (Cited: [C38][C39][C43]); mixed then passing UAT retests, not proof for MyCTO's account (Cited: [C45]).
- **Missing / unproven:** **Unproven** approved CSP/account, cross-customer isolation, least-privilege roles, read-back and throttling on the intended pilot rails (Cited: [C44][C45]; Local doc: `_evidence/common.md#Problems` P-21/P-22/P-24/P-47). **Missing** captured Intune/Autopilot and per-user activity routes (Cited: [K14][C39][C44]); activity is not needed for unassigned seats as scoped in P7v2, and manual device handling is not API support (Cited: [C41]).
- **End-user-direct covered:** Partial; delegated technical actions exist, but the caller-to-customer relationship on the chosen account remains open.
- **Status verdict:** Confirmed Needs extension; prove the narrow set on representative customers before estimating optional Graph routes.
- **% present:** 60%
- **Extension:** M · 64–104h · builder Stellr + CIS API/Architecture (account/route permissions, lifecycle, operation proof and supported semantics; pod mapping and sync excluded).
- **Foundry delta:** Data Connection and Action webhooks change integration plumbing, not Stellr/Graph entitlement or GDAP (Model knowledge).
- **Consistency:** HTML Needs extension / 011 New MyCTO + conditional Extend shared / CBA Extend + new N-07 → consistent on shared gaps once layers are split; flag: CBA sizes activity/device routes that the narrow P7v2 pilot does not need. A6 applies; A1/A4 set identity and data lifecycle boundaries.
- **Confidence:** M

### G2-07 MyCTO MCP server
- **Claimed:** shared capability "MCP framework, gateway, tool policy (A5)" · status Needs extension · A-item A5
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `#Connections`, routes 13–14):
  - If enabled, authorize every allow-listed read as the correct customer and caller, including service-initiated calls; deny ambiguous or revoked authority.
  - Keep approved writes on deterministic adapters; use scoped slices for inventory and avoid duplicating the same reads and policies on a second path in the pilot.
- **Named CIS component(s):** MCP Framework + MCP Gateway → Fit: Partial; the platform registers and governs tools, but reseller token scope is not proved to be the end-customer boundary.
- **Exists:** Tool registration, gateway clients and trusted UserInfo parameter handling (Cited: [C9]); Digital Bridge read-tool precedent (Cited: [C44]).
- **Missing / unproven:** **Unproven** per-call verified micro-SMB scope, identity granularity and consistent binding across tools (Cited: [C9][C44]; Local doc: `_evidence/common.md#Problems` P-03/P-04/P-21); **Missing** pilot-specific tool set as a shipped capability (Local doc: `_evidence/g2.md#7. CIS Build Assessment region extracts (cards, existing coverage, feasibility, security, citations)`, proposed N-03).
- **End-user-direct covered:** No; injecting a reseller-sourced identity is not evidence of downstream customer authorization.
- **Status verdict:** Change to External / deferred for the pilot with deterministic adapters and N-05 slices; if a specific read genuinely needs MCP, reclassify as Needs extension pending proof.
- **% present:** 60%
- **Extension:** None · 0–0h · builder none for pilot (if enabled, MCP Gateway + Identity/GSSO own proof, 28–44h per 011; pod tools separate).
- **Foundry delta:** CIS-only component; use the authorized Functions/Actions path, not an assumption of gateway parity.
- **Consistency:** HTML Needs extension / 011 New MyCTO + conditional Configure + Defer in pilot / CBA New → flag: chart and CBA carry N-03 as a build while 011 permits removing it; chart inventory MCP route also differs from D-18's slices-only inventory boundary. A5 governs optional tools, A1 identity; neither requires N-03 for this pilot.
- **Confidence:** M

### G2-08 Commerce adapter
- **Claimed:** shared capability "Commerce connector contracts, idempotency, reconciliation (A6)" · status Needs extension · A-item A6
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `#Connections`, routes 16–17, 27):
  - Bind Sam's renewal and Maria's hardware/cloud quote and commitment to the verified buyer and approved offer; separate draft from commit on each selected rail.
  - Recover uncertain outcomes without duplicate spend; verify order/subscription, shipment and invoice against source references before advancing a case.
- **Named CIS component(s):** New MyCTO adapter over acpop / Stellr / Partner API → Fit: Partial; primitives are relevant, but quote idempotency is not proof of commit/reconciliation semantics.
- **Exists:** CPO quote creation and quote-level idempotency with optional auto-conversion; separate order-conversion operation (Cited: [K13]); Stellr update and operation-status reads (Cited: [C44]); Partner API order/invoice functions (Local doc: `research/cis/00_source_TD_Synnex_Partner_API_and_MCP.md`, [X1]).
- **Missing / unproven:** **Unproven** chosen house/direct account eligibility, account-specific read-back, authorization, safe recovery across commit timeout and consistency of parent/child order references (Cited: [K13][C44][C50]; Local doc: `_evidence/common.md#Problems` P-03/P-21/P-22/P-28). Disable auto-conversion for drafts unless the owner proves the approved contract separates them.
- **End-user-direct covered:** Partial; commerce functions exist but neither direct eligibility nor safe identity binding on the chosen rail is established.
- **Status verdict:** Confirmed Needs extension; supported per-operation semantics and account proof must precede the app facade.
- **% present:** 50%
- **Extension:** M · 52–86h · builder Commerce/acpop + Stellr + CIS API with Finance-AR and Architecture (rail conformance and recovery proof; excludes payment changes, account activation lead time and pod adapter).
- **Foundry delta:** An Action can initiate the workflow, but commit, reconciliation and payment remain in the same domain services (Model knowledge).
- **Consistency:** HTML Needs extension / 011 New MyCTO + conditional Extend shared / CBA Extend + new N-08 → consistent on the shared dependency, but flag: N-08 is venture work; A6 defines adapter semantics, A3 owns account/authorization policy and A2/A8 only their workflow/evidence parts.
- **Confidence:** M

### G2-09 Manual fulfilment fallback
- **Claimed:** shared capability "Human task queue" · status Exists · A-item none explicit (011 A2/A8)
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `#Connections`, routes 22, 22b, 25):
  - Assign a real exception to authorized internal staff; capture completion and evidence and return control to the orchestrator.
  - For Sam's failed seat change or Maria's provisioning/order mismatch, limit the staff view to the case and reconcile against provider state before closing; no new spend on the old approval.
- **Named CIS component(s):** Human Task to AMIS queue → Fit: Right for internal work-queue mechanics, not for executing or confirming the underlying action.
- **Exists:** Human Task creation/completion, workflow node and queue configuration (Cited: [C13][C15][C48][C49]); real human work is an appropriate use rather than parking long waits (Cited: [C14]).
- **Missing / unproven:** **Unproven** staffed queue, SLA, permission to execute on the pilot account and supported provider reconciliation (Local doc: `_evidence/common.md#Problems` P-21/P-29; Cited: [C44] for provider scope). **Missing** delivered MyCTO takeover and evidence workflow (Local doc: `_evidence/g2.md#7. CIS Build Assessment region extracts (cards, existing coverage, feasibility, security, citations)`, proposed N-02 extensions).
- **End-user-direct covered:** N/A for the internal queue; authority for any customer change still has to be established on the selected rail.
- **Status verdict:** Confirmed Exists for queue mechanics; not an operational readiness sign-off. Confirm routing, authority and staffed SLA before relying on fallback.
- **% present:** 100%
- **Extension:** None · 0–0h · builder MyCTO pod and Operations configure queues only; Operations owns staffing. Keep reusable takeover/evidence conventions under A2/A8; pod builds reconciliation.
- **Foundry delta:** Workshop + Actions can host staff task interaction, but queue/SLA behavior would need its own validation (Model knowledge).
- **Consistency:** HTML Exists / 011 Configure + New MyCTO / CBA Extend → flag: CBA extension is the case/task integration, not a Human Task contract change. 011's A2/A8 standards allocation is not a queue-platform extension.
- **Confidence:** H

### G2-10 Events & data ingestion
- **Claimed:** shared capability "Event ingestion and polling" · status Exists · A-item none explicit (related A2/A6/A8)
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Connections`, routes 17–19, `#Open items (24)`):
  - Collect Sam's scheduled seat snapshots and Maria's provider shipment/provisioning/settlement status from documented feeds or bounded polling.
  - Match the source account and reference to an authorized case, handle duplicate or out-of-order updates and prove recovery from missing updates without false completion.
- **Named CIS component(s):** New handler on Dev Studio Events → Fit: Partial; workflow triggers and scheduling are not an upstream provider feed or verified delivery contract.
- **Exists:** Dev Studio event triggers, registration/consumer approval and schedule/alert patterns (Cited: [C16][C17][C18]); order/tracking and invoice/remittance query primitives for polling (Cited: [K3][K4][K5][K6]); Stellr operation status (Cited: [C44]).
- **Missing / unproven:** **Unproven** actual production sources by account, delivery/replay guarantees, recovery bounds and coverage for shipment, settlement and seat statuses (Local doc: `diagrams/P7v2_cis_architecture_spec.md#Open items (24)` items 11/13/16 and `_evidence/common.md#Problems` P-21/P-45; Cited: [C81] for drop-ship limit). **Missing** delivered MyCTO normalized event/case bindings (Local doc: `MyCTO CIS Build Assessment.html`, proposed N-02 / N-02 ext).
- **End-user-direct covered:** Partial; internal transport works, but applicability of source read-back and binding for the selected direct customer is unproven.
- **Status verdict:** Change to Needs extension for transport plus provider ingestion; proof needed. If narrowed to internal event/schedule primitives only, that sub-claim is Exists.
- **% present:** 60%
- **Extension:** S · 24–40h · builder Workflow/Event + Commerce/Finance-AR/Stellr (prove delivery, replay and one feed or bounded polling alternative per required outcome; part of A2/A6/A8, not a standalone add-on).
- **Foundry delta:** External transforms/Pipeline Builder and object updates replace Dev Studio ingestion mechanics, not provider feed guarantees (Local doc: `diagrams/P6v2_foundry_architecture_spec.md#Connections`).
- **Consistency:** HTML Exists / 011 no standalone disposition (N-02 pod-owned new events on shared runtime; adapter polling) / CBA no standalone card (N-02 New, Integration N-02 ext Extend) → flag: separately accountable source and replay proof is missing from the costing view. A2 owns resume, A6 provider status and A8 evidence; pod owns normalized events.
- **Confidence:** M

### G2-11 Future connectors
- **Claimed:** shared capability "Connector framework" · status External / deferred · A-item none explicit (011 A6)
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Cards`):
  - When selected, authorize a specific direct SMB tenant and consent purpose for each provider with a supported read/write, rate-limit and revocation contract.
  - Keep Sam and Maria's pilot paths on Microsoft and selected commerce rails; do not assume Google Workspace, HRIS or RMM parity.
- **Named CIS component(s):** Connector Bridge (future) → Fit: Partial; an established integration pattern, not a catalog of end-user-direct ready connectors.
- **Exists:** Connector Bridge workflows for named PSA/CRM providers and a documented QuickBooks implementation method (Cited: [C46][C47]); Google user-management functionality for reseller tenants (Local doc: `research/cis/00_source_TD_Synnex_Partner_API_and_MCP.md`, [X1]).
- **Missing / unproven:** **Unproven** production coverage and direct tenant entitlement for the future provider list; QuickBooks in a process document is not runtime evidence, and the pack did not identify Gusto, RMM or security-tool routes (Cited: [C46][C47] for observed scope; Local doc: `_evidence/g2.md#7. CIS Build Assessment region extracts (cards, existing coverage, feasibility, security, citations)` for bounded no-find).
- **End-user-direct covered:** No; examples are not a reusable direct SMB authorization or provider contract.
- **Status verdict:** Confirmed External / deferred; define today's interface only where needed for pilot rails.
- **% present:** 30%
- **Extension:** None · 0–0h · builder none for deferred connectors (011's 3–6h shared interface allowance belongs to A6; estimate provider builds after scope and entitlement).
- **Foundry delta:** same
- **Consistency:** HTML External / deferred / 011 Defer / CBA Gap (deferred) → consistent on scope; flag: CBA's interface-only allowance belongs to A6 and should not duplicate N-07/N-08 contracts.
- **Confidence:** H

## Section 2: A-item assessments

### A4 Scoped context and data lifecycle
- **Claimed:** shared capability "Scoped context and data lifecycle" · status not stated in HTML A-table · A-item A4; HTML assigns allowed fields per slice to MyCTO and calls out SMB staff consent/deletion for direct use.
- **Required capability** (`fde-notes/1-write/01-siq-first-proj/mycto/011-mycto-cis-build-validation-and-ownership.md#Capabilities to standardize with MyCTO`):
  - Provide server-enforced access, field minimization, provenance, freshness, purpose checks and cache invalidation.
  - Establish storage rules by data class and deletion or retention of originals and derived data. Prove the same boundary for signed-in and scheduled reads and revocation on structured records; document an approved path before indexing personal material.
- **Named CIS component(s):** No A-table Runs on column; G2 mappings use Aggregate Service, MySQL/CRUD, Knowledge Service, Redis, and File Service → Fit: Partial; storage and composition tools do not provide a supported cross-store lifecycle.
- **Exists:** Aggregate composition and scoped invocation (Cited: [C31][C32][C33]); CRUD/change logging, company namespaces, live memory and file indexing primitives (Cited: [C3][C27][C28][C30][K11]).
- **Missing / unproven:** **Missing** documented shared slice or Knowledge Service deletion interface in the captured sources (Cited: [K7][C27][K12]); **Unproven** standard customer-level access, purpose checks, cache invalidation and revocation across all approved stores and audit/derived copies (Local doc: `_evidence/g2.md#4. 011 platform gaps (rows relevant to this group)`, `_evidence/common.md#Problems` P-14/P-16/P-32). A capture of a single Aggregate authorization policy is not conformance evidence for all consumers (Cited: [C31]).
- **End-user-direct covered:** No; the cross-store proof must include two customers under the same account and a scheduled actor, plus post-revocation reads.
- **Status verdict:** New shared build (HTML unstated); create a reusable method on existing services, not a new universal data store. Scope the first delivery to approved structured records and shared non-personal retrieval.
- **% present:** 30%
- **Extension:** M · 80–120h · builder Architecture + Data/Knowledge/File Platform + Privacy/Security (pilot data classes, reference enforcement, lineage/freshness, revocation and lifecycle conformance; Identity supplies A1 binding). Estimate includes relevant assembler/profile/proof allowances; excludes personal memory, new deletion primitives for deferred stores and the pod's slice policies.
- **Foundry delta:** Functions and Ontology permission controls change implementation; purpose and lifecycle across derived objects, datasets and logs still need proof (Model knowledge).
- **Consistency:** HTML unstated / 011 standardize A4, N-05/N-06 New MyCTO and personal memory Defer / CBA no A4 build type (assembler Extend, profile New, memory Extend, index Reuse) → flag: no aggregate readiness label; the individual storage/card verdicts cannot stand in for A4. Keep A1 identity and A8 evidence boundaries explicit.
- **Confidence:** H

### A6 Shared connector and transaction contracts
- **Claimed:** shared capability "Shared connector and transaction contracts" · status not stated in HTML A-table · A-item A6; case mapping and offer assembly are venture-layer, ordering under the chosen account is end-user-direct.
- **Required capability** (`fde-notes/1-write/01-siq-first-proj/mycto/011-mycto-cis-build-validation-and-ownership.md#Capabilities to standardize with MyCTO`):
  - Standardize actor/tenant scope, errors, async status, idempotency, reconciliation, limits and conformance. Publish supported operations and evidence for Stellr and CIS commerce; keep credit, payment and cash posting in their owner domains.
  - Prove an authorized renewal, event, invoice lookup and timeout recovery using the selected account.
- **Named CIS component(s):** No A-table Runs on column; G2 mappings use Stellr, CIS API / Graph proxy, Commerce/acpop and Partner API with Finance-AR → Fit: Partial; motivated by real provider operations, without one proven cross-rail behavioral contract.
- **Exists:** Graph proxy and Stellr operations, including async status (Cited: [C38][C39][C44]); CPO draft/create and conversion plus captured quote-level idempotency (Cited: [K13]); order/invoice/AR read primitives (Cited: [K4][K5][K6][K10]).
- **Missing / unproven:** **Unproven** exact operations and support on approved direct-customer rails, including read-back after uncertain commit, error/limit handling, settlement semantics and scoped status (Cited: [C44][C45][C50][K13]; Local doc: `_evidence/g2.md#4. 011 platform gaps (rows relevant to this group)`, `_evidence/common.md#Problems` P-21/P-22/P-28/P-43). **Missing** a cited common conformance contract in the reviewed pack (None: no evidence of an existing product-independent contract; 011 defines a target, not a delivery).
- **End-user-direct covered:** Partial; provider mechanics are documented, but authorization and recovery are not proved for the buyer/account combination.
- **Status verdict:** Needs extension (HTML unstated); existing domain owners must extend or prove supported contracts. Publish a common standard and conformance suite, not a new commerce backbone.
- **% present:** 50%
- **Extension:** L · 121–180h · builder Architecture + CIS API/Stellr/Commerce/Finance-AR (selected Stellr and commerce rails, account/operation conformance, timeout/read-back and status proof; includes overlapping G2-06/G2-08 and provider-facing G2-10 work). Excludes policy decisions, new payment/cash-posting implementations, lead time and pod adapter code; re-estimate if a new rail is required.
- **Foundry delta:** Action/webhook wrappers cannot provide provider-side idempotency or commercial authority that the rail does not guarantee (Model knowledge).
- **Consistency:** HTML unstated / 011 standardize A6, N-07/N-08 New MyCTO + conditional shared changes / CBA no A6 build type (both adapters Extend + new APIs) → flag: publish separate provider and pod dispositions; future connectors remain deferred, and N-02 transport/replay belongs to A2, not a second A6 budget.
- **Confidence:** M

## Section 3: Summary table

| ID | Component | HTML status | Your status | Fit | % present | Size | Hours | Builder | EU-direct | Conf |
|---|---|---|---|---|---|---|---|---|---|---|
| G2-01 | Context Assembler | New shared build | New shared build | Partial | 30% | M | 48–72 | Architecture + Data + Identity | No | H |
| G2-02 | Tenant profile & tech inventory | Exists | Needs extension | Partial | 50% | S | 20–30 | Data/CRUD + Identity + Architecture | Partial | H |
| G2-03 | Long-context memory | Needs extension | External / deferred | Partial | 30% | None | 0–0 | None (pilot) | No | H |
| G2-04 | Retrieval index | Needs extension | Needs extension | Right | 80% | S | 8–16 | Knowledge + AI Gateway | N/A | H |
| G2-05 | Order & case status | Exists | Venture-only | Partial | 0% | None | 0–0 | Pod (venture only) | No | H |
| G2-06 | M365 connector | Needs extension | Needs extension | Partial | 60% | M | 64–104 | Stellr + CIS API + Architecture | Partial | M |
| G2-07 | MyCTO MCP server | Needs extension | External / deferred | Partial | 60% | None | 0–0 | None (pilot) | No | M |
| G2-08 | Commerce adapter | Needs extension | Needs extension | Partial | 50% | M | 52–86 | Commerce/acpop + Stellr + CIS API + Finance-AR + Architecture | Partial | M |
| G2-09 | Manual fulfilment fallback | Exists | Exists | Right | 100% | None | 0–0 | Pod + Operations (configure) | N/A | H |
| G2-10 | Events & data ingestion | Exists | Needs extension | Partial | 60% | S | 24–40 | Workflow/Event + Commerce/Finance-AR/Stellr | Partial | M |
| G2-11 | Future connectors | External / deferred | External / deferred | Partial | 30% | None | 0–0 | None (pilot) | No | H |
| A4 | Scoped context and data lifecycle | Not stated | New shared build | Partial | 30% | M | 80–120 | Architecture + Data/Knowledge/File + Privacy/Security | No | H |
| A6 | Shared connector and transaction contracts | Not stated | Needs extension | Partial | 50% | L | 121–180 | Architecture + CIS API/Stellr/Commerce/Finance-AR | Partial | M |

Components (11): Exists 1; Needs extension 5; New shared build 1; Venture-only 1; External / deferred 3. Changed vs HTML: 5 (G2-02, G2-03, G2-05, G2-07, G2-10). A-items (2): New shared build 1, Needs extension 1; two first-time verdicts, no HTML baseline to compare. Fit: components Right 2, Partial 9; A-items Partial 2; combined Right 2, Partial 11, Wrong 0, Unclear 0.

## Section 4: Cross-cutting findings

**Misleading descriptions and systematic status bias**

- Three of four HTML `Exists` claims conflate lower-level primitives with usable capabilities: CRUD is not end-customer storage authorization (G2-02), provider status is not a shared case service (G2-05), and event transport is not production provider ingestion (G2-10). The queue holds up only at the component's claimed internal scope (G2-09).
- "Conversation memory runtime" conflates live state with governed long-term memory; the CBA's proposed purge work depends on a documented operation it did not find (G2-03). Its Context Engine traceability plan also retains slice payloads; inventory that copy under A4/A8 before approving any personal data class. Production non-personal retrieval is a separate proof, not blocked by the same erasure requirement (G2-04).
- "Idempotency, reconciliation" is operation-specific, not inherited from CPO quote create or a Stellr operation ID (G2-08/A6). The first shared sign-off should name the buyer/account, exact route, authoritative read-back and recovery behavior for an uncertain commit. Demonstrate a second customer under the same account is denied, not merely that a reseller token works (G2-06/G2-07/A6).

**Missing accountability and double counting**

- Make the cross-zone customer-to-provider identity binding visible as a dependency with one owner and a proof for both interactive and scheduled callers (A1/customer master). It is not an independent new store in every component. Likewise, add a named A4 lifecycle deliverable covering originals, caches, derived records and audit copies with each owner's responsibilities.
- CBA and 011 lack a standalone G2-10 build/disposition row. Add an accountable source-feed/polling acceptance entry with owner, coverage, latency and replay proof per required provider outcome, even if implementation stays under N-07/N-08 and the orchestrator. Do not charge again for N-02 registration or instrumentation.
- Charge the authorized slice pattern once under A4 and shared identity once under A1; N-05 slice rules and N-06 schema are pod work. Charge provider conformance under A6, resume and deduplication under A2, and evidence policy under A8. Keep N-01 projection, normalized N-02 events, queue forms and adapter glue with the pod; do not also bill them as shared platform extensions or duplicate the AMIS inventory/ops view. Carry N-03 only if a named tool use survives pilot scope review.

**What holds up**

1. Aggregate Service is a credible internal composition host, not the required slice contract (G2-01, [C32][C33]).
2. Generated MySQL CRUD and change logs are credible profile infrastructure (G2-02, [C30]).
3. Redis is supported by a transient-memory precedent (G2-03, [C3]); persistent personal memory is correctly excluded by 011.
4. Knowledge Service is the right non-personal search engine, conditional on proving the PROD path (G2-04, [C27][C29][C37]).
5. CIS provider status services should remain authoritative; the case should reference them, not become a second ledger (G2-05, D-14, [K3][K4][K5][K6][K10]).
6. Stellr users/licences/subscriptions are the right first path; distinguish Sam's unassigned seats from per-user inactivity and keep optional device automation out of the pilot estimate (G2-06, [C44], P-23/P-26).
7. Human Task and AMIS suit real staffed exceptions, not parked long waits (G2-09, [C13][C14][C48][C49]).
8. Dev Studio Events is a credible internal delivery primitive, and 011 correctly separates N-02 transport from pod-owned event schemas (G2-10, [C16][C17]).
9. Deferring additional providers and retaining the adapter boundary is supported by D-22; existing Connector Bridge examples are precedents, not direct-customer launch evidence (G2-11, [C46][C47]).