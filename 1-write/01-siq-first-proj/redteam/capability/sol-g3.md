---
tags:
  - fde
  - mycto
  - redteam
model: sol
group: G3
updated: 2026-12-07
---
# Sol capability red team: G3

## Section 1: Component assessments

Grades refer to the local evidence only: Cited means captured earlier, not re-verified. Percentages are judgment estimates rounded to 10%; hours are incremental shared-side planning ranges, not quotes or additive across rows. CBA = CIS Build Assessment; 011 labels below are as captured in `_evidence/g3.md#5. 011 dispositions per component` unless noted.

### G3-01 Identity & SSO
- **Claimed:** shared capability "Identity and SSO" · status Needs extension · A-item none explicit; A1/A5 in 011 allocation.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`):
  - Bind Sam's Teams operator and the owner's portal identities to verified customer membership and distinct roles.
  - Give staff, services and scheduled jobs distinct scoped identities; propagate current authority and invalidate it on removal.
- **Named CIS component(s):** login-portal / GSSO → Fit: Partial; sign-in is real but the documented external audience does not prove direct customer identity.
- **Exists:** OAuth2/OIDC, refresh rotation and revocation; internal federation and SPY; platform client/service credentials (Cited: [C53][C54][C55][C9]).
- **Missing / unproven:** Unproven direct account eligibility and Teams-to-portal binding (Cited: [C54]; Local doc: `_evidence/common.md#Problems`, P-30/P-39). Unproven per-agent issuance and downstream enforcement of customer and actor semantics (Cited: NDP-7270/NDP-8148; Local doc: `_evidence/common.md#Problems`, P-04). Refresh revocation does not prove next-action denial (Model knowledge: token lifecycle vs resource authorization).
- **End-user-direct covered:** No; external federation is not a verified direct owner/operator enrollment path.
- **Status verdict:** Confirmed Needs extension; proof needed for customer principal, claims and lifecycle.
- **% present:** 50%
- **Extension:** M · 48-96h · builder Identity/GSSO and Customer Master + Gateway (principal/account mapping, claim and invalidation proof); pod UX excluded. Re-estimate if a separate identity path is required.
- **Foundry delta:** Foundry OAuth changes sign-in mechanics, not the customer/account binding or downstream authority proof.
- **Consistency:** HTML Needs extension / 011 Configure + New MyCTO + Extend shared / CBA Extend → flag: HTML omits A1 identity mapping and does not surface the A5 service identity dependency; mixed 011 labels reflect the scope split, not a competing shared verdict.
- **Confidence:** M

### G3-02 Consent registry
- **Claimed:** shared capability "Purpose and grant records, revocation (A4)" · status New shared build · A-item A4.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`):
  - Capture evidence of direct SMB consent for specific purposes, resources and durations, distinct from GDAP delegation.
  - Stop unauthorized ingest, retrieval and scheduled processing on expiry or revocation; coordinate applicable derivative-data erasure.
- **Named CIS component(s):** New MyCTO consent registry → Fit: Partial; the proposed registry is the right record shape, but enforcement and lifecycle span other services.
- **Exists:** Generic CRUD and access controls; Stellr GDAP create/list/terminate as separate provider authority (Cited: [C30][C53][C8][C44]).
- **Missing / unproven:** Missing documented reusable purpose-grant registry (Cited: [K17], bounded search). Unproven legal-purpose baseline, policy enforcement and erasure across downstream stores (Local doc: `_evidence/common.md#Problems`, P-31/P-16; Cited: [C27][K12] for the documented Knowledge Service gap).
- **End-user-direct covered:** No; provider delegation is not direct consent for MyCTO to use data for each purpose.
- **Status verdict:** Confirmed New shared build for the product-independent grant/revocation contract; writing N-09 on CRUD is not delivery of the whole contract.
- **% present:** 20%
- **Extension:** L · 125-210h · builder Architecture/Privacy + CRUD and data-service owners (grant contract, revocation propagation, conformance and scoped erasure handoff); excludes terms/UI, A1 identity enforcement and a new store-specific purge implementation.
- **Foundry delta:** Consent objects provide a representation; actions, connectors and derived outputs still need enforcement and lifecycle evidence.
- **Consistency:** HTML New shared build / 011 New MyCTO + platform/Privacy minimum contract / CBA New → flag: A4 is shared but CBA's N-09 and 011's New MyCTO describe the venture registry; 011 allocation also invokes A1/A5 for hooks, not extra registries.
- **Confidence:** M

### G3-03 Tenant isolation
- **Claimed:** shared capability "Authorization contract and enforcement (A1)" · status New shared build · A-item A1.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`):
  - Bind each case, store, file, action and downstream resource to the end customer, not merely to the house account.
  - Apply the same boundary to operator, owner, support and background work, including after revocation.
- **Named CIS component(s):** tenantGuard shared check → Fit: Partial; a helper is a useful enforcement point, not proof that every surface honors the boundary.
- **Exists:** Token-derived reseller/customer inputs and some identity-aware policy hooks (Cited: [C9][C31]); AI Gateway owner-isolated log queries in captured tests (Cited: [C62], not an end-customer proof).
- **Missing / unproven:** Missing documented native end-customer storage boundary under the same house account (Cited: [C27][C28]; Local doc: `_evidence/common.md#Problems`, P-14). Unproven consistent resource binding downstream, in async/support flows and after revocation (Cited: NDP-7270/NDP-8148; Local doc: `_evidence/g3.md#4. 011 platform gaps (rows relevant to this group)`).
- **End-user-direct covered:** No; company/region or reseller boundaries are not per SMB.
- **Status verdict:** Confirmed New shared build for common end-customer resource enforcement; individual checks are reusable ingredients.
- **% present:** 20%
- **Extension:** L · 125-220h · builder CIS Architecture + Gateway and affected data/service owners (common enforcement, adoption and reusable conformance for two end customers); overlaps A1, excludes app-owned membership UX.
- **Foundry delta:** Object policies and markings offer another enforcement mechanism; verify scope also survives functions, jobs, outputs and connectors.
- **Consistency:** HTML New shared build / 011 Conditional shared + New MyCTO / CBA Extend → flag: CBA sizes a helper and suite around assumed per-API coverage; neither it nor the A1 mapping proves the cross-service contract. 011 also assigns A4/A9 work; do not duplicate erasure or suite hours.
- **Confidence:** H

### G3-04 Secrets
- **Claimed:** shared capability "Secret store" · status Exists · A-item none explicit; A5/A9 in 011 allocation.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`):
  - Store environment- and workload-scoped credentials; support inventory, rotation and auditable access.
  - Inject them through a supported binding for the selected connector and Aggregate runtimes, without putting secrets into workflow data or customer output.
- **Named CIS component(s):** CIS Vault → Fit: Right; the store is appropriate, but consumer integration must be proved.
- **Exists:** Vault details/owners, expiry reminders and supported Java/Python SDK paths; some CIS consumers already use Vault (Cited: [C56][C57][C31][C62]).
- **Missing / unproven:** Unproven supported production secret binding for Aggregate N-05/N-07/N-08 (Cited: [C56] documents SDKs, not that runtime; Local doc: `_evidence/common.md#Problems`, P-36). Expiry notification alone does not establish successful rotation (Model knowledge: secret operation vs notification).
- **End-user-direct covered:** N/A; internal credential control, not a customer-facing contract.
- **Status verdict:** Change to Needs extension for the selected runtime path; proof needed. Restore Exists if an approved binding or supported host needs only configuration.
- **% present:** 80%
- **Extension:** S · 8-32h · builder Vault/API Service + Dev Studio runtime owners (prove binding and rotation; document supported path). A new supported integration would need separate sizing; excludes inventory/runbook setup.
- **Foundry delta:** Data Connection credentials cover that runtime's connector binding; non-connector consumers still need a supported path.
- **Consistency:** HTML Exists / 011 Configure + conditional Extend shared / CBA Reuse → flag: CBA's reuse card includes the unresolved runtime dependency; A5/A9 allocation covers binding and rotation, not a replacement vault.
- **Confidence:** M

### G3-05 Policy & approvals
- **Claimed:** shared capability "Rules engine, approval evidence (A3)" · status Needs extension · A-item A3.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`):
  - Route Sam's operator decision and the owner's spend decision to distinct authorities; record approval for Maria's exact charged offer.
  - Bind evidence to the immutable action version and enforce current authority, expiry and one-time consumption at execution.
- **Named CIS component(s):** Decision Rules + Human Task → Fit: Partial; they route decisions but do not establish the effect boundary.
- **Exists:** Decision tables, threshold tiers, SPY lookup and Human Task (Cited: [C34][C58][C13]); Agent Bridge has UAT precedent for durable quote outcomes, version/binding checks and an outbox (Cited: NDP-8311).
- **Missing / unproven:** Unproven reuse of Agent Bridge for direct owners and current authorization at commit, including stale offers and duplicates (Cited: NDP-8311; Local doc: `_evidence/g3.md#4. 011 platform gaps (rows relevant to this group)`). Missing agreed business roster/thresholds and decision on automated remittance exception in the design (Local doc: `_evidence/common.md#Problems`, P-33/P-08).
- **End-user-direct covered:** Partial; task/rule mechanics exist, but a staff title or a forwarded link does not establish SMB spend authority.
- **Status verdict:** Confirmed Needs extension; prove Agent Bridge reuse, then close the boundary and consumer gaps.
- **% present:** 50%
- **Extension:** M · 60-110h · builder Architecture + Agent Bridge/Workflow + Security (bound decision contract and reference enforcement, part of A3); business gates/roster and app UI excluded.
- **Foundry delta:** Action submission criteria are an entry control, not evidence that downstream effects honor current authority and the approved version.
- **Consistency:** HTML Needs extension / 011 Configure + New MyCTO + Conditional shared / CBA Extend → consistent at the shared level with A3; the CBA rule and gate-token design is not evidence that A3 has shipped.
- **Confidence:** M

### G3-06 Audit
- **Claimed:** shared capability "Logs and evidence store (A8)" · status Needs extension · A-item A8.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`):
  - Preserve attributable, ordered evidence for Sam's renewal and Maria's authorization, fulfilment and exceptions.
  - Give authorized reviewers scoped traceability, with reliable ingestion, integrity, retention and redaction.
- **Named CIS component(s):** New MyCTO audit service + platform logs → Fit: Partial; captured logs are inputs, and the proposed service is not an existing evidence store.
- **Exists:** Workflow/HTTP/event tracing, before/after change capture, Agent Builder activity and AI Gateway events (Cited: [C19][C59][K16][C8][C62]).
- **Missing / unproven:** Missing documented approved case-evidence store with verified retention, integrity and access semantics (Local doc: `_evidence/g3.md#Audit log`, `_evidence/common.md#Problems`, P-32). Unproven complete delivery/recovery across emitters (Local doc: `_evidence/g3.md#3. 011 definitions of the A-items`). A per-case hash chain is not independent proof of completeness or resistance to privileged rewriting (Model knowledge: integrity versus trusted persistence).
- **End-user-direct covered:** N/A; internal review only, but it must preserve customer attribution and evidence isolation.
- **Status verdict:** Change to New shared build for durable governed evidence; extending trace feeds is a dependency, not a substitute for the store and evidence contract.
- **% present:** 30%
- **Extension:** L · 125-220h · builder Audit/Log Services + Security/Privacy and SRE (approved evidence storage, durable ingestion, independent integrity, retention and scoped lookup; part of A8). Pod schema, case view and journey emitters excluded.
- **Foundry delta:** Action logs are evidence inputs, not automatically an end-to-end record of external effects and decisions.
- **Consistency:** HTML Needs extension / 011 New MyCTO + conditional shared evidence store/Extend shared / CBA New → flag: HTML bundles real logs with an unproved store; CBA's N-10 is a venture build proposal, while A8 owns the common evidence contract.
- **Confidence:** M

### G3-07 Observability
- **Claimed:** shared capability "Telemetry and alerting" · status Exists · A-item A8 referenced, not explicit in the label.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`):
  - Correlate a renewal or order from channel through workflow and provider to reconciliation, without putting raw prompts or PII in general telemetry.
  - Route actionable alerts to named responders and support scoped drill-down and verified recovery.
- **Named CIS component(s):** log-service, Grafana, Alert Center → Fit: Partial; monitors and alert transport fit, but transport does not supply ownership or end-to-end coverage.
- **Exists:** CIS span assembly, Grafana/VictoriaMetrics, alert inputs and ops tooling (Cited: [C19][C20][C60][C61][C66]).
- **Missing / unproven:** Unproven consistent trace propagation/redaction and the external journey's incident handoff (Local doc: `_evidence/g3.md#4. 011 platform gaps (rows relevant to this group)`, `_evidence/common.md#Problems`, P-34). Captured log access default requires verification before production (Cited: [C62]).
- **End-user-direct covered:** N/A; telemetry is internal; direct traffic still needs scoped traces and restricted drill-down.
- **Status verdict:** Change to Needs extension; proof needed for the cross-service operational contract, not for basic dashboards.
- **% present:** 60%
- **Extension:** M · 48-88h · builder SRE/Security + Log Service/Alert Center (propagation/redaction convention, alert routing and recovery proof; part of A8); pod SLIs/dashboards excluded.
- **Foundry delta:** AIP observability covers platform events, not ownership or correlation beyond Foundry by itself.
- **Consistency:** HTML Exists / 011 Configure + New MyCTO (platform owns propagation/redaction) / CBA Extend → flag: Exists is narrower than CBA and A8; 011 allocation includes A9 for operational conformance.
- **Confidence:** H

### G3-08 AI guardrails
- **Claimed:** shared capability "Safety filters, evaluation" · status Needs extension · A-item unmarked; 011 allocation A5/A8/A9.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#Platform controls & governance strip`):
  - Apply approved safety policy across chat, transcript and tool-derived content and avoid exposing sensitive logs.
  - Keep unsupported advice distinct from verified facts; reject price/quantity mismatches and keep tool authority outside model discretion.
- **Named CIS component(s):** AI Gateway Guardrails + claims validator → Fit: Partial; the gateway is a real preflight; the validator is proposed product code.
- **Exists:** Prompt Shield/Text Analyze preflight, per-client modes and custom rule/detection support (Cited: [C62][C63][C10]).
- **Missing / unproven:** Missing documented generic groundedness guardrail (Cited: [K19], bounded search). Unproven enforceable policy coverage on all selected paths and safe log settings (Cited: [C62]; Local doc: `_evidence/common.md#Problems`, P-35/P-37). A recognized source ID does not prove a free-text claim is supported (Model knowledge: provenance versus entailment).
- **End-user-direct covered:** Partial; generic input filtering helps, but advice and price correctness are not established.
- **Status verdict:** Confirmed Needs extension; proof needed for common runtime coverage and conformance. Keep commercial fact validation in MyCTO unless a separate cross-product requirement is shown.
- **% present:** 50%
- **Extension:** M · 45-90h · builder AI Gateway + AI Quality/Security (coverage proof, standard output policy hooks and compatible eval signals); excludes MyCTO validators and A9 release suite as standalone charges.
- **Foundry delta:** AIP Evals addresses testing; it does not replace inline safety and quote checks in production. (Model knowledge.)
- **Consistency:** HTML Needs extension / 011 Configure + New MyCTO + conditional Extend shared / CBA Extend → flag: CBA combines app validation and shared coverage; no explicit A5/A8/A9 mapping in the HTML row.
- **Confidence:** M

### G3-09 Payment & tax (in Commerce Backbone)
- **Claimed:** shared capability "Hosted payment capture, tax, invoice services" · status Exists · A-item none explicit; A3/A6/A8 overlap in 011 commerce and settlement allocations.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#External Systems`, `#Open items (24)`):
  - Show the direct SMB the exact tax and approved total; authorize, capture or reverse against the agreed account and commercial terms.
  - Keep card data outside MyCTO, then link billing, refunds and settlement evidence to the offer and case.
- **Named CIS component(s):** CIS credit-cc / payment-service, tax service → Fit: Partial; proven primitives, not the combined hosted direct payment flow; invoicing is a separate service.
- **Exists:** Card tokenization/billing/refund, captured US end-customer payment precedent, sales-order tax and invoice reads (Cited: [K24][C83][K23][C79][K6]).
- **Missing / unproven:** Unproven authorized hosted flow with offer-stage tax, delayed capture, reversal, invoice linkage and settlement for the chosen account (Local doc: `_evidence/g3.md#TD SYNNEX commerce & billing`, `_evidence/common.md#Problems`, P-21/P-43; Cited: [K24][C83] support narrower primitives). Merchant of record, rail choice and PCI ownership are open (Local doc: P-43); hosted capture is not by itself a PCI scope determination (Model knowledge).
- **End-user-direct covered:** Partial; end-customer card precedent is not proof of MyCTO merchant/account eligibility or terms.
- **Status verdict:** Change to Needs extension; prove one approved rail and extend shared contracts where required.
- **% present:** 60%
- **Extension:** M · 60-115h · builder Finance/AR + Payments, Tax and Invoice owners (hosted authorization/capture/refund proof, quote/order tax parity and AR read-back); excludes portal and N-08 app plumbing, and replacement processor procurement.
- **Foundry delta:** same.
- **Consistency:** HTML Exists / 011 Conditional reuse + New MyCTO + conditional Extend shared (combined commerce) / CBA Extend (combined parent and N-08 payment extension) → flag: original card is not a separate CBA budget; A3/A6/A8 control and reconciliation also cross G3-10.
- **Confidence:** M

### G3-10 TD SYNNEX Commerce Backbone (Q2C)
- **Claimed:** shared capability "Quote-to-cash" · status Exists · A-item none explicit; 011 commerce allocation A3/A6, plus A8 for settlement.
- **Required capability** (`diagrams/P1v2_mvp_architecture_spec.md#Principles`, `diagrams/P7v2_cis_architecture_spec.md#External Systems`):
  - Resolve the direct SMB to an eligible commercial account for hardware and cloud; accept the priced, approved action over the appropriate rail.
  - Return reliable order, invoice and settlement status and route credit, price and refund exceptions inside the Backbone.
- **Named CIS component(s):** TD SYNNEX core business → Fit: Partial; this is a business boundary, not a service contract; CPO, customer/credit and order/AR integrations are the relevant surfaces.
- **Exists:** Customer creation and credit lookup, hardware quote-to-order precedent, invoice and tracking/status primitives, and a remittance query (Cited: [K22][K1][K13][K6][K3][K4][K5]).
- **Missing / unproven:** Unproven approved direct account hierarchy and resource/customer binding across CPO, Stellr and AR (Cited: [C44][C50][X1]; Local doc: `_evidence/common.md#Problems`, P-03/P-13/P-21). No matching operation found in the captured KB; proposed exact-match posting still needs authority (Cited: [K5]; Local doc: `_evidence/common.md#Problems`, P-08/P-09).
- **End-user-direct covered:** Partial; account creation and read-back exist, but no accepted end-to-end offer-to-settlement proof for a direct micro-SMB.
- **Status verdict:** Change to Needs extension; prove the chosen rail and its commercial identity, scope and reconciliation before committing to reuse.
- **% present:** 50%
- **Extension:** L · 130-240h · builder Commerce/CPO + Customer Master/Credit + Finance/AR (shared eligibility and account resolution, durable cross-rail status and settlement contract). Scope includes review of downstream integration with G3-09, not a second implementation of payment/tax.
- **Foundry delta:** same.
- **Consistency:** HTML Exists / 011 Conditional reuse + New MyCTO + conditional Extend shared / CBA Extend (combined commerce; eligibility, quote, tracking and settlement also assessed as Extend) → flag: abstraction hides the direct rail and settlement gap; explicit A3/A6/A8 links are absent from the component row.
- **Confidence:** M

### G3-11 Stellr (Digital Bridge)
- **Claimed:** shared capability "Cloud reseller platform: subscriptions, licences, GDAP" · status Exists · A-item none explicit; provider contract aligns with A6, authority with A1.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#External Systems`, `#Open items (24)`):
  - Scope subscriptions, licence reads and delegated operations to the right direct customer under the chosen commercial account.
  - Read back approved seat/renewal and provisioning changes, and confirm delegated access ends on offboarding.
- **Named CIS component(s):** TD SYNNEX shared (Stellr/Digital Bridge) → Fit: Partial; a capable reseller platform, with no demonstrated MyCTO direct-account and write assurance.
- **Exists:** Reseller-scoped subscriptions, users/licences, GDAP lifecycle and operation status; end-customer records under reseller (Cited: [C44][C76][C77][C78]).
- **Missing / unproven:** Unproven selected account/tenant onboarding and scope for MyCTO (Cited: [C44][C50][X1]; Local doc: `_evidence/common.md#Problems`, P-21/P-47). Write reliability and read-back across pilot fixtures need proof: initial failures later passed with different test data (Cited: [C45]; Local doc: P-22); this is not evidence of a persistent outage.
- **End-user-direct covered:** Partial; a reseller can hold an end-customer record, but that is not proof of the direct sales and access model.
- **Status verdict:** Change to Needs extension; proof needed for account eligibility, customer authority, and authoritative write outcomes.
- **% present:** 60%
- **Extension:** M · 45-100h · builder Stellr/Digital Bridge + Commerce account owner (scoping, supported lifecycle and read-back proof; contract fixes if small); excludes N-07/N-08 app integration and unapproved Graph route work.
- **Foundry delta:** same.
- **Consistency:** HTML Exists / 011 no standalone disposition (Configure/validate under customer tenant; commercial reuse conditional) / CBA no standalone card (customer tenant and adapter work Extend) → flag: reseller capability exists but adjacent proofs are not done; A6/A1 dependencies implicit, not mapped.
- **Confidence:** M

### G3-12 Vendors & distribution
- **Claimed:** shared capability "Fulfilment" · status External / deferred · A-item none explicit; A6 in 011 allocation.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#External Systems`, `#Open items (24)`):
  - Limit Maria's offer to products authorized for direct sale by vendor, geography and account.
  - Deliver/provision those items and give MyCTO defensible shipped versus delivered evidence with minimal data disclosure.
- **Named CIS component(s):** External → Fit: Partial; vendor fulfilment is the right function, but approval evidence and status are separate shared-side interfaces.
- **Exists:** CIS order and tracking feeds, and Stellr Microsoft subscriptions (Cited: [K3][K4][C44]).
- **Missing / unproven:** Unproven direct resale rights on the pilot SKUs; no authorization list/API found in captured search (Cited: [K25]; Local doc: `_evidence/common.md#Problems`, P-44). Delivery evidence limited for drop-ship (Cited: [C81]; Local doc: P-45).
- **End-user-direct covered:** Partial; some fulfilment works, but direct-sale permission is not implied by shipment capability.
- **Status verdict:** Confirmed External / deferred for the vendor service boundary; vendor dependency and proof are in scope, and the A6 rights/status contract must not be marked deferred by association.
- **% present:** 50%
- **Extension:** S · 12-32h · builder Vendor Management + Distribution Ops (approve and expose pilot entitlement/status contract; no vendor built work or MyCTO rule coding). Price any larger vendor API separately.
- **Foundry delta:** same.
- **Consistency:** HTML External / deferred / 011 New MyCTO over existing feeds, owner commercial terms / CBA Extend → flag: external vendor operations are not built by CIS, but 011/CBA still require internal A6 entitlement and delivery work.
- **Confidence:** M

### G3-13 Customer M365 tenant
- **Claimed:** shared capability "–" · status External / deferred · A-item none explicit; external provider contract relates to A6, A1 and A4.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#External Systems`, `#Open items (24)`):
  - Customer accepts least-privilege delegated authority and CSP relationship in the production tenant; expose only required user and seat signals.
  - Verify provisioning changes, honor throttling and prove withdrawal/offboarding; device or activity scope must be explicit.
- **Named CIS component(s):** Customer-owned → Fit: Right; the tenant is the right resource boundary; Stellr and N-07 are integration, not ownership.
- **Exists:** GDAP role and assignment surfaces and captured lifecycle operations, with customer acceptance and published throttling guidance (Cited: [C76][C77][C44][C41][C38]).
- **Missing / unproven:** Unproven accept/revoke path with the pilot account and actual scoped roles (Local doc: `_evidence/common.md#Problems`, P-24/P-47). No captured device or per-user activity routes meeting extended scenarios (Cited: [C39][C44][K14]; Local doc: P-23/P-26); acquired vs assigned in P7v2 need not depend on those routes.
- **End-user-direct covered:** Partial; scope comes from the customer tenant, but that customer's agreement, eligibility and revoked-access proof are still required.
- **Status verdict:** Confirmed External / deferred for the customer-owned system, not for the MVP delegated-access contract.
- **% present:** 60%
- **Extension:** S · 16-32h · builder Stellr/Cloud Ops + Security (pilot GDAP role/acceptance, scope and offboarding proof with customer admin); excludes Stellr write assurance already in G3-11, app onboarding and new Graph routes.
- **Foundry delta:** same provider contract; do not assume a separate direct Graph app has authority.
- **Consistency:** HTML External / deferred / 011 Configure/validate + New MyCTO / CBA Extend → flag: component is external, but the A6/A1/A4-dependent integration and proof are not deferred and need explicit ownership.
- **Confidence:** H

### G3-14 On-site & partners
- **Claimed:** shared capability "Field service" · status External / deferred · A-item none explicit; A2/A8 optional handoff in 011 allocation.
- **Required capability** (`diagrams/P7v2_cis_architecture_spec.md#External Systems`, `#Humans only on exceptions`):
  - If an on-site exception is accepted, route a minimum-data request to a named service owner with supported coverage and an SLA.
  - Record manual completion and keep partner automation out of pilot scope.
- **Named CIS component(s):** TD SYNNEX Services; partners later → Fit: Unclear; DACH service listings do not demonstrate US pilot coverage or an agreed owner.
- **Exists:** Captured DACH Professional Services and external Services Hub precedent (Cited: [C82]); manual task routing mechanisms in CIS (Cited: [C13][C48][C49]).
- **Missing / unproven:** No US catalogue or dispatch API found in captured evidence (Cited: [C82], bounded search); unproven service coverage, roster and SLA (Local doc: `_evidence/common.md#Problems`, P-46).
- **End-user-direct covered:** No; no evidenced US SMB service path; omit from commitment unless accepted by Services.
- **Status verdict:** Confirmed External / deferred for partner automation and pilot scope; P7v2's manual exception is conditional, not a committed field-service capability.
- **% present:** 10%
- **Extension:** None · 0-0h · builder none (deferred); any approved manual fallback needs owner/SLA from TD SYNNEX Services, plus pod configuration, separately scoped.
- **Foundry delta:** same.
- **Consistency:** HTML External / deferred / 011 Defer, Configure when routing/partner/SLA exist / CBA Gap (manual) → flag: P7v2 and CBA show a potential manual step while 011 defers it for the proposed pilot; optional A2/A8 handoff is not partner automation.
- **Confidence:** M

## Section 2: A-item assessments

The HTML A-table states capabilities, owners and end-user requirements, not statuses. A-items are assessed independently and excluded from the changed-versus-HTML denominator. Definitions: `mycto/011-mycto-cis-build-validation-and-ownership.md#Capabilities to standardize with MyCTO`.

### A1 Tenant, actor and workload authorization
- **Claimed:** shared capability "Tenant, actor and workload authorization" · HTML status not stated · A-item A1.
- **Required capability** (011):
  - Standardize subject/tenant claims, resource binding and delegated authority for people, service principals and jobs, with explicit support roles.
  - Standardize revocation and backend enforcement/tests; prove least privilege for two customers under one reseller plus Ops and a scheduled actor.
- **Named CIS component(s):** no A-table Runs on; mapped login-portal/GSSO, Gateway and tenantGuard → Fit: Partial; primitives serve pieces of the contract, not the common authorization plane.
- **Exists:** Platform authentication and JWT-derived identity; identity-aware Aggregate precedent; narrower storage namespace and gateway isolation (Cited: [C53][C54][C9][C31][C27][C28][C62], NDP-7270).
- **Missing / unproven:** Missing common authority contract for same-reseller end customers (Local doc: `_evidence/g3.md#4. 011 platform gaps (rows relevant to this group)`). Unproven audience, resource binding and revocation across service and job boundaries (Cited: NDP-8148; Local doc: `_evidence/common.md#Problems`, P-03/P-14/P-30).
- **End-user-direct covered:** No; a verified reseller or platform tenant is not delegated authority for either end customer.
- **Status verdict:** New shared build against an unstated HTML status; reuse authentication and policy primitives, not the reseller account as the tenant boundary.
- **% present:** 30%
- **Extension:** L · 200-300h · builder CIS Architecture + Identity/Gateway + Customer Master and representative service owners (claims, binding, revocation, reference enforcement/conformance); includes overlapping G3-01/G3-03 work, excludes rollout to every service and product membership UX.
- **Foundry delta:** Policies and markings are alternative enforcement primitives; the commercial principal and provider-scope contract still need proof.
- **Consistency:** HTML no status / 011 reusable standard + conditional platform proof / CBA no A1 card (Identity Extend; Isolation Extend) → flag: component mapping is explicit only for isolation; neither Extend estimate captures the shared contract's full scope.
- **Confidence:** H

### A3 Bound approvals and safe action execution
- **Claimed:** shared capability "Bound approvals and safe action execution" · HTML status not stated · A-item A3.
- **Required capability** (011):
  - Record who approved which immutable action/version, purpose, scope, expiry and result; reuse proven Agent Bridge outcomes where applicable.
  - Standardize handoff, concurrency and current authorization at commit; prove operator/owner distinction, denial after drift and correct duplicate outcome.
- **Named CIS component(s):** no A-table Runs on; mapped Decision Rules, Human Task and Agent Bridge → Fit: Partial; decision capture is closer than routing alone but effect-side guarantees are still open.
- **Exists:** Rules/Human Task and a UAT Agent Bridge quote-outcome precedent with version, pending binding and outbox (Cited: [C34][C58][C13], NDP-8311).
- **Missing / unproven:** Unproven reuse across direct owner roles, channels, and provider commit/reconciliation; no demonstrated common handling of concurrent decisions and changed authority (Cited: NDP-8311; Local doc: `_evidence/g3.md#4. 011 platform gaps (rows relevant to this group)`). Finance authority for remittance exception remains open (Local doc: `_evidence/common.md#Problems`, P-08).
- **End-user-direct covered:** Partial; review primitives and quote precedent exist, but the SMB owner's authority and exact effect are not proved.
- **Status verdict:** Needs extension against an unstated HTML status; proof needed before adopting the Agent Bridge transport or outcome primitive.
- **% present:** 50%
- **Extension:** L · 125-210h · builder Architecture + Agent Bridge/Workflow + Security and Payments/Stellr owners (shared semantics and representative money/cloud execution conformance); includes G3-05, excludes MyCTO gate catalog and UI.
- **Foundry delta:** Action submission controls do not prove current authorization during the external effect or correct duplicate handling.
- **Consistency:** HTML no status / 011 shared standard + conditional Agent Bridge / CBA no A3 card (Policy Extend; commerce Extend) → flag: HTML mapping to Policy is valid but incomplete without the commerce and provision effect boundaries.
- **Confidence:** M

### A8 Evidence, observability and incident response
- **Claimed:** shared capability "Evidence, observability and incident response" · HTML status not stated · A-item A8.
- **Required capability** (011):
  - Publish correlation fields, approved redaction/storage and access/retention rules; support cross-service lookup and authorized evidence review.
  - Establish alert routing, replay/restore expectations and escalation; prove one renewal through approval, downstream effect and reconciliation.
- **Named CIS component(s):** no A-table Runs on; mapped Audit/Log, Grafana and Alert Center → Fit: Partial; real telemetry can be extended, but the audit and operating contract is larger.
- **Exists:** Trace assembly, change/agent logs, dashboards and alert transport (Cited: [C19][C59][C8][C20][C60][C62]).
- **Missing / unproven:** Missing documented approved case-evidence service and named pilot incident handoff (Local doc: `_evidence/common.md#Problems`, P-32/P-34, and `_evidence/g3.md#Audit log`; Cited: [C65] is DACH precedent only). Unproven end-to-end trace/restore, redaction and privileged access boundaries (Cited: [C62]; Local doc: `_evidence/g3.md#4. 011 platform gaps (rows relevant to this group)`).
- **End-user-direct covered:** N/A; internal evidence and response, but associated data remains customer-scoped.
- **Status verdict:** Needs extension against an unstated HTML status for the combined service; extend operational infrastructure and add the missing governed evidence component, rather than treating telemetry itself as new.
- **% present:** 40%
- **Extension:** L · 185-295h · builder Architecture + SRE/Security + Audit/Log Services (correlation, evidence service, incident agreements and representative restore/review proof); rolls up G3-06/G3-07 with overlap, excludes MyCTO schema/SLIs.
- **Foundry delta:** Action logs and AIP observability change the native event source, not the cross-rail evidence and response obligations.
- **Consistency:** HTML no status / 011 reusable operational and evidence contract / CBA no A8 card (Audit New; Monitoring Extend) → flag: HTML Audit Needs extension plus Observability Exists understates the combined work and omits explicit operational dependencies.
- **Confidence:** M

### A9 Release and AI evaluation baseline
- **Claimed:** shared capability "Release and AI evaluation baseline" · HTML status not stated · A-item A9.
- **Required capability** (011):
  - Support DEV/UAT/PROD paths, versioning and rollback for workflow, model and tool configuration, with representative identities.
  - Provide reusable tenancy, tool-permission, recovery and safe-output conformance; demonstrate deployment and restore before rollout.
- **Named CIS component(s):** no A-table Runs on; inferred Dev Studio DP/DO, OneTool NDP and Agent Builder → Fit: Partial; base deployment is relevant; the end-to-end release and evaluation baseline is not a single existing component.
- **Exists:** Dev Studio deployment for workflows/components, NDP approval precedent and DEV/UAT Agent Builder post-deploy testing (Cited: [C23][C25][C55][C8]).
- **Missing / unproven:** Unproven sanctioned external ingress and stateful rollback/restore across in-flight cases and model/tool versions (Cited: [C71] is an exception precedent; Local doc: `_evidence/common.md#Problems`, P-42, and `_evidence/g3.md#4. 011 platform gaps (rows relevant to this group)`). No demonstrated reusable suite spanning two end customers, tool permissions and release recovery (Local doc: `mycto/011-mycto-cis-build-validation-and-ownership.md#Capabilities to standardize with MyCTO`; [C8] only supports narrower testing).
- **End-user-direct covered:** No; generic deployment does not prove external ingress or same-account customer separation in representative release tests.
- **Status verdict:** Needs extension against an unstated HTML status; prove the existing pipeline supports the deployment shape, then add shared conformance and recovery gates.
- **% present:** 40%
- **Extension:** L · 145-250h · builder Architecture + Dev Studio/Release Engineering + AI Quality/Security (supported pipeline, rollback and reusable release checks); excludes product fixtures and does not duplicate A1/A3/A8 assertions.
- **Foundry delta:** Existing Foundry release/eval tooling may change implementation; external identity, connector effects and in-flight restore still require drills. (Model knowledge.)
- **Consistency:** HTML no status / 011 reusable baseline + pod fixtures / CBA no A9 card (split across release sign-off, runtime and guardrails) → flag: no component row represents the full release capability; do not count existing CI as A9 complete.
- **Confidence:** M

## Section 3: Summary table

| ID | Component | HTML status | Your status | Fit | % present | Size | Hours | Builder | EU-direct | Conf |
|---|---|---|---|---|---|---|---|---|---|---|
| G3-01 | Identity & SSO | Needs extension | Needs extension | Partial | 50% | M | 48-96 | Identity/GSSO + Customer Master/Gateway | No | M |
| G3-02 | Consent registry | New shared build | New shared build | Partial | 20% | L | 125-210 | Architecture/Privacy + CRUD/data owners | No | M |
| G3-03 | Tenant isolation | New shared build | New shared build | Partial | 20% | L | 125-220 | CIS Architecture + Gateway/data owners | No | H |
| G3-04 | Secrets | Exists | Needs extension | Right | 80% | S | 8-32 | Vault/API Service + Dev Studio runtime | N/A | M |
| G3-05 | Policy & approvals | Needs extension | Needs extension | Partial | 50% | M | 60-110 | Architecture + Agent Bridge/Workflow + Security | Partial | M |
| G3-06 | Audit | Needs extension | New shared build | Partial | 30% | L | 125-220 | Audit/Log Services + Security/Privacy + SRE | N/A | M |
| G3-07 | Observability | Exists | Needs extension | Partial | 60% | M | 48-88 | SRE/Security + Log Service/Alert Center | N/A | H |
| G3-08 | AI guardrails | Needs extension | Needs extension | Partial | 50% | M | 45-90 | AI Gateway + AI Quality/Security | Partial | M |
| G3-09 | Payment & tax | Exists | Needs extension | Partial | 60% | M | 60-115 | Finance/AR + Payments/Tax/Invoice | Partial | M |
| G3-10 | Q2C Backbone | Exists | Needs extension | Partial | 50% | L | 130-240 | Commerce/CPO + Customer Master/Credit + Finance/AR | Partial | M |
| G3-11 | Stellr | Exists | Needs extension | Partial | 60% | M | 45-100 | Stellr/Digital Bridge + Commerce account owner | Partial | M |
| G3-12 | Vendors & distribution | External / deferred | External / deferred | Partial | 50% | S | 12-32 | Vendor Management + Distribution Ops | Partial | M |
| G3-13 | Customer M365 tenant | External / deferred | External / deferred | Right | 60% | S | 16-32 | Stellr/Cloud Ops + Security | Partial | H |
| G3-14 | On-site & partners | External / deferred | External / deferred | Unclear | 10% | None | 0-0 | None (deferred) | No | M |
| A1 | Tenant, actor and workload authorization | Not stated | New shared build | Partial | 30% | L | 200-300 | CIS Architecture + Identity/Gateway + Customer Master/service owners | No | H |
| A3 | Bound approvals and safe action execution | Not stated | Needs extension | Partial | 50% | L | 125-210 | Architecture + Agent Bridge/Workflow + Security/Payments/Stellr | Partial | M |
| A8 | Evidence, observability and incident response | Not stated | Needs extension | Partial | 40% | L | 185-295 | Architecture + SRE/Security + Audit/Log Services | N/A | M |
| A9 | Release and AI evaluation baseline | Not stated | Needs extension | Partial | 40% | L | 145-250 | Architecture + Dev Studio/Release + AI Quality/Security | No | M |

**Status counts:** Components: 0 Exists, 8 Needs extension, 3 New shared build, 0 Venture-only, 3 External / deferred; 6 of 14 changed. A-items: 0 Exists, 3 Needs extension, 1 New shared build, 0 Venture-only, 0 External / deferred; 4 of 4 have no comparable HTML status. Combined: 0 Exists, 11 Needs extension, 4 New shared build, 0 Venture-only, 3 External / deferred.

**Fit counts:** Components: 2 Right, 11 Partial, 0 Wrong, 1 Unclear. A-items: 0 Right, 4 Partial, 0 Wrong, 0 Unclear. Combined: 2 Right, 15 Partial, 0 Wrong, 1 Unclear.

## Section 4: Cross-cutting findings

**Misleading labels and omitted control surfaces**

1. **Direct sign-in is not direct authorization.** GSSO enrollment, commercial customer mapping and A1 resource/actor enforcement are separate proofs. Add explicit workload/support/epoch-or-revocation acceptance to the pilot gate; charge the common contract once. (Cited: [C54][C9], NDP-7270/NDP-8148; Local doc: P-03/P-14/P-30.)
2. **Q2C is a business boundary, not a reusable API.** Add explicit named owner contracts for direct eligibility/credit, approved quote-to-order, delivery evidence, and invoice-to-remittance reconciliation under the Backbone. Expose merchant-of-record and tax/offer parity as release prerequisites. Some are in the CBA but not independently represented in the component table; do not move credit/price/refund exceptions out of Q2C. (Local doc: `diagrams/P1v2_mvp_architecture_spec.md#Principles`, `_evidence/g3.md#Extra AI Core cards relevant to this group`; Cited: [K1][K3][K5][K6][C83].)
3. **A3 belongs at the effect boundary.** Rule routing, a decision record and the execution authorization check are distinct. Elevate the authorization boundary to a required cross-rail contract and close the remittance gate decision instead of assuming CBA's proposed exception is approved. (Cited: [C13][C58], NDP-8311; Local doc: D-09/P-08.)
4. **Telemetry, governed evidence and incident response are not interchangeable.** Name a retention/integrity owner, independent integrity requirement and a Security/SRE incident handoff; neither a case hash chain nor a DACH SOC listing proves them. Add an explicit A9 release/conformance owner, supported external ingress, and a restore drill for in-flight cases. (Cited: [C19][C62][C65][C71]; Local doc: 011 platform gaps, P-32/P-34/P-42.)
5. **External ownership is not deferral.** Vendor resale eligibility, delivery evidence and customer GDAP/CSP acceptance/revocation are MVP dependencies even when the systems are customer- or vendor-owned. Add their pilot readiness contracts and do not sell unconfirmed service coverage. (Cited: [C44][C81][K25]; Local doc: P-44/P-46/P-47.)
6. **Purpose consent and commercial claims need sharper labels.** Separate the A4 purpose/erasure contract from N-09 app records and GDAP provider authorization; explicitly gate personal-data memory on a supported lifecycle. Distinguish shared safety filtering/evals from MyCTO's deterministic offer checks. (Cited: [C44][K17][K19][C27][K12][C62]; Local doc: P-16/P-31/P-35.)

**Double-counting checks**

- Treat A1/A3/A8/A9 as work-package views, not added estimates. Track G3-01/G3-03 under A1, G3-05 under A3, and G3-06/G3-07 under A8. A9 owns the common release harness, not a second build of tenant, approval, observability or guardrail assertions.
- G3-09 is contained in G3-10. Put authorized hosted payments/tax in one owner package, eligibility/account linkage in another, and AR match and reconciliation in one package with N-04. Do not charge payment integration again as CBA R3 N-08 plumbing or R6 PCI/support work without itemizing distinct deliverables.
- G3-11 and G3-13 share pilot provisioning fixtures and acceptance/offboarding evidence with N-07, A1/A4/A6 and the A9 suite. Charge each shared contract/proof once; distinguish common test design, service-side work and product-specific wiring. Likewise, charge the A8 evidence transport once and separate its adoption and product schema from regional emitters, dashboards and alerts.
- CBA's note that hours are not double-counted is not independent validation. Its governance component rows total **284-432h**, and adding its **44-66h** allowance yields **328-498h**; check whether the allowance's telemetry tasks and earlier dashboard/emitter tasks buy distinct outcomes before carrying that total forward. (Local doc: `_evidence/g3.md#Traceability / observability (Governance)`.)

**Status pattern and claims that hold up**

All five HTML Exists rows in G3 need at least a proof under the brief: one runtime binding, one operational contract, and three commerce/provider contracts. None requires replacing its underlying platform on current evidence. Audit is the only additional change from another status. External/deferred is defensible only for external system ownership or genuinely deferred partner automation, not for pilot readiness. These eight narrower propositions hold up:

- GSSO/login-portal supply genuine OAuth/SSO primitives; direct enrollment needs extension (Cited: [C53][C54][C55]).
- N-09 needs a new purpose-record capability; GDAP is a real separate delegated-access control (Cited: [K17][C44]).
- The end-customer isolation contract is genuinely new; narrower scope mechanisms predate it (Cited: [C9][C27][C28][C31]).
- CIS Vault is the right secret store for supported consumers (Cited: [C56][C57]).
- Decision Rules/Human Task are real routing controls and Agent Bridge offers a closer UAT precedent (Cited: [C13][C58], NDP-8311).
- CIS has usable platform tracing and alert transport, even though end-to-end A8 is open (Cited: [C19][C20][C60]).
- AI Gateway has real preflight guardrails, not proof of commercial correctness (Cited: [C62][K19]).
- Card, tax, invoice and reseller-cloud primitives exist; vendor/tenant ownership remains external (Cited: [K24][K23][K6][C44][C41][C81]).