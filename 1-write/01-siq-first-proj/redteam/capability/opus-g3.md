---
tags:
  - fde
  - mycto
  - redteam
model: opus
group: G3
updated: 2026-12-07
---
# Opus capability red team: G3

Sources used: `cap\_evidence\g3.md`, `cap\_evidence\common.md`, `diagrams\P7v2_cis_architecture_spec.md#Platform controls & governance strip`, `proj\redteam\002-synthesis-platform.md`. All [C##]/[K##] are "captured by an earlier run, not re-verified". Hours below are shared-side only unless stated.

## Section 1: Component assessments

### G3-01 Identity & SSO
- **Claimed:** shared capability "Identity and SSO" · status Needs extension · A-item A1 (via A-table)
- **Required capability:**
  - A sign-in identity for a micro-SMB owner/operator who is not a reseller user, with self-service or invited sign-up, MFA, recovery and revocation (P7v2#Connections route 2, 29; P7v2 OPEN 1).
  - A token that carries an end-customer `tenantRef` and a role (owner / approver / member), so the BFF, orchestrator and gates can tell Sam's owner from Sam's operator (g3.md#Entra ID: identity & SSO, N-06 ext).
  - Mapping of a Teams user (customer Entra object) to the same binding (P-39; P7v2 OPEN 2).
  - Staff identity (GSSO -> Entra AD + SPY roles) and per-agent/per-service workload identities (D-06, P-04; P7v2 OPEN 12).
- **Named CIS component(s):** login-portal / GSSO / Foundry OAuth -> Fit: Partial (right platform for external sign-in, but the end-customer account type and tenantRef claim do not exist)
- **Exists:**
  - login-portal OAuth2/OIDC with refresh-token rotation, reuse detection, RFC 7009 revocation (Cited: [C55])
  - GSSO account store for external apps (ECX, Digital Bridge, Connector Bridge); internal users to Entra AD (Cited: [C54])
  - /api JWT and /public/api SSO + SPY filter service protection (Cited: [C53])
  - GSSO audit events (password, MFA, access) (Cited: [C64])
  - MCP tenant/user extraction from JWT (NDP-7270) and token audience work (NDP-8148) (Cited: 011 platform gaps, g3.md#4)
  - SPY roles for staff approvers and operators (Cited: [C53]; Local doc: g3.md work items)
- **Missing / unproven:**
  - Missing: end-customer (micro-SMB owner) account type; GSSO test scenarios only cover reseller and EC user accounts tied to reseller customer accounts (Cited: [C54]; P-30)
  - Missing: tenantRef/role claim on tokens; requires a login-portal/GSSO token-semantics change, not app config (Local doc: g3.md work item "tenantRef claim on tokens"; 011 "Platform owns token semantics")
  - Unproven: MCP OAuth2 flow for external users is "in coding" (Cited: [C55])
  - Unproven: per-agent AI Gateway / MCP client IDs (P-04, D-06)
  - Unproven: Teams identity mapping (P-39)
  - Unproven: external P1 ingress is only by exception (LEAP) (P-42; PLAT-08)
- **End-user-direct covered:** No (the only external account types are reseller-anchored; the CBA's own effort note says it grows to L if GSSO cannot create non-reseller accounts)
- **Status verdict:** Confirmed Needs extension, proof needed. Escalates to New shared build if GSSO cannot host a non-reseller account type (CBA Effort note).
- **% present:** 40%
- **Extension:** L · 100-220h · builder both: IT Service API team (login-portal/GSSO) ~55% for account type, tenantRef/role claim, revocation-on-role-change; Architecture ~20% for the A1 identity contract; MyCTO pod ~25% for onboarding binding and SPY role config. 011 allocates only 28-44h Architecture + 6-10h MyCTO, which assumes the principal already exists.
- **Foundry delta:** worse: Foundry external-user sign-up/consumer mode for 10k-100k micro-SMB users is unverified (PLAT-01); the owner would still need a CIS identity for commerce.
- **Consistency:** HTML Needs extension / 011 Configure + New MyCTO + Extend shared / CBA Extend -> consistent on label; flag: 011 hours (34-54h total) price a configure job for what is an account-type change owned by another team.
- **Confidence:** M

### G3-02 Consent registry
- **Claimed:** shared capability "Purpose and grant records, revocation (A4)" · status New shared build · A-item A4
- **Required capability:**
  - Record which owner agreed to which purpose (tenant access, transcript ingest, proactive monitoring, contact), terms version, expiry and evidence (g3.md N-09).
  - Deny-by-default check before every data use: orchestrator step, Assembler slice, memory ingest ("Meeting consent verified first; else nothing ingested", CBA Consent card).
  - Revocation that stops ingestion, terminates GDAP and erases derived data across stores (D-24; P-16).
  - Consent captured from the end customer directly, not inherited from a reseller agreement.
- **Named CIS component(s):** New MyCTO consent registry / Consent objects -> Fit: Partial (the HTML names a MyCTO-scoped store while labelling it shared; only the GDAP part has a shared home in Stellr)
- **Exists:**
  - GDAP create / list / terminate via Stellr (tenant-access consent only) (Cited: [C44])
  - CRUD Service and Aggregate patterns to build a registry on, with automatic change audit (Cited: [C30])
  - Access controls: SPY roles, Skills tool allow-lists, AI Gateway per-agent data scoping (Cited: [C53][C8][C62])
- **Missing / unproven:**
  - Missing: any consent registry or consent API in CIS (Cited: [K17]; only EMEA marketing permissions in SAP CRM)
  - Missing: consent purposes, terms and lawful basis (P-31)
  - Missing: delete/purge on Knowledge Service, so revocation cannot erase transcripts/memory (Cited: [C27][K12]; P-16)
  - Unproven: a shared owner. N-09 is named `mycto-consent-registry` with MyCTO purposes, and only the MyCTO orchestrator may write (g3.md N-09 table)
- **End-user-direct covered:** No (nothing exists; GDAP consent is given by the customer's Global Admin to TD SYNNEX as partner, which is a tenant grant, not a purpose record)
- **Status verdict:** Confirmed New shared build, with a flag: as designed and funded it is Venture-only. It only becomes shared if Privacy/Architecture own the purpose model and the revocation-propagation contract (011 allocation gives Architecture 34-50h for "common purpose grants").
- **% present:** 10%
- **Extension:** M · 80-140h · builder both: Privacy/Legal + Architecture ~35% (purpose taxonomy, revocation contract, erasure across stores), MyCTO pod ~65% as first implementer (CRUD model, check endpoint, GDAP mirror). Excludes the Knowledge Service delete API (P-16), which is a separate platform build.
- **Foundry delta:** same build as Ontology objects plus Actions; erasure across dataset history, derived datasets and action log is harder and unproven (PLAT-05).
- **Consistency:** HTML New shared build / 011 New MyCTO / CBA New (N-09 mycto-*) -> flag: HTML says shared, 011 and CBA scope it to MyCTO; no shared owner named anywhere.
- **Confidence:** M

### G3-03 Tenant isolation
- **Claimed:** shared capability "Authorization contract and enforcement (A1)" · status New shared build · A-item A1
- **Required capability:**
  - Two micro-SMBs under one house account can never see each other's profile, inventory, memory, cases, evidence or credentials (011 A1 proof; P7v2 strip 3).
  - tenantRef taken only from token or case, checked on every resource, including async jobs, Ops Console views, files and logs (g3.md Tenant isolation work items).
  - Downstream CIS calls (Stellr, credit-cc, order, tracking) scoped to the right end customer, not just the reseller.
- **Named CIS component(s):** tenantGuard shared check / object policies + markings -> Fit: Partial (right concept for MyCTO-owned stores; does not reach downstream CIS services, which scope by company/reseller/custNo)
- **Exists:**
  - MCP parameterHandler injects custNo from the token (Cited: [C9]; D-07)
  - AI Gateway customer-data-access AGGREGATE rule as precedent (Cited: [C31])
  - AI Gateway logs owner-isolated; 12 cross-tenant scenarios returned empty (Cited: [C62])
  - CIS stores isolate by company/region namespace (Cited: [C28][C27]; P-14)
- **Missing / unproven:**
  - Missing: any end-customer-level isolation primitive; CIS isolates per company, not per customer (P-14)
  - Missing: tenantGuard itself (new contract, include and filter) and the end-to-end cross-tenant suite (Local doc: g3.md work items)
  - Missing: tenantRef claim (depends on G3-01)
  - Unproven: queryForm exposure on CRUD services (P-20)
  - No OPEN item tracks it on P7v2 (PLAT-25)
- **End-user-direct covered:** No (separating end customers inside one house account is exactly what no CIS service does)
- **Status verdict:** Confirmed New shared build for the house-reseller model. Conditional: if P-21 gives each micro-SMB its own CIS customer number ([K22] customer-service create), the existing custNo scoping applies downstream and this drops to Needs extension. The HTML should state that condition.
- **% present:** 20%
- **Extension:** M · 70-120h · builder both: Architecture + MCP/Gateway framework owners ~55% (reusable guard include/filter, conformance suite usable by other products), MyCTO pod ~45% (resource bindings, two-tenant journey tests). 011 shows 24-36h Architecture + 4-6h MyCTO, which only buys a narrow helper.
- **Foundry delta:** object security policies + markings exist, but don't carry through Functions, OSDK outputs or writebacks, and marking-per-customer scale is unverified (PLAT-02).
- **Consistency:** HTML New shared build / 011 Conditional shared / CBA Extend -> flag: three different labels; the CBA sizes it as Extend (28-42h) while the HTML calls it a new shared build.
- **Confidence:** M

### G3-04 Secrets
- **Claimed:** shared capability "Secret store" · status Exists · A-item none (011 maps Vault to A5/A9)
- **Required capability:**
  - Store Stellr, Partner API, Graph, AI Gateway/MCP client secrets and service keys, one vault detail per identity (D-25).
  - Read them from every MyCTO runtime, including Aggregate scripts (N-05, N-07, N-08) (P-36; P7v2 OPEN 21).
  - Expiry and rotation.
- **Named CIS component(s):** CIS Vault / Data Connection credentials -> Fit: Right
- **Exists:**
  - CIS Vault on Azure Key Vault / HashiCorp, on-prem Kubernetes, admin and key tools, P1 Vault Services APIs (Cited: [C56])
  - Owner isolation: owners see only their vault details (Cited: [C57])
  - Expiry reminder mail; Java/Python SDK; inbound API; test-as blocked (Cited: [C56])
  - AI Gateway and outbound-ai-proxy already read credentials from it (Cited: [C62][C31])
- **Missing / unproven:**
  - Unproven: Aggregate-script access to vault details (P-36)
  - Missing: KB documentation (Cited: [K18]), so the API contract is Confluence-only
- **End-user-direct covered:** N/A (no customer secrets held in MVP; D-19)
- **Status verdict:** Confirmed Exists. If P-36 fails and apiservice must add a script binding, that slice becomes Needs extension (S); MyCTO can avoid it with a small Java host.
- **% present:** 90%
- **Extension:** None · 0-16h · builder MyCTO pod (vault request, inventory, rotation drill). Contingency S 16-40h for apiservice if a script binding is needed.
- **Foundry delta:** same: Data Connection source credentials exist; no gap.
- **Consistency:** HTML Exists / 011 Configure (Extend shared only if P-36) / CBA Reuse -> consistent.
- **Confidence:** H

### G3-05 Policy & approvals
- **Claimed:** shared capability "Rules engine, approval evidence (A3)" · status Needs extension · A-item A3
- **Required capability:**
  - The SMB owner approves spend against the exact, immutable offer (offer hash, tax, total), single use, from any channel (P7v2 route 29; D-26, D-33).
  - Separate operator and owner decisions for Sam; denial after offer drift; correct outcome on duplicate approval (011 A3 proof).
  - Routing of staff exceptions (credit, margin, refund, manual fulfilment, on-site) to named TD SYNNEX approvers with thresholds (CBA gate table).
  - Evidence of who approved which version, purpose, scope, expiry and result, re-checked at the commit boundary.
- **Named CIS component(s):** Decision Rules + Human Task / Action submission criteria -> Fit: Partial (both are staff-side tools: Decision Rules resolve approvers from SPY by title, Human Task is an internal work queue; neither models an external end-customer approver)
- **Exists:**
  - Decision Rule component with cumulative tiers and SPY title approver lookup (Cited: [C58][C34])
  - Human Task node and governance guidance (Cited: [C13][C14])
  - Dev Studio deployment approval for rule changes (Cited: [C23])
  - Agent Bridge NDP-8311: durable quote outcomes, pending binding checks, quote versioning, outcome outbox (Cited: 011 platform gaps, NDP-8311 UAT report)
  - Agent Bridge approval threshold and Quote Preview (Cited: [C7])
- **Missing / unproven:**
  - Missing: an external-actor approval primitive; the owner gate is the MyCTO N-01 gate token (Local doc: CBA gate table "Defined (R1)")
  - Missing: thresholds and approver roster (P-33; PLAT-37)
  - Unproven: whether NDP-8311 outcome primitives can be reused outside the reseller Agent Bridge audience and release (011 "Direct reuse depends on release, audience and execution semantics")
  - Unproven: Human Task resume after multi-day waits; D-04 forbids parking long waits in Human Task (Cited: [C14])
  - Missing: security-incident gate route (P-34)
- **End-user-direct covered:** No (staff routing is covered; the end-customer owner approval is a MyCTO build on top)
- **Status verdict:** Confirmed Needs extension, proof needed on NDP-8311 reuse.
- **% present:** 40%
- **Extension:** M · 60-120h · builder both: Agent Bridge/Workflow + Architecture ~60% (adopt or generalise the outcome/evidence primitive, single-consumption and reauthorization semantics, reference tests), MyCTO pod ~40% (gate catalogue, three decision rules, boundary tests). 011 shows 22-34h Architecture.
- **Foundry delta:** Action submission criteria and immutable Approval objects fit well (P6v2 Approve Offer -> Approval -> Execute), but the external owner still needs a Foundry identity (PLAT-01).
- **Consistency:** HTML Needs extension / 011 Configure + New MyCTO + Conditional shared / CBA Extend -> consistent.
- **Confidence:** M

### G3-06 Audit
- **Claimed:** shared capability "Logs and evidence store (A8)" · status Needs extension · A-item A8
- **Required capability:**
  - One ordered, tamper-evident timeline per case linking agent requests, AI Gateway calls, gate decisions with rule version, and downstream IDs (D-27).
  - Retention classes, redaction at end of retention, erasure compatibility (P-32).
  - Authorised evidence review for Ops and auditors, with reads audited.
- **Named CIS component(s):** New MyCTO audit service + platform logs / Action log + intent records -> Fit: Partial (the platform logs are the right inputs; the evidence store itself is a MyCTO build)
- **Exists:**
  - log-service trace assembly (workflow, HTTP, event spans) (Cited: [C19])
  - Data Capture before/after snapshots and Data_Change APIs (Cited: [C59][K16])
  - CRUD Service automatic audit log (Cited: [C30])
  - Agent Builder Activity Logs: Request ID, tool, input, output (Cited: [C8])
  - AI Gateway prompt and guardrail logs (Cited: [C9][C62])
  - GSSO audit events (Cited: [C64])
- **Missing / unproven:**
  - Missing: per-case ordered, tamper-evident evidence store (Cited: g3.md Audit card "None of these gives one ordered, tamper-evident timeline")
  - Missing: shared correlation contract and approved redaction standard (011 A8 definition)
  - Missing: retention periods and legal basis for keeping evidence vs erasure (P-32)
  - Unproven: MongoDB as an acceptable append-only store (CBA effort assumption)
  - Unproven: AI Gateway log AAD enforcement on (default off) (Cited: [C62]; P-37)
- **End-user-direct covered:** N/A (internal)
- **Status verdict:** Confirmed Needs extension for the shared side (platform logs exist; correlation, retention and integrity primitives need an owner). Flag: the HTML "Runs on" names a new MyCTO service, which the CBA labels New; that part is Venture-only and should not be counted as shared.
- **% present:** 40%
- **Extension:** M · 50-90h shared · builder Audit/Log Services + Security ~80%, Architecture ~20% (correlation fields, retention class, immutable store option, redaction standard). The N-10 service (56-80h) is MyCTO pod work on top.
- **Foundry delta:** Action log records successes only, so custom attempt/failure records are needed (PLAT-31); otherwise similar.
- **Consistency:** HTML Needs extension / 011 New MyCTO + Extend shared / CBA New -> flag: CBA says New, HTML says Needs extension; both are right about different halves, and the table mixes them.
- **Confidence:** M

### G3-07 Observability
- **Claimed:** shared capability "Telemetry and alerting" · status Exists · A-item none in HTML (011 maps Monitoring to A8/A9)
- **Required capability:**
  - Traces, metrics, dashboards and alert routing for every MyCTO journey (CBA Monitor card).
  - A security-incident route for cross-tenant leaks or compromised credentials (chart "TD SYNNEX Services 24x7").
  - Standard PII/prompt redaction in logs and controlled access to prompt logs.
- **Named CIS component(s):** log-service, Grafana, Alert Center / AIP observability -> Fit: Right
- **Exists:**
  - log-service traces (Cited: [C19]); Grafana / VictoriaMetrics (Cited: [C20])
  - Alert Center SDK, REST, mail collector, MCP tools (Cited: [C60][C66])
  - Ops Center and Dev Studio alert mail (Cited: [C61][C18])
- **Missing / unproven:**
  - Missing: security-incident runbook/route; only a DACH SOC subcontractor was found (Cited: [C65]; P-34)
  - Missing: platform-standard redaction and cross-service propagation (011 Monitoring row: "belong to the platform")
  - Unproven: AAD log enforcement enabled for MyCTO clients; TestAs can view prompts otherwise (Cited: [C62]; P-37)
- **End-user-direct covered:** N/A (internal)
- **Status verdict:** Change to Needs extension. 011 allocates 18-30h of Architecture work (above the 16h "Exists" ceiling) and the security-incident hand-off needs Security / TD SYNNEX Services to create a contract that does not exist.
- **% present:** 70%
- **Extension:** S · 24-40h · builder SRE/Security + TD SYNNEX Services (incident route, redaction standard) and AI Gateway team (AAD enforcement config). MyCTO SLIs, dashboards and runbooks are venture work.
- **Foundry delta:** same gaps; AIP observability covers model calls but not the incident route.
- **Consistency:** HTML Exists / 011 Configure + New MyCTO / CBA Extend -> flag: HTML Exists vs CBA Extend.
- **Confidence:** M

### G3-08 AI guardrails
- **Claimed:** shared capability "Safety filters, evaluation" · status Needs extension · A-item none in HTML (011 maps to A5/A8/A9)
- **Required capability:**
  - Prompt-injection and harm filtering on every model call, including customer-supplied text (transcripts, email replies) (D-28).
  - "Verified facts vs assumptions": unsourced claims shown as assumptions; prices and quantities match the quote (CBA guardrails card).
  - Evaluation and red-team baseline before release, protecting non-expert buyers.
- **Named CIS component(s):** AI Gateway Guardrails + claims validator / AIP Evals -> Fit: Partial (filters are right; the validator is a MyCTO build; no shared evaluation service is named in CIS)
- **Exists:**
  - Prompt Shield and Text Analyze before the model call; DISABLED/AUDIT/ENFORCE per bot, client, model (Cited: [C62])
  - Custom rules and detection events (Cited: [C63][C10])
  - Per-client guardrail isolation (Cited: [C62])
- **Missing / unproven:**
  - Missing: groundedness / fact-check guardrail (Cited: [K19]; P-35)
  - Missing: shared AI evaluation harness on CIS; Agent Builder tests only after deploy in DEV/UAT (Cited: [C8]; P-11)
  - Unproven: guardrail coverage for the chosen engine path (AgentForge vs AI Workflow) and for tool outputs injected into prompts (PLAT-12; P-05)
- **End-user-direct covered:** Partial (input safety applies to any caller; nothing shared protects the buyer from a confident wrong recommendation)
- **Status verdict:** Confirmed Needs extension, proof needed on runtime coverage.
- **% present:** 50%
- **Extension:** M · 40-90h · builder AI Gateway team ~50% + AI Quality/Security ~50% (engine coverage proof, reusable eval/red-team harness, optional groundedness primitive). The claims validator (16-24h) and scenarios are MyCTO pod work.
- **Foundry delta:** better on evaluation (AIP Evals exists, Model knowledge); input-safety filter equivalent to Prompt Shield not evidenced locally.
- **Consistency:** HTML Needs extension / 011 Configure + New MyCTO + Extend shared / CBA Extend -> consistent.
- **Confidence:** M

### G3-09 Payment & tax (in Commerce Backbone)
- **Claimed:** shared capability "Hosted payment capture, tax, invoice services" · status Exists · A-item none (011 maps commerce to A3/A6)
- **Required capability:**
  - Hosted card capture on a MyCTO-facing page so card data never enters MyCTO (PCI out of scope) (D-38).
  - Authorise at owner approval, capture at shipment/activation, refund through a gate; authorised amount equals the approved offer (N-08 ext payment.*).
  - Exact tax on the offer before approval (D-39); invoices to the end customer.
  - End customer pays by card or terms instead of reseller credit; a merchant of record decided (P-43).
- **Named CIS component(s):** CIS credit-cc / payment-service, tax service -> Fit: Partial (credit-cc, FirstData and tax-service are the right services; "payment-service" in CIS is a paged remittance query [K5], not capture; the auth/capture split and hosted capture for a new external app are not shown)
- **Exists:**
  - creditcard-firstdata-service tokenisation and token deletion (Cited: [K24])
  - credit-cc bills stored cards by order and refunds (Cited: [K24])
  - Payment-gateway cards kept for a US end customer (NDP-9126 precedent) (Cited: [C83])
  - tax-service sales-order tax; P1 TAX API on Avalara rates (Cited: [K23][C79])
  - invoice-service (Cited: [K6])
  - PCI DSS obligations listed for the payment gateway (Cited: [C80])
- **Missing / unproven:**
  - Missing: decision on payment method, merchant of record, PCI ownership (P-43; PLAT-15)
  - Unproven: authorise-at-approval / capture-at-ship; the KB shows a bill-by-order cron, not a separate authorisation (Cited: [K24] endpoint list)
  - Unproven: hosted tokenisation embeddable in a new external P1 portal (P-42)
  - Unproven: tax for a ship-to before an order exists (tax-service is sales-order based, [K23])
  - Missing: remittance matching (N-04, P-09) for the "payment matched" step
- **End-user-direct covered:** Partial (card-on-file for an end customer has precedent [C83]; terms/credit for micro accounts and merchant-of-record do not)
- **Status verdict:** Change to Needs extension. The CBA rates commerce & billing Extend / Partial / L 60-96h, and 011 says "Conditional reuse ... Extend shared if commercial eligibility or payment contract is missing"; Finance/AR and the payment owner must prove auth, capture, reversal and reconciliation.
- **% present:** 50%
- **Extension:** M · 50-110h · builder both: Finance/AR + credit-cc/payments owner ~60% (auth/capture contract, hosted capture page pattern, PCI scope evidence), MyCTO pod ~40% (N-08 payment/tax calls). Excludes N-04 remittance matching (FinOps).
- **Foundry delta:** same; Foundry has no payment capability and must call the CIS rail through an external source, adding an egress and credential path.
- **Consistency:** HTML Exists / 011 Conditional reuse + Extend shared / CBA Extend (L) -> flag: HTML Exists conflicts with both.
- **Confidence:** M

### G3-10 TD SYNNEX Commerce Backbone (Q2C)
- **Claimed:** shared capability "Quote-to-cash" · status Exists · A-item none
- **Required capability:**
  - A customer account for a micro-SMB under the chosen model (direct account or end customer under a house reseller) (P-21, P-03).
  - Eligibility and credit for small direct accounts with no credit history (P-13).
  - Quote (acpop CPO), order, fulfilment and invoice records MyCTO can reference, distinguishable from reseller orders (D-20; [C50]).
  - Status and settlement events back to the orchestrator (P7v2 route 17).
- **Named CIS component(s):** TD SYNNEX core business -> Fit: Right (it is the Q2C system of record; the gap is the account model, not the component)
- **Exists:**
  - customer-service create customer master with credit, addresses, contacts; credit info queries (Cited: [K22][K1])
  - Digital Bridge end-customer create under a reseller (Cited: [C78])
  - acpop-service CPO create/flow, idempotent under CREATE_PO lock, poToSo (Cited: [K13])
  - order-service, tracking-service, invoice-service (Cited: [K4][K3][K6])
- **Missing / unproven:**
  - Missing: commercial account decision (P-21)
  - Missing: credit profile defaults / eligibility policy for micro accounts; live eligibility OPEN (P-03, P-13)
  - Unproven: Ion APIs may not tell reseller orders from end-customer orders (Cited: [C50])
  - Unproven: status/settlement event feeds (P7v2 OPEN 11, 16)
- **End-user-direct covered:** Partial (account creation exists; credit and eligibility for small direct accounts do not)
- **Status verdict:** Change to Needs extension, proof needed. Customer Master and Credit owners must define the micro-SMB account and credit contract (011 Eligibility & Credit allocates 12-20h Architecture for "reusable authorized credit and eligibility interfaces").
- **% present:** 60%
- **Extension:** M · 50-110h · builder Customer Master + Credit + Q2C/Ion owners ~70% (account model, default credit profile, end-customer order flag), MyCTO pod ~30% (N-08 account mapping). Overlaps G3-09; count the commerce allowance once.
- **Foundry delta:** same; the backbone stays in CIS.
- **Consistency:** HTML Exists / 011 Conditional reuse + Extend shared (commerce row) / CBA Extend (commerce & billing) -> flag: HTML Exists vs both.
- **Confidence:** M

### G3-11 Stellr (Digital Bridge)
- **Claimed:** shared capability "Cloud reseller platform: subscriptions, licences, GDAP" · status Exists · A-item none
- **Required capability:**
  - Hold M365 subscriptions for micro-SMBs bought directly from TD SYNNEX; change seats and renew (Sam) (D-20).
  - GDAP relationship with a least-privilege role template and a CSP relationship per tenant (D-37; P-47).
  - Reliable writes with readable completion status (P-22; P7v2 OPEN 18).
  - Seat-assignment events/signals (P7v2 route 18).
- **Named CIS component(s):** TD SYNNEX shared -> Fit: Partial (right platform, but reseller-scoped: paths carry {resellerNo} and the customer account is injected from the reseller token [C44])
- **Exists:**
  - Subscriptions create, changeSeats, renew; async operation status (Cited: [C44])
  - GDAP create / list / terminate; customer Microsoft roles; GDAP assignment (Cited: [C44][C76][C77])
  - End-customer create under a reseller (Cited: [C78])
  - Users, licences, roles, groups via lightweight user management (Cited: [X1])
- **Missing / unproven:**
  - Missing: a house reseller (or direct) account for micro-SMBs (P-21, P-47)
  - Unproven: write reliability; five Stellr-backed tools had zero happy-path success in a 2026-09-02 UAT retest, later passing with other data (Cited: [C45]; P-22)
  - Missing: per-user activity and Intune device data (P-26, P-23); these are API Service team Graph routes, counted in G2
  - Unproven: seat-assignment event feed (P7v2 OPEN 16)
- **End-user-direct covered:** Partial (works only if MyCTO acts as a house reseller; no direct end-customer mode)
- **Status verdict:** Change to Needs extension, proof needed (house-reseller set-up and a per-operation reliability matrix from the Stellr/Digital Bridge owners).
- **% present:** 60%
- **Extension:** M · 40-80h · builder Stellr/Digital Bridge owners ~70% (house reseller account, GDAP role template mapping, completion-status guarantees), MyCTO pod ~30% (read-back verification). Graph activity/device routes excluded (G2).
- **Foundry delta:** same; Stellr is reached from Foundry via an external source.
- **Consistency:** HTML Exists / 011 no own row (Customer M365 tenant row: Configure/validate) / CBA covered under Customer M365 tenant (Extend) and Integration N-07 -> flag: HTML Exists vs CBA Extend; no row anywhere carries Stellr's own hours.
- **Confidence:** M

### G3-12 Vendors & distribution
- **Claimed:** shared capability "Fulfilment" · status External / deferred · A-item none (011 maps to A6)
- **Required capability:**
  - Ship Maria's hardware bundle (Dell, Lenovo, Apple) and provision Microsoft licences (P7v2 External Systems; route 21).
  - Sell only SKUs TD SYNNEX may sell directly to an end customer (D-40; P-44).
  - Delivery evidence the case can rely on, including drop-ship (P-45).
- **Named CIS component(s):** External -> Fit: Partial (the vendors are external, but the "Fulfilment" capability MyCTO uses is TD SYNNEX order + tracking, which is internal and exists; resale rights have no owner)
- **Exists:**
  - tracking-service track info and delivery date; order-service (Cited: [K3][K4])
  - Stellr for Microsoft licences (Cited: [C44])
  - Decision Rules usable for a catalog allow-list (Cited: [C58])
- **Missing / unproven:**
  - Missing: resale-rights list or API (Cited: [K25]; P-44; PLAT-29)
  - Unproven: drop-ship delivery confirmation; vendor-direct orders show only "Completed / shipped" (Cited: [C81]; P-45)
  - Unproven: zero-touch device enrolment; only a DACH service found (Cited: [C41]; P-27)
- **End-user-direct covered:** No (vendor rights to sell to end customers directly are unknown)
- **Status verdict:** Confirmed External / deferred for the vendor party only. Flag: "deferred" is wrong for MVP, since Maria's bundle depends on it, and the label hides an MVP-blocking business dependency (P-44) and a TD SYNNEX-side owner gap (Vendor Management allow-list).
- **% present:** 50%
- **Extension:** S · 16-40h shared · builder Vendor Management (approved direct-sale SKU list) + Operations (drop-ship evidence definition); MyCTO pod builds the allow-list rule (CBA 22-34h).
- **Foundry delta:** same.
- **Consistency:** HTML External / deferred / 011 New MyCTO / CBA Extend -> flag: three labels; HTML implies no MVP work while 011 and CBA both carry 22-34h.
- **Confidence:** M

### G3-13 Customer M365 tenant
- **Claimed:** shared capability "–" · status External / deferred · A-item none
- **Required capability:**
  - The micro-SMB's tenant accepts a GDAP relationship with a least-privilege role set and a CSP relationship (D-37; P-24).
  - Users, licences (MVP), devices and activity (P-23, P-26) readable; approved changes only (P7v2 route 15).
  - Offboarding ends access; two synthetic UAT tenants.
- **Named CIS component(s):** Customer-owned -> Fit: Unclear (no shared capability named; the TD SYNNEX-side capability is Stellr GDAP, assessed in G3-11)
- **Exists:**
  - GDAP role list and assignment via Stellr (Cited: [C76][C77][C44])
  - Partner Center authorisation needs a customer Global Admin (Cited: [C41])
  - Graph throttling notes (Cited: [C38])
- **Missing / unproven:**
  - Unproven: micro-SMB owner knows/has the Global Admin to accept (P-24)
  - Missing: GDAP expiry/re-consent design (PLAT-17; Model knowledge: GDAP relationships max 2 years)
  - Missing: device and activity routes (P-23, P-26), counted in G2
- **End-user-direct covered:** N/A (customer-owned)
- **Status verdict:** Confirmed External / deferred (customer-owned). Flag: "deferred" is wrong; the Sam journey cannot start without tenant acceptance.
- **% present:** n/a (customer-owned; TD SYNNEX-side access path ~60%, see G3-11)
- **Extension:** None · 0h shared (TD SYNNEX-side work sits in G3-11 and G2 M365 connector; MyCTO onboarding UX 28-42h per CBA)
- **Foundry delta:** same.
- **Consistency:** HTML External / deferred / 011 Configure/validate + New MyCTO / CBA Extend (28-42h) -> flag: label implies no work; GDAP template, two-tenant tests and offboarding also appear in Integration and Governance (011 "Charge each once").
- **Confidence:** H

### G3-14 On-site & partners
- **Claimed:** shared capability "Field service" · status External / deferred · A-item none
- **Required capability:**
  - Manual dispatch of on-site work (e.g. device set-up for Maria) from the Ops Console with SLA and completion (D-41).
  - Local partner network later (chart "Jake: OPEN").
- **Named CIS component(s):** TD SYNNEX Services; partners later -> Fit: Unclear (only DACH Professional Services and an external Services Hub were found; no US on-site catalogue)
- **Exists:**
  - DACH Professional Services and Services Hub (Cited: [C82])
  - Human Task / AMIS queue to carry a manual dispatch (Cited: [C13][C48])
- **Missing / unproven:**
  - Missing: dispatch API, US on-site catalogue, partner contracts, insurance, SLAs (Cited: [C82]; P-46; P7v2 OPEN 20)
- **End-user-direct covered:** No (no US SMB-direct field service found)
- **Status verdict:** Confirmed External / deferred. Note the CBA gate roster still lists an "On-site work" gate, so the deferral should be stated as "manual, by exception" rather than absent.
- **% present:** 0%
- **Extension:** None · 0h shared for MVP (MyCTO pod 6-10h dispatch template)
- **Foundry delta:** same.
- **Consistency:** HTML External / deferred / 011 Defer / CBA Gap (manual) -> consistent.
- **Confidence:** M

## Section 2: A-item assessments

The HTML A-table carries no status column, so "Claimed" quotes the A-table row.

### A1 Tenant, actor and workload authorization
- **Claimed:** venture layer "MyCTO membership rules" · EU-direct "End-customer level under one house account; SMB owner/operator roles" · owner "CIS Architecture + Identity/Gateway + Customer Master" · status not labelled
- **Required capability:** 011 A1: standard subject and tenant claims, resource-to-tenant binding, delegated authority for users/service principals/jobs, explicit support roles, revocation, reusable backend enforcement and tests; proof with two end customers under one reseller plus Ops and a scheduled actor.
- **Named CIS component(s):** GSSO/login-portal, MCP JWT extraction, parameterHandler, AI Gateway RBAC -> Fit: Right (owners and primitives are the right ones; the end-customer level is what is missing)
- **Exists:**
  - JWT-derived MCP identity, tenant/user extraction (NDP-7270), token audience (NDP-8148) (Cited: 011 platform gaps)
  - custNo injection by parameterHandler (Cited: [C9])
  - AI Gateway multi-tenant RBAC, owner-isolated logs (Cited: [C62])
- **Missing / unproven:**
  - Missing: end-customer account type and tenantRef claim (P-30; G3-01)
  - Missing: reusable enforcement for MyCTO-owned stores (tenantGuard; G3-03)
  - Unproven: scheduled/workload actor identity and per-agent clients (P-04)
  - Missing: revocation semantics across member, provider grant and job principals (011 platform gaps)
- **End-user-direct covered:** No
- **Status verdict:** New shared build (primitives exist, but the end-customer authorization contract does not).
- **% present:** 30%
- **Extension:** L · 150-280h · builder both: Identity/GSSO + Gateway + Customer Master ~65%, Architecture ~15%, MyCTO pod ~20%. Includes G3-01 and G3-03 shared hours; do not add them again.
- **Foundry delta:** object policies + markings + external users all unproven at scale (PLAT-01, PLAT-02).
- **Consistency:** HTML A-table (no status) / 011 platform gap / CBA spread across Identity (Extend) and Tenant isolation (Extend) -> flag: HTML component rows call the A1 parts both Needs extension (G3-01) and New shared build (G3-03).
- **Confidence:** M

### A3 Bound approvals and safe action execution
- **Claimed:** venture layer "Thresholds, roster, gate definitions" · EU-direct "The end customer's owner approves spend (no reseller PO)" · owner "Architecture + Agent Bridge/Workflow + Security" · status not labelled
- **Required capability:** 011 A3: standard evidence for who approved which immutable action version, purpose, scope, expiry and result; reuse Agent Bridge outcome work; reference for scopes, approval handoff, concurrent decisions, current authorization at commit.
- **Named CIS component(s):** Decision Rules, Human Task, Agent Bridge outcome primitives (NDP-8311) -> Fit: Partial (Agent Bridge serves resellers; Decision Rules/Human Task serve staff)
- **Exists:**
  - Decision Rules with SPY approver lookup (Cited: [C58]); Human Task (Cited: [C13])
  - NDP-8311 durable quote outcomes, binding checks, versioning, outbox (Cited: 011 platform gaps)
  - acpop CREATE_PO idempotency lock (Cited: [K13])
- **Missing / unproven:**
  - Unproven: NDP-8311 reuse outside its audience/release
  - Missing: external owner as approver; roster and thresholds (P-33)
  - Unproven: downstream dedupe on Stellr writes (PLAT-27; P-22)
- **End-user-direct covered:** No
- **Status verdict:** Needs extension, proof needed.
- **% present:** 40%
- **Extension:** M · 60-120h · builder Agent Bridge/Workflow + Architecture ~60%, Security ~10%, MyCTO pod ~30%. Same hours as G3-05; count once.
- **Foundry delta:** Action criteria + Approval objects fit; external identity unproven.
- **Consistency:** HTML G3-05 Needs extension / 011 Conditional shared / CBA Extend -> consistent.
- **Confidence:** M

### A8 Evidence, observability and incident response
- **Claimed:** venture layer "Case evidence schema, SLIs" · EU-direct "–" · owner "Architecture + SRE/Security + Audit/Log" · status not labelled
- **Required capability:** 011 A8: correlation fields, approved redaction and evidence storage, access/retention rules, cross-service trace lookup, alert routing, replay/restore expectations and escalation.
- **Named CIS component(s):** log-service, Data_Change, Agent Builder logs, AI Gateway logs, Grafana, Alert Center -> Fit: Right
- **Exists:** traces, change capture, activity logs, guardrail logs, metrics, alerting (Cited: [C19][C59][C8][C62][C20][C60])
- **Missing / unproven:**
  - Missing: correlation contract, redaction standard, evidence store with retention/integrity (G3-06)
  - Missing: security-incident route (P-34)
  - Missing: retention vs erasure periods (P-32)
  - Unproven: replay/restore expectations for in-flight cases (011 platform gaps "External ingress, release and SRE")
- **End-user-direct covered:** N/A
- **Status verdict:** Needs extension.
- **% present:** 50%
- **Extension:** M · 80-120h · builder Audit/Log Services + SRE/Security ~75%, Architecture ~25%. Equals G3-06 + G3-07 shared hours; count once.
- **Foundry delta:** action log success-only (PLAT-31).
- **Consistency:** HTML G3-06 Needs extension and G3-07 Exists, both mapped to A8 -> flag: one A-item, two different statuses.
- **Confidence:** M

### A9 Release and AI evaluation baseline
- **Claimed:** venture layer "Eval scenarios, fixtures" · EU-direct "Two-end-customers-under-one-account negative tests" · owner "Architecture + Dev Studio/Release + AI Quality/Security" · status not labelled
- **Required capability:** 011 A9: supported DEV/UAT/PROD paths, versioning and rollback for workflow/model/tool configuration, representative test identities and a shared conformance suite for tenancy, tool permissions, release/recovery and safe output.
- **Named CIS component(s):** Dev Studio DP/DO, Agent Builder, AI Gateway Guardrails -> Fit: Partial (release paths exist; no shared AI evaluation or conformance suite)
- **Exists:**
  - Dev Studio DP/DO deployment and deployment approvals (Cited: [C23][C25])
  - NDP production deployment statements with IT/QC Leader sign-off (Cited: [C55])
  - Agent Builder DEV/UAT test after deploy (Cited: [C8])
- **Missing / unproven:**
  - Missing: shared conformance suite (tenancy, tool permissions, safe output) and AI eval baseline (Local doc: 011 A9; [K19])
  - Unproven: rollback of stateful in-flight workflows (011 platform gaps)
  - Missing: representative external test identities (depends on P-30)
  - Unproven: UAT LLM budget cap $50/client/month blocks eval runs (Cited: [C11]; P-07)
- **End-user-direct covered:** No (two-end-customers test needs the A1 identity first)
- **Status verdict:** New shared build for the evaluation/conformance half; release paths are Needs extension.
- **% present:** 30%
- **Extension:** L · 120-220h · builder Dev Studio/Release + AI Quality/Security ~60%, Architecture ~15%, MyCTO pod ~25% (first fixtures and scenarios).
- **Foundry delta:** better on evaluation (AIP Evals, Model knowledge); release/branching exists; same conformance gap.
- **Consistency:** no HTML component row maps to A9 in G3; 011 Governance regional allowance (32-48h Architecture) is the only place it is priced -> flag: under-priced and unowned in the component table.
- **Confidence:** M

## Section 3: Summary table

| ID | Component | HTML status | Your status | Fit | % present | Size | Hours | Builder | EU-direct | Conf |
|---|---|---|---|---|---|---|---|---|---|---|
| G3-01 | Identity & SSO | Needs extension | Needs extension (proof needed; may become New shared build) | Partial | 40% | L | 100-220 | IT Service API (login-portal/GSSO) 55%, Architecture 20%, pod 25% | No | M |
| G3-02 | Consent registry | New shared build | New shared build (designed as Venture-only; needs shared owner) | Partial | 10% | M | 80-140 | Privacy + Architecture 35%, pod 65% | No | M |
| G3-03 | Tenant isolation | New shared build | New shared build (Needs extension if per-SMB custNo) | Partial | 20% | M | 70-120 | Architecture + MCP/Gateway 55%, pod 45% | No | M |
| G3-04 | Secrets | Exists | Exists | Right | 90% | None | 0-16 | pod (apiservice S if P-36 fails) | N/A | H |
| G3-05 | Policy & approvals | Needs extension | Needs extension (proof needed) | Partial | 40% | M | 60-120 | Agent Bridge/Workflow + Architecture 60%, pod 40% | No | M |
| G3-06 | Audit | Needs extension | Needs extension (N-10 is Venture-only) | Partial | 40% | M | 50-90 | Audit/Log + Security 80%, Architecture 20% | N/A | M |
| G3-07 | Observability | Exists | **Needs extension** | Right | 70% | S | 24-40 | SRE/Security + Services, AI Gateway | N/A | M |
| G3-08 | AI guardrails | Needs extension | Needs extension (proof needed) | Partial | 50% | M | 40-90 | AI Gateway 50%, AI Quality/Security 50% | Partial | M |
| G3-09 | Payment & tax | Exists | **Needs extension** | Partial | 50% | M | 50-110 | Finance/AR + payments 60%, pod 40% | Partial | M |
| G3-10 | Commerce Backbone (Q2C) | Exists | **Needs extension** (proof needed) | Right | 60% | M | 50-110 | Customer Master + Credit + Q2C 70%, pod 30% | Partial | M |
| G3-11 | Stellr (Digital Bridge) | Exists | **Needs extension** (proof needed) | Partial | 60% | M | 40-80 | Stellr/Digital Bridge 70%, pod 30% | Partial | M |
| G3-12 | Vendors & distribution | External / deferred | External / deferred ("deferred" wrong for MVP) | Partial | 50% | S | 16-40 | Vendor Management + Operations | No | M |
| G3-13 | Customer M365 tenant | External / deferred | External / deferred ("deferred" wrong for MVP) | Unclear | n/a | None | 0 | (see G3-11, G2) | N/A | H |
| G3-14 | On-site & partners | External / deferred | External / deferred | Unclear | 0% | None | 0 | TD SYNNEX Services (later) | No | M |
| A1 | Tenant, actor, workload authorization | (none) | New shared build | Right | 30% | L | 150-280 (incl. G3-01, G3-03) | Identity/Gateway/Customer Master 65%, Arch 15%, pod 20% | No | M |
| A3 | Bound approvals, safe execution | (none) | Needs extension (proof needed) | Partial | 40% | M | 60-120 (= G3-05) | Agent Bridge/Workflow + Arch 60%, Security 10%, pod 30% | No | M |
| A8 | Evidence, observability, incidents | (none) | Needs extension | Right | 50% | M | 80-120 (= G3-06 + G3-07) | Audit/Log + SRE/Security 75%, Arch 25% | N/A | M |
| A9 | Release and AI evaluation baseline | (none) | New shared build (eval/conformance) | Partial | 30% | L | 120-220 | Dev Studio/Release + AI Quality 60%, Arch 15%, pod 25% | No | M |

Shared-side total for G3 components without double counting (A1 replaces G3-01 + G3-03; A3 = G3-05; A8 = G3-06 + G3-07; G3-09/G3-10 overlap about 30%): roughly 650-1,260h including A9 (about 530-1,040h without A9), against 011's Architecture allocation for these rows of about 280-420h (Governance rows 198-300h + regional allowance 32-48h + commerce 30-48h, vendors 6-10h, on-site 1-2h, external allowance 10-16h).

## Section 4: Cross-cutting findings

### Wrong or misleading "shared capability" descriptions
- **Consent registry (G3-02):** labelled shared ("A4"), but every design artefact names it `mycto-consent-registry` with MyCTO purposes and an orchestrator-only writer; 011 calls it New MyCTO. Without a Privacy/Architecture owner it is Venture-only.
- **Audit (G3-06):** "Logs and evidence store" mixes a shared half (platform logs, correlation, retention) with a MyCTO half (N-10 hash-chained case timeline). The status fits one half and the "Runs on" names the other.
- **Payment & tax (G3-09):** "payment-service" in CIS is a paged remittance query [K5]; capture is credit-cc/FirstData [K24]. "Hosted payment capture" is not evidenced for a new external portal.
- **Policy & approvals (G3-05):** "Rules engine, approval evidence" implies the owner approval is shared. Decision Rules and Human Task are staff tools; the owner gate is a MyCTO N-01 token.
- **Stellr (G3-11):** "Cloud reseller platform" is accurate, which is the problem: the EU-direct column asks for "Subscriptions held for end customers directly", which Stellr only does under a house reseller.
- **Customer M365 tenant / Vendors (G3-12, G3-13):** "External / deferred" reads as "not in MVP" although both are on the Sam and Maria critical paths.

### Components missing from the table
- **Security-incident response** (P-34): no CIS runbook; only a DACH SOC subcontractor [C65]. Not a row, not an A-item owner.
- **Retention and erasure service** (P-16, P-32): Knowledge Service has no delete; consent revocation and audit redaction both depend on it. No component row owns it.
- **Customer account / customer master for micro-SMBs** (P-03, P-21, P-30): the root dependency of identity, isolation, credit, payment and Stellr, buried inside "Commerce Backbone".
- **Security programme items** (threat model, pen test, recertification, release sign-off; CBA 32-48h): no row.
- **Eligibility & Credit and remittance matching (N-04)** sit in AI Core, but their shared halves (credit interfaces, FinOps matching API) are Governance/External capabilities with no shared row.
- **Teams-to-portal identity mapping** (P-39) falls between G3-01 and Channels.

### Double counting
- Payment & tax is a separate row "in Commerce Backbone"; the CBA prices both inside one commerce & billing card (60-96h). Count once.
- GDAP role template, two-tenant tests and offboarding appear in External (Customer M365 tenant), Integration (N-07) and Governance (consent revocation); 011 says "Charge each once".
- tenantRef: claimed in Identity (G3-01 work item), Tenant isolation (G3-03) and A1. A1 should carry it once.
- A8 is mapped from both Audit and Observability with different statuses; their hours overlap in the correlation contract.
- CBA's per-region security hours plus R5's eight Governance components; the CBA says "no hours double counted", which holds for its own table but not when the HTML adds A-item effort on top.

### Systematic over- or under-statement
- **"Exists" is overstated.** Five rows say Exists; only Secrets survives. Observability, Payment & tax, Q2C and Stellr all have CBA build type Extend and a business decision (P-21, P-43, P-34) or owner contract change in the way. The pattern: services exist for resellers, so the label was given for the service, not for the end-customer-direct use.
- **Shared-side hours are understated.** 011 prices Identity at 28-44h Architecture on the assumption that the principal exists; it does not (P-30). Most Governance rows price the MyCTO half and assume the platform half is a short configuration.
- **"New shared build" is used for MyCTO builds** (Consent) and for conditional ones (Tenant isolation, which depends on P-21).
- **External rows are under-scoped:** "External / deferred" hides 22-42h per row of MVP contract work in the CBA.

### Items that hold up
1. CIS Vault covers secrets with owner isolation, expiry and SDKs [C56][C57]; Exists is right.
2. No consent registry or consent API exists in CIS [K17]; New is right.
3. No groundedness guardrail exists [K19]; the claims validator is correctly treated as a build.
4. AI Gateway Prompt Shield / Text Analyze with per-client DISABLED/AUDIT/ENFORCE modes [C62] is a real, reusable input-safety layer.
5. Decision Rules with cumulative tiers and SPY approver lookup [C58] fit the staff exception gates.
6. No end-customer (micro-SMB owner) account type in GSSO [C54]; Identity correctly marked Needs extension.
7. Stellr and Digital Bridge are reseller-scoped [C44]; end customers can be created under a reseller [C78], so a house-reseller model is feasible.
8. Card tokenisation for a US end customer has precedent [C83]; hosted capture keeping MyCTO out of PCI scope is plausible.
9. No vendor resale-rights API or list exists [K25]; the allow-list decision rule (D-40) is a sound stopgap.
10. On-site work has no dispatch API [C82]; manual dispatch for MVP is the honest position.




