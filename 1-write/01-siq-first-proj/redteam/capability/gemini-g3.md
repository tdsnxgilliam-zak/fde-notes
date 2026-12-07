---
tags:
  - fde
  - mycto
  - redteam
model: gemini
group: G3
updated: 2026-12-07
---
# Gemini capability red team: G3

## Section 1: Component assessments

### G3-01 Identity & SSO
- **Claimed:** shared capability "Identity and SSO" · status `Needs extension` · A-item none in C-row (mapped to `A1` in HTML A-table and `A1/A5` in 011)
- **Required capability:**
  - Authenticate three identity planes: micro-SMB end-customer owners and operators (Maria on Web portal; Sam on Teams and Web portal), TD SYNNEX internal Ops/Specialist staff, and non-human agents/services (per-agent AI Gateway and MCP client IDs plus service keys) (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`, `fde-notes/1-write/01-siq-first-proj/redteam/capability/_evidence/common.md#Decisions` D-06, D-23).
  - Bind an external micro-SMB user to an authoritative `tenantRef` and role (`owner` | `approver` | `member`) without merging scopes across tenants, and map external Teams Entra identities to the same login-portal binding (P-30, P-39).
  - Revoke refresh tokens on offboarding, role change, or consent revocation, and block staff `TestAs` impersonation from viewing MyCTO prompt/response logs (D-29, P-37).
- **Named CIS component(s):** `login-portal / GSSO / Foundry OAuth` → Fit: `Partial` (Covers staff SSO via Entra AD, OAuth2/OIDC token lifecycle, and reseller/EC external accounts, but lacks a micro-SMB end-customer account type, end-customer `tenantRef` claims, and confirmed per-agent client issuance).
- **Exists:**
  - `login-portal` OAuth2/OIDC gateway with stateful refresh-token rotation, reuse detection, and RFC 7009 revocation (`Cited`: `[C55]`).
  - GSSO (PingOne) account management for ECX/Digital Bridge external users and federation of internal staff to Entra AD with SPY roles (`Cited`: `[C53]`, `[C54]`).
  - GSSO audit events for password, MFA, and user-access (`Cited`: `[C55]`, `[C64]`).
  - Dev Studio inbound API keys and tenant-level AI Gateway / MCP client IDs (`Cited`: `[C1]`, `[C9]`, `[C53]`).
- **Missing / unproven:**
  - Missing: Non-reseller micro-SMB end-customer account type in GSSO / `login-portal`; existing test scenarios cover reseller and EC user accounts tied to reseller customer accounts only (P-30; `Cited`: `[C54]`, `Local doc`: `_evidence/common.md#Problems`).
  - Missing: Authoritative end-customer `tenantRef` claim contract and mapping from external customer Teams Entra users to `login-portal` identity (P-03, P-30, P-39; `Local doc`: `_evidence/common.md#Problems`).
  - Unproven: Per-agent AI Gateway and MCP Gateway client ID issuance; client IDs are currently issued per tenant (P-04; `Cited`: `[C1]`, `[C9]`).
  - Unproven: MCP OAuth2 external-user flow is still "in coding" (`Cited`: `[C55]`).
- **End-user-direct covered:** `No` (GSSO external accounts are bound to reseller customer accounts; no micro-SMB direct end-customer account type or `tenantRef` claim exists today, P-30).
- **Status verdict:** `Confirmed Needs extension` (Identity/GSSO, Customer Master, and AI/MCP Gateway owners must add an end-customer account/claim contract, Teams identity mapping, and per-agent client IDs; proof needed on whether GSSO can host non-reseller users).
- **% present:** `50%`
- **Extension:** `M` · `40–80h` · builder `both` (Identity/GSSO + Customer Master + AI/MCP Gateway: 30–60h for end-customer account path, `tenantRef` claim, Teams mapping, and per-agent client issuance; MyCTO pod: 10–20h for `myctoTenantMember` binding and revocation wiring; CBA warns effort grows to L if GSSO cannot host non-reseller accounts).
- **Foundry delta:** Foundry provides SSO/OAuth and user pre-registration, but external micro-SMB self-signup ("consumer mode"), external Entra federation, and licensing are unverified (`research/foundry/02_aip_automate_apps_governance.md#8. OSDK, hosting and external identity`); same `Needs extension` status.
- **Consistency:** HTML `Needs extension` (no A-item in C-row) / 011 `Configure + New MyCTO + Extend shared (A1/A5)` / CBA `Extend` → flag: HTML C-row omits `A1` despite HTML A-table and 011 assigning end-customer identity to A1; CBA's 34–54h assumes GSSO already supports non-reseller accounts.
- **Confidence:** `H`

### G3-02 Consent registry
- **Claimed:** shared capability "Purpose and grant records, revocation (A4)" · status `New shared build` · A-item `A4`
- **Required capability:**
  - Store explicit, versioned, purpose-scoped consent records (`tenant_access`, `transcript_ingest`, `proactive_monitoring`, `contact`) collected directly from the micro-SMB owner/operator (`diagrams/P1v2_mvp_architecture_spec.md#Platform controls & governance strip`, `diagrams/C_data_mapping_spec.md#Entities (22)`).
  - Expose a deny-by-default check called by the Orchestrator, Context Assembler, and memory ingest before reading data, running actions, or storing transcripts (D-24).
  - Execute revocation end to end: halt ingestion, terminate GDAP via Stellr, trigger erasure of tenant data across stores, and log to audit (`_evidence/g3.md#Consent & least privilege`).
  - Mirror GDAP consent status from Stellr while keeping Stellr authoritative for M365 tenant access (D-24).
- **Named CIS component(s):** `New MyCTO consent registry / Consent objects` → Fit: `Right` (Nothing exists in CIS, so a new registry is required; however, naming it "New MyCTO consent registry" risks a venture-only silo unless Architecture owns the shared A4 contract).
- **Exists:**
  - Dev Studio CRUD Service (MySQL) and Aggregate Service building blocks (`Cited`: `[C30]`, `[C32]`).
  - Stellr GDAP create/list/terminate tools for M365 tenant consent (`Cited`: `[C44]`).
  - Coarse RBAC primitives (SPY roles, Agent Builder Skills, AI Gateway RBAC) for the least-privilege half (`Cited`: `[C53]`, `[C8]`, `[C62]`).
- **Missing / unproven:**
  - Missing: Any CIS consent registry or privacy opt-in API; KB search returned none and Atlassian only has EMEA SAP CRM marketing permissions (`Cited`: `[K17]`).
  - Missing: Knowledge Service document delete/purge API, blocking actual erasure of `mycto_memory` transcripts on revocation (P-16; `Cited`: `[C27]`, `[K12]`).
  - Missing: Legal/Privacy definition of consent purposes, terms text, and lawful basis for direct end-customer data processing (P-31; `Local doc`: `_evidence/common.md#Problems`).
- **End-user-direct covered:** `No` (Existing TD SYNNEX model relies on resellers holding end-customer consent; no direct end-customer consent store or revocation propagation exists).
- **Status verdict:** `Confirmed New shared build` (No consent registry exists in CIS; building a reusable purpose/revocation contract under A4 is necessary, with downstream erasure blocked on P-16).
- **% present:** `10%`
- **Extension:** `M` · `60–100h` · builder `both` (CIS Architecture + Privacy + Knowledge Service: 34–50h for shared consent/revocation contract and purge hook; MyCTO pod: 26–50h for N-09 CRUD/check, GDAP mirror, and revocation wiring, excluding consent UI).
- **Foundry delta:** Same `New shared build` — Foundry has no native consent store (requires Action-only Consent objects), and row-level erasure across datasets, history, and action logs is unverified (`research/foundry/01_data_ontology_writeback_security.md#Data deletion and retention`).
- **Consistency:** HTML `New shared build (A4)` / 011 `New MyCTO + Platform/Privacy contract (A1/A4/A5)` / CBA `New` → consistent (minor tension: HTML "Runs on" calls it "New MyCTO consent registry" while tagging it `New shared build`).
- **Confidence:** `H`

### G3-03 Tenant isolation
- **Claimed:** shared capability "Authorization contract and enforcement (A1)" · status `New shared build` · A-item `A1`
- **Required capability:**
  - Enforce strict per-end-customer isolation across all stores, caches, vector/memory indexes, APIs, MCP tools, scheduled jobs, log views, and Ops Console screens—even when multiple micro-SMBs sit under one house reseller account (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`, `diagrams/C_data_mapping_spec.md#Entities (22)`).
  - Source `tenantRef` strictly from verified caller tokens or server-side case records, never from LLM arguments or request bodies (D-07, P-14).
  - Prevent cross-tenant queries through CRUD `queryForm` (P-20) and `TestAs` log access (P-37), and prove isolation with two-end-customers-under-one-account negative tests (`_evidence/g3.md#3. 011 definitions of the A-items` A1).
- **Named CIS component(s):** `tenantGuard shared check / object policies + markings` → Fit: `Partial` (`tenantGuard` does not exist yet in CIS and is a proposed app-layer contract; Foundry object policies + markings exist, but row policies do not propagate to Functions, AIP Logic, or OSDK payloads).
- **Exists:**
  - Company/region namespace isolation in CIS stores (Mongo `${db}_${company}`, Knowledge Service `ak_${knowledgeId}_${companyName}`) (`Cited`: `[C27]`, `[C28]`).
  - MCP `parameterHandler` injecting `custNo` from token, AI Gateway `customer-data-access` AGGREGATE rule precedent, and owner-isolated AI Gateway log queries (`Cited`: `[C9]`, `[C31]`, `[C62]`).
  - Backend-only CRUD and Internal Aggregate Service access scopes (`Cited`: `[C30]`, `[C32]`).
- **Missing / unproven:**
  - Missing: Native per-customer isolation in CIS stores, Knowledge Service indexes, and CRUD `queryForm` (P-14, P-20; `Cited`: `[C27]`, `[C28]`, `[C30]`).
  - Missing: Reusable `tenantGuard` contract (aggregate-script include + Java filter) covering sync, async/scheduled jobs, Ops Console views, and memory retrieval (`Local doc`: `_evidence/g3.md#4. 011 platform gaps`).
  - Unproven: End-to-end isolation of two end customers sharing one house reseller account (P-03, P-21; `Local doc`: `_evidence/g3.md#4. 011 platform gaps`).
- **End-user-direct covered:** `No` (CIS isolates by company/region or reseller `custNo`, not by micro-SMB end customers sharing a single house account).
- **Status verdict:** `Confirmed New shared build` (CIS has no native per-end-customer isolation; a reusable shared authorization/enforcement contract under A1 must be built from scratch).
- **% present:** `20%`
- **Extension:** `M` · `50–85h` · builder `both` (CIS Architecture + Platform/Gateway owners: 30–50h for standard A1 enforcement contract, `tenantGuard` library, and cross-surface conformance suite; MyCTO pod: 20–35h to apply across N-01/N-05–N-10 and run two-tenant negative tests; CBA's 28–42h excludes 22–34h spread across R1–R3).
- **Foundry delta:** Foundry offers native object security policies and mandatory markings, but row policies do not propagate to Functions/AIP Logic/OSDK and per-customer marking scalability at SMB volumes is unverified (`research/foundry/01_data_ontology_writeback_security.md#7. Security, tenant isolation, deletion`); status is `Needs extension` (proof needed) on Foundry.
- **Consistency:** HTML `New shared build (A1)` / 011 `Conditional shared + New MyCTO (A1/A4/A9)` / CBA `Extend` → flag: CBA calls this `Extend` (28–42h) despite stating CIS has no native per-customer isolation (P-14) and counting another 22–34h of isolation work in R1–R3.
- **Confidence:** `H`

### G3-04 Secrets
- **Claimed:** shared capability "Secret store" · status `Exists` · A-item none (mapped to `A5/A9` in 011 ownership allocation)
- **Required capability:**
  - Store and rotate credentials for Stellr read/write clients, Partner API, Graph token, per-agent AI/MCP client secrets, and internal service keys with owner isolation (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`, `_evidence/g3.md#Azure Key Vault`).
  - Provide supported runtime secret injection for both Java services and Dev Studio Aggregate scripts (N-05, N-07, N-08, N-11) with no secrets in `p1helper` ConfigMaps or scripts (D-25, P-36).
  - Log every secret read, alert on upcoming expiry, and block `test-as` impersonation (`_evidence/g3.md#Azure Key Vault`).
- **Named CIS component(s):** `CIS Vault / Data Connection credentials` → Fit: `Right` (CIS Vault is TD SYNNEX's enterprise secret store with owner isolation, expiry reminders, and SDKs).
- **Exists:**
  - CIS Vault (`vault-service`), admin/key tools, P1 Vault Services APIs over HashiCorp Vault, owner-isolated vault details, expiry reminder mail, request logging, and `test-as` block (`Cited`: `[C56]`, `[C57]`).
  - Java and Python Vault SDKs and inbound API access; AI Gateway and `outbound-ai-proxy` already read Vault credentials (`Cited`: `[C56]`, `[C31]`, `[C62]`).
- **Missing / unproven:**
  - Unproven: Direct Vault secret retrieval from Dev Studio Aggregate scripts (used by N-05, N-07, N-08, N-11); Vault SDK is documented for Java and Python only (P-36; `Cited`: `[C56]`, `Local doc`: `_evidence/common.md#Problems`).
  - Missing: CIS API KB documentation for `vault-service` (Confluence only; `Cited`: `[K18]`).
- **End-user-direct covered:** `N/A` (MVP holds no per-customer secrets; M365 access runs under TD SYNNEX's partner identity via GDAP, D-19/D-25).
- **Status verdict:** `Change to Needs extension` (proof needed: Vault exists for Java/Python services, but MyCTO's core adapters run as Dev Studio Aggregate scripts where Vault access is unproven per P-36; if unsupported, `apiservice` must extend Aggregate secret binding or MyCTO must re-host adapters in Java).
- **% present:** `80%`
- **Extension:** `S` · `10–20h` · builder `both` (API Service team `apiservice`: 6–12h to prove or enable Aggregate-script Vault binding; MyCTO pod: 4–8h for vault setup, key inventory, and UAT rotation drill; if a net-new Aggregate binding must be built platform-wide, effort exceeds S).
- **Foundry delta:** Foundry Data Connection sources store encrypted credentials read via `get_secret(...)` in Python external transforms and webhooks (`research/foundry/01_data_ontology_writeback_security.md#1. Data Connection: sources, agent, egress, REST API source`); `Exists` on Foundry.
- **Consistency:** HTML `Exists` / 011 `Configure + Extend shared if runtime unsupported (A5/A9)` / CBA `Reuse` → flag: HTML `Exists` and CBA `Reuse` hide P-36 (unproven Aggregate-script Vault binding) and drop 011's conditional `Extend shared` warning.
- **Confidence:** `H`

### G3-05 Policy & approvals
- **Claimed:** shared capability "Rules engine, approval evidence (A3)" · status `Needs extension` · A-item `A3`
- **Required capability:**
  - Enforce "owner approves every spend; auto-approve = Future" for Sam (renewal right-sizing) and Maria (new-hire hardware + cloud bundle) with immutable binding between the exact offer (`offerHash`), approver identity, case state, and execution boundary (`diagrams/P1v2_mvp_architecture_spec.md#Platform controls & governance strip`, `diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`, D-26).
  - Route the 7 mandatory human gates (owner spend, credit exception, margin exception, order failure/mismatch, refund over threshold, on-site work, security incident) via versioned decision rules and SPY approver lookup (`_evidence/g3.md#Policy & approvals + Mandatory human gates`).
  - Prevent replay, concurrent-decision races, offer drift after approval, and adapter execution without current approved state across channels (`_evidence/g3.md#3. 011 definitions of the A-items` A3).
- **Named CIS component(s):** `Decision Rules + Human Task / Action submission criteria` → Fit: `Partial` (Dev Studio Decision Rules + Human Task handle internal staff routing via SPY, and Agent Bridge NDP-8311 provides quote-outcome precedent, but neither natively supports external micro-SMB owner spend approval bound to an immutable `offerHash` at the commit boundary).
- **Exists:**
  - Dev Studio Decision Rule component with cumulative tier tables, SPY title approver lookup, and two-approver deployment change control (`Cited`: `[C34]`, `[C58]`, `[C23]`).
  - Dev Studio Human Task for internal staff approval steps (`Cited`: `[C13]`, `[C14]`).
  - Agent Bridge durable quote outcomes, pending binding checks, quote versioning, and outcome outbox (NDP-8311 UAT quality report; `Cited`: `_evidence/g3.md#4. 011 platform gaps`).
- **Missing / unproven:**
  - Missing: Shared external-owner approval-evidence and commit-boundary contract (`offerHash`, single consumption, reauthorization after offer drift, duplicate-approval idempotency; `Local doc`: `_evidence/g3.md#4. 011 platform gaps`, D-26).
  - Unproven: Whether Agent Bridge NDP-8311 durable quote outcomes can be reused for direct micro-SMB end-customer audiences and MyCTO's execution semantics (`Local doc`: `_evidence/g3.md#4. 011 platform gaps`).
  - Missing: Business thresholds, approver roster, credit policy, margin floor, refund authority, and Finance sign-off on exact-match remittance (P-08, P-13, P-33; `Local doc`: `_evidence/common.md#Problems`).
- **End-user-direct covered:** `No` (Decision Rules, Human Task, and SPY serve internal TD SYNNEX staff; external SMB owner spend approval bound to an exact offer hash is not native).
- **Status verdict:** `Confirmed Needs extension` (Rules engine and internal Human Task exist plus NDP-8311 precedent, but Architecture + Agent Bridge/Workflow owners must extend/adopt a shared approval-evidence and commit-boundary contract; proof needed on NDP-8311 reuse).
- **% present:** `40%`
- **Extension:** `M` · `40–70h` · builder `both` (CIS Architecture + Agent Bridge/Workflow + Security: 22–34h per 011 for shared A3 evidence contract, NDP-8311 adoption/extension, and commit-boundary semantics; MyCTO pod: 18–36h for N-01 gate token binding, rule versioning, and boundary tests, excluding venture roster/thresholds).
- **Foundry delta:** Action submission criteria check user ID and parameters but are not a complete approval lifecycle; Automate proposals expire in 24h and are visible only to the creator, and Automate runs as its owner, not the customer (`research/foundry/02_aip_automate_apps_governance.md#6. Submission criteria and human approvals`); same `Needs extension` status.
- **Consistency:** HTML `Needs extension (A3)` / 011 `Configure + New MyCTO + Conditional shared (A3)` / CBA `Extend` → consistent.
- **Confidence:** `H`

### G3-06 Audit
- **Claimed:** shared capability "Logs and evidence store (A8)" · status `Needs extension` · A-item `A8`
- **Required capability:**
  - Record every agent action, tool call, slice reference, rule version, gate decision, and external write/intent in one ordered, tamper-evident case timeline so authorized reviewers can replay why an action occurred (`diagrams/P1v2_mvp_architecture_spec.md#Platform controls & governance strip`, `diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`, D-27).
  - Link existing platform logs (`log-service`, `Data_Change`, Agent Builder Activity Logs, AI Gateway logs, GSSO events) by correlation ID without duplicating raw prompts/PII (D-27).
  - Provide write-once integrity, audited read access via SPY role, per-class retention, and payload redaction on erasure while retaining hashes (D-27, P-32).
- **Named CIS component(s):** `New MyCTO audit service + platform logs / Action log + intent records` → Fit: `Partial` (Operational logs exist across four disconnected silos, but none provides an ordered, tamper-evident case evidence store; N-10 `mycto-audit` is a net-new service on MongoDB).
- **Exists:**
  - `log-service` distributed traces and `Data_Change` before/after snapshots (`LOG.data_capture_change_log`) (`Cited`: `[C19]`, `[C59]`, `[K16]`).
  - CRUD Service automatic audit log (`Cited`: `[C30]`).
  - Agent Builder Activity Logs (Request ID, tool, input/output), AI Gateway prompt/guardrail logs, and GSSO audit events (`Cited`: `[C8]`, `[C9]`, `[C55]`, `[C62]`, `[C64]`).
- **Missing / unproven:**
  - Missing: Unified, append-only, tamper-evident case/decision evidence store in CIS; CBA builds N-10 `mycto-audit` from scratch (`Local doc`: `_evidence/g3.md#Audit log`, D-27).
  - Missing: Platform-wide correlation contract, legal retention classes, privileged-modification controls, and erasure-vs-audit redaction policy (P-32; `Local doc`: `_evidence/g3.md#5. 011 dispositions per component`).
  - Unproven: Whether a Dev Studio MongoDB component with app-level hash chaining meets legal/security immutability standards (`Local doc`: `_evidence/g3.md#Audit log`).
- **End-user-direct covered:** `N/A` (Internal audit plane, though direct end-customer PII/transcripts in linked logs create retention-vs-erasure conflicts under P-16/P-32).
- **Status verdict:** `Change to New shared build` (HTML says `Needs extension`, but CBA classifies N-10 as `New` at 56–80h and 011 assigns 38–54h to Architecture for a shared A8 audit transport, retention, and integrity store; disconnected operational logs are not an evidence store).
- **% present:** `30%`
- **Extension:** `M` · `56–90h` · builder `both` (CIS Architecture + Audit/Log Services + Security: 38–54h per 011 for shared A8 evidence store, correlation/redaction contract, and immutability compliance; MyCTO pod: 18–36h for emitters, timeline query, and Ops replay wiring).
- **Foundry delta:** Foundry Action logs record successful action submissions only (omitting failures and non-Action edits), and purging action-log objects for erasure is unverified (`research/foundry/01_data_ontology_writeback_security.md#5. Action types, webhooks, action log`); `Needs extension` on Foundry.
- **Consistency:** HTML `Needs extension (A8)` / 011 `New MyCTO + Extend shared (A8)` / CBA `New` → flag: HTML `Needs extension` understates CBA's `New` (56–80h) and 011's 38–54h shared A8 build.
- **Confidence:** `H`

### G3-07 Observability
- **Claimed:** shared capability "Telemetry and alerting" · status `Exists` · A-item none in C-row (refs `011 A8`)
- **Required capability:**
  - Trace requests end to end across channels, AI Core, Context Engine, and external connectors using shared `caseId`/`traceId` (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`, `_evidence/g3.md#Traceability / observability (Governance)`).
  - Provide SLO/SLI dashboards, Alert Center deduplication/routing, and operational runbooks for 7 failure classes (`_evidence/g3.md#Azure Monitor / App Insights`).
  - Route security incidents to a 24x7 SOC/incident response path (P-34) and prevent unredacted PII/prompts from leaking into logs or `TestAs` sessions (P-37).
- **Named CIS component(s):** `log-service, Grafana, Alert Center / AIP observability` → Fit: `Partial` (Core telemetry, Grafana, and Alert Center are the right stack, but cross-service redaction/correlation standards, AAD log enforcement, and a 24x7 security-incident hand-off runbook are missing).
- **Exists:**
  - `log-service` trace assembly across workflow, HTTP, and event spans (`Cited`: `[C19]`).
  - Grafana on VictoriaMetrics for metrics and dashboards (`Cited`: `[C20]`).
  - Alert Center (SDK, REST API, mail collector, MCP server), Ops Center, and Dev Studio alert mail (`Cited`: `[C18]`, `[C60]`, `[C61]`, `[C66]`).
- **Missing / unproven:**
  - Missing: 24x7 security-incident hand-off runbook to TD SYNNEX Services 24x7; only a DACH subcontractor (`Secuinfra`) was found in Confluence (P-34; `Cited`: `[C65]`).
  - Missing: Platform-enforced PII/prompt redaction and cross-service correlation contract; AI Gateway AAD log enforcement is off by default, allowing `TestAs` sessions to view prompts unless enabled (P-37; `Cited`: `[C62]`, `Local doc`: `_evidence/g3.md#5. 011 dispositions per component`).
  - Unproven: Named platform and product on-call ownership and escalation SLAs for external micro-SMB incidents (`Local doc`: `_evidence/g3.md#4. 011 platform gaps`).
- **End-user-direct covered:** `N/A` (Internal operational plane, though direct end-customer PII/prompts in logs require redaction and P-37 AAD enforcement).
- **Status verdict:** `Change to Needs extension` (HTML claims `Exists`, but CBA rates it `Extend` at 26–42h, 011 allocates 18–30h to Architecture/SRE/Security under A8 for correlation/redaction and incident routing, P-34 shows no 24x7 security-incident runbook, and P-37 requires AI Gateway team action).
- **% present:** `70%`
- **Extension:** `S` · `20–35h` · builder `both` (SRE/Security + AI Gateway + Architecture: 18–30h per 011 for correlation/redaction contract, P-37 AAD log enforcement, and P-34 24x7 incident routing; MyCTO pod: 2–5h shared wiring, with MyCTO SLIs/dashboards in the venture layer).
- **Foundry delta:** Foundry has native Workflow Lineage, AIP observability, and Data Health, but Azure Monitor export is unverified and chatbot session logs contain prompts/PII needing retention/access controls (`research/foundry/02_aip_automate_apps_governance.md#10. Observability, audit and data health`); same `Needs extension` status.
- **Consistency:** HTML `Exists` (refs `011 A8`) / 011 `Configure + New MyCTO (A8/A9, 18–30h Arch)` / CBA `Extend (26–42h)` → flag: HTML `Exists` contradicts CBA (`Extend`, 26–42h) and 011 (18–30h shared A8 work + P-34/P-37).
- **Confidence:** `H`

### G3-08 AI guardrails
- **Claimed:** shared capability "Safety filters, evaluation" · status `Needs extension` · A-item none in C-row (maps to `A5/A8/A9` in 011)
- **Required capability:**
  - Filter prompt injection (via transcripts, email replies, tenant names) and harmful content before model calls with per-agent client enforcement (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`, D-28).
  - Enforce "verified facts vs assumptions": every factual claim cites its context-slice source and prices/quantities match the authoritative N-08 quote, protecting non-expert micro-SMB buyers from unverified advice (`diagrams/P1v2_mvp_architecture_spec.md#Platform controls & governance strip`, D-28).
  - Enforce "no unrestricted admin" (no Global Administrator in GDAP; no admin tools in Skills) and run a shared adversarial/red-team evaluation baseline (`_evidence/g3.md#AI guardrails`).
- **Named CIS component(s):** `AI Gateway Guardrails + claims validator / AIP Evals` → Fit: `Partial` (AI Gateway Guardrails handles input injection/harm filtering and custom rules, but has no groundedness/fact-checking; the claims validator is unbuilt, and CIS has no native shared AI evaluation harness like AIP Evals).
- **Exists:**
  - `outbound-ai-proxy` / AI Gateway Guardrails running Azure Content Safety Prompt Shield and Text Analyze with `DISABLED` / `AUDIT` / `ENFORCE` modes per bot, client, or model (`Cited`: `[C62]`, `[C10]`).
  - AI Gateway Guardrails custom rules, rule catalogue, and detection events (`Cited`: `[C63]`, `[C10]`).
- **Missing / unproven:**
  - Missing: Groundedness or fact-checking guardrail in CIS; KB and Atlassian searches confirmed none exists (P-35; `Cited`: `[K19]`).
  - Missing: Deterministic claims and price validator in the Orchestrator (must be built; D-28, `_evidence/g3.md#AI guardrails`).
  - Missing: Shared offline evaluation and red-team conformance harness (A9); Agent Builder only supports post-deploy manual Test in DEV/UAT (P-11; `Cited`: `[C8]`).
  - Unproven: Guaranteed gateway guardrail coverage across all MyCTO runtime paths (AgentForge vs AI Workflow Agent Node, transcript/tool outputs; `Local doc`: `_evidence/g3.md#5. 011 dispositions per component`).
- **End-user-direct covered:** `Partial` (Input Prompt Shield/Text Analyze work for any user, but protecting non-expert SMB buyers from unverified advice or fabricated prices requires custom rules and the unbuilt claims validator).
- **Status verdict:** `Confirmed Needs extension` (Input safety filters and custom rules exist, but groundedness/claims validation, full-path coverage proof, and a shared AI evaluation harness do not).
- **% present:** `40%`
- **Extension:** `M` · `40–65h` · builder `both` (AI Gateway + AI Quality/Security: 24–36h per 011 for shared gateway policy coverage, custom-rule templates, and A9 shared evaluation/red-team baseline; MyCTO pod: 16–29h for deterministic claims/price validator, GDAP/Skill CI checks, and MyCTO red-team fixtures).
- **Foundry delta:** Foundry includes native AIP Evals for scripted chatbot/Logic evaluation, but still lacks a turnkey groundedness/price-binding guardrail and requires custom deterministic validation (`research/foundry/02_aip_automate_apps_governance.md#3. AIP Evals`); same `Needs extension` status.
- **Consistency:** HTML `Needs extension` (no A-item in C-row) / 011 `Configure + New MyCTO + Extend shared (A5/A8/A9)` / CBA `Extend (40–62h)` → flag: HTML C-row omits `A9` despite naming "evaluation" in the shared capability.
- **Confidence:** `H`

### G3-09 Payment & tax (in Commerce Backbone)
- **Claimed:** shared capability "Hosted payment capture, tax, invoice services" · status `Exists` · A-item none (mapped to `A3/A6` in 011 under TD SYNNEX commerce & billing)
- **Required capability:**
  - Compute exact US end-customer sales tax on draft offers before owner approval so Maria/Sam approve the exact total (`diagrams/P1v2_mvp_architecture_spec.md#Cards`, D-39).
  - Capture end-customer payment via hosted card tokenisation (keeping MyCTO out of PCI card-data scope), authorise at owner approval bound to `offerHash`, capture at shipment or activation, and support gated refunds (`_evidence/g3.md#TD SYNNEX commerce & billing [OPEN]`, D-38).
  - Issue end-customer invoices and feed payment-matched settlement/remittance reconciliation into Billing & Settlement (P-09).
- **Named CIS component(s):** `CIS credit-cc / payment-service, tax service` → Fit: `Partial` (`credit-cc`, `creditcard-firstdata-service`, `tax-service`, and `invoice-service` exist as back-office/order services with a US end-customer card precedent, but there is no proven external portal hosted-capture flow, no proven authorize-at-approval / capture-at-ship split, and no remittance-matching API).
- **Exists:**
  - `credit-cc` (billing and refunding stored cards, including cron billing by `orderNo`) and `creditcard-firstdata-service` (`POST /api/token`, token deletion) (`Cited`: `[K24]`).
  - Precedent for payment-gateway cards stored for a US end customer (NDP-9126; `Cited`: `[C83]`).
  - `tax-service` (`getTaxRateAndTaxable` for US/CA sales-order tax) and P1 TAX API with Avalara rates (`Cited`: `[K23]`, `[C79]`).
  - `invoice-service`, `payment-service` paged remittance query, and documented PCI DSS obligations (`Cited`: `[K5]`, `[K6]`, `[C80]`).
- **Missing / unproven:**
  - Missing: Business decision on payment method (card on file vs net terms), merchant of record, and PCI scope ownership (P-43; `Local doc`: `_evidence/common.md#Problems`).
  - Missing: Remittance-matching API (`N-04` needed; `payment-service` only exposes a paged query; P-09; `Cited`: `[K5]`).
  - Unproven: External portal hosted card-capture flow with separate authorize-at-approval and capture-at-shipment/activation semantics (`credit-cc` documents cron billing by `orderNo`, not a portal pre-auth/capture API; `Cited`: `[K24]`, `Local doc`: `_evidence/g3.md#5. 011 dispositions per component`).
  - Unproven: End-customer sales-tax calculation on pre-order draft offers (`tax-service` is documented for sales orders, and `diagrams/C_data_mapping_spec.md#Entity-to-feed crosswalk` has no mapped tax entity; `Cited`: `[K23]`).
- **End-user-direct covered:** `Partial` (US end-customer card storage precedent [C83] and Avalara tax [K23] exist, but external hosted capture, pre-auth/deferred capture, and direct merchant-of-record/PCI terms are unbuilt or undecided, P-43).
- **Status verdict:** `Change to Needs extension` (HTML `Exists` is overstated: `credit-cc` is not a turnkey external hosted-capture + pre-auth/capture API, `payment-service` lacks remittance matching [P-09], payment method/PCI ownership are open [P-43], CBA rates commerce & billing `Extend` at 60–96h, and 011 marks it `Conditional reuse` / `Extend shared`).
- **% present:** `50%`
- **Extension:** `M` · `40–75h` · builder `both` (Finance/AR + Payment/Tax service owners: 20–35h to prove/expose hosted token capture, auth-at-approval/capture-at-ship, draft-offer tax quote, and remittance-matching N-04; MyCTO pod: 20–40h for N-08 ext `tax.quote`/`payment.*` wiring and PCI scope evidence).
- **Foundry delta:** Same — Foundry calls the same CIS payment, tax, and invoice services over webhooks/Data Connection (`diagrams/P6v2_foundry_architecture_spec.md#Cards`).
- **Consistency:** HTML `Exists` / 011 `Conditional reuse + Extend shared (A3/A6)` / CBA `Extend (60–96h combined with Commerce Backbone)` → flag: HTML splits Payment & tax out and labels it `Exists`, contradicting CBA (`Extend`), 011 (`Conditional reuse` / `Extend shared`), and P-43/P-09.
- **Confidence:** `H`

### G3-10 TD SYNNEX Commerce Backbone (Q2C)
- **Claimed:** shared capability "Quote-to-cash" · status `Exists` · A-item none (mapped to `A3/A6` in 011)
- **Required capability:**
  - Support direct micro-SMB quote-to-cash: create/link a micro-SMB commercial account, run live eligibility and credit checks for small direct accounts, create priced quotes (`acpop-service` CPO), convert approved quotes to orders (`poToSo`), track shipments, and emit status and settlement events back to MyCTO (`diagrams/P1v2_mvp_architecture_spec.md#Cards`, `diagrams/P7v2_cis_architecture_spec.md#Cards`, D-20).
  - Keep internal Q2C exceptions inside the Backbone and isolate micro-SMB end-customer orders from reseller orders (`diagrams/P1v2_mvp_architecture_spec.md#Principles (user-approved)`).
- **Named CIS component(s):** `TD SYNNEX core business` → Fit: `Partial` (TD SYNNEX's Q2C services—`customer-service`, `acpop-service`, `order-service`, `tracking-service`, `invoice-service`, Partner API—are mature for **reseller** commerce, but are reseller-scoped and lack a direct micro-SMB account model, direct credit/eligibility rules, and end-customer order separation).
- **Exists:**
  - `customer-service` (customer master creation with credit/addresses/contacts; `creditInfo` lookup) and Digital Bridge end-customer CRUD under a reseller (`PUT /api/reseller/{resellerNo}/eu`) (`Cited`: `[K22]`, `[K1]`, `[C78]`).
  - `acpop-service` CPO (`/api/cpo/create/flow`, `/api/cpo/{cpoId}/poToSo`) with idempotent `CREATE_PO` lock (`Cited`: `[K13]`).
  - `order-service`, `tracking-service`, `invoice-service`, and Partner API (`SubmitPO`, order status, invoices) (`Cited`: `[K3]`, `[K4]`, `[K6]`, `[X1]`).
  - `credit-cc`, `credit-form`, and `finops-ai` AgentForge tenant precedent (`Cited`: `[K2]`, `[C1]`).
- **Missing / unproven:**
  - Missing: Direct-commerce commercial account model; Digital Bridge, Stellr, and Partner API are reseller-scoped (`{resellerNo}` injected from reseller token), and a PACE page notes Ion APIs "may not tell reseller orders apart from end-customer orders yet" (P-03, P-21; `Cited`: `[C44]`, `[C50]`, `[X1]`).
  - Missing: Live eligibility and credit policy for micro-SMB direct accounts (P-13, P-33; `Local doc`: `_evidence/common.md#Problems`).
  - Missing: Remittance-matching API (`N-04`) and resolution of the no-human-gate unmatched remittance conflict (P-08, P-09; `Cited`: `[K5]`).
  - Unproven: Event-driven status and settlement feeds from the Backbone (`diagrams/P7v2_cis_architecture_spec.md#Connections` route 17 still says "feed or polling").
- **End-user-direct covered:** `No` (The core Q2C backbone is built around resellers; micro-SMB end customers lack a CIS customer account model [P-03, P-21], direct eligibility/credit policy [P-13], and reseller-vs-end-customer order separation [C50]).
- **Status verdict:** `Change to Needs extension` (HTML `Exists` holds only for reseller Q2C; for direct micro-SMB sales, Customer Master, Commerce/Ion, Credit, and FinOps owners must define/extend the direct or house-reseller account contract, credit/eligibility policy, and order separation; CBA rates this `Extend`, L 60–96h).
- **% present:** `60%`
- **Extension:** `M` · `50–90h` · builder `both` (Customer Master + Commerce/Q2C + Credit + FinOps owners: 30–50h for P-21 account model/order separation, P-13 eligibility/credit contract, and status/settlement event contract; MyCTO pod: 20–40h for account-link/credit defaults and Q2C integration, excluding payment/tax counted in G3-09).
- **Foundry delta:** Same — Foundry connects to the same CIS Q2C Backbone via Data Connection and webhooks (`diagrams/P6v2_foundry_architecture_spec.md#Cards`).
- **Consistency:** HTML `Exists` / 011 `Conditional reuse + Extend shared (A3/A6)` / CBA `Extend (60–96h)` → flag: HTML `Exists` contradicts CBA (`Extend`, L 60–96h), 011 (`Conditional reuse` / `Extend shared`), and the `OPEN` tag on Q2C in P1v2/P7v2.
- **Confidence:** `H`

### G3-11 Stellr (Digital Bridge)
- **Claimed:** shared capability "Cloud reseller platform: subscriptions, licences, GDAP" · status `Exists` · A-item none (mapped to `A6` in 011)
- **Required capability:**
  - Read and manage micro-SMB M365 users, assigned licences, groups, cloud subscriptions (create, `changeSeats`, renew), and GDAP relationships/roles through `digital-bridge-service` (`diagrams/P7v2_cis_architecture_spec.md#Cards`, D-19, D-20).
  - Provision a Stellr customer record and CSP relationship for new micro-SMB tenants under the chosen direct or house-reseller account (P-47, P-21).
  - Deliver reliable write outcomes (or read-back confirmation) for licence assignment, renewal, and GDAP changes (P-22), plus per-user M365 seat-activity data for Sam's unused-seat journey (P-26).
- **Named CIS component(s):** `TD SYNNEX shared` → Fit: `Partial` (Stellr / Digital Bridge is the right cloud platform for M365 subscriptions, lightweight user/licence management, and GDAP, but it is reseller-scoped [`{resellerNo}`], lacks per-user activity and Intune device routes [P-23, P-26], and had 5 critical write-tool UAT failures [P-22]).
- **Exists:**
  - Stellr / Digital Bridge APIs and MCP tools for end-customer CRUD under a reseller (`PUT /api/reseller/{resellerNo}/eu`), cloud subscriptions (create, `changeSeats`, renew, async status), lightweight user/licence/group management, and GDAP create/list/terminate + Microsoft roles per customer (`Cited`: `[C44]`, `[C76]`, `[C77]`, `[C78]`, `[X1]`).
  - Partner-level M365 usage aggregate (`M365_getUsageCurrent`) via `MicrosoftApiProxy` (`Cited`: `[C39]`, `Local doc`: `diagrams/C_data_mapping_spec.md#Entities (22)`).
- **Missing / unproven:**
  - Missing: Direct end-customer account model without a reseller (`{resellerNo}` is required on Stellr paths and injected from the reseller token; P-21, P-47; `Cited`: `[C44]`, `[X1]`).
  - Missing: Per-user M365 last-activity / sign-in route for unused-seat detection (P-26; `Cited`: `[C44]`, `[C39]`) and Intune managed-device/Autopilot routes (P-23; `Cited`: `[C39]`, `[K14]`, `[X1]`).
  - Unproven: Write reliability of core Stellr tools—5 Stellr-backed tools (`assign_cloud_microsoft_user_licenses`, `get_cloud_billing_summary`, `create/terminate_cloud_microsoft_gdap_relationship`, `renew_cloud_subscription`) had zero happy-path success in the 2026-09-02 UAT retest before passing later with different test data, creating silent HTTP 200 risk (P-22; `Cited`: `[C45]`).
- **End-user-direct covered:** `No` (Stellr is a cloud reseller platform requiring `{resellerNo}` and reseller tokens; direct micro-SMB subscriptions require a house-reseller account model [P-21, P-47] or Stellr contract changes).
- **Status verdict:** `Change to Needs extension` (HTML `Exists` overlooks P-21/P-47 reseller-only paths, P-22 UAT write reliability requiring hardening/proof, and P-26 missing per-user activity routes; proof and contract work with Stellr/Digital Bridge owners are needed).
- **% present:** `70%`
- **Extension:** `S` · `20–40h` · builder `both` (Stellr / Digital Bridge owners: 12–24h for house-reseller/direct-account onboarding contract, P-22 write reliability/idempotency fixes, and Insights/activity route alignment; MyCTO pod: 8–16h for CSP onboarding flow and mandatory read-back verification in N-07/N-08).
- **Foundry delta:** Same — Foundry calls the same Stellr / Digital Bridge APIs via webhooks and Data Connection syncs (`diagrams/P6v2_foundry_architecture_spec.md#Cards`, OPEN 12).
- **Consistency:** HTML `Exists` / 011 `Configure/validate + New MyCTO (under Customer M365 tenant & Integration)` / CBA `not a separate External card (covered in Integration D-19/D-20 and Customer M365 tenant Extend 28–42h)` → flag: HTML breaks Stellr out as `Exists`, hiding P-21/P-47, P-22, and P-26 and omitting an A-item link.
- **Confidence:** `H`

### G3-12 Vendors & distribution
- **Claimed:** shared capability "Fulfilment" · status `External / deferred` · A-item none (mapped to `A6` in 011)
- **Required capability:**
  - Ship hardware (Maria's Dell/Lenovo/Apple devices) and provision cloud licences (Microsoft via Stellr) with shipment/delivery status feeding Fulfilment Tracking (`diagrams/P7v2_cis_architecture_spec.md#Cards`, `_evidence/g3.md#Vendors & distribution`).
  - Enforce vendor resale rights so MyCTO only offers SKUs TD SYNNEX may sell directly to end customers (D-40, P-44).
  - Handle drop-ship visibility limits ("Completed / shipped" with no delivery confirmation, P-45) and defer US automated zero-touch enrolment (P-27).
- **Named CIS component(s):** `External` → Fit: `Right` (External OEM vendors—Dell, Lenovo, Apple, Microsoft—are outside TD SYNNEX's build scope, though the internal catalog allow-list decision rule and shipment-status contract are TD SYNNEX work).
- **Exists:**
  - `tracking-service` (`trackInfo`, `actualDeliveryDate`), `order-service`, and Stellr for Microsoft provisioning (`Cited`: `[K3]`, `[K4]`, `[C44]`).
  - Existing reseller vendor distribution networks (`Local doc`: `_evidence/g3.md#Vendors & distribution`).
- **Missing / unproven:**
  - Missing: Vendor resale-rights API or approved direct-to-end-customer SKU list across Dell, Lenovo, Apple, and Microsoft; none found in KB or Atlassian (P-44; `Cited`: `[K25]`).
  - Missing: Delivery confirmation on vendor-direct (drop-ship) orders, which may only report "Completed / shipped" (P-45; `Cited`: `[C81]`).
  - Missing: US automated zero-touch device enrolment (Autopilot/ADE); only a manual DACH C&I service SKU was found (P-27; `Cited`: `[C41]`, `[K14]`).
- **End-user-direct covered:** `No` (Vendor resale rights for direct-to-end-customer sales across Dell, Lenovo, Apple, and Microsoft are unconfirmed and blocked on Vendor Management, P-44).
- **Status verdict:** `Confirmed External / deferred` (External vendor/distribution systems are outside TD SYNNEX's build scope; the internal MVP workaround—a catalog allow-list decision rule `mycto.catalog.rule.allowed` and drop-ship status contract—is a small venture/business-table task of 22–34h in CBA, with Vendor Management owning commercial sign-off).
- **% present:** `50%`
- **Extension:** `S` · `6–10h` · builder `both` (Vendor Management + Operations: 6–10h per 011 for shared A6 product entitlement/delivery-evidence contract and resale-rights sign-off; MyCTO pod: 16–24h venture-layer allow-list rule and eligibility check, excluded from shared extension).
- **Foundry delta:** Same — external vendors and resale rights are platform-independent.
- **Consistency:** HTML `External / deferred` / 011 `New MyCTO (A6)` / CBA `Extend (22–34h)` → flag: HTML marks it `External / deferred`, while CBA budgets 22–34h (`Extend`) for the allow-list decision rule, eligibility check, and drop-ship contract; external vendors are external, but the allow-list/resale-rights work is in MVP scope.
- **Confidence:** `H`

### G3-13 Customer M365 tenant
- **Claimed:** shared capability "–" · status `External / deferred` · A-item none
- **Required capability:**
  - Provide delegated, least-privilege access to the micro-SMB's own M365 tenant (users, assigned licences, Entra groups, and later Intune devices and per-user activity) via a fixed GDAP role template (no Global Administrator) and CSP relationship through Stellr (`diagrams/P7v2_cis_architecture_spec.md#Cards`, D-37).
  - Support micro-SMB onboarding through Partner Center GDAP/CSP acceptance (which requires a Global Administrator in the customer tenant, P-24), respect Graph 429/504 throttling, and terminate GDAP cleanly on offboarding (`_evidence/g3.md#Customer Microsoft 365 tenant [OPEN]`).
  - Provide two synthetic M365 test tenants for cross-tenant isolation testing (`_evidence/g3.md#Customer Microsoft 365 tenant [OPEN]`).
- **Named CIS component(s):** `Customer-owned` → Fit: `Right` (The tenant is genuinely external and customer-owned; TD SYNNEX only owns the GDAP role template, CSP onboarding contract, throttling rules, and test tenants).
- **Exists:**
  - Microsoft GDAP and CSP Partner Center delegation model, exposed via Stellr reseller APIs (`Cited`: `[C44]`, `[C76]`, `[C77]`; `Model knowledge`: Microsoft Partner Center GDAP supports granular non-Global-Admin role templates with fixed expiry and requires customer Global Admin acceptance).
  - Graph 429/504 throttling guidance (`Cited`: `[C38]`).
- **Missing / unproven:**
  - Missing: Security-approved least-privilege GDAP role template (no Global Administrator) (`Local doc`: `_evidence/g3.md#Customer Microsoft 365 tenant [OPEN]`, D-37).
  - Missing: Decided TD SYNNEX commercial/CSP account under which new micro-SMB tenants establish a CSP relationship (P-47, P-21; `Local doc`: `_evidence/common.md#Problems`).
  - Missing: Guided onboarding UX for micro-SMB owners who may not know which account holds Global Administrator (P-24; `Local doc`: `_evidence/common.md#Problems`).
  - Missing: Outbound Graph routes and GDAP roles for Intune devices (P-23) and per-user activity (P-26) (`Cited`: `[C39]`, `[K14]`).
- **End-user-direct covered:** `Partial` (GDAP/CSP works technically for any M365 tenant, but requires a customer Global Administrator [P-24] and an undecided TD SYNNEX CSP/house-reseller account [P-47]).
- **Status verdict:** `Confirmed External / deferred` (The customer M365 tenant itself is customer-owned and outside TD SYNNEX's build scope; however, CBA budgets 28–42h of MVP contract/onboarding/test-tenant work that partially overlaps Integration and Governance).
- **% present:** `80%`
- **Extension:** `None` · `0h` · builder `Customer-owned` (TD SYNNEX-side GDAP template, CSP invite, throttling, offboarding, and two test tenants are 28–42h of MyCTO pod + Stellr contract work in CBA, partially overlapping Integration N-07 and Governance N-09).
- **Foundry delta:** Same — customer M365 tenant and GDAP/CSP constraints are platform-independent.
- **Consistency:** HTML `External / deferred` / 011 `Configure/validate + New MyCTO (flags double-counting with Integration/Governance)` / CBA `Extend (28–42h)` → flag: HTML marks it `External / deferred` with `–` shared capability, whereas CBA budgets 28–42h (`Extend`) for GDAP/CSP/throttling/test-tenant work and 011 flags double-counting across regions.
- **Confidence:** `H`

### G3-14 On-site & partners
- **Claimed:** shared capability "Field service" · status `External / deferred` · A-item none (mapped to `A2/A8` in 011 if needed)
- **Required capability:**
  - For MVP: allow an Ops Console operator to submit a manual on-site dispatch request (case, site, task, contact, window; no tenant credentials) to TD SYNNEX Services and record completion (`diagrams/P7v2_cis_architecture_spec.md#Cards`, D-41).
  - Post-MVP: integrate local partners (e.g., "Jake", OPEN on chart) with dispatch APIs, contracts, insurance, and SLAs (`_evidence/g3.md#On-site & partners [OPEN]`, P-46).
- **Named CIS component(s):** `TD SYNNEX Services; partners later` → Fit: `Right` (Local partners are deferred and no US on-site dispatch API exists, making manual hand-off the only MVP option).
- **Exists:**
  - DACH Professional Services and external Services Hub precedent only (`Cited`: `[C82]`).
  - Ops Console Human Task / AMIS queue pattern for manual forms (`Cited`: `[C13]`, `[C48]`, `[C49]`).
- **Missing / unproven:**
  - Missing: US on-site service catalogue, dispatch API, and local partner contracts, insurance, and SLAs (P-46; `Cited`: `[C82]`, `Local doc`: `_evidence/common.md#Problems`).
- **End-user-direct covered:** `No` (No US micro-SMB field-service catalogue, partner network, or dispatch API exists today, P-46).
- **Status verdict:** `Confirmed External / deferred` (Partner network and automated dispatch are deferred out of MVP; 011 also recommends deferring even the 6–10h manual Ops Console dispatch form for pilot until a partner and SLA exist).
- **% present:** `0%`
- **Extension:** `None` · `0h` · builder `TD SYNNEX Services / Venture team` (deferred for pilot per 011; 6–10h manual Ops Console form if included, of which 1–2h is shared A2/A8 template).
- **Foundry delta:** Same — manual dispatch and deferred partner network are platform-independent.
- **Consistency:** HTML `External / deferred` / 011 `Defer for pilot + Configure manual routing when partner/SLA exist (A2/A8)` / CBA `Gap (manual) (XS, 6–10h)` → consistent.
- **Confidence:** `H`

## Section 2: A-item assessments

### A1 Tenant, actor and workload authorization
- **Claimed:** shared capability "Tenant, actor and workload authorization" · status none in HTML A-table (C-rows: G3-01 `Needs extension`, G3-03 `New shared build`) · A-item `A1`
- **Required capability:**
  - Standard subject and tenant claims, resource-to-tenant binding, delegated authority for users/service principals/jobs, explicit support roles, revocation/invalidation, and reusable backend enforcement and tests (`_evidence/g3.md#3. 011 definitions of the A-items`).
  - First MyCTO proof: two end customers under one reseller/house account, plus Ops and a scheduled actor, proving least privilege and revocation; future projects onboard with the same identity contract and their own membership rules (`_evidence/g3.md#3. 011 definitions of the A-items`).
- **Named CIS component(s):** `login-portal / GSSO + SPY + MCP parameterHandler + new tenantGuard` → Fit: `Partial` (Staff Entra SSO, OAuth2/OIDC token lifecycle, and reseller-level `custNo` extraction in MCP `parameterHandler` [NDP-7270] exist, but micro-SMB end-customer accounts under one house account, per-agent client IDs, and reusable cross-surface `tenantGuard` enforcement do not).
- **Exists:**
  - `login-portal` OAuth2/OIDC with refresh-token rotation/revocation and GSSO external reseller/EC accounts + staff Entra AD (`Cited`: `[C53]`, `[C54]`, `[C55]`).
  - MCP `parameterHandler` extracting tenant/user from JWT (NDP-7270) and token audience/downstream permissions work (NDP-8148) (`Cited`: `[C9]`, `_evidence/g3.md#4. 011 platform gaps`).
  - AI Gateway `customer-data-access` AGGREGATE rule precedent and owner-isolated log queries (`Cited`: `[C31]`, `[C62]`).
- **Missing / unproven:**
  - Missing: Non-reseller micro-SMB end-customer account type and authoritative `tenantRef` claim under a shared house account (P-03, P-21, P-30; `Cited`: `[C54]`, `Local doc`: `_evidence/g3.md#4. 011 platform gaps`).
  - Missing: Reusable cross-surface `tenantGuard` backend enforcement across sync, async/scheduled jobs, Ops Console, CRUD `queryForm`, and Knowledge Service retrieval (P-14, P-20; `Cited`: `[C27]`, `[C28]`, `[C30]`).
  - Unproven: Per-agent AI Gateway and MCP client ID issuance (P-04; `Cited`: `[C1]`, `[C9]`), Teams-to-GSSO identity mapping (P-39), and two-end-customers-under-one-reseller proof (`Local doc`: `_evidence/g3.md#4. 011 platform gaps`).
- **End-user-direct covered:** `No` (Neither GSSO account types nor CIS stores nor MCP `custNo` scoping natively separate individual micro-SMB end customers sharing a house account).
- **Status verdict:** `New shared build` (While GSSO/`login-portal` is `Needs extension`, A1 as a cohesive end-customer multi-tenant authorization and workload-identity contract does not exist in CIS and must be built once by Architecture + Identity/Gateway + Customer Master).
- **% present:** `30%`
- **Extension:** `L` · `130–200h` · builder `both` (CIS Architecture + Identity/Gateway + Customer Master: 90–140h for core A1 identity/claim contract, per-agent client issuance, and `tenantGuard` enforcement; MyCTO pod: 40–60h for MyCTO membership/resource bindings and two-tenant proof tests).
- **Foundry delta:** Foundry provides native OAuth, object security policies, and mandatory markings, reducing enforcement build, but external SMB self-signup ("consumer mode") and row-policy non-propagation into Functions/AIP Logic/OSDK still require `Needs extension` (`research/foundry/01_data_ontology_writeback_security.md#7. Security, tenant isolation, deletion`, `research/foundry/02_aip_automate_apps_governance.md#8. OSDK, hosting and external identity`).
- **Consistency:** HTML A-table (no status; G3-01 omits A1 tag, G3-03 tagged A1 `New shared build`) / 011 `Architecture-led standard + proof (A1)` / CBA `Extend (Identity 34–54h + Isolation 28–42h)` → flag: CBA marks both halves `Extend` (62–96h total), understating 011's cross-region A1 Architecture scope and masking the missing end-customer isolation contract.
- **Confidence:** `H`

### A3 Bound approvals and safe action execution
- **Claimed:** shared capability "Bound approvals and safe action execution" · status none in HTML A-table (C-row: G3-05 `Needs extension`) · A-item `A3`
- **Required capability:**
  - Standard evidence for who approved which immutable action version, purpose, scope, expiry, and result; reuse Agent Bridge outcome work where supported; provide a reference for scopes, approval handoff, concurrent decisions, and current authorization at the commit boundary (`_evidence/g3.md#3. 011 definitions of the A-items`).
  - First MyCTO proof: separate owner/operator decisions, denial after offer drift, and correct outcome on duplicate approval; other projects reuse approval evidence and enforcement while defining their own approvers and thresholds (`_evidence/g3.md#3. 011 definitions of the A-items`).
- **Named CIS component(s):** `Decision Rules + Human Task + Agent Bridge (NDP-8311) + N-01 gate tokens` → Fit: `Partial` (Decision Rules + Human Task handle internal staff routing, and Agent Bridge NDP-8311 provides durable quote outcomes/versioning/outbox, but reuse for external micro-SMB owners and MyCTO commit-boundary semantics is unproven).
- **Exists:**
  - Dev Studio Decision Rules with SPY title lookup and Human Task (`Cited`: `[C13]`, `[C34]`, `[C58]`).
  - Agent Bridge durable quote outcomes, pending binding checks, quote versioning, and outcome outbox (NDP-8311 UAT quality report; `Cited`: `_evidence/g3.md#4. 011 platform gaps`).
- **Missing / unproven:**
  - Unproven: Direct reusability of Agent Bridge NDP-8311 across MyCTO's channels for external micro-SMB owners (`Local doc`: `_evidence/g3.md#4. 011 platform gaps`).
  - Missing: Standard server-side commit-boundary enforcement preventing adapter execution without current approved case state, single-consumption tokens, and offer-drift denial (`Local doc`: `_evidence/g3.md#4. 011 platform gaps`, D-26).
  - Missing: Business thresholds, approver roster, and Finance sign-off on exact-match remittance (P-08, P-33; `Local doc`: `_evidence/common.md#Problems`).
- **End-user-direct covered:** `No` (Decision Rules + Human Task target internal staff; external SMB owner spend approval bound to an immutable offer without a reseller PO is not native).
- **Status verdict:** `Needs extension` (Credible building blocks exist—Decision Rules, Human Task, Agent Bridge NDP-8311—but Architecture + Agent Bridge/Workflow + Security must prove NDP-8311 reuse or extend it into a reusable A3 approval-evidence and commit-boundary contract).
- **% present:** `40%`
- **Extension:** `M` · `50–85h` · builder `both` (CIS Architecture + Agent Bridge/Workflow + Security: 30–50h for shared A3 approval-evidence contract, NDP-8311 reuse/extension, and commit-boundary enforcement; MyCTO pod: 20–35h for Sam/Maria offer binding, duplicate/drift negative tests, and channel handoff).
- **Foundry delta:** Action submission criteria check user/parameter conditions, but immutable offer-version binding, concurrency control, and decoupling human approval from service-owned Automate execution must still be built (`research/foundry/02_aip_automate_apps_governance.md#6. Submission criteria and human approvals`); same `Needs extension` status.
- **Consistency:** HTML A-table (maps to G3-05 `Needs extension`) / 011 `Architecture-led standard + proof (A3)` / CBA `Extend (Policy 40–60h + R1/R3 gate wiring)` → consistent.
- **Confidence:** `H`

### A8 Evidence, observability and incident response
- **Claimed:** shared capability "Evidence, observability and incident response" · status none in HTML A-table (C-rows: G3-06 `Needs extension`, G3-07 `Exists`) · A-item `A8`
- **Required capability:**
  - Publish correlation fields, approved redaction and evidence storage, access/retention rules, cross-service trace lookup, alert routing, replay/restore expectations, and incident escalation (`_evidence/g3.md#3. 011 definitions of the A-items`).
  - First MyCTO proof: trace one renewal end to end, including approval, downstream operation, reconciliation, and authorized evidence review; future projects reuse the same data contracts and operational integrations (`_evidence/g3.md#3. 011 definitions of the A-items`).
- **Named CIS component(s):** `log-service + Grafana/VictoriaMetrics + Alert Center + Ops Center + new N-10 audit service` → Fit: `Partial` (Telemetry and alerting primitives exist, but the tamper-evident case evidence store [N-10] does not exist, AAD log enforcement is off by default [P-37], retention-vs-erasure is open [P-32], and no 24x7 security-incident handoff runbook exists [P-34]).
- **Exists:**
  - `log-service` traces and `Data_Change` audit logs (`Cited`: `[C19]`, `[C59]`, `[K16]`).
  - Grafana/VictoriaMetrics, Alert Center (SDK/REST/mail/MCP), and Ops Center (`Cited`: `[C20]`, `[C60]`, `[C61]`, `[C66]`).
  - Agent Builder Activity Logs, AI Gateway logs, and GSSO audit events (`Cited`: `[C8]`, `[C9]`, `[C55]`, `[C62]`, `[C64]`).
- **Missing / unproven:**
  - Missing: Unified append-only decision evidence store (N-10 `mycto-audit` is `New`, 56–80h; `Local doc`: `_evidence/g3.md#Audit log`, D-27).
  - Missing: 24x7 security-incident runbook and escalation to TD SYNNEX Services (only DACH subcontractor `Secuinfra` found; P-34; `Cited`: `[C65]`).
  - Missing: Standard PII/prompt redaction, legal retention classes, erasure-vs-audit policy (P-32), and enabled AI Gateway AAD log enforcement (P-37; `Cited`: `[C62]`).
  - Unproven: Named platform/product on-call handoff and replay/restore drills (`Local doc`: `_evidence/g3.md#4. 011 platform gaps`).
- **End-user-direct covered:** `N/A` (Internal governance/SRE plane, though direct end-customer PII/prompts heighten P-32 erasure and P-37 log-access exposure).
- **Status verdict:** `New shared build` (Telemetry/alerting exists at ~70%, but the tamper-evident evidence store [N-10] is a net-new build and the cross-service correlation/redaction/retention/24x7-incident contract does not exist).
- **% present:** `40%`
- **Extension:** `M` · `80–120h` · builder `both` (CIS Architecture + SRE/Security + Audit/Log Services: 56–84h per 011—38–54h Audit + 18–30h Monitoring/incident routing—plus AAD log enforcement and 24x7 runbook; MyCTO pod: 24–36h for MyCTO emitters, SLIs, and end-to-end renewal trace proof).
- **Foundry delta:** Foundry provides Workflow Lineage, AIP observability, Data Health, and Action logs (successful actions only), but still requires custom intent/failure records, retention/erasure governance, and verified Azure Monitor export (`research/foundry/02_aip_automate_apps_governance.md#10. Observability, audit and data health`); `Needs extension` on Foundry.
- **Consistency:** HTML A-table (maps to G3-06 `Needs extension` and G3-07 `Exists`) / 011 `Architecture-led standard + proof (A8)` / CBA `Audit New (56–80h) + Monitor Extend (26–42h)` → flag: HTML marks Observability `Exists` and Audit `Needs extension`, understating CBA's `New` + `Extend` and 011's 56–84h shared A8 Governance build.
- **Confidence:** `H`

### A9 Release and AI evaluation baseline
- **Claimed:** shared capability "Release and AI evaluation baseline" · status none in HTML A-table (orphaned: zero C-rows carry an `(A9)` tag) · A-item `A9`
- **Required capability:**
  - Supported DEV/UAT/PROD paths, versioning and rollback for workflow/model/tool configuration, representative test identities, and a shared conformance suite for tenancy, tool permissions, release/recovery, and safe output (`_evidence/g3.md#3. 011 definitions of the A-items`).
  - First MyCTO proof: gate the first rollout with a deployment/restore drill and common negative cases (including two-end-customers-under-one-account negative tests); other AI teams run the same controls with their domain fixtures (`_evidence/g3.md#3. 011 definitions of the A-items`).
- **Named CIS component(s):** `Dev Studio DP/DO + OneTool NDP + (missing) shared AI evaluation & conformance harness` → Fit: `Partial` (DP/DO and NDP deployment statements exist for internal CIS services, but there is no documented external-app release standard [P-42], no stateful in-flight case rollback drill, and no shared CIS offline AI evaluation harness [P-11]).
- **Exists:**
  - Dev Studio DP/DO deployment workflow with two-approver governance and OneTool NDP production deployment statements with risk tables (`Cited`: `[C23]`, `[C25]`, `[C55]`, `[C62]`).
  - Manual post-deploy Agent Builder "Test" mode in DEV/UAT (`Cited`: `[C8]`).
- **Missing / unproven:**
  - Missing: Shared offline AI evaluation and red-team conformance harness; Agent Builder only supports manual Test after deploy in DEV/UAT (P-11; `Cited`: `[C8]`, `Local doc`: `_evidence/common.md#Problems`).
  - Missing: Documented release/hosting standard for external customer-facing apps on P1 (LEAP went live as a non-P1 exception; P-42; `Cited`: `[C71]`).
  - Missing: Shared two-end-customers-under-one-account negative conformance suite, representative test identities, and stateful in-flight case rollback/restore drill (`Local doc`: `_evidence/g3.md#4. 011 platform gaps`).
  - Unproven: UAT LLM budget headroom ($50/client/month default will block automated eval and load runs unless raised; P-07; `Cited`: `[C11]`).
- **End-user-direct covered:** `No` (No external-app release standard [P-42] and no multi-end-customer-under-one-account conformance fixtures exist today).
- **Status verdict:** `New shared build` (While DP/DO and NDP deployment statements exist for internal services, the offline AI evaluation harness, stateful workflow rollback/restore baseline, external-app release template, and multi-tenant conformance suite do not exist in CIS and must be built once under A9).
- **% present:** `30%`
- **Extension:** `M` · `60–110h` · builder `both` (CIS Architecture + Dev Studio/Release Engineering + AI Quality/Security: 40–70h for external-app release/rollback standard, shared offline eval harness, and multi-tenant conformance suite; MyCTO pod: 20–40h for Sam/Maria eval fixtures, synthetic test identities, and first deploy/restore drill).
- **Foundry delta:** Foundry includes native AIP Evals for chatbot/Logic testing, reducing the eval-harness build, though external OSDK hosting approval and multi-tenant/stateful-recovery conformance tests still require `Needs extension` (`research/foundry/02_aip_automate_apps_governance.md#3. AIP Evals`, `#8. OSDK, hosting and external identity`).
- **Consistency:** HTML A-table (defines A9, but zero C-rows are tagged `(A9)`) / 011 `Architecture-led standard + proof (A9 across Governance regional allowance 32–48h, Guardrails 24–36h, Portal, Isolation)` / CBA `Governance regional security/obs 44–66h + offline eval in R1 + cross-tenant suite in R5` → flag: A9 is orphaned in the HTML C-array despite G3-08 claiming "evaluation" and 011 allocating major A9 hours.
- **Confidence:** `H`

## Section 3: Summary table

| ID | Component | HTML status | Your status | Fit | % present | Size | Hours | Builder | EU-direct | Conf |
|---|---|---|---|---|---:|---|---|---|---|---|
| G3-01 | Identity & SSO | Needs extension | Needs extension | Partial | 50% | M | 40–80h | both (Identity/GSSO + Customer Master + AI/MCP Gateway, MyCTO pod) | No | H |
| G3-02 | Consent registry | New shared build | New shared build | Right | 10% | M | 60–100h | both (CIS Architecture + Privacy + Knowledge Service, MyCTO pod) | No | H |
| G3-03 | Tenant isolation | New shared build | New shared build | Partial | 20% | M | 50–85h | both (CIS Architecture + Platform/Gateway, MyCTO pod) | No | H |
| G3-04 | Secrets | Exists | Needs extension | Right | 80% | S | 10–20h | both (API Service team apiservice, MyCTO pod) | N/A | H |
| G3-05 | Policy & approvals | Needs extension | Needs extension | Partial | 40% | M | 40–70h | both (CIS Architecture + Agent Bridge/Workflow + Security, MyCTO pod) | No | H |
| G3-06 | Audit | Needs extension | New shared build | Partial | 30% | M | 56–90h | both (CIS Architecture + Audit/Log Services + Security, MyCTO pod) | N/A | H |
| G3-07 | Observability | Exists | Needs extension | Partial | 70% | S | 20–35h | both (SRE/Security + AI Gateway + Architecture, MyCTO pod) | N/A | H |
| G3-08 | AI guardrails | Needs extension | Needs extension | Partial | 40% | M | 40–65h | both (AI Gateway + AI Quality/Security, MyCTO pod) | Partial | H |
| G3-09 | Payment & tax (in Commerce Backbone) | Exists | Needs extension | Partial | 50% | M | 40–75h | both (Finance/AR + Payment/Tax owners, MyCTO pod) | Partial | H |
| G3-10 | TD SYNNEX Commerce Backbone (Q2C) | Exists | Needs extension | Partial | 60% | M | 50–90h | both (Customer Master + Commerce/Q2C + Credit + FinOps, MyCTO pod) | No | H |
| G3-11 | Stellr (Digital Bridge) | Exists | Needs extension | Partial | 70% | S | 20–40h | both (Stellr / Digital Bridge owners, MyCTO pod) | No | H |
| G3-12 | Vendors & distribution | External / deferred | External / deferred | Right | 50% | S | 6–10h | both (Vendor Management + Operations, MyCTO pod) | No | H |
| G3-13 | Customer M365 tenant | External / deferred | External / deferred | Right | 80% | None | 0h | Customer-owned | Partial | H |
| G3-14 | On-site & partners | External / deferred | External / deferred | Right | 0% | None | 0h | TD SYNNEX Services / Venture team | No | H |
| A1 | Tenant, actor and workload authorization | (A-table) | New shared build | Partial | 30% | L | 130–200h | both (CIS Architecture + Identity/Gateway + Customer Master, MyCTO pod) | No | H |
| A3 | Bound approvals and safe action execution | (A-table) | Needs extension | Partial | 40% | M | 50–85h | both (CIS Architecture + Agent Bridge/Workflow + Security, MyCTO pod) | No | H |
| A8 | Evidence, observability and incident response | (A-table) | New shared build | Partial | 40% | M | 80–120h | both (CIS Architecture + SRE/Security + Audit/Log Services, MyCTO pod) | N/A | H |
| A9 | Release and AI evaluation baseline | (A-table) | New shared build | Partial | 30% | M | 60–110h | both (CIS Architecture + Dev Studio/Release + AI Quality/Security, MyCTO pod) | No | H |

## Section 4: Cross-cutting findings

### Wrong or misleading "shared capability" descriptions
- **G3-09 Payment & tax:** Claims "Hosted payment capture, tax, invoice services" as `Exists`, implying a ready-to-use external portal checkout with authorize-at-approval and capture-at-ship. In reality, `credit-cc` only documents cron/order billing and stored-card tokenisation (`[K24]`), hosted portal capture and split auth/capture are unproven, remittance matching does not exist (P-09), and payment method/PCI ownership are still open (P-43).
- **G3-06 Audit:** Claims "Logs and evidence store (A8)" as `Needs extension`, implying an evidence store already exists. CIS only has four disconnected operational log silos; the tamper-evident case evidence store (`N-10`) is a net-new build (56–80h in CBA; 38–54h Architecture in 011).
- **G3-08 AI guardrails:** Claims "Safety filters, evaluation", bundling existing AI Gateway input safety filters with an offline AI evaluation harness that does not exist in CIS (P-11) and an unbuilt deterministic claims/price validator (P-35).
- **G3-02 Consent registry and G3-06 Audit:** Both list "New MyCTO ..." in the HTML "Runs on" column while claiming shared A4/A8 capabilities, creating ambiguity over whether Architecture or the MyCTO pod owns the reusable service.

### Components missing from the table (or orphaned)
- **A9 Release and AI evaluation baseline is orphaned:** Defined in the HTML A-table, yet zero component rows carry an `(A9)` tag. External-app P1 release/hosting standards (P-42), stateful workflow rollback, and the shared offline AI evaluation harness (P-11) have no component row.
- **Remittance-matching service (`N-04`):** Missing from the External/Governance rows despite being required by Billing & Settlement (P-09) and being the only open exception to the mandatory human-gate rule (P-08, D-09).
- **24x7 Security-incident response / SOC hand-off:** Referenced in Policy & approvals and Observability, but no CIS runbook or US owner exists (only a DACH subcontractor `Secuinfra`, P-34).
- **Programme-level security deliverables:** Cross-region threat model, external pen test, quarterly access recertification, and NDP release sign-off (32–48h in CBA; 44–66h in 011's Governance regional allowance) have no row in the HTML table.

### Double counting
- **G3-09 Payment & tax vs G3-10 Commerce Backbone (Q2C):** HTML splits Payment & tax out as a separate row, whereas CBA and 011 combine them into one `TD SYNNEX commerce & billing` line (60–96h). Separating them risks double-counting integration and contract hours.
- **G3-13 Customer M365 tenant vs G3-11 Stellr vs Integration (N-07) & Governance (N-09):** 011 explicitly flags that CBA's 28–42h for GDAP template, retry/throttling, offboarding, and two synthetic test tenants overlaps Integration and Governance.
- **G3-03 Tenant isolation and G3-06 Audit across regions:** CBA's Governance rows (28–42h isolation; 56–80h audit) exclude 22–34h of per-API isolation and 32–46h of audit emitters counted in R1–R3.
- **G3-08 AI guardrails vs R1 eval harness:** Red-team evaluation work is split between AI Core's offline eval harness (R1) and Governance's AI guardrails (R5, 8–12h).

### Systematic over-statement of "Exists"
- **Zero of 5 HTML `Exists` claims in G3 survive validation.** Every single component marked `Exists` (`G3-04 Secrets`, `G3-07 Observability`, `G3-09 Payment & tax`, `G3-10 Commerce Backbone`, `G3-11 Stellr`) actually requires `Needs extension` under the brief's criteria (<=16h shared work, no contract change, end-user-direct covered).
- **Root cause — reseller-vs-end-user blind spot:** G3-09, G3-10, and G3-11 exist for TD SYNNEX's **reseller** business, so the HTML labels them `Exists` even though its own "End-user-direct" column documents the missing direct-to-SMB contracts (P-03, P-21, P-43, P-47, P-22, P-26). For G3-04 and G3-07, `Exists` hides concrete platform gaps: unproven Aggregate-script Vault access (P-36), off-by-default AI Gateway AAD log enforcement (P-37), and no 24x7 security-incident runbook (P-34).
- **Under-stated `External / deferred` MVP work:** Labeling G3-12 (`Vendors & distribution`) and G3-13 (`Customer M365 tenant`) as `External / deferred` is technically right for the external systems themselves, but obscures 50–76h of in-scope MVP CBA work (catalog allow-list rule, drop-ship contract, GDAP role template, CSP onboarding, synthetic test tenants) and the commercial blocker on vendor direct-resale rights (P-44).

### Items that hold up
1. **G3-01 Identity & SSO (`Needs extension`):** Correctly recognizes that `login-portal`/GSSO/Entra exist for staff and resellers while the micro-SMB end-customer account type does not (P-30).
2. **G3-02 Consent registry (`New shared build`):** Correctly reflects that CIS has no consent store (`[K17]`) and direct end-customer consent/revocation must be built new under A4.
3. **G3-03 Tenant isolation (`New shared build`):** Correctly reflects that CIS has no native per-customer isolation (P-14) and requires a new shared A1 authorization/enforcement contract (more accurate than CBA's `Extend`).
4. **G3-04 Secrets (`Fit: Right`, 80% present):** CIS Vault is a real, mature secret store with owner isolation, expiry alerts, and Java/Python SDKs; only Aggregate-script runtime binding (P-36) needs proof.
5. **G3-05 Policy & approvals (`Needs extension`):** Correctly captures that Decision Rules and Human Task exist for internal staff while external owner spend approval bound to an exact offer requires extension under A3.
6. **G3-08 AI guardrails (`Needs extension`):** Correctly recognizes that AI Gateway Prompt Shield/Text Analyze exist while groundedness/claims validation (P-35) and shared evaluation do not.
7. **G3-14 On-site & partners (`External / deferred`):** Correctly reflects that no US on-site dispatch API or partner network exists (P-46) and should stay deferred for MVP/pilot.
