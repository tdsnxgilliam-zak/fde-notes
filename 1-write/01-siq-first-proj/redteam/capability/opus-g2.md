---
tags:
  - fde
  - mycto
  - redteam
model: opus
group: G2
updated: 2026-12-07
---
# Opus capability red team: G2

## Section 1: Component assessments

Abbreviations: pack = `cap\_evidence\g2.md`; common = `cap\_evidence\common.md`; 011 = `proj\mycto\011-mycto-cis-build-validation-and-ownership.md`; CBA = CIS Build Assessment card (quoted in pack#7); P7v2 = `repo\diagrams\P7v2_cis_architecture_spec.md`; P1v2 = `repo\diagrams\P1v2_mvp_architecture_spec.md`; cis00 = `repo\research\cis\00_source_TD_Synnex_Partner_API_and_MCP.md`. All [C##]/[K##] are "captured by an earlier run, not re-verified".

### G2-01 Context Assembler
- **Claimed:** shared capability "Scoped context: field allow-lists, provenance, freshness (A4)" · status New shared build · A-item A4
- **Required capability:**
  - Server-side composition of one per-agent, per-case slice from profile, case/Q2C, memory and retrieval stores, read-only, orchestrator-only caller (P7v2#Cards line 82; pack#7 N-05).
  - Tenant scope enforced at the micro-SMB end-customer level (tenantRef), never from the request body (pack#7 isolation design).
  - Field minimisation, provenance (sliceHash, sources[]) and freshness for the claims validator (common D-28).
  - Same boundary for signed-in and scheduled reads (011 A4 "first proof").
- **Named CIS component(s):** new MyCTO assembler on Aggregate Service → Fit: Partial (Aggregate Service is the right host; the allow-list/provenance logic and end-customer scoping are MyCTO builds, not something the platform has)
- **Exists:**
  - Aggregate Service as a PROD Dev Studio component with engine and Internal/External access-scope controls (Cited: [C32][C33][C34])
  - Identity-aware customer-data-access AGGREGATE rule in AI Gateway, scoped to reseller customer, precedent only (Cited: [C31] NDP-8790)
  - Workflows already pass context to agent nodes as variables (Cited: [C3])
- **Missing / unproven:**
  - Missing: any context-assembly or slice API (Cited: [K7])
  - Missing: native per-end-customer isolation; CIS isolates by company/region namespace (Cited: [C27][C28]; common P-14)
  - Unproven: whether Aggregate scripts can read Vault secrets directly; may force a small Java service (Local doc: common P-36)
  - Unproven: a second consumer for a "shared" slice pattern. 011 names none; it calls N-05 "Pod-owned new" (Local doc: 011#Disposition of the proposed interfaces)
- **End-user-direct covered:** No (the only precedent scopes to reseller custNo; tenantRef binding depends on P-03/P-30, both open)
- **Status verdict:** Change to Venture-only. The slices, allow-lists and freshness rules are MyCTO logic hosted on an existing service. The genuinely shared residue (a tenant-filter helper and slice-audit convention) is small and belongs to A4/A1, not to a "New shared build" of an assembler.
- **% present:** 30%
- **Extension:** S · 16-40h · builder Architecture (tenantGuard helper + slice-audit convention, reusable by Aggregate scripts); pod owns 64-112h of slice work. 011 gives Architecture 48-72h here, which overlaps the R5 tenantGuard and A1 hours.
- **Foundry delta:** Ontology object security and markings give row-level scoping natively (Model knowledge); slice logic is still venture work.
- **Consistency:** HTML New shared build / 011 New MyCTO / CBA Extend / A4 → flag: three different labels; HTML is the only one calling it shared
- **Confidence:** M

### G2-02 Tenant profile & tech inventory
- **Claimed:** shared capability "Profile store, CRUD tooling" · status Exists · A-item none
- **Required capability:**
  - Per-tenant profile plus M365 users, licences (and devices later), refreshed from Stellr/Graph (pack#7 card; P7v2 line 83).
  - A stable end-customer key that ties the profile to the CIS/Stellr customer record ("End-customer master records" in the HTML EU column; common P-03).
  - Row-level tenant enforcement and retention/soft-delete (pack#7 work items).
- **Named CIS component(s):** new MyCTO profile service (MySQL) → Fit: Partial (CRUD Service is the right tooling; the end-customer master it must hang off is not proven)
- **Exists:**
  - CRUD Service generating REST over MySQL/Sybase with automatic change log (Cited: [C30])
  - CRUD, MongoDB, ES Schema as PROD component types (Cited: [C34])
  - customer-service as CIS customer master (Cited: [K9])
  - Stellr/Digital Bridge create_customer / search_customers for end-customer records (Local doc: cis00 lines 247-262)
- **Missing / unproven:**
  - Missing: an end-customer M365 inventory store anywhere in CIS (Cited: [K9])
  - Unproven: how a direct micro-SMB gets a CIS customer number / tenant key (Local doc: common P-03, P-30)
  - Missing: row-level enforcement; queryForm accepts filters on any column (Cited: [C30]; common P-20)
  - Unproven: a regional MySQL schema grant for a new pod (Local doc: pack#7 effort assumption)
- **End-user-direct covered:** Partial (storage yes; the end-customer master identity is open)
- **Status verdict:** Change to Needs extension (proof needed). CRUD tooling exists, but the HTML's EU-direct claim ("End-customer master records") needs the customer-master owner to confirm or add a direct end-customer account type. That is a contract decision, not configuration.
- **% present:** 50%
- **Extension:** S · 20-40h · builder CIS customer master (customer-service) + Architecture (end-customer key mapping, schema grant); pod 28-42h schema and snapshots
- **Foundry delta:** Ontology objects + Actions replace CRUD; the customer-key problem is identical.
- **Consistency:** HTML Exists / 011 New MyCTO (Extend shared if identity missing) / CBA New / no A-item → flag: HTML "Exists" ignores 011's conditional Extend and the CBA "Partial" feasibility
- **Confidence:** M

### G2-03 Long-context memory
- **Claimed:** shared capability "Conversation memory runtime" · status Needs extension · A-item none (011 maps it to A4/A5)
- **Required capability:**
  - Live conversation memory within a session (P7v2 line 84 "Redis live memory").
  - Cross-session history of decisions and transcripts, with tenant filter, retention and erasure on request (HTML EU column; pack#7 card).
  - For MVP, 011 defers personal transcript/vector memory; structured case history lives in the case model (011#2 Context Engine).
- **Named CIS component(s):** Redis live memory → Fit: Partial (Redis covers the live tier only; the long-term tier is Knowledge Service, which lacks deletion)
- **Exists:**
  - Redis memory, 12h default (Cited: [C3])
  - AgentForge "facts in current thread only" memory (Cited: [C36])
  - Chat-memory index and persistence precedent in Knowledge Service (Cited: [C35][K8])
- **Missing / unproven:**
  - Missing: delete/purge API for Knowledge Service documents (Cited: [C27][K12]; common P-16)
  - Unproven: PROD Knowledge Base Node route ("currently queries UAT knowledge data") (Cited: [C29]; common P-15)
  - Missing: retention periods and legal basis (Local doc: common P-12, P-31, P-32)
- **End-user-direct covered:** No (SMB staff personal data cannot be deleted on request)
- **Status verdict:** Confirmed Needs extension for the long-term tier (Knowledge Service owner must add delete-by-filter and prove PROD routing). The live tier is Exists by configuration. For the MVP, 011's Defer is the better label; the HTML should say so.
- **% present:** 40%
- **Extension:** M · 40-80h · builder Knowledge Service team (delete-by-tenantRef/docId, PROD route proof) + Privacy (retention classes); pod 10-16h if included
- **Foundry delta:** No delete-API gap, but per-customer erasure across dataset history and derived data is unproven (PLAT-05).
- **Consistency:** HTML Needs extension / 011 Defer / CBA Extend / no A-item in HTML (011 says A4/A5) → flag: HTML does not show the 011 deferral or the A-item
- **Confidence:** H

### G2-04 Retrieval index
- **Claimed:** shared capability "Knowledge search" · status Needs extension · A-item none (011 maps it to A4/A9)
- **Required capability:**
  - Grounding corpus for the Advisor: bundle guides, licence rules, policy, FAQs (pack#7 card; common D-12).
  - Shared, non-tenant content only; tenant facts come via the Assembler (common D-12; HTML "must stay internal: tenant PII in a shared index").
  - A working PROD retrieval route (P7v2 OPEN 10).
- **Named CIS component(s):** Knowledge Service (Elasticsearch hybrid) + Knowledge Base Node → Fit: Right (for a non-personal corpus)
- **Exists:**
  - Knowledge Services API: save, advanced retrieval, vectorize, index; 10 knowledgeIds, some in PROD (Cited: [C27])
  - RAG Service and AI Knowledge Base Management as PROD (Cited: [C37][C34])
  - KB Node with Top K and score threshold (Cited: [C29])
- **Missing / unproven:**
  - Unproven: PROD route for the KB Node; the direct Knowledge Service API (called from the Assembler) may avoid this, but nobody has tested it for a new US knowledgeId (Cited: [C29]; Local doc: common P-15)
  - Unproven: embedding model choice for a new knowledgeId (Local doc: common P-18)
  - Missing: content rights for vendor material (Local doc: pack#7 dependencies)
- **End-user-direct covered:** N/A (shared corpus, no per-customer data by design)
- **Status verdict:** Confirmed Needs extension (proof needed). This is the closest G2 item to Exists: if the Knowledge team confirms a PROD knowledgeId onboarding path, it becomes Exists.
- **% present:** 70%
- **Extension:** S · 8-16h · builder Knowledge Platform (PROD knowledgeId onboarding and route proof); pod 16-32h corpus and evals
- **Foundry delta:** AIP semantic search over Ontology/media sets; no route gap, but any corpus copied from CIS needs the PLAT-05 sign-off.
- **Consistency:** HTML Needs extension / 011 Configure + New MyCTO / CBA Reuse / no A-item in HTML → flag: CBA "Reuse" and 011 "Configure" are both more optimistic than HTML; all three agree the PROD route is the open item
- **Confidence:** M

### G2-05 Order & case status
- **Claimed:** shared capability "Case and state service pattern" · status Exists · A-item none
- **Required capability:**
  - One MyCTO case record with stage references (quote, order, shipment, invoice, remittance), Orchestrator as sole writer (P7v2 line 86; common D-14).
  - Authoritative status reads from CIS order, tracking, invoice and payment services (pack#7 Q2C card).
  - Status for end customers directly (HTML EU column), including drop-ship and settlement.
- **Named CIS component(s):** new MyCTO case service → Fit: Partial (CIS systems of record are right for the reads; "case and state service pattern" is not a named CIS component)
- **Exists:**
  - order-service current/history/archive queries (Cited: [K10][K4]); invoice-service (Cited: [K6]); payment-service remittance query (Cited: [K5]); tracking-service (Cited: [K3])
  - Documented MySQL outbox setup and idempotent consumers; Agent Bridge outcome/outbox in UAT (Local doc: 011#3 AI Core row "Workflow orchestrator", no primary citation in the pack)
- **Missing / unproven:**
  - Missing: any Q2C timeline or case API (Cited: [K7][K10])
  - Missing: a settlement event; payment-service has only a paged remittance query (Cited: [K5]; common P-09)
  - Unproven: whether order status can be told apart for end-customer vs reseller orders (Cited: [C50]); drop-ship lines may lack delivery confirmation (Cited: [C81]; common P-45)
  - Unproven: GetPOList 14-day window and polling-only sources (Local doc: PLAT-21 in `proj\redteam\002-synthesis-platform.md`)
- **End-user-direct covered:** Partial (reads exist under a reseller/customer number; the end-customer account under which orders sit is open, P-21)
- **Status verdict:** Change to Venture-only. The case service (N-01 q2c) is a MyCTO build; 011 calls it "Pod-owned new". The "case and state service pattern" label describes no actual shared component. The reads it depends on exist.
- **% present:** 50%
- **Extension:** S · 8-22h · builder Architecture (lineage/evidence convention, shared with A2/A6/A8); pod 32-48h. Do not count the 14-22h Architecture hours again in A2.
- **Foundry delta:** Ontology object + Actions; same venture build, sources arrive by sync instead of live reads.
- **Consistency:** HTML Exists / 011 New MyCTO / CBA Extend (on N-01) / no A-item → flag: HTML "Exists" conflicts with both; CBA calls it "Q2C transaction record" and HTML calls it "Order & case status"
- **Confidence:** M

### G2-06 M365 connector
- **Claimed:** shared capability "Stellr and Graph access; connector contracts (A6)" · status Needs extension · A-item A6
- **Required capability:**
  - Sam: purchased vs assigned seats per SKU, then a seat change at renewal (P7v2 line 76 "acquired vs assigned seats (via Stellr)"; P7v2 line 92).
  - Maria: create user and assign licence after approval, with read-back (pack#7 work items).
  - GDAP consent request/status/terminate per SMB with a least-privilege role template (common D-37).
  - The SMB's CSP and GDAP relationship sits under an account that can sell direct (HTML EU column; common P-47).
- **Named CIS component(s):** new MyCTO connector over Stellr (digital-bridge-service) → Fit: Partial (Stellr covers users, licences, groups, seats and GDAP; it is a reseller API, and devices/activity are not covered)
- **Exists:**
  - list_cloud_microsoft_users (with assigned licences), create_cloud_microsoft_user, GDAP create/list/terminate, all requiring customerNo (Local doc: cis00 lines 325-360; Cited: [C44])
  - Stellr subscriptions: add seats, change plan, renewals, async operation status (Local doc: cis00 lines 498-505; Cited: [X1])
  - MicrosoftApiProxy Graph and Partner Center routes; outbound-api-proxy Graph pattern (Cited: [C39][C38])
- **Missing / unproven:**
  - Missing: Intune device and Autopilot APIs (Cited: [K14][C39]; common P-23)
  - Missing: per-user last-activity route (Cited: [C39]; common P-26). Not needed for the MVP Sam journey, which is unassigned seats (see Section 4).
  - Unproven: write reliability; 5 Stellr tools had zero UAT success on 2026-09-02 (Cited: [C45]; common P-22)
  - Unproven: Stellr scoping is resellerNo from the token plus customerNo; a direct-sale house account is not set up (Cited: [C44]; common P-21, P-47)
  - Unproven: whether a direct end customer's GDAP can be issued from TD SYNNEX's partner tenant under a house reseller (Model knowledge: GDAP is partner-tenant-to-customer-tenant; the partner of record must be the CSP reseller)
- **End-user-direct covered:** Partial (mechanics yes; the commercial/CSP relationship for a direct SMB is open)
- **Status verdict:** Confirmed Needs extension. Stellr/Digital Bridge owners must enable a direct-sale account path and prove write reliability; new Graph routes are a further extension only if devices or activity enter scope.
- **% present:** 60%
- **Extension:** M · 60-120h · builder Stellr/Digital Bridge (house account enablement, reliability fixes, read-back contract) + Architecture (A6 conformance, GDAP role template); +24-40h API Service Team if device/activity Graph routes are added. Pod 48-72h mapping and sync.
- **Foundry delta:** No Stellr-native path; Action webhooks + Data Connection to Stellr add egress setup and credential work; the account issue is the same.
- **Consistency:** HTML Needs extension / 011 New MyCTO + Extend shared for Graph routes / CBA Extend / A6 → consistent on status; flag: 011 also maps A1/A4, and HTML Runs-on says "Graph / Entra / Intune" while Intune has no route (PLAT-20)
- **Confidence:** M

### G2-07 MyCTO MCP server
- **Claimed:** shared capability "MCP framework, gateway, tool policy (A5)" · status Needs extension · A-item A5
- **Required capability:**
  - Read-only tools for journey agents: catalog, price, existing quotes, order status, inventory (P7v2 line 93; common D-18).
  - Customer bound per call from the caller identity, never from the LLM (P7v2 line 93).
  - One MCP client per agent (common D-06).
- **Named CIS component(s):** MCP Framework + MCP Gateway → Fit: Partial (framework and gateway are right; the binding they support is the reseller, not the end customer)
- **Exists:**
  - Tool registration, parameterHandler custNo injection from the token, per-client gateway keys (Cited: [C9])
  - Digital Bridge's 53 tools give tested endpoints to copy (Cited: [C44]; Local doc: cis00 tool tables)
- **Missing / unproven:**
  - Missing: per-call end-customer binding; parameterHandler injects the token's custNo, which for Digital Bridge is the reseller, and customerNo is a parameter (Cited: [C44]; Local doc: PLAT-24 in `proj\redteam\002-synthesis-platform.md`)
  - Unproven: per-agent client IDs (Local doc: common P-04)
  - Unproven: registering private APIs without backend code (Local doc: pack#7 N-03 effort assumption)
- **End-user-direct covered:** No for tenant-specific tools (quote, order, invoice, credit); Yes for global catalog reads under a house account
- **Status verdict:** Confirmed Needs extension (MCP Platform must carry a tenantRef/end-customer claim into parameterHandler). But 011 says Defer, and with D-18 most reads already go through slices and N-07/N-08. Keeping it only makes sense for open-ended catalog search by the Advisor.
- **% present:** 50%
- **Extension:** S · 24-48h · builder MCP Platform / AI Gateway team (end-customer claim, per-agent clients); pod 40-64h tools if kept
- **Foundry delta:** Not applicable (CIS only); Foundry uses AIP Logic tools over the Ontology, scoped by object security.
- **Consistency:** HTML Needs extension / 011 Defer / CBA New / A5 (A5 is a G1 item) → flag: 011 Defer is not shown in the HTML; CBA "New" vs HTML "Needs extension"
- **Confidence:** M

### G2-08 Commerce adapter
- **Claimed:** shared capability "Commerce connector contracts, idempotency, reconciliation (A6)" · status Needs extension · A-item A6
- **Required capability:**
  - Maria: priced hardware + cloud quote, submit the approved order once, read back order, shipment and invoice (P1v2 line 99; P7v2 line 94).
  - Sam: renewal seat change on Stellr with effective-date read-back (PLAT-26).
  - Transacting for a direct end customer under a chosen account, with tax and payment (HTML EU column; common P-21, P-43, D-39).
  - Idempotent submit and safe replay (common D-20; PLAT-27).
- **Named CIS component(s):** new MyCTO adapter over acpop / Stellr / Partner API → Fit: Partial (the rails are right for mechanics; all are reseller-account APIs)
- **Exists:**
  - acpop POST /api/cpo/create/flow, idempotent under a CREATE_PO lock, plus poToSo (Cited: [K13])
  - Stellr subscription changes and async operation status (Cited: [C44]; Local doc: cis00 lines 498-505)
  - Partner API SubmitPO, order status, invoices; OAuth 2h tokens (Cited: [X1]; Local doc: cis00)
  - tax-service on the quote (Cited: [K23][C79] via common D-39)
- **Missing / unproven:**
  - Missing: the commercial account a direct micro-SMB buys under; all rails are reseller-scoped (Cited: [C44][C50]; common P-21, P-47)
  - Missing: payment method and merchant of record (Local doc: common P-43)
  - Unproven: dedupe for order submit on the Partner/Stellr path; Stellr false-success in UAT (Cited: [C45]; Local doc: PLAT-27)
  - Unproven: quote writes on the MCP path (update_quote echoed input) (Cited: [C45]; common P-28), avoided by using create/flow
  - Unproven: one owner per renewal operation across diagrams (Local doc: PLAT-26)
- **End-user-direct covered:** No (the account model is undecided; nothing is proven for a direct buyer)
- **Status verdict:** Confirmed Needs extension, with a caveat: if the venture picks a direct-commerce account model instead of a house reseller account, the shared side becomes New shared build (account type across CPO, Stellr, credit, tax and AR).
- **% present:** 50%
- **Extension:** L · 120-240h · builder Commerce/CPO + Stellr + Finance-AR (house account enablement, operation contracts, read-back, dedupe proof) + Architecture (A6); pod 44-70h. 011's 52-86h Architecture covers contracts but not account enablement.
- **Foundry delta:** Calls the same rails through Action webhooks; Automate is at-least-once (A-01), so dedupe proof matters more.
- **Consistency:** HTML Needs extension / 011 New MyCTO + Extend shared conditional / CBA Extend / A6 → consistent; flag: CBA OPEN tag "resolved for mechanics only" is not visible in the HTML status
- **Confidence:** M

### G2-09 Manual fulfilment fallback
- **Claimed:** shared capability "Human task queue" · status Exists · A-item none
- **Required capability:**
  - On adapter failure or mismatch, a task with the case context goes to a staffed queue; the operator completes it with a downstream reference; the Orchestrator reconciles (P7v2 line 95; common D-21).
  - Operator sees only the queued case (HTML "must stay internal").
  - A named owner and SLA (P7v2 OPEN 15).
- **Named CIS component(s):** Human Task → AMIS queue → Fit: Right (for mechanics)
- **Exists:**
  - Human Task node and governance; human-task-service create, bpm-service complete (Cited: [C13][C14][C15])
  - AMIS page creation and configurable queue columns (Cited: [C48][C49])
  - Manual provisioning precedent for device enrolment (DACH, C&I) (Cited: [C41])
- **Missing / unproven:**
  - Missing: staffing, owner and SLA (Local doc: common P-29; PLAT-40)
  - Unproven: operator access scoped to one case and permission to act in Stellr/CPO under the MyCTO account (Local doc: PLAT-40; P7v2 OPEN 1)
- **End-user-direct covered:** N/A (internal staff tool)
- **Status verdict:** Confirmed Exists for the queue capability. The real gap is an operations owner, which is not a platform build.
- **% present:** 70%
- **Extension:** None · 0-16h · builder Ops (queue and routing configuration); pod 18-28h templates and reconciliation
- **Foundry delta:** Workshop + Actions; staff access is equally unproven.
- **Consistency:** HTML Exists / 011 Configure + New MyCTO / CBA Extend / no A-item (011 maps A2/A8) → flag: CBA says Extend, HTML and 011 say Exists/Configure
- **Confidence:** H

### G2-10 Events & data ingestion
- **Claimed:** shared capability "Event ingestion and polling" · status Exists · A-item none
- **Required capability:**
  - Status and signal feeds into the Orchestrator: Stellr seat assignments, order and shipment status, settlement (P7v2 line 96, routes 17-19; P1v2 line 100 "M365 / Intune signals and commerce status feeds").
  - Normalisation, dedupe and replay into case transitions (011 A2).
  - Freshness per feed, because sources are polling-only (PLAT-21).
- **Named CIS component(s):** new handler on Dev Studio Events / Schedule → Fit: Partial (the event runtime and scheduler are right; no source pushes events and the polling handlers are MyCTO code)
- **Exists:**
  - Dev Studio Events trigger workflows; event registration; Schedule (Cited: [C16][C17]; common D-03)
  - Documented MySQL outbox and idempotent consumer pattern (Local doc: 011#3 "Workflow orchestrator")
- **Missing / unproven:**
  - Missing: webhooks from Stellr or the Partner API; GetPOList has a 14-day window; tokens last 2h (Local doc: PLAT-21; cis00)
  - Missing: a settlement event; remittance is a paged query only (Cited: [K5]; common P-09)
  - Missing: Intune signals (Cited: [K14]; common P-23)
  - Missing: any CBA card or 011 hours row for this component (Local doc: pack#7 has no card; 011 lists only "N-02 event family")
- **End-user-direct covered:** N/A (internal plumbing; correct per-tenant routing is a pod rule)
- **Status verdict:** Confirmed Exists for the event runtime. The label "Event ingestion and polling" overstates it: polling and normalisation are MyCTO work, and some feeds don't exist at the source.
- **% present:** 50%
- **Extension:** None · 0-16h · builder Workflow/Event platform (registration and replay standard, counted in A2); pod builds pollers (unestimated, see Section 4)
- **Foundry delta:** Polling via external transforms or Data Connection syncs; no proven inbound webhook (PLAT-19).
- **Consistency:** HTML Exists / 011 none (N-02 "Pod-owned new on shared runtime") / CBA none / no A-item → flag: component has no estimate in either source
- **Confidence:** M

### G2-11 Future connectors
- **Claimed:** shared capability "Connector framework" · status External / deferred · A-item none (011 maps A6)
- **Required capability:**
  - Later: Google Workspace, QuickBooks / Gusto, RMM, security tools (P1v2 line 102).
  - Now: only the adapter interface that N-07/N-08 follow (common D-22).
- **Named CIS component(s):** Connector Bridge (future) → Fit: Partial (Connector Bridge connects reseller PSA tools such as ConnectWise and Autotask; it is not built for an SMB's own SaaS)
- **Exists:**
  - Connector Bridge workflows for ConnectWise, Autotask, ServiceNow, HubSpot (Cited: [C46])
  - 5-phase connector method naming QuickBooks (Cited: [C47])
  - Stellr Google user and licence management (Local doc: cis00 line 503; Cited: [X1])
- **Missing / unproven:**
  - Missing: Gusto, RMM and security-tool connectors (Cited: pack#7 "not found")
  - Unproven: end-customer OAuth consent for SMB SaaS under Connector Bridge, which is built for reseller credentials (Model knowledge + [C46])
- **End-user-direct covered:** No (and out of MVP)
- **Status verdict:** Confirmed External / deferred. But "Google Workspace = Future" is overstated: Stellr already manages Google users and licences (PLAT-18).
- **% present:** 30%
- **Extension:** None · 3-8h now (interface doc) · builder Architecture; each later connector about 40-80h (CBA, Low confidence)
- **Foundry delta:** Data Connection offers more off-the-shelf source connectors (Model knowledge); writes back still need webhooks.
- **Consistency:** HTML External / deferred / 011 Defer / CBA Gap (deferred) / no A-item (011 A6) → consistent
- **Confidence:** H

## Section 2: A-item assessments

### A4 Scoped context and data lifecycle
- **Claimed:** HTML A-table "Allowed fields per agent slice" (venture) / "Consent and deletion for SMB staff personal data" (EU-direct) · owner Architecture + Data/Knowledge/File + Privacy/Security · status not stated in the A-table; G2-01 carries it as New shared build
- **Required capability (011 definition):**
  - Server-enforced access, field minimisation, provenance, freshness, purpose checks, cache invalidation.
  - Deletion/retention of originals and derived data; storage rules by data class.
  - First proof: signed-in and scheduled reads see the same customer boundary; revocation works on structured records while personal memory is deferred.
- **Named CIS component(s):** Aggregate Service, CRUD Service, Redis, Knowledge Service, file-service → Fit: Partial (each store has its own controls; no common lifecycle or end-customer scope)
- **Exists:**
  - Store-level controls: CRUD change log and delete; Redis TTL; Aggregate access scopes (Cited: [C30][C32]; pack#7 security table)
  - Company/region namespace isolation (Cited: [C27][C28])
- **Missing / unproven:**
  - Missing: Knowledge Service delete/purge (Cited: [C27][K12])
  - Missing: per-end-customer isolation as a platform feature (Local doc: common P-14)
  - Missing: retention periods, purposes, lawful basis (Local doc: common P-31, P-32)
  - Unproven: PROD KB Node routing (Cited: [C29])
- **End-user-direct covered:** No
- **Status verdict:** Needs extension (not New shared build). The stores exist; the Knowledge Service owner must add deletion and Architecture must publish a data-class standard and a tenant-filter helper. For the MVP 011's own scope (no personal data in Knowledge Service, revocation on structured records only) shrinks the shared work to S.
- **% present:** 40%
- **Extension:** M · 60-120h · builder Architecture (standard, tenantGuard, slice-audit convention) + Knowledge Service (delete) + Privacy (data classes). 011 spreads 106-166h of A4-mapped Architecture hours across four rows and also counts the same tenant check under A1 and R5.
- **Foundry delta:** Markings and object security cover scope natively; erasure across dataset history is the Foundry gap (PLAT-05).
- **Consistency:** HTML (via G2-01) New shared build / 011 Architecture-led shared capability / CBA has no A-items → flag: 011 assigns A4 to Assembler, profile, memory and retrieval, but HTML tags only the Assembler with A4
- **Confidence:** M

### A6 Shared connector and transaction contracts
- **Claimed:** HTML A-table "Case mapping, offer assembly" (venture) / "Ordering for an end customer under the chosen account" (EU-direct) · owner Architecture + CIS API / Stellr / Commerce / Finance-AR
- **Required capability (011 definition):**
  - Standard adapter behaviour: actor/tenant scope, errors, async status, idempotency, reconciliation, limits, conformance.
  - Published supported operations and evidence, starting with Stellr and CIS commerce; credit, payment and cash posting stay in domain services.
  - First proof: one authorised renewal, event, invoice lookup and timeout recovery on the selected account.
- **Named CIS component(s):** Stellr, acpop CPO, Partner API, Digital Bridge → Fit: Partial (right rails, reseller-account audience)
- **Exists:**
  - acpop create/flow idempotency (Cited: [K13]); Stellr async operation status (Cited: [C44]; Local doc: cis00 lines 498-505); Partner API reads (Cited: [X1])
  - Outbound API proxy with per-route alerting (Cited: [C38][C42])
- **Missing / unproven:**
  - Missing: the account for a direct end customer (Local doc: common P-21, P-47)
  - Unproven: write reliability and dedupe on Stellr/Partner API (Cited: [C45]; Local doc: PLAT-27)
  - Missing: published per-operation semantics (create vs commit, read-back) from the service owners (Local doc: 011#4 "Supported downstream interfaces")
  - Unproven: Vault access from Aggregate scripts that host N-07/N-08 (Local doc: common P-36)
- **End-user-direct covered:** No
- **Status verdict:** Needs extension. The rails exist; their owners must publish contracts and enable an account. It becomes New shared build only if a direct-commerce account type is chosen.
- **% present:** 50%
- **Extension:** L · 150-280h · builder Stellr/Digital Bridge + Commerce/CPO + Finance-AR (contracts, account enablement, reliability) + Architecture (conformance kit). 011 Architecture hours for A6-mapped rows (connector 64-104, commerce 52-86, future 3-6, integration allowance 28-44) total 147-240h and exclude account enablement.
- **Foundry delta:** Same rails via webhooks; at-least-once Automate raises the dedupe bar.
- **Consistency:** HTML A6 on M365 connector and Commerce adapter / 011 maps A6 to those two plus Q2C record, Future connectors and the Integration allowance / CBA has no A-items → flag: HTML omits A6 on Order & case status and Future connectors
- **Confidence:** M

## Section 3: Summary table

| ID | Component | HTML status | Your status | Fit | % present | Size | Hours | Builder | EU-direct | Conf |
|---|---|---|---|---|---|---|---|---|---|---|
| G2-01 | Context Assembler | New shared build | Venture-only | Partial | 30% | S | 16-40 | Architecture (pod 64-112) | No | M |
| G2-02 | Tenant profile & tech inventory | Exists | Needs extension (proof) | Partial | 50% | S | 20-40 | Customer master + Architecture | Partial | M |
| G2-03 | Long-context memory | Needs extension | Needs extension (MVP: defer) | Partial | 40% | M | 40-80 | Knowledge Service + Privacy | No | H |
| G2-04 | Retrieval index | Needs extension | Needs extension (proof) | Right | 70% | S | 8-16 | Knowledge Platform | N/A | M |
| G2-05 | Order & case status | Exists | Venture-only | Partial | 50% | S | 8-22 | Architecture (pod 32-48) | Partial | M |
| G2-06 | M365 connector | Needs extension | Needs extension | Partial | 60% | M | 60-120 (+24-40 Graph) | Stellr/Digital Bridge + Architecture (+API Service Team) | Partial | M |
| G2-07 | MyCTO MCP server | Needs extension | Needs extension (011: defer) | Partial | 50% | S | 24-48 | MCP Platform / AI Gateway | No | M |
| G2-08 | Commerce adapter | Needs extension | Needs extension | Partial | 50% | L | 120-240 | Commerce/CPO + Stellr + Finance-AR + Architecture | No | M |
| G2-09 | Manual fulfilment fallback | Exists | Exists | Right | 70% | None | 0-16 | Ops | N/A | H |
| G2-10 | Events & data ingestion | Exists | Exists | Partial | 50% | None | 0-16 | Workflow/Event (pod pollers unestimated) | N/A | M |
| G2-11 | Future connectors | External / deferred | External / deferred | Partial | 30% | None | 3-8 | Architecture | No | H |
| A4 | Scoped context and data lifecycle | (New shared build via G2-01) | Needs extension | Partial | 40% | M | 60-120 | Architecture + Knowledge Service + Privacy | No | M |
| A6 | Shared connector and transaction contracts | (not stated) | Needs extension | Partial | 50% | L | 150-280 | Stellr + Commerce + Finance-AR + Architecture | No | M |

## Section 4: Cross-cutting findings

**Wrong or misleading "shared capability" descriptions**
- G2-05 "Case and state service pattern" names no CIS component. The case service is pod-owned new in 011; only the source reads exist.
- G2-10 "Event ingestion and polling" implies a shared poller. CIS has an event runtime and a scheduler; every source in scope is polling-only and the pollers are MyCTO code (PLAT-21).
- G2-01 "Scoped context ... (A4)" presents MyCTO slice logic as a shared build. The reusable part is a tenant-filter helper and an audit convention.
- G2-06 Runs-on still says "Graph / Entra / Intune". No Intune route exists [K14]; the MVP connector is Stellr users, licences, seats and GDAP.
- G2-07 "tool policy (A5)" implies per-customer binding. The framework binds the reseller from the token; end-customer binding needs an MCP Platform change (PLAT-24).

**Components missing from the table**
- End-customer account creation and the direct-sale account model (create_customer, house reseller, CSP relationship). It is the blocker for G2-02, G2-06, G2-08 and has no row (P-21, P-47).
- Graph outbound routes (API Service Team) for devices or activity: an owner-side build hidden inside the M365 connector.
- Pollers/normalisers for Stellr, Partner API, tracking and remittance: no CBA card and no 011 hours, yet G2-10 depends on them.
- Region security/observability allowances (Context Engine 44-70h, Integration 40-64h) are in the CBA but not tied to any component row.
- Script-side secret binding for Aggregate-hosted adapters (P-36): possibly a small Java service per adapter if Vault cannot be read from scripts.

**Double counting**
- Tenant filter/guard: Context Engine security (8-12h), R5 tenantGuard, A1/A4 Architecture hours on the Assembler (48-72h) and on the profile (20-30h).
- GDAP consent lifecycle: connector work item (16-24h), Integration security (4-8h), D-37 External contract and the G3 consent registry.
- Retry, read-back and dedupe: N-07, N-08, A2 and A6 all price them.
- Q2C lineage: 14-22h Architecture under Q2C record plus A2 and A8.
- Inventory screen: N-06 Amis page (8-12h) plus the Ops Console in G1.

**Systematic over- or under-statement of "Exists"**
- 3 of 4 HTML "Exists" labels in G2 are tooling-level claims. Tenant profile and Order & case status mark "Exists" for CRUD and a pattern, while the EU-direct column for both claims end-customer coverage that depends on the open account model.
- Overall, "Exists" is overstated where the EU-direct column asserts end-customer records or status. It is accurate where the need is internal (manual queue, event runtime).
- "Needs extension" items are mostly right, but hours sit in 011's Architecture column without the service-owner enablement work (account set-up, delete API), so shared effort is understated for G2-08 and A6.

**Items that hold up**
1. Retrieval limited to a shared, non-tenant corpus (D-12) is sound and removes the cross-tenant path [C27].
2. Stellr covers Sam's MVP signal: list users with assigned licences plus subscription quantities give unassigned seats (cis00 lines 325-360, 498-505; P7v2 line 76). P-26 (per-user activity) is not needed for "unassigned seats"; it matters only for later "inactive user" right-sizing.
3. acpop create/flow is idempotent under a CREATE_PO lock [K13], so quotes should be created server-side, not through MCP (P-28).
4. Human Task + AMIS is the right fallback mechanism [C13][C14][C48]; the gap is staffing (P-29).
5. Knowledge Service lacks deletion [C27][K12]; deferring personal long-term memory (011) is the right MVP call.
6. Keeping writes out of MCP (D-18) and gating N-07/N-08 behind the Orchestrator matches TD SYNNEX's own Write-tool approval rule [X1].
7. Reseller scoping of Stellr/Digital Bridge (resellerNo from token, customerNo as parameter) is correctly identified as the main EU-direct blocker [C44]; cis00 confirms every Microsoft user/GDAP tool needs customerNo.
8. Future connectors are correctly deferred; the only correction is that Google Workspace user/licence management already exists in Stellr (PLAT-18).

