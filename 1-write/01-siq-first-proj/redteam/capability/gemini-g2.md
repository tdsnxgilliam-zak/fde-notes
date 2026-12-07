---
tags:
  - fde
  - mycto
  - redteam
model: gemini
group: G2
updated: 2026-12-07
---
# Gemini capability red team: G2

## Section 1: Component assessments

### G2-01 Context Assembler
- **Claimed:** shared capability "Scoped context: field allow-lists, provenance, freshness (A4)" · status New shared build · A-item A4
- **Required capability:**
  - Assemble per-agent, read-only, tenant-isolated context slices across tenant profile/inventory, memory, retrieval index, and order/case status for Sam (unused seats, renewal) and Maria (new hire, hardware + cloud bundle) (`diagrams/P1v2_mvp_architecture_spec.md#Cards`, `diagrams/P7v2_cis_architecture_spec.md#Cards`, `diagrams/C_data_mapping_spec.md#Connectors`).
  - Enforce server-side end-customer isolation (`tenantRef` resolved from the case/session, never LLM-supplied), field allow-lists, PII minimization, provenance (`sources[]`), freshness checks, and token budgets (`redteam/capability/_evidence/g2.md#Context Assembler / Injector`).
  - Apply the same end-customer boundary to both interactive signed-in reads and scheduled background reads such as Proactive Monitor (`redteam/capability/_evidence/g2.md#3. 011 definitions of the A-items`).
- **Named CIS component(s):** New MyCTO assembler on Aggregate Service / Functions -> Fit: Partial (Aggregate Service is a real CIS API-composition runtime, but it provides no native scoped-slice engine, field allow-listing, provenance, or end-customer tenant-filter enforcement; those must be built from scratch).
- **Exists:**
  - Dev Studio Aggregate Service (`aggrConfig` engine, Internal/External/Multi access scopes) is a PROD component type (Cited: [C32], [C33], [C34]).
  - Precedent exists for AI Gateway forwarding original user identity to Aggregate Service under allow-listed headers to block cross-customer requests (Cited: [C31] NDP-8790, precedent only).
  - Dev Studio Workflows can pass assembled context payloads to Agent Nodes as workflow variables (Cited: [C3]).
- **Missing / unproven:**
  - Missing: Any existing context-assembly, slice allow-list, field minimization, provenance, or freshness API in CIS (Cited: [K7]).
  - Missing: Native per-end-customer isolation in CIS stores, which isolate by company/region namespace rather than customer, requiring application/shared `tenantRef` injection and enforcement (Cited: [C27], [C28]; Local doc: `redteam/capability/_evidence/common.md#Problems` P-14).
  - Unproven: Whether Dev Studio Aggregate scripts can read CIS Vault secrets directly for downstream service keys (Local doc: `redteam/capability/_evidence/common.md#Problems` P-36).
  - Unproven / Inconsistent: P1v2 and P6v2 still draw Context Assembler as read/write while P7v2 and C narrow it to read-only (Local doc: `redteam/001-synthesis-arch.md` ARCH-14).
- **End-user-direct covered:** No (Aggregate Service has no end-customer scoping primitive; the NDP-8790 precedent is reseller-scoped `custNo`, and micro-SMB end-customer identity P-03 is unresolved).
- **Status verdict:** Confirmed New shared build (No scoped-context capability exists in CIS; Aggregate Service is only the hosting runtime, and A4 requires building a reusable authorized-slice, minimization, provenance, and freshness layer).
- **% present:** 20%
- **Extension:** M · 48–72h · builder both (Architecture + API Service / Data Platform: 48–72h for A1/A4 reusable authorized-slice pattern, shared `tenantGuard` helper, provenance/freshness conventions, and script-side Vault secret binding; excludes MyCTO pod's 32–48h for the 10 MyCTO slice definitions).
- **Foundry delta:** Foundry Functions run scoped Ontology queries, but object security policies and markings do not automatically propagate through Functions, AIP Logic, or OSDK outputs (`redteam/002-synthesis-platform.md` PLAT-02), so fail-closed scope checks and slice/provenance logic remain a new build.
- **Consistency:** HTML New shared build / 011 New MyCTO (with 48–72h shared A1/A4 prerequisite) / CBA Extend (new aggregate + New API N-05) / A-item A4 -> flag: CBA labels it Extend (treating Aggregate Service as the base), whereas HTML calls it New shared build and 011 splits it into New MyCTO plus a shared A1/A4 platform prerequisite.
- **Confidence:** H

### G2-02 Tenant profile & tech inventory
- **Claimed:** shared capability "Profile store, CRUD tooling" · status Exists · A-item none (011 maps shared work to A1/A4)
- **Required capability:**
  - Store per-SMB business profile, tenant membership (`tenantRef` linked to M365 `tenantId` and buying-account IDs), and M365 tech inventory (users, licences, subscriptions, and later devices) for Sam and Maria (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `diagrams/C_data_mapping_spec.md#Entities`).
  - Enforce end-customer-level isolation (every query bound to `tenantRef`, never exposed via open `queryForm` or MCP), capture audit logs on writes, and support freshness/soft-delete reconciliation (`redteam/capability/_evidence/g2.md#Tenant profile & tech inventory`, `redteam/capability/_evidence/common.md#Problems` P-14, P-17, P-20).
- **Named CIS component(s):** New MyCTO profile service (MySQL) / Ontology objects -> Fit: Partial (Regional MySQL + Dev Studio CRUD Service provides generic database and REST generation, but CIS has no end-customer profile or tech-inventory store, and `customer-service` is reseller customer master only).
- **Exists:**
  - Regional MySQL + Dev Studio CRUD Service (`BACK-END` API type) is a PROD component type that generates REST endpoints and automatic `Data_Change` audit logs in `log-service` (Cited: [C30], [C34]).
  - `customer-service` holds the CIS customer master and profiles (Cited: [K9]).
- **Missing / unproven:**
  - Missing: Any existing store of end-customer M365 tech inventory in CIS (Cited: [K9]).
  - Missing: Row-level per-tenant isolation in CRUD Service; `queryForm` accepts filters on any column, so cross-tenant isolation must be enforced via BACK-END service keys and Assembler filter injection (Cited: [C30]; Local doc: `redteam/capability/_evidence/common.md#Problems` P-14, P-20).
  - Missing: End-customer master key and cross-service identity binding for micro-SMB customers (Local doc: `redteam/capability/_evidence/common.md#Problems` P-03; `redteam/capability/_evidence/g2.md#5. 011 dispositions per component`).
- **End-user-direct covered:** No (`customer-service` is reseller-oriented; no end-customer master key P-03 or per-end-customer tenant boundary P-14 exists in CIS CRUD tooling).
- **Status verdict:** Change to Needs extension (HTML marks this Exists by reducing the shared capability to generic CRUD tooling, but the HTML itself requires end-customer master records and 011 allocates 20–30h of shared A1/A4 work for scoped storage, cross-service customer identity, and retention interfaces—exceeding the 16h config-only threshold for Exists).
- **% present:** 60%
- **Extension:** S · 20–30h · builder both (Architecture + Data Platform / CIS customer master: 20–30h for A1/A4 scoped storage, end-customer master identity contract, and retention/erasure interface; excludes MyCTO pod's 28–42h schema, upsert/merge, and Ops screen).
- **Foundry delta:** Foundry Ontology object types (`Customer`, `Tenant`, `User`, `Licence`, `Subscription`) provide the store, but fail-closed query enforcement (`PLAT-02`) and end-customer key resolution (`P-03`) are still required.
- **Consistency:** HTML Exists / 011 New MyCTO + Extend shared (20–30h A1/A4) / CBA New (N-06, Feasible: Partial) / A-item none in HTML (A1/A4 in 011) -> flag: HTML claims Exists with no A-item, disagreeing with CBA (New, Partial feasibility) and 011 (Extend shared + 20–30h A1/A4).
- **Confidence:** H

### G2-03 Long-context memory
- **Claimed:** shared capability "Conversation memory runtime" · status Needs extension · A-item none (011 maps to A4/A5)
- **Required capability:**
  - Persist live multi-turn conversation state for Sam and Maria sessions, plus cross-session decision/conversation memory and consented transcript history if included (`diagrams/P1v2_mvp_architecture_spec.md#Cards`, `redteam/capability/_evidence/g2.md#Long-context memory`).
  - Enforce end-customer (`tenantRef`) isolation, consent/purpose checks, retention limits, and verifiable erasure of SMB staff personal data on request across live and derived stores (`redteam/capability/_evidence/common.md#Problems` P-12, P-14, P-16; `redteam/capability/_evidence/g2.md#4. 011 platform gaps`).
- **Named CIS component(s):** Redis live memory / Ontology + Actions -> Fit: Partial (Redis covers transient 12h live conversation memory only; long-context cross-session memory in CBA relies on CIS Knowledge Service `mycto_memory`, which is blocked for PII by missing deletion and unverified PROD routing).
- **Exists:**
  - Redis live conversation memory pattern (12h default TTL) used in the Flagship Agent (Cited: [C3]).
  - Precedent for persisting chat memory in Knowledge Service (`sales_ai_assistant_chat_memory`, `sales-ai-service` `AgentProxyChatMemory#save2KnowledgeService`) and vectorizing uploaded files via `file-service` (Cited: [C27], [C35], [K8], [K11]).
  - AgentForge thread-local memory ("Facts in current thread only") (Cited: [C36]).
- **Missing / unproven:**
  - Missing: Any delete or purge API in Knowledge Service; only save, retrieval, vectorize, and index are documented, blocking PROD storage of personal data and erasure compliance (Cited: [C27], [K12]; Local doc: `redteam/capability/_evidence/common.md#Problems` P-16).
  - Unproven: PROD retrieval path for Knowledge Base Node, which currently queries UAT knowledge data (Cited: [C29]; Local doc: `redteam/capability/_evidence/common.md#Problems` P-15).
  - Missing: Native per-customer isolation in Knowledge Service (indexes are scoped by `knowledgeId` and company name, with caller-supplied filters) (Cited: [C27]; Local doc: P-14).
  - Missing: Retention policy, embedding model selection, and consent-revocation propagation to stored transcripts/vectors (Local doc: P-12, P-18, `redteam/001-synthesis-arch.md` ARCH-35).
- **End-user-direct covered:** No (SMB staff personal data and transcripts cannot be erased on request or isolated natively in Knowledge Service).
- **Status verdict:** Confirmed Needs extension (Transient Redis memory exists, so it is not a blank-slate build, but long-context memory requires Knowledge Platform to add delete/purge, prove PROD routing, and enforce tenant-isolated personal-data lifecycle; 011 rightly recommends deferring personal vector memory for the pilot).
- **% present:** 30%
- **Extension:** M · 40–80h · builder both (Knowledge Service / Data Platform + Architecture: 30–48h per 011 for isolated storage/retrieval, runtime memory policy, and PROD route proof, plus 10–32h for Knowledge Service delete/purge API if personal memory is enabled; excludes MyCTO pod's 10–16h for summaries/integration).
- **Foundry delta:** Foundry uses Ontology + Actions for structured case/decision memory and restricted media storage for transcripts rather than Knowledge Service, but per-customer erasure across dataset history, derived data, Ontology edits, action logs, and media is also unproven (`redteam/002-synthesis-platform.md` PLAT-05).
- **Consistency:** HTML Needs extension / 011 Defer (personal vector memory; 30–48h A4/A5 Architecture if included) / CBA Extend (40–64h, Feasible: Yes) / A-item none in HTML (A4/A5 in 011) -> flag: HTML drops A4/A5 linkage, 011 recommends Defer for pilot, and CBA marks it Feasible: Yes despite P-16 blocking PROD PII.
- **Confidence:** H

### G2-04 Retrieval index
- **Claimed:** shared capability "Knowledge search" · status Needs extension · A-item none (011 maps to A4/A9)
- **Required capability:**
  - Provide hybrid/vector search over a shared, non-tenant corpus (bundle guides, licence rules, policy, FAQs) to ground Advisor & Configure and MyCTO Agent answers for Sam and Maria (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `redteam/capability/_evidence/g2.md#Retrieval index`).
  - Guarantee PROD-environment retrieval (not UAT), clear corpus onboarding/entitlement, and strict exclusion of tenant PII (`redteam/capability/_evidence/common.md#Problems` P-15; `redteam/capability/_evidence/g2.md#4. 011 platform gaps`).
- **Named CIS component(s):** Knowledge Service (Elasticsearch) / Ontology queries -> Fit: Right (Knowledge Service Elasticsearch kNN + reciprocal rank fusion + Workflow Knowledge Base Node directly fits shared non-tenant RAG search per D-12).
- **Exists:**
  - Knowledge Services API (save, advanced retrieval, vectorize, index) with 10 registered `knowledgeId`s, some in PROD (Cited: [C27]).
  - Workflow Knowledge Base Node (Top K <= 10, score threshold), RAG Service listed as PROD on Knowledge Platform, and AI Knowledge Base Management as a PROD Dev Studio component (Cited: [C29], [C34], [C37]).
- **Missing / unproven:**
  - Unproven: PROD retrieval path from the Workflow Knowledge Base Node; documentation states it "currently queries UAT knowledge data" through AI Gateway (Cited: [C29]; Local doc: `redteam/capability/_evidence/common.md#Problems` P-15).
  - Unproven: Embedding model choice (`text-embedding-ada-002` vs `gemini-embedding-001`) and US-namespace `knowledgeId` entitlement/isolation (Cited: [C27]; Local doc: P-18, `redteam/capability/_evidence/g2.md#5. 011 dispositions per component`).
- **End-user-direct covered:** N/A (By D-12, the MVP retrieval index stores shared non-tenant catalog/policy content only; no end-customer data is indexed).
- **Status verdict:** Confirmed Needs extension (Proof needed: the RAG service exists, but PROD Knowledge Base Node routing is unproven per [C29]/P-15, which meets the brief's rule that unproven-but-plausible coverage needing a proof counts as Needs extension).
- **% present:** 80%
- **Extension:** S · 8–16h · builder Knowledge Platform / AI Gateway (Prove or enable PROD Knowledge Base Node routing, environment isolation, and `knowledgeId` onboarding per 011 A4/A9; excludes MyCTO pod's 8–16h corpus curation and evals).
- **Foundry delta:** Foundry uses scoped Ontology queries (OSv2) rather than CIS Knowledge Service, avoiding the UAT-only KB Node gap, though production corpus ingestion/freshness remains open (`diagrams/P6v2_foundry_architecture_spec.md` OPEN 6).
- **Consistency:** HTML Needs extension / 011 Configure (once PROD routing is proven; 8–16h A4/A9) / CBA Reuse (16–32h) / A-item none in HTML (A4/A9 in 011) -> flag: CBA calls it Reuse, 011 calls it Configure (conditional on PROD proof), and HTML calls it Needs extension with no A-item.
- **Confidence:** H

### G2-05 Order & case status
- **Claimed:** shared capability "Case and state service pattern" · status Exists · A-item none (011 maps Q2C record to A2/A6/A8)
- **Required capability:**
  - Persist MyCTO case state across long waits (approval, fulfilment, settlement—not parked in Human Tasks per D-04), offer-bound approval/gate records, write-intent/correlation records, and a Q2C lifecycle projection (`eligibility -> offer -> order -> shipment -> settlement`) referencing authoritative CIS records (`diagrams/P1v2_mvp_architecture_spec.md#Cards`, `diagrams/P7v2_cis_architecture_spec.md#Cards`, `redteam/001-synthesis-arch.md` ARCH-17).
  - Expose end-customer-direct status views without leaking internal CIS references or other customers' cases, with Orchestrator as sole writer and explicit conflict/reconciliation rules against inbound feeds (`redteam/001-synthesis-arch.md` ARCH-15).
- **Named CIS component(s):** New MyCTO case service / Ontology + Actions -> Fit: Partial (Authoritative CIS domain services—`order-service`, `invoice-service`, `payment-service`, `tracking-service`—exist as systems of record, but no CIS case-state or Q2C-timeline service exists; `N-01 mycto-case-service` is a net-new build).
- **Exists:**
  - Authoritative CIS commerce read services: `order-service` (current/history/archive), `invoice-service`, `payment-service` (paged remittance query), and `tracking-service` (Cited: [K3], [K4], [K5], [K6], [K10]).
  - Documented CIS MySQL outbox and idempotent consumer pattern for workflow/event state (Local doc: `mycto/011-mycto-cis-build-validation-and-ownership.md` line 33).
- **Missing / unproven:**
  - Missing: Any CIS case-management or Q2C-timeline API; KB gap checks explicitly found none (Cited: [K7], [K10]).
  - Missing: Standardized write-intent, correlation, and approval-decision record schema across long-running AI workflows (Local doc: `redteam/001-synthesis-arch.md` ARCH-17; `redteam/capability/_evidence/g2.md#6. 011 ownership allocation`).
  - Missing: Reconciler and conflict rule separating inbound commerce projections from Orchestrator-owned workflow state on P1v2/P6v2 (Local doc: `redteam/001-synthesis-arch.md` ARCH-15).
  - Unproven: End-customer-safe status projection and filtering (stripping internal CIS refs and enforcing `tenantRef` isolation, P-14).
- **End-user-direct covered:** No (CIS order/invoice/tracking APIs are reseller-scoped; there is no existing end-customer case/status service).
- **Status verdict:** Change to Venture-only (There is no real shared "case and state service" underneath in CIS—HTML uses a generic pattern label to mark a net-new MyCTO service `N-01` as Exists. Per 011, `N-01 case and Q2C` is "Pod-owned new", with only 14–22h of Architecture guidance for A2/A6/A8 lineage/evidence conventions).
- **% present:** 20%
- **Extension:** S · 14–22h · builder Architecture + Workflow/Event Platform (A2/A6/A8 reusable lineage, outbox, and lifecycle evidence conventions per 011; the actual `N-01` case service 40–64h in AI Core + `q2c` sub-resource 18–26h in Context Engine are MyCTO venture builds).
- **Foundry delta:** Foundry models Quote, Order, Shipment, Invoice, Payment, Approval, Exception, and write-intent/correlation directly as Ontology object types + Actions, reducing custom REST boilerplate compared to building `N-01` in CIS, though the schema, reconciliation rules (`ARCH-15`), and tenant isolation (`PLAT-02`) are still MyCTO builds.
- **Consistency:** HTML Exists / 011 New MyCTO ("Pod-owned new", 14–22h A2/A6/A8 Architecture + 18–26h MyCTO for Q2C) / CBA Extend (on N-01, which is New in AI Core; 32–48h) / A-item none in HTML (A2/A6/A8 in 011) -> flag: HTML claims Exists for a service that does not exist in CIS, contradicting CBA (New N-01 + Extend q2c) and 011 (Pod-owned new).
- **Confidence:** H

### G2-06 M365 connector
- **Claimed:** shared capability "Stellr and Graph access; connector contracts (A6)" · status Needs extension · A-item A6
- **Required capability:**
  - Read customer M365 tenant inventory (users, assigned licences, groups, subscriptions, tenant ID, per-user activity for Sam's unused seats, and later Intune devices for Maria) and apply approved changes (create user, assign licence, change seats/renewals) with read-back verification (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `diagrams/C_data_mapping_spec.md#Entities`).
  - Establish and manage direct GDAP consent and CSP relationships with each micro-SMB end customer using a least-privilege role template (no Global Admin), acceptance flow, expiry monitoring, and offboarding termination (`redteam/capability/_evidence/common.md#Decisions` D-19, D-37; `redteam/capability/_evidence/common.md#Problems` P-24, P-47).
- **Named CIS component(s):** New MyCTO connector over Stellr / Action webhook + Data Connection -> Fit: Partial (Stellr via `digital-bridge-service` covers users, licences, groups, subscriptions, and GDAP, and `MicrosoftApiProxy` covers ~290 Partner Center/Graph routes, but neither has Intune device or per-user sign-in activity endpoints, and Stellr is reseller-scoped `{resellerNo}`).
- **Exists:**
  - Digital Bridge `dbg_connectors` tools backed by `stellr-reseller-api` for Microsoft users, licences, groups, GDAP create/list/terminate, subscriptions (`changeSeats`, `changePlan`, `suspend`, `activate`), operation status, and customer profile (Cited: [C44], [X1]).
  - `MicrosoftApiProxy` (`microsoft_pac_proxy_api`, ~290 DONE routes) covering Partner Center customers, subscriptions, `grantCustomerAppConsent`, Graph users/groups/roles/secure score, and partner-level M365 usage (`M365_getUsageCurrent`), plus `outbound-api-proxy` Graph client-token pattern and Dev Studio Outbound API registration (Cited: [C38], [C39], [C43]).
- **Missing / unproven:**
  - Missing: Per-user M365 sign-in/activity route needed for Sam's unused-seat detection; `MicrosoftApiProxy` has only monthly tenant-aggregate usage and Stellr shows assigned licences only (Cited: [C39], [C44]; Local doc: `redteam/capability/_evidence/common.md#Problems` P-26).
  - Missing: Any CIS API for Intune managed devices or Autopilot zero-touch enrolment; Autopilot exists only as a manual DACH C&I service SKU (Cited: [K14], [C41], [C39]; Local doc: P-23, P-27, `redteam/002-synthesis-platform.md` PLAT-20).
  - Missing: Direct micro-SMB commercial account and CSP relationship model; Stellr paths require `{resellerNo}` injected from a reseller token (Cited: [C44], [X1]; Local doc: P-21, P-47).
  - Unproven: Write reliability and idempotency; in the 2026-09-02 UAT retest, 5 Stellr-backed tools (including licence assign, GDAP create/terminate, renew subscription) had zero happy-path success before later retests (Cited: [C45]; Local doc: P-22, `redteam/002-synthesis-platform.md` PLAT-27).
  - Inconsistent: Renewal/seat-change write ownership conflicts across M365 connector vs Commerce adapter across P6v2, P7v2, and C (Local doc: `redteam/001-synthesis-arch.md` ARCH-03, `redteam/002-synthesis-platform.md` PLAT-26).
- **End-user-direct covered:** No (Stellr is reseller-scoped `{resellerNo}` with no decided direct-SMB account/CSP model P-21/P-47, and GDAP requires a customer Global Admin to accept TD SYNNEX as CSP P-24).
- **Status verdict:** Confirmed Needs extension (Core Stellr user/licence/GDAP/subscription endpoints exist, but CIS API Service Team and Stellr owners must add outbound Graph routes for per-user activity and later devices, prove write reliability/read-back, and establish direct-SMB account/GDAP contracts under A1/A4/A6).
- **% present:** 50%
- **Extension:** M · 64–104h · builder both (CIS API Service Team + Stellr / Digital Bridge + Architecture: 64–104h per 011 for A1/A4/A6 new outbound Graph routes, direct-SMB Stellr/GDAP access contract, and conformance/read-back proof; excludes MyCTO pod's 48–72h for N-07 field mapping, sync, and operation binding).
- **Foundry delta:** Foundry uses Data Connection (synced reads) + Action webhooks (writes) over the same Stellr/Graph APIs, so all upstream Stellr/Graph/GDAP/account gaps are identical; Foundry also needs an explicit write-intent + independent read-back pattern because Automate is at-least-once and Stellr has no inbound webhooks (`diagrams/P6v2_foundry_architecture_spec.md` OPEN 9/10, `redteam/002-synthesis-platform.md` PLAT-21/PLAT-27).
- **Consistency:** HTML Needs extension / 011 New MyCTO + Extend shared (64–104h A1/A4/A6, 48–72h MyCTO) / CBA Extend (112–176h, Feasible: Partial, + New API N-07) / A-item A6 -> consistent (all agree shared extension is required, though CBA bundles shared route work and MyCTO facade together, and P7v2 over-labels the card "Graph / Entra / Intune via Stellr" despite Intune being absent).
- **Confidence:** H

### G2-07 MyCTO MCP server
- **Claimed:** shared capability "MCP framework, gateway, tool policy (A5)" · status Needs extension · A-item A5
- **Required capability:**
  - Expose ~12 read-only tools (catalog, pricing, availability, SPA, existing quotes, order status, tracking, invoice, credit, eligibility stub) to MyCTO journey agents with per-agent Skills and allow-lists (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `redteam/capability/_evidence/g2.md#N-03 mycto_mcp_server build`).
  - Enforce per-call end-customer (`tenantRef`) scoping from verified caller/case context (never LLM-supplied parameter, never reseller-only token), per-agent MCP client IDs, and zero write tools (`redteam/capability/_evidence/common.md#Decisions` D-06, D-07, D-18; `redteam/002-synthesis-platform.md` PLAT-24).
- **Named CIS component(s):** MCP Framework + MCP Gateway (CIS only) -> Fit: Partial (CIS MCP Framework + MCP Gateway provide tool registration, gateway keys, and `parameterHandler`, but `parameterHandler` binds reseller `custNo` from a per-tenant token rather than per-end-customer per call, and per-agent client issuance is unproven).
- **Exists:**
  - CIS MCP Framework + MCP Gateway with tool registration in Dev Studio, `parameterHandler` (`custNo` injection from `UserInfo`), and per-tenant gateway keys (Cited: [C9]).
  - Digital Bridge 53 `dbg_connectors` MCP tools over the same backend APIs as precedent (Cited: [C44], [X1]).
- **Missing / unproven:**
  - Missing: Per-call end-customer binding; MCP `parameterHandler` injects reseller `custNo` from the caller token, whereas MyCTO callers are per-agent service clients and `customerNo` is a parameter, making P7v2's "customer bound from caller identity" claim false today (Cited: [C9], [C44]; Local doc: `redteam/capability/_evidence/common.md#Problems` P-03, P-21, `redteam/002-synthesis-platform.md` PLAT-24).
  - Unproven: Per-agent MCP client ID issuance (`mcp_df_mycto_*`); client IDs are currently issued per tenant, not per agent (Cited: [C1], [C9]; Local doc: P-04).
  - Architectural conflict: Direct agent calls to MCP contradict Context Engine's "Assembler is the sole reader" rule and route deterministic Transact through an LLM-oriented MCP path (Local doc: `redteam/001-synthesis-arch.md` ARCH-04; 011 recommends deferring N-03 in pilot when scoped slices and deterministic adapters cover reads).
- **End-user-direct covered:** No (MCP Gateway / Digital Bridge binds the reseller `custNo` from the token; per-call end-customer binding for micro-SMB does not exist).
- **Status verdict:** Confirmed Needs extension (MCP Framework and Gateway exist, but the MCP platform team must extend client issuance to per-agent IDs P-04 and support server-enforced per-call end-customer scoping rather than reseller-only `custNo` binding).
- **% present:** 50%
- **Extension:** S · 28–44h · builder MCP Gateway / AI Gateway team + Architecture (Per 011 A1/A5 allocation: per-agent service identity issuance, shared tool authorization, and per-call end-customer scoping defaults; excludes MyCTO pod's 12–20h for tool definitions if N-03 is not deferred).
- **Foundry delta:** Foundry has no MCP server; agents call Foundry Functions and Ontology queries directly inside the platform, avoiding MCP Gateway altogether (though fail-closed scope checks in Functions are still required, `PLAT-02`).
- **Consistency:** HTML Needs extension / 011 New MyCTO + Configure (if supported) + Defer (in pilot; 28–44h A1/A5 Architecture, 12–20h MyCTO) / CBA New (40–64h, Feasible: Yes) / A-item A5 -> flag: CBA calls it New and Feasible: Yes, 011 recommends Defer in pilot while still allocating 28–44h of A1/A5 work, and HTML calls it Needs extension.
- **Confidence:** H

### G2-08 Commerce adapter
- **Claimed:** shared capability "Commerce connector contracts, idempotency, reconciliation (A6)" · status Needs extension · A-item A6
- **Required capability:**
  - Provide a single orchestrator-only facade across hardware/bundle quote and order (`acpop-service` CPO `create/flow` + `poToSo`), cloud M365 subscriptions (`Stellr` create / `changeSeats` / renew), and order/status/invoice read-back (`Partner API` / CIS services) for Sam and Maria (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `redteam/capability/_evidence/common.md#Decisions` D-20).
  - Enforce server-side gate-token + `offerHash` re-verification, price/availability drift detection, end-to-end idempotency/dedupe across timeouts, independent read-back verification, and direct end-customer transacting under an approved commercial account model (`redteam/capability/_evidence/g2.md#TD SYNNEX commerce adapter [OPEN]`, `redteam/002-synthesis-platform.md` PLAT-27).
- **Named CIS component(s):** New MyCTO adapter over acpop / Stellr / Partner API -> Fit: Partial (`acpop-service`, `Stellr`, and `Partner API` are the real TD SYNNEX commerce backends, but they are separate reseller-scoped rails with no unified connector contract, inconsistent idempotency, and unresolved direct-SMB account support).
- **Exists:**
  - `acpop-service` `POST /api/cpo/create/flow` (idempotent quote create under `CREATE_PO` lock with `idempotentId`, optional `autoConvert`) and `POST /api/cpo/{cpoId}/poToSo` (Cited: [K13]).
  - Digital Bridge / Partner API / Stellr endpoints for product search, pricing, availability, SPA, quote detail/summary, `SubmitPO`, `GetOrderStatus`, `GetPOList` (14-day window), invoices, credit, `create_customer`, and `create_cloud_subscription` (Cited: [C44], [X1]).
  - Precedents: Connector Bridge quote/PO sync and LEAP Salesforce-to-CIS/WebQuote quote API (Cited: [C46], [C52]).
- **Missing / unproven:**
  - Missing: Commercial account model for direct micro-SMB purchasing; Digital Bridge, Stellr (`{resellerNo}`), and Partner API are reseller-scoped, and Ion APIs "may not tell reseller orders apart from end-customer orders yet" (Cited: [C44], [C50], [X1]; Local doc: `redteam/capability/_evidence/common.md#Problems` P-21, P-03).
  - Unproven: End-to-end idempotency and dedupe on order submit and Stellr subscription writes; Stellr lacks a documented idempotency key and had UAT failures, MCP `update_quote` failed to persist (`BUG-QT-02`), and `poToSo` timeout replay is unproven (Cited: [C45]; Local doc: P-22, P-28, `redteam/002-synthesis-platform.md` PLAT-27).
  - Missing: Shared connector contract for error classification, async reconciliation, price-drift re-verification, payment capture (`P-43`), and separation of shared catalog vs account-specific buy prices (`redteam/001-synthesis-arch.md` ARCH-31).
  - Inconsistent: Renewal/seat-change write ownership conflicts across M365 connector vs Commerce adapter across P6v2, P7v2, and C (Local doc: `redteam/001-synthesis-arch.md` ARCH-03, `redteam/002-synthesis-platform.md` PLAT-26).
- **End-user-direct covered:** No (All three underlying rails—`acpop`, `Stellr`, `Partner API`—are reseller-scoped; transacting for an end customer under a house account vs direct-commerce account is unresolved P-21).
- **Status verdict:** Confirmed Needs extension (Core commerce backends exist, but Commerce, Stellr, and CIS API owners must contract the direct-SMB account rail, idempotency/retry semantics, and read-back verification under A6).
- **% present:** 50%
- **Extension:** M · 52–86h · builder both (Commerce / Stellr / CIS API owners + Architecture: 52–86h per 011 for A2/A3/A6 owned transaction contracts, direct-SMB account enablement proof, retry/idempotency, and read-back semantics; excludes MyCTO pod's 44–70h for N-08 rail mapping and journey integration, and excludes payment capture).
- **Foundry delta:** Foundry uses Data Connection (reads) + Action webhooks (writes) over the same `acpop` / `Stellr` / `Partner API` endpoints, so all commercial-account, idempotency, and read-back gaps are identical, plus Foundry requires durable write-intent + reconciler handling for Automate's at-least-once delivery (`diagrams/P6v2_foundry_architecture_spec.md` OPEN 10, `redteam/002-synthesis-platform.md` PLAT-27).
- **Consistency:** HTML Needs extension / 011 New MyCTO + Extend shared (52–86h A2/A3/A6, 44–70h MyCTO) / CBA Extend (96–156h, Feasible: Partial, + New API N-08) / A-item A6 -> consistent (all agree shared extension is required; CBA bundles shared rail/contract proof with MyCTO adapter build).
- **Confidence:** H

### G2-09 Manual fulfilment fallback
- **Claimed:** shared capability "Human task queue" · status Exists · A-item none (011 maps to A2/A8)
- **Required capability:**
  - Route commerce order failures, M365/Stellr provisioning failures, and manual device enrolment (Autopilot/C&I) to an internal human work queue worked via the Ops Console (`diagrams/P1v2_mvp_architecture_spec.md#Cards`, `diagrams/P7v2_cis_architecture_spec.md#Cards`, `redteam/001-synthesis-arch.md` ARCH-05).
  - Restrict operator access strictly to the queued case slice, require an authoritative downstream reference plus read-back verification before Orchestrator resume (no close on operator assertion alone, no new spend without a new gate), and enforce SLAs (`redteam/capability/_evidence/g2.md#Supervised manual fulfilment fallback`, `redteam/002-synthesis-platform.md` PLAT-40).
- **Named CIS component(s):** Human Task to AMIS queue / Workshop + Actions -> Fit: Right (Human Task node, `human-task-service`, `bpm-service`, and configurable AMIS queues are the exact CIS internal human-work-queue tools, and D-21 confirms real human exception work fits Human Task governance).
- **Exists:**
  - Dev Studio Human Task node, `human-task-service` create, and `bpm-service` complete (Cited: [C13], [C14], [C15]).
  - AMIS page creation and configurable AMIS queue columns in Dev Studio (Cited: [C48], [C49]).
  - Operational precedent for manual C&I work orders with block-and-release (Cited: [C41]).
- **Missing / unproven:**
  - Missing: Operational owner, staffing, queue routing, and SLA (order desk, cloud ops, C&I) (Local doc: `redteam/capability/_evidence/common.md#Problems` P-29, `redteam/002-synthesis-platform.md` PLAT-40).
  - Unproven: Case-scoped operator access control in AMIS so staff cannot access records beyond the queued case (Local doc: `redteam/002-synthesis-platform.md` PLAT-40).
  - Missing: Shared takeover, evidence-before-completion, and authoritative reconciliation conventions (011 A2/A8), plus diagrammed routing for M365 provisioning failures and Ops disposition return path (`redteam/001-synthesis-arch.md` ARCH-05).
- **End-user-direct covered:** N/A (Internal TD SYNNEX ops/specialist exception queue; end customers do not use it directly).
- **Status verdict:** Change to Needs extension (Proof needed: while Human Task and AMIS queue mechanics exist, case-scoped operator restriction in AMIS is unproven per PLAT-40, and 011 allocates 22–36h of shared A2/A8 work for takeover and reconciliation conventions—above the 16h config-only threshold for Exists).
- **% present:** 70%
- **Extension:** S · 22–36h · builder both (Architecture + AMIS / Workflow Platform: 22–36h per 011 for A2/A8 shared task takeover, case-scoped operator access proof, and authoritative reconciliation conventions; excludes MyCTO pod's 18–28h for task templates/routing and Ops Console UI in R4).
- **Foundry delta:** Foundry uses Workshop apps + Actions for exception queues (documented, `A-02`), which is functionally comparable to Human Task + AMIS, though case-scoped staff access and authoritative read-back before close are equally unproven (`PLAT-40`).
- **Consistency:** HTML Exists / 011 Configure (queue mechanics) + New MyCTO (takeover/reconciliation) + 22–36h A2/A8 Architecture / CBA Extend (40–64h, Feasible: Yes) / A-item none in HTML (A2/A8 in 011) -> flag: HTML says Exists with no A-item, while CBA says Extend (40–64h) and 011 allocates 22–36h of shared A2/A8 Architecture work.
- **Confidence:** M

### G2-10 Events & data ingestion
- **Claimed:** shared capability "Event ingestion and polling" · status Exists · A-item none
- **Required capability:**
  - Ingest M365/Stellr seat-assignment and activity signals (Sam's unused-seat trigger), commerce order/shipment/invoice/settlement status feeds, and future hiring-intent signals, normalizing and correlating them to the right `tenantRef` and `caseId` (`diagrams/P1v2_mvp_architecture_spec.md#Cards`, `diagrams/P7v2_cis_architecture_spec.md#Cards`).
  - Handle polling-only upstream APIs (no Stellr or Partner API webhooks: 14-day `GetPOList` window, 1-month billing summary, 2-hour OAuth tokens, Graph 429 throttling) with ingress authentication, customer-key binding, deduplication, and ordering rules (`redteam/001-synthesis-arch.md` ARCH-29, `redteam/002-synthesis-platform.md` PLAT-21).
- **Named CIS component(s):** New handler on Dev Studio Events / external transforms -> Fit: Partial (Dev Studio Events + Schedule provide internal CIS event dispatch and scheduled jobs, but upstream sources are polling-only with no webhooks, and Dev Studio Events has no built-in external-feed normalization, windowing, or end-customer key correlation).
- **Exists:**
  - Dev Studio Events (event registration + consumer approval) and Dev Studio Schedule trigger workflows (Cited: [C16], [C17], `redteam/capability/_evidence/common.md#Decisions` D-03).
  - `N-02` event contracts (`mycto.intent.submitted`, `mycto.gate.decided`, `mycto.order.shipped`, `mycto.invoice.settled`, `mycto.exception.cleared`, `mycto.integration.failed`, `mycto.fulfilment.manualCompleted`) defined on Dev Studio Events (Local doc: `MyCTO CIS Build Assessment.html` lines 268, 843).
- **Missing / unproven:**
  - Missing: Standalone assessment card and estimate in CBA and 011; `Events & data ingestion` was added as a NEW card in P1v2/P6v2/P7v2, while its work remains fragmented across AI Core N-02, N-07 nightly sync (16–24h), N-08 status read-back/polling (16–24h), and Fulfilment Tracking (16–32h) (Local doc: `diagrams/P1v2_mvp_architecture_spec.md#Cards`, `MyCTO CIS Build Assessment.html`).
  - Missing: Upstream event/webhook sources; Stellr and Partner API are polling-only (`GetPOList` 14-day window, 2h OAuth tokens, monthly billing summary), drop-ship orders may lack delivery confirmation (P-45), and hiring intent has no event source (P-10, PLAT-19) (Cited: [X1], [C81]; Local doc: `redteam/002-synthesis-platform.md` PLAT-21).
  - Unproven / Missing: Ingress authentication, customer-key binding, replay/dedupe, and ordering rules on inbound feeds (Local doc: `redteam/001-synthesis-arch.md` ARCH-29, `diagrams/P7v2_cis_architecture_spec.md` OPEN 16).
- **End-user-direct covered:** Partial (Internal Dev Studio Events/Schedule are tenant-agnostic plumbing; correlating polled external feeds to the right micro-SMB `tenantRef` and `caseId` depends on unresolved P-03/P-21 and custom ingestion handlers).
- **Status verdict:** Change to Needs extension (Proof needed: internal Dev Studio Events and Schedule exist, but external event/polling feeds are unproven per P7v2 OPEN 16, ingress auth/dedupe/ordering standards are missing per ARCH-29, and 011 assigns Workflow/Event Platform to establish routing, delivery, and replay standards under A2).
- **% present:** 50%
- **Extension:** S · 20–36h · builder both (Workflow/Event Platform + Architecture: 20–36h for A2/A6 shared event-delivery/replay/dedupe standards, ingress authentication, and polling-window/token-refresh conformance; excludes MyCTO pod's event handlers/pollers currently split across N-02, N-07, and N-08).
- **Foundry delta:** Foundry uses Pipeline Builder + external transforms + Data Connection via a TD SYNNEX agent proxy to sync datasets into Ontology (OSv2), with Data Health monitoring feed lag; however, upstream polling limits (`PLAT-21`), lack of inbound webhooks (`PLAT-19`), and ingress correlation (`ARCH-29`) are identical, plus Foundry adds agent-proxy network setup (`diagrams/P6v2_foundry_architecture_spec.md` OPEN 11).
- **Consistency:** HTML Exists / 011 missing as a component (lists only `N-02 event family` as Pod-owned new domain events on shared runtime) / CBA missing as a card (work split across N-02, N-07, N-08, Fulfilment Tracking) / A-item none in HTML (A2/A6 in 011) -> flag: HTML claims Exists for a P1v2/P7v2 card that was never evaluated as a standalone component in CBA or 011.
- **Confidence:** M

### G2-11 Future connectors
- **Claimed:** shared capability "Connector framework" · status External / deferred · A-item none (011 maps interface boundary to A6)
- **Required capability:**
  - Out of MVP scope (Google Workspace, QuickBooks / Gusto, RMM, security tools); for MVP, define only the common adapter interface contract (operation contract, consent reference, idempotency, failure event) so future connectors plug in cleanly (`redteam/capability/_evidence/common.md#Decisions` D-22, `redteam/capability/_evidence/g2.md#Future connectors (Future)`).
  - Note commercial scope risk: Google Workspace leads the 1–10 seat micro-SMB band and Stellr already documents Google user/licence endpoints, while Maria's hiring-intent trigger lacks an HRIS route in MVP (`redteam/002-synthesis-platform.md` PLAT-18, PLAT-19).
- **Named CIS component(s):** Connector Bridge (future) -> Fit: Partial (Connector Bridge is a real CIS framework for PSA/CRM connectors—ConnectWise, Autotask, ServiceNow, HubSpot—with a 5-phase method naming QuickBooks, but no Gusto/RMM/security connectors exist, and Google Workspace user/licence management sits in Stellr rather than Connector Bridge).
- **Exists:**
  - Connector Bridge workflows for ConnectWise, Autotask, ServiceNow, and HubSpot, plus an AMIS connector console (Cited: [C46]).
  - Documented 5-phase connector integration method naming QuickBooks OAuth 2.0 (Cited: [C47]).
  - Stellr 2.8.1 lightweight user management documents Google customer users and licences for resale tenants (Cited: [X1]; Local doc: `redteam/002-synthesis-platform.md` PLAT-18).
- **Missing / unproven:**
  - Missing: Connectors for Gusto (HRIS), RMM, and security tools; none found in Atlassian or KB (Local doc: `redteam/capability/_evidence/g2.md#Future connectors (Future)`).
  - Missing: Google Workspace per-user activity/usage signals even where Stellr covers users/licences (Local doc: `redteam/002-synthesis-platform.md` PLAT-18).
  - Missing: Shared MyCTO adapter interface contract across N-07, N-08, and future connectors (Local doc: `redteam/capability/_evidence/g2.md#Future connectors (Future)`).
- **End-user-direct covered:** No (Connector Bridge targets reseller PSA/CRM tools; Stellr Google endpoints are reseller-scoped; direct-SMB OAuth consent per third-party SaaS tool is not built).
- **Status verdict:** Confirmed External / deferred (Explicitly deferred out of MVP by P1v2/P7v2, D-22, CBA, and 011; only a 3–6h shared A6 interface boundary is in MVP scope).
- **% present:** 30%
- **Extension:** S · 3–6h · builder Architecture (MVP interface boundary only under A6 per 011, plus 1–2h MyCTO backlog scope; each future connector post-MVP is ~40–80h).
- **Foundry delta:** Foundry marks Future connectors as "undetermined" (`diagrams/P6v2_foundry_architecture_spec.md`), lacking CIS's Connector Bridge PSA/QuickBooks precedent; otherwise identically deferred for MVP.
- **Consistency:** HTML External / deferred / 011 Defer (3–6h A6 Architecture + 1–2h MyCTO) / CBA Gap (deferred) (XS 4–8h, Feasible: No for MVP) / A-item none in HTML (A6 in 011) -> consistent (all agree deferred for MVP; minor omission of A6 in HTML).
- **Confidence:** H

## Section 2: A-item assessments

### A4 Scoped context and data lifecycle
- **Claimed:** shared capability "Scoped context and data lifecycle" (HTML A-table: MyCTO layer "Allowed fields per agent slice"; End-user-direct "Consent and deletion for SMB staff personal data"; Owners "Architecture + Data/Knowledge/File + Privacy/Security") · status New shared build (via G2-01; G2-02/03/04 not mapped to A4 in HTML) · A-item A4
- **Required capability:**
  - Provide a supported method for server-enforced access, field minimization, provenance, freshness, purpose checks, cache invalidation, and deletion/retention of originals and derived data across CRUD, file, cache, and knowledge stores (`redteam/capability/_evidence/g2.md#3. 011 definitions of the A-items`, `redteam/capability/_evidence/g2.md#4. 011 platform gaps`).
  - Establish separate storage rules by approved data class, proving signed-in and scheduled reads observe the same end-customer boundary, and proving revocation and deletion/authorized retention through every derived copy before personal data leaves the approved store (`redteam/capability/_evidence/g2.md#3. 011 definitions of the A-items`).
- **Named CIS component(s):** Dev Studio Aggregate Service + CRUD Service (MySQL) + Redis + Knowledge Service (Elasticsearch) + file-service -> Fit: Partial (Underlying storage and composition runtimes exist in CIS, but they have disparate controls, company-level rather than customer-level isolation, no Knowledge Service delete/purge API, and unverified PROD KB Node routing).
- **Exists:**
  - PROD underlying primitives: Aggregate Service ([C32]–[C34]), CRUD Service with automatic `Data_Change` audit ([C30]), Redis live memory ([C3]), `file-service` ([K11]), Knowledge Service save/retrieve/vectorize ([C27]), and NDP-8790 identity-forwarding precedent ([C31]) (Cited).
- **Missing / unproven:**
  - Missing: Reusable scoped-context/slice engine, field minimization, provenance, freshness, and shared `tenantGuard` enforcement (Cited: [K7]; Local doc: `redteam/capability/_evidence/common.md#Problems` P-14).
  - Missing: Knowledge Service delete/purge API across indexed vectors/documents (Cited: [C27], [K12]; Local doc: P-16, `redteam/002-synthesis-platform.md` PLAT-13).
  - Unproven: Knowledge Base Node PROD routing (Cited: [C29]; Local doc: P-15) and Aggregate script access to CIS Vault (Local doc: P-36).
  - Missing: Cross-store data-class storage policy, legal retention/erasure periods, and end-customer master key (Local doc: P-03, P-12, P-31, P-32).
- **End-user-direct covered:** No (CIS isolates stores by company/region namespace rather than end-customer `tenantRef`; SMB staff personal data cannot be erased from Knowledge Service).
- **Status verdict:** Confirmed New shared build (While individual stores exist, the cross-store scoped-context and personal-data lifecycle capability does not exist in CIS and must be built as a new shared Architecture/Platform capability).
- **% present:** 30%
- **Extension:** L · 106–166h · builder both (Architecture + Data/Knowledge/File Platform + Privacy/Security: sums 011's Architecture hours across G2-01 48–72h, G2-02 20–30h, G2-03 30–48h, G2-04 8–16h—or 76–118h if G2-03 personal memory is deferred per 011—plus Knowledge Service delete/purge API effort if personal memory is enabled).
- **Foundry delta:** Foundry Ontology + Actions + Data Health give stronger native lineage and structured storage, but object policies/markings do not propagate through Functions/Logic/OSDK (`PLAT-02`) and per-customer erasure across dataset history, derived data, Ontology edits, action logs, and uploaded media is equally unproven (`PLAT-05`).
- **Consistency:** HTML maps only G2-01 to A4 / 011 maps G2-01, G2-02, G2-03, G2-04 (and G2-06) to A4 / CBA treats them as separate regional cards without an A4 umbrella -> flag: HTML under-maps A4 to G2-01 alone, obscuring that G2-02 (marked Exists), G2-03, and G2-04 all depend on A4's data-lifecycle and isolation work.
- **Confidence:** H

### A6 Shared connector and transaction contracts
- **Claimed:** shared capability "Shared connector and transaction contracts" (HTML A-table: MyCTO layer "Case mapping, offer assembly"; End-user-direct "Ordering for an end customer under the chosen account"; Owners "Architecture + CIS API / Stellr / Commerce / Finance-AR") · status Needs extension (via G2-06 and G2-08) · A-item A6
- **Required capability:**
  - Standardize adapter behavior for actor/tenant scope, error classification, async operation status, idempotency, read-back reconciliation, quotas/rate limits, and conformance across TD SYNNEX downstream providers (`redteam/capability/_evidence/g2.md#3. 011 definitions of the A-items`, `redteam/capability/_evidence/g2.md#4. 011 platform gaps`).
  - Publish supported provider operations and UAT evidence (starting with Stellr and CIS commerce), prevent broad reseller credentials from becoming the application tenancy boundary, and keep credit/payment/cash-posting execution in their domain services (`redteam/capability/_evidence/g2.md#3. 011 definitions of the A-items`, `redteam/capability/_evidence/g2.md#4. 011 platform gaps`).
- **Named CIS component(s):** Stellr (`digital-bridge-service`) + `MicrosoftApiProxy` / `outbound-api-proxy` + `acpop-service` + Partner API + Connector Bridge -> Fit: Partial (Underlying reseller APIs exist, but there is no unified connector/transaction contract across them, no direct-SMB account model, incomplete Graph routes, and unproven end-to-end idempotency/reliability).
- **Exists:**
  - `acpop-service` idempotent quote create (`CREATE_PO` lock) and `poToSo` (Cited: [K13]).
  - Stellr / Digital Bridge 53 MCP tools and Partner API endpoints (Cited: [C44], [X1]).
  - `MicrosoftApiProxy` (~290 routes) and `outbound-api-proxy` Graph and alerting patterns (Cited: [C38], [C39], [C42], [C43]).
  - Connector Bridge precedent and 5-phase connector method (Cited: [C46], [C47]).
- **Missing / unproven:**
  - Missing: Direct micro-SMB commercial account and CSP model across Stellr, `acpop`, and Partner API (Cited: [C44], [C50], [X1]; Local doc: `redteam/capability/_evidence/common.md#Problems` P-21, P-47).
  - Missing: Outbound Graph routes for per-user M365 activity and Intune devices (Cited: [C39], [K14]; Local doc: P-23, P-26).
  - Unproven: Stellr write reliability and cross-rail idempotency/timeout recovery (Cited: [C45]; Local doc: P-22, P-28, `redteam/002-synthesis-platform.md` PLAT-27).
  - Missing: Upstream webhooks (polling-only, `PLAT-21`), payment capture/AR remittance-matching contracts (P-09, P-43), and consistent renewal-rail ownership (`ARCH-03`, `PLAT-26`).
- **End-user-direct covered:** No (All underlying provider rails are reseller-scoped; direct-SMB ordering, CSP/GDAP onboarding, and end-customer tenancy binding are unresolved).
- **Status verdict:** Confirmed Needs extension (Underlying provider APIs exist, so A6 is a shared standardization, route-extension, and commercial-enablement effort across CIS API, Stellr, Commerce, and Finance-AR owners—gated on commercial rail sign-off P-21).
- **% present:** 50%
- **Extension:** L · 147–240h · builder both (Architecture + CIS API / Stellr / Commerce / Finance-AR: sums 011's G2 Integration A6-linked Architecture hours—G2-06 64–104h, G2-08 52–86h, G2-11 3–6h, plus Integration regional allowance 28–44h; 011 also links A6 to G2-05 Q2C 14–22h and G1/G3 Eligibility/Billing/Commerce items outside G2 Integration).
- **Foundry delta:** Foundry calls the exact same TD SYNNEX downstream APIs via Data Connection + Action webhooks, so A6's commercial account, Graph route, idempotency, and read-back gaps are identical, plus Foundry adds durable write-intent handling for Automate's at-least-once delivery.
- **Consistency:** HTML maps only G2-06 and G2-08 to A6 / 011 maps G2-05, G2-06, G2-08, G2-11, Integration regional allowance, plus G1/G3 commerce/billing items to A6 / CBA has no A6 umbrella -> flag: HTML narrows A6 to G2-06 and G2-08, omitting G2-05, G2-11, and cross-group commerce/AR dependencies included in 011.
- **Confidence:** H

## Section 3: Summary table

| ID | Component | HTML status | Your status | Fit | % present | Size | Hours | Builder | EU-direct | Conf |
|---|---|---|---|---|---:|---|---|---|---|---|
| G2-01 | Context Assembler | New shared build | New shared build | Partial | 20% | M | 48–72h | Both (Arch + API/Data Platform) | No | H |
| G2-02 | Tenant profile & tech inventory | Exists | Needs extension | Partial | 60% | S | 20–30h | Both (Arch + Data Platform / Customer Master) | No | H |
| G2-03 | Long-context memory | Needs extension | Needs extension | Partial | 30% | M | 40–80h | Both (Knowledge/Data Platform + Arch) | No | H |
| G2-04 | Retrieval index | Needs extension | Needs extension | Right | 80% | S | 8–16h | Knowledge Platform / AI Gateway | N/A | H |
| G2-05 | Order & case status | Exists | Venture-only | Partial | 20% | S | 14–22h | Arch + Workflow/Event Platform | No | H |
| G2-06 | M365 connector | Needs extension | Needs extension | Partial | 50% | M | 64–104h | Both (CIS API + Stellr + Arch) | No | H |
| G2-07 | MyCTO MCP server | Needs extension | Needs extension | Partial | 50% | S | 28–44h | MCP/AI Gateway + Arch | No | H |
| G2-08 | Commerce adapter | Needs extension | Needs extension | Partial | 50% | M | 52–86h | Both (Commerce + Stellr + CIS API + Arch) | No | H |
| G2-09 | Manual fulfilment fallback | Exists | Needs extension | Right | 70% | S | 22–36h | Both (Arch + AMIS / Workflow Platform) | N/A | M |
| G2-10 | Events & data ingestion | Exists | Needs extension | Partial | 50% | S | 20–36h | Both (Workflow/Event Platform + Arch) | Partial | M |
| G2-11 | Future connectors | External / deferred | External / deferred | Partial | 30% | S | 3–6h | Arch | No | H |
| A4 | Scoped context and data lifecycle | New shared build | New shared build | Partial | 30% | L | 106–166h | Both (Arch + Data/Knowledge/File + Privacy/Sec) | No | H |
| A6 | Shared connector and transaction contracts | Needs extension | Needs extension | Partial | 50% | L | 147–240h | Both (Arch + CIS API/Stellr/Commerce/Finance-AR) | No | H |

## Section 4: Cross-cutting findings

### Wrong or misleading "shared capability" descriptions
- **G2-05 (`Order & case status`) invents a nonexistent shared capability:** HTML calls the shared capability "Case and state service pattern" and marks it `Exists`, while naming `New MyCTO case service`. KB checks (`[K7]`, `[K10]`) confirm no case or Q2C-timeline API exists in CIS, and 011 classifies `N-01` as "Pod-owned new".
- **G2-02 (`Tenant profile & tech inventory`) hides missing identity and isolation behind "CRUD tooling":** Generic MySQL/CRUD generation exists (`[C30]`), but CIS has no end-customer M365 inventory store (`[K9]`), no micro-SMB master key (`P-03`), and no row-level isolation on `queryForm` (`P-14`, `P-20`).
- **G2-07 (`MyCTO MCP server`) misstates caller-identity scoping:** P7v2 claims customer binding comes from caller identity, but CIS MCP `parameterHandler` binds the *reseller* `custNo` from a per-tenant token; per-call end-customer scoping and per-agent client IDs do not exist (`P-04`, `PLAT-24`).
- **G2-06 (`M365 connector`) overstates Intune and activity coverage:** P7v2 labels the connector "Graph / Entra / Intune via Stellr", yet Stellr has no Intune/device endpoints (`[K14]`, `PLAT-20`) and no per-user sign-in activity route for Sam's unused seats (`P-26`).
- **G2-10 (`Events & data ingestion`) implies event-driven feeds where none exist:** Stellr and Partner API are polling-only (`GetPOList` 14-day window, 2h OAuth tokens, monthly billing summary; `PLAT-21`), and hiring intent has no event source (`P-10`, `PLAT-19`).

### Components missing from the table (or missing from upstream assessments)
- **G2-10 (`Events & data ingestion`) has no CBA card or 011 component row:** Added as a `(NEW)` card in P1v2/P6v2/P7v2, its work is fragmented across AI Core N-02, N-07 sync, N-08 polling, and Fulfilment Tracking—yet HTML still stamps it `Exists`.
- **Unowned Context Engine reference tables:** `Approvers & approval limits` (S5b) and `Bundle templates & vendor allow-list` (S5a) are Context Engine entities with "No owner" in `diagrams/C_data_mapping_spec.md`, absent from G2's component table.
- **Consented transcript / file upload storage:** `file-service` (`[K11]`) on CIS and restricted media storage on Foundry sit underneath G2-03's transcript pipeline but have no G2 row, obscuring their erasure/retention gap (`PLAT-05`).
- **Shared `tenantGuard` helper:** Referenced in R2/R5 (`P-14`) as the cross-store customer-isolation primitive, but not listed as a standalone shared artifact in G2 (folded into G2-01/A4).

### Double counting
- **Event ingestion and polling:** G2-10 (`Events & data ingestion`) overlaps with work already estimated in AI Core (`N-02` event contracts), Integration (`N-07` nightly sync 16–24h, `N-08` status read-back 16–24h), and Fulfilment Tracking (16–32h).
- **Tenant isolation, GDAP, and read-back verification:** Priced across individual cards (G2-01, G2-02, G2-06, G2-07, G2-08) and again in the Context Engine (24–38h) and Integration (24–42h) security registers (also flagged in `mycto/011-mycto-cis-build-validation-and-ownership.md` line 264).
- **N-03 read-only MCP vs Context Assembler / adapters:** G2-07 (`40–64h` in CBA) duplicates read paths already handled by N-05 slices and N-07/N-08 deterministic adapters; 011 recommends deferring N-03 in the pilot.
- **Renewal / seat-reduction writes:** Double-homed between G2-06 (M365 connector) and G2-08 (Commerce adapter) across P6v2, P7v2, and C (`ARCH-03`, `PLAT-26`).

### Systematic over-statement of "Exists" and under-mapping of A-items
- **4 of 4 `Exists` claims in G2 fail the definition:** Every G2 component marked `Exists` in the HTML (G2-02, G2-05, G2-09, G2-10) conflates existing low-level CIS runtimes (MySQL CRUD, Human Task/AMIS, Dev Studio Events, order/invoice read APIs) with a ready-to-configure shared capability. All four require >16h of shared contract, isolation, or proof work—or are net-new MyCTO builds (G2-05).
- **Zero end-user-direct coverage across G2:** 0 of 11 components cover end-user-direct needs today (8 `No`, 1 `Partial`, 2 `N/A`). Every CIS store isolates by company/region (`P-14`), and every commerce/Stellr/MCP rail is reseller-scoped (`P-03`, `P-21`).
- **A-item mappings are systematically truncated in HTML:** HTML maps only 4 of 11 G2 components to A-items (G2-01 -> A4; G2-06, G2-08 -> A6; G2-07 -> A5), omitting 011's shared A-item dependencies on G2-02 (A1/A4), G2-03 (A4/A5), G2-04 (A4/A9), G2-05 (A2/A6/A8), G2-09 (A2/A8), G2-10 (A2/A6), and G2-11 (A6).

### Items that hold up
1. **G2-01 (`Context Assembler` -> `New shared build`, A4):** Correctly recognizes that no scoped-slice/provenance/freshness engine exists in CIS and that Aggregate Service is only the hosting runtime.
2. **G2-03 (`Long-context memory` -> `Needs extension`):** Accurately flags that SMB staff personal data cannot be deleted in Knowledge Service (`P-16`) and needs platform extension (or pilot deferral per 011).
3. **G2-04 (`Retrieval index` -> `Needs extension`, Fit: `Right`):** Limiting MVP RAG to a shared, non-tenant corpus (D-12) cleanly avoids cross-tenant PII leaks, and Knowledge Service Elasticsearch RAG is the right tool once PROD KB Node routing (`P-15`) is proven.
4. **G2-06 (`M365 connector`) and G2-08 (`Commerce adapter` -> `Needs extension`, A6):** Both accurately reflect that core Stellr, `acpop-service` (`create/flow` idempotent lock `[K13]`), and Partner API endpoints exist, while direct-SMB account enablement (`P-21`), missing Graph routes (`P-23`, `P-26`), and read-back verification (`P-22`, `PLAT-27`) require shared extension.
5. **G2-07 (`MyCTO MCP server` -> `Needs extension`, A5):** Correctly identifies that CIS MCP Framework/Gateway exist but need per-call end-customer binding and per-agent client IDs (`P-04`, `PLAT-24`), and restricting MCP to read-only (D-18) is sound.
6. **G2-11 (`Future connectors` -> `External / deferred`):** Correctly defers Google Workspace, QuickBooks/Gusto, RMM, and security tools out of MVP while preserving an adapter interface boundary (D-22).
