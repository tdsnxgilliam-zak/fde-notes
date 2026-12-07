---
tags:
  - fde
  - mycto
  - architecture
updated: 2026-12-04
---

# MyCTO CIS build validation and ownership

**Architecture recommendation.** Reuse CIS runtimes, gateway and operations services where their supported configuration is proven. Build the MyCTO case model, workflows, user experience and product policies in the implementation pod. Make CIS Architecture accountable for shared contracts and for getting service owners to prove or deliver the underlying capabilities. The largest unknown is whether CIS can enforce customer authority and recover a commercial change across services under the actual account model.

The published **1,848–2,902h** adds up for the December 1 assessment. It combines a feature-rich scope, reuse of existing primitives, application deliverables, and platform dependencies that still lack delivery estimates. For a proposed narrower controlled pilot, the work breakdown below gives **688–1,112h of MyCTO implementation** and **112–208h of platform/service-owner validation**. These are low-confidence planning allowances based on the specified scope. Shared platform implementation, business decisions and calendar lead times need their own estimates. [Original build assessment](../cis-build/001-mycto-cis-build-assessment.md), [Six-region evidence review](009-mycto-cis-architecture-red-team.md)

**Ownership recommendation for the full December 1 scope.** Allocate **about 55% to Architecture-led reusable capabilities and 45% to MyCTO-specific implementation**. This is a planning allocation of the original hours, with a component-level calculation and a standalone capability backlog below. Architecture should deliver the first supported version with MyCTO as its proving use case. Existing CIS service teams should own durable changes to their domain APIs. [Ownership calculation](#full-scope-ownership-allocation), [Capabilities to standardize with MyCTO](#capabilities-to-standardize-with-mycto)

## How to interpret reuse

- **Configure** means the existing owned component provides the runtime capability. MyCTO still has to request access, supply configuration and verify it in the target environment.
- **Extend shared** means a central service changes a contract or adds capability for its consumers. That service owner builds and operates it. Architecture sets the boundary and acceptance criteria.
- **New MyCTO** means product-specific behavior, service, workflow or configuration artifact must be built. A reusable runtime, SDK or precedent reduces the effort without making the MyCTO artifact an extension of that product.
- **Conditional** means eligibility, a usable interface or environmental readiness is unproven. **Defer** means the chosen pilot takes no dependency on the capability.

## Component-by-component disposition

Hours in this section are from the original source. The findings state what the range can reasonably cover and which work needs a different owner or scope. Use the refreshed work packages later in this note for summing.

### 1 · AI Core

| Component | Original | Reuse and actual build | Range assessment and owner |
|---|---:|---|---|
| MyCTO router | 40–64h | **New MyCTO** intent schema, dialog and case handoff on an existing Agent Builder runtime. Flagship and PartnerFirst are design references. | Plausible for two bounded journeys with known inputs. Include handoff, unresolved intent and a golden conversation set. MyCTO owns the router. AI Platform owns runtime provisioning. |
| Workflow orchestrator | 116–168h | **New MyCTO** state model and orchestration on CIS Workflow/Events. Reuse Human Task for real operator work. CIS documents a MySQL outbox setup and idempotent consumers. Agent Bridge has a quote approval outcome/outbox implementation in UAT evidence. | The range can cover bounded case, gate and flow work once the execution pattern is fixed. Long-lived cases, provider timeout after commit, multi-rail compensation and upgrade/resume remain weakly sized. MyCTO builds case semantics. Workflow/Event and Agent Bridge owners confirm whether to configure, integrate or extend shared primitives. |
| Compute | 4–8h | **Configure** if a supported landing zone covers the chosen agent engine, app workers and environment. Any unsupported hosting or deployment capability is **Extend shared**. | Fits a routine request and smoke test. Separate runtime selection, private egress, per-environment deployment, capacity, rollback and approvals. Platform provides the deployment path. The pod owns manifests, application releases and smoke tests. |
| Shared LLM | 8–16h | **Configure** AI Gateway for an approved client/model and budget. Workload-specific model evaluation and fallback belong to MyCTO. | Fits adding and testing known entitlements. Client-level controls, model alternatives, quota, retention and environment support are platform proofs. |
| Onboarding and discovery | 24–40h | **New MyCTO** onboarding flow over GSSO, Customer Master and Stellr. **Extend shared** only if owner identity, account linking or entitlement is missing. | Fits workflow wiring once an owner/account link works. Fresh account creation, duplicate recovery, reassignment and support need dedicated coverage. Never count a generated customer record as user identity. |
| Proactive monitor | 32–56h | **New MyCTO** scheduled detector using known seats and renewal. Reuse Stellr reads and scheduling. Per-user workload activity is **conditional shared** connector work. | Reasonable for unassigned seats, freshness, nudges and deduplication. Person-level inactivity or transcript/HR triggers require separate, proved data and evaluation. |
| Advisor and configure | 40–64h | **New MyCTO** bundle/rules and text delivery using catalog and pricing APIs. Reuse deterministic pricing and availability reads. | Fits a small approved catalog. Commercial rights, substitutions and verification for security/backup require a provider contract and separate work. Product owns offer rules and evidence. |
| Transact | 16–24h | **New MyCTO** deterministic step using an owned commerce adapter. Reuse CIS backend commands once the application identity and rail are supported. | Fits wiring a verified command. Gating, unknown outcome recovery, effective-date checks and idempotency need a shared pattern and an adapter implementation. Count them once. |
| Eligibility and credit | 24–40h | **New MyCTO** policy, triage and evidence using credit/entitlement reads. Finance owns policy. Commerce and Credit own source interfaces. | Fits one policy and one account type after proving data. Stub effort cannot stand for live eligibility or a new customer credit model. |
| Quote and order validation | 32–56h | **New MyCTO** validation around existing CPO/Stellr mechanisms. Conditional reuse of Agent Bridge approval outcome tracking. | Fits normalized offer, line and gate validation for a bounded rail. The adapter owns provider read-back and request identity. Prove pre-approval creation cannot submit, and changed price/terms require a new decision. |
| Fulfilment tracking | 16–32h | **New MyCTO** tracking projection over tracking or subscription status APIs. | Fits one rail's status and a verified terminal transition. Multiple shipments, delivery proof, device provisioning and late partial events need more effort and provider evidence. |
| Billing and settlement | 40–64h | **New MyCTO** invoice and case reconciliation. **Conditional reuse or shared extension** of AR matching and posting. AR owns posting and exception policy. | This card excludes N-04 implementation. Price invoice read-back separately from payment/matching and posting. Keep fund movement out of the agent's tools. |
| Exception resolution | 40–64h | **New MyCTO** exception rules, evidence, queue routing and optional explanation. Reuse Human Task and AMIS as runtime/UI primitives. | Plausible for bounded operations and a staffed queue. Count routing logic, task mechanics and UI separately. Shared incident handling and provider recovery have separate owners. |

Sources for reuse claims. [Agent Builder](https://confluence.synnex.com/pages/viewpage.action?pageId=750805268), [Human Task governance](https://confluence.synnex.com/pages/viewpage.action?pageId=505363122), [CIS Event Driven Guide](https://confluence.synnex.com/pages/viewpage.action?pageId=258554421), [NDP-8311 UAT quality report](https://confluence.synnex.com/pages/viewpage.action?pageId=793515727), [AR cash posting NDP-7491](https://confluence.synnex.com/pages/viewpage.action?pageId=776425910)

### 2 · Context Engine

| Component | Original | Reuse and actual build | Range assessment and owner |
|---|---:|---|---|
| Context Assembler | 80–120h | **New MyCTO** field allow-lists, provenance and case slices. Aggregate hosts composition. A shared tenant authorization contract is a prerequisite. | Ten agent slices drive the original size. Start with case, inventory and ops views. Platform supplies supported enforcement hooks and sanctioned data routes. The pod owns allowed fields and freshness. |
| Tenant profile / inventory | 48–72h | **New MyCTO** schema, snapshots, reconciliation and retention logic using standard CRUD/database tooling. **Extend shared** if cross-service customer identity or storage enforcement is missing. | Fits one region, limited inventory and a verified tenant key. Generated CRUD saves endpoint work. Add only one cost for the inventory/ops screen and define ownership of the customer master. |
| Long-context memory | 40–64h | **Defer** personal transcript/vector memory in the proposed pilot. Reuse transient thread features only within approved policy. Structured case history is part of the case model. | Bounds include a purge job whose underlying operation is unproven. Knowledge/File owners must prove isolated retrieval and deletion across derived data before a production estimate. MyCTO would own summaries, purpose and UX. |
| Retrieval index | 16–32h | **Configure** Knowledge Service for a shared non-personal corpus once production routing is demonstrated. **New MyCTO** corpus and relevance evaluation. | Reasonable for a small corpus and approved route. PROD corpus split, service entitlement and operational recovery belong to Knowledge Platform. For pilot product facts a curated rule/catalog path can also work. |
| Q2C record | 32–48h | **New MyCTO** case projection and versioned evidence pointers over authoritative quote, order and invoice sources. | Fits a single rail and narrow stage model. Multiple rails, line-level splits and compensation add work. Q2C owns lineage. Adapters own provider polling and normalization. |

Sources. [Aggregate Multi Engine](https://confluence.synnex.com/pages/viewpage.action?pageId=641398519), [CRUD Service](https://confluence.synnex.com/pages/viewpage.action?pageId=247743368), [Knowledge Base Node](https://confluence.synnex.com/pages/viewpage.action?pageId=743016557), [Knowledge Services APIs](https://confluence.synnex.com/pages/viewpage.action?pageId=572504162)

### 3 · Integration

| Component | Original | Reuse and actual build | Range assessment and owner |
|---|---:|---|---|
| Graph / Entra / Intune connector | 112–176h | **New MyCTO** mapped inventory, sync and case operations over existing Stellr. **Extend shared** for new Graph routes or entitlements. | Card allocates 24–40h for new routes and mixes GDAP/template, change verification and data sync with central dependencies. Split by route, authority, operation and release owner. MyCTO owns mapping and conformance tests. CIS API and Stellr own central access and routes. |
| Commerce adapter | 96–156h | **New MyCTO** application adapter and case mapping over CPO/Stellr. **Extend shared** if operation status, safe retries or commercial access cannot be supported on the chosen rail. | Good as a rough two-rail integration allowance after entitlement. It omits actual account enablement, complex recovery and payment capture. Make order/seat change, status, and invoice lookup separate proofs. |
| Supervised manual fulfilment | 40–64h | **Configure** Human Task and queue mechanics. **New MyCTO** takeover, evidence and reconciliation. | Plausible for few queues. The pod owns tasks and integration. Ops owns routing, staffed SLA and permission to act. Separate task lifecycle from the AMIS UI estimate. |
| Future connectors | 4–8h | **Defer** new providers. Reuse the interface boundary. Discovery into Google Workspace, HRIS or others is separate. | Fits interface documentation. Cross-provider abstraction and connectors are work only once scope and a second real provider justify them. |
| N-03 read-only MCP | 40–64h | **New MyCTO** tool registration and schemas if needed. **Configure** framework identity/tool policy if supported. **Defer** in the pilot when scoped context and deterministic adapters cover the reads. | Plausible for a small, explicit tool set. Exclude duplicate R1/R3 allow-list and tenant tests. Service identities and shared tool tenancy are owned by the MCP platform. |

Sources. [MCP Framework](https://confluence.synnex.com/pages/viewpage.action?pageId=633813454), [Digital Bridge tool and service map](https://confluence.synnex.com/pages/viewpage.action?pageId=785811727), [Digital Bridge UAT evidence](https://confluence.synnex.com/pages/viewpage.action?pageId=777776608), [MicrosoftApiProxy catalog](https://confluence.synnex.com/pages/viewpage.action?pageId=477079417)

### 4 · Channels

| Component | Original | Reuse and actual build | Range assessment and owner |
|---|---:|---|---|
| Teams app | 68–104h | **Defer** in the proposed pilot. **New MyCTO** manifest, channel identity/UX and notification integration if selected. Existing bot setup and publishing precedent can be borrowed. | Plausible for app wiring once distribution is approved. Multi-tenant rollout, account mapping, customer admin policy and support remain. Platform owns its supported hosting/sign-in hooks. |
| Web portal / N-11 | 96–148h | **New MyCTO** portal and edge handlers; reuse approved EC hosting, login portal and UI components. | Treat secure BFF authorization and ingress as attributable work. Restrict the initial app to signed-in forms, exact approvals, case status and essentials. Content uploads and payment entry are separate extensions. |
| Email and mobile push | 36–56h | **Configure** Notification Center. **New MyCTO** approved templates and reminder policy. Use signed-in portal links in the narrowed pilot. | Original range includes exempt links, repeat tests and several channels. Mobile push requires an eligible app/channel. Count token design and tests once if a later release needs them. |
| Live meeting agent | 2–4h | **Defer**. Reusing a voice or Teams prototype needs a separate capture/consent decision. | Only a documentation allowance. |
| Ops / Specialist Console | 52–78h | **New MyCTO** AMIS case views, disposition actions and support rules. Reuse framework and existing human-task mechanics. | Fits bounded internal UI work with an existing queue. Rich audit playback, multiqueue escalation, on-site dispatch and data access reviews expand scope. |

Sources. [AgentForge integration options](https://confluence.synnex.com/pages/viewpage.action?pageId=807554103), [Notification Center](https://confluence.synnex.com/pages/viewpage.action?pageId=670732827), [LEAP external link precedent](https://confluence.synnex.com/pages/viewpage.action?pageId=756376149), [AMIS guide](https://confluence.synnex.com/pages/viewpage.action?pageId=780939659)

### 5 · Governance

| Component | Original | Reuse and actual build | Range assessment and owner |
|---|---:|---|---|
| Identity / SSO | 34–54h | **Configure** GSSO/login portal and SPY for a supported identity. **New MyCTO** onboarding, membership and role lifecycle. **Extend shared** for missing claim/actor propagation or external-customer identity. | Fits app registration and role mapping if the target principal and entitlement are established. Platform owns token semantics, customer identity integration and service auth. |
| Consent and least privilege | 48–72h | **New MyCTO** usage purpose, grant records and feature checks using existing CRUD. Platform and Privacy own minimum consent and deletion contract. | Plausible for a small grant registry. Processing revocation, deleting derivative data across stores and enforcing access for jobs require end-to-end coverage. Start with only approved data classes. |
| Tenant isolation | 28–42h | **Conditional shared** end-customer enforcement. Reuse JWT validation and downstream policy hooks where the subject and audience fit. **New MyCTO** resource binding wherever the pod owns data. | Fits a narrow helper and some tests, assuming downstream shared services already enforce the needed scope. Multi-surface enforcement across async, support, files and data is a platform proof plus an application implementation responsibility. |
| Vault | 12–20h | **Configure** approved Vault interop. **Extend shared** only if the selected runtime cannot access secrets through its supported mechanism. | The itemized 12–20h includes 4–8h for runtime binding contingent on P-36. It cannot cover implementing and supporting a new integration for all Aggregate users. Use an approved binding or supported adapter host. |
| Policy and human approvals | 40–60h | **Configure** Decision Rules and Human Task where applicable. **New MyCTO** business gate definitions, role roster and thresholds. **Conditional shared** approval evidence and boundary enforcement. | Plausible for rule definition and boundary tests after roster and shared semantics are decided. Assign token/outcome validation once, independent of email, Teams or portal. |
| Audit | 56–80h | **New MyCTO** case evidence schema, emitters and timeline. Reuse shared logs and, if approved, a platform evidence store. **Extend shared** for a missing audit retention, separation or integrity primitive. | Fits case timeline and linkage for limited sources. Privileged modification, reliable ingestion and legal retention exceed a standalone per-case hash chain estimate. Align with the platform's evidence and operating model. |
| Monitoring | 26–42h | **Configure** existing trace, dashboard and alerting tools. **New MyCTO** metrics, incidents, SLIs and operational runbook. | Plausible for app instrumentation on existing telemetry. Cross-service propagation and standard redaction belong to the platform. Ops/Security must own incident routing. |
| AI guardrails | 40–62h | **Configure** AI Gateway safety policy. **New MyCTO** factual and commercial output checks and scenario evaluations. **Extend shared** if a required runtime or input path bypasses platform coverage. | Plausible for structured validation and some evals. Full transcript/tool output coverage and a generalized groundedness service are separate. |

Sources. [NDP-7270 MCP and identity release](https://confluence.synnex.com/pages/viewpage.action?pageId=777748959), [NDP-8148 token audience and downstream permissions](https://confluence.synnex.com/pages/viewpage.action?pageId=780956798), [CIS Vault](https://confluence.synnex.com/pages/viewpage.action?pageId=459027917), [Decision Rules](https://confluence.synnex.com/pages/viewpage.action?pageId=750799571), [AI Gateway guardrail preflight](https://confluence.synnex.com/pages/viewpage.action?pageId=764787175)

### 6 · External systems and contracts

| Component | Original | Reuse and actual build | Range assessment and owner |
|---|---:|---|---|
| Customer Microsoft 365 tenant | 28–42h | **Configure/validate** Microsoft and Stellr access, role mapping and UAT tenants. **New MyCTO** guided onboarding and offboarding. | Useful as external proof work. GDAP template, retry, offboarding and two-tenant tests also appear in Integration or Governance. Charge each once with its owner. |
| TD SYNNEX commerce and billing | 60–96h | **Conditional reuse** of authorized tax, payment, invoice and settlement services. **New MyCTO** offer and operations integration. **Extend shared** if commercial eligibility or payment contract is missing. | Covers defined integration tasks after the commercial rail and processor are agreed. The 24–40h payment item is a narrow allowance for using an existing hosted path. Finance/AR and provider owners prove authorization, capture, reversal and reconciliation. |
| Vendors and distribution | 22–34h | **New MyCTO** directed catalog and readiness evidence over approved products and existing fulfilment feeds. | Fit only for a small approved catalog and known coverage. Vendor Management owns resale and commercial terms. Operations owns delivery evidence offers can promise. |
| On-site and partners | 6–10h | **Defer** for the proposed pilot. **Configure** manual routing when partner and SLA exist. | Fits contract/form content. Greenfield dispatch and regional operations have separate scope. |

Sources. [Stellr reseller API](https://confluence.synnex.com/pages/viewpage.action?pageId=325798632), [NDP-9126 end-customer payment precedent](https://confluence.synnex.com/pages/viewpage.action?pageId=810817534), [Eurolog delivery evidence](https://confluence.synnex.com/pages/viewpage.action?pageId=812808111)

## Platform architecture gaps and team boundaries

Architecture is accountable for the cross-service design decisions and evidence gates. Each named platform or domain service owner is the proposed builder and operator of changes to its service. The MyCTO pod delivers and operates its own service and product configuration. Confirm ownership with the teams before treating it as assigned.

| Shared capability | Evidence and what is still missing | Architecture and platform/service owner | MyCTO implementation responsibility | Acceptance before dependent work |
|---|---|---|---|---|
| End-customer identity, tenancy and entitlement | GSSO/OAuth and JWT-derived MCP identity are credible primitives. NDP-7270 documents tenant/user extraction in an MCP release. A signed platform tenant or reseller account does not by itself identify an authorized end customer within that reseller. | Architecture + Identity/Customer Master define authoritative membership and account mapping, token audience, user vs workload actor, and revocation semantics. Gateway and backend owners implement the required enforcement. | Implement membership UX and resource/role bindings for MyCTO cases, journeys and operator tooling. Use centrally sanctioned account mapping. | With two end customers under the same reseller, a valid portal, service or job principal can only perform its authorized actions. Revoking the member or provider grant denies the next applicable action. [NDP-7270](https://confluence.synnex.com/pages/viewpage.action?pageId=777748959), [NDP-8148](https://confluence.synnex.com/pages/viewpage.action?pageId=780956798) |
| Workload execution, outbox and recovery | CIS Event Driven Guide documents MySQL outbox setup and requires idempotent consumers. That covers an event publication pattern. External order acceptance, local state transition and external reconciliation still need distinct proofs. | Architecture + Workflow/Event owners approve the case database and publish/consume pattern, retries, replay controls and upgrades. Commerce owners specify lookup, idempotency and ambiguous outcome semantics by operation. | Implement a typed state machine, durable operation records, replay-safe handlers, deadlines, case-level remediation and any expressly approved compensation. | During a lost downstream response or duplicate/out-of-order event, one authorized change takes effect. Show the reconciled state and durable evidence after process restart. [CIS Event Driven Guide](https://confluence.synnex.com/pages/viewpage.action?pageId=258554421) |
| Approval authority and evidence | Decision Rules and Human Task exist. NDP-8311 reports a concrete Agent Bridge implementation with durable quote outcomes, pending binding checks, quote versioning and an outcome outbox. Direct reuse depends on release, audience and execution semantics. | Architecture + Agent Bridge/Workflow owners decide which approval transport, outcome or evidence primitive can be adopted. Define approved actor, resource/version, single consumption, reauthorization and what fails closed. | Bind Sam’s operator and owner decisions and Maria’s exact offer, build product-specific review pages, and route credit/margin/refund exceptions per policy. | Prove the same rule holds across channels, role changes, replay and offer drift. Demonstrate an adapter cannot execute a spend operation without the approved current case state. [NDP-8311 UAT quality report](https://confluence.synnex.com/pages/viewpage.action?pageId=793515727), [Decision Rules](https://confluence.synnex.com/pages/viewpage.action?pageId=750799571) |
| AI execution and tooling policy | Agent Builder, AgentForge, AI Gateway and MCP provide pieces. The assessment does not prove one set of production policies across the chosen runtime, background jobs, model calls and tool calls. | AI Platform and Security supply provisioned runtime/model/credential matrix, limited tool routing, secret bindings, model and trace retention, input-path policy and environment limits. Architecture chooses the supported composition. | Ship one router and deterministic workflow actions for the pilot. Implement product facts validation, scoped tool requests where needed, and scenario evals. | Show allowed runtime actions and denied unapproved actions under real identities, plus measurable model/tool behavior in the chosen environments. [Agent Builder](https://confluence.synnex.com/pages/viewpage.action?pageId=750805268), [Guardrail preflight](https://confluence.synnex.com/pages/viewpage.action?pageId=764787175) |
| Data lifecycle, isolated retrieval and deletion | CRUD, file, cache and knowledge assets have different controls. The chosen personal-data lifecycle is not established across them. Production Knowledge Base Node routing is an open check. | Architecture + Data/Knowledge/File/Security approve storage, scope enforcement and evidence retention by data class. Providers supply supported deletion/restoration semantics if required. Privacy defines permitted purpose and retention. | Minimize collected fields, record grants, enforce purpose in features and implement pod-owned purge/status. Include lineage for derived records. | Before personal data leaves the approved store, show allowed access, denial, revocation and deletion or authorized retention through every derived copy in the feature. [Knowledge Services APIs](https://confluence.synnex.com/pages/viewpage.action?pageId=572504162), [Knowledge Base Node](https://confluence.synnex.com/pages/viewpage.action?pageId=743016557) |
| Supported downstream interfaces | Stellr and CIS commerce, tax, payment and AR have different service owners and identifiers. Read-back, change support and safe replay are operation-specific. | Domain owners contract supported caller/rail, resource binding, create/commit distinction, error and status semantics, quotas and evidence retention. Architecture prevents broad reseller credentials from becoming the application tenancy boundary. | Write the minimal application adapter for the approved rail. Use conformance tests, normalization and case projection. Finance and Vendor Management supply terms, eligibility and allow-lists. | Prove operation, auth and read-back in a representative UAT account pair. Require actual rail sign-off before adding cards, new provider routes or reuse claims. [Digital Bridge service map](https://confluence.synnex.com/pages/viewpage.action?pageId=785811727), [NDP-7491](https://confluence.synnex.com/pages/viewpage.action?pageId=776425910) |
| External ingress, release and SRE | Dev Studio DP/DO, GSSO, Alert Center and log-service cover primitives. A documented deployment path for MyCTO’s full external edge, application services and in-flight cases is still needed. | Architecture + Dev Studio/hosting/SRE approve environments, network and ingress, CI/CD, supported secret injection, rollback for stateful workflows, recovery targets, operational ownership, and central trace/audit contract. | Build application ingress and release artifacts, wire business-state metrics and evidence, own runbooks for journeys, and exercise degraded mode and restore. | Reproduce UAT deployment, test rollback of a queued/in-flight case, trace one failure and verified recovery, and obtain named platform and product on-call handoffs. [Dev Studio Deployment Workflow](https://confluence.synnex.com/pages/viewpage.action?pageId=532952125), [Log Service KB](https://confluence.synnex.com/pages/viewpage.action?pageId=734227791) |

### Disposition of the proposed interfaces

| Interface | Build ownership and reuse decision |
|---|---|
| N-01 case and Q2C | **Pod-owned new.** Keep one case schema and transition authority. Reuse the approved outbox and event runtime. Investigate reusing Agent Bridge outcome/evidence for approvals. Keep Q2C a case projection. |
| N-02 event family | **Pod-owned new domain events on shared runtime.** Workflow/Event owns routing, delivery and replay standards. Allocate registration and instrumentation once. |
| N-03 MCP | **Defer** unless a scoped tool call proves necessary. If needed, the pod owns the tool schemas and capabilities. MCP Platform owns tool entitlement and identity semantics. |
| N-04 remittance | **AR-owned conditional reuse or shared extension.** The pod owns case display and handoff. Do not implement a second posting authority in MyCTO. |
| N-05 / N-06 assembler, profile and membership | **Pod-owned new.** Reuse approved composition/storage and authorize against central customer identity, with service-level checks on all pod-owned records. Identity owns first-time external principal and entitlement integration. |
| N-07 / N-08 Microsoft and commerce | **Pod-owned new adapters.** CIS API, Stellr, Commerce and Finance own any requested changes to their existing contracts. Keep provider commands and read-back verifiable for each operation. |
| N-09 consent | **Pod-owned new purpose and workflow records**, with a Privacy-approved processing contract. Central source owners remain authoritative for provider grants. Establish a second consumer or a policy mandate before commissioning a standalone shared consent product. |
| N-10 audit | **Pod-owned domain evidence and view** on approved facilities. Platform/Security own central access, retention and integrity. Create a new shared evidence service only if the current facilities cannot satisfy the agreed contract. |
| N-11 channel BFF | **Pod-owned new portal boundary.** Reuse approved ingress, sign-in and notification facilities. Make session-to-case authorization explicit and consistent. |

## Capabilities to standardize with MyCTO

Architecture is accountable for shipping the contract, reference implementation or supported configuration, conformance suite, release documentation and named operator. Use an existing CIS service when its implementation passes the acceptance test, and have its owner close gaps. Where a new shared implementation is necessary, commission the smallest product-independent version using MyCTO as the first integration. Keep application language, product rules and provider-specific business choices in the use case. A capability earns the “shared” label when another internal AI project can adopt it with its own identities and policy configuration, without copying MyCTO data, code paths or business rules.

| ID | Reusable capability and what Architecture should deliver | First MyCTO proof and what other AI projects inherit | Delivery owner |
|---|---|---|---|
| **A1** | **Tenant, actor and workload authorization.** Standard subject and tenant claims, resource-to-tenant binding, delegated authority for users/service principals/jobs, explicit support roles, revocation/invalidation, and reusable backend enforcement and tests. | Two end customers under one reseller, plus Ops and a scheduled actor, prove least privilege and revocation. Future projects onboard a new domain with the same identity contract and their own membership rules. | CIS Architecture + Identity/Gateway + Customer Master |
| **A2** | **Durable AI workflow execution.** Package the supported workflow/outbox pattern with versioned events, consumer deduplication, durable operation records, timeouts, controlled replay, handoff and recovery on deployment. Define how adapter outcomes reconcile before retry. | A restarted renewal resumes once after a duplicate or missing callback. Future workflows reuse the state/event and recovery primitives with their own states, policy and deadlines. | Architecture + Workflow/Event Platform |
| **A3** | **Bound approvals and safe action execution.** Standard evidence for who approved which immutable action version, purpose, scope, expiry and result. Reuse Agent Bridge outcome work where supported. Provide a reference for scopes, approval handoff, concurrent decisions and current authorization at the commit boundary. | Prove separate owner/operator decisions, denial after offer drift, and correct outcome on duplicate approval. Other projects reuse approval evidence and enforcement while defining their own approvers and thresholds. | Architecture + Agent Bridge/Workflow + Security |
| **A4** | **Scoped context and data lifecycle.** Provide a supported method for server-enforced access, field minimization, provenance, freshness, purpose checks, cache invalidation and deletion/retention of originals and derived data. Establish separate storage rules by approved data class. | Show signed-in and scheduled reads observe the same customer boundary. While personal memory is deferred, validate revocation on structured records. Future workloads get a documented path before indexing personal material. | Architecture + Data/Knowledge/File Platform + Privacy/Security |
| **A5** | **AI runtime, model and tool control.** Standard runtime provisioning, environment and model entitlements, workload-scoped tool allow-lists, a governed read/write boundary, approved secret binding, budgets, processing constraints and coverage across input paths. | Provision the router with only approved context and prove a workload cannot reach unapproved tools or customer data. Future teams reuse the gateway configuration, deployment policy and test harness. | AI/MCP Gateway + Dev Studio + Security |
| **A6** | **Shared connector and transaction contracts.** Standard adapter behavior for actor/tenant scope, errors, async status, idempotency, reconciliation, limits and conformance. Publish supported provider operations and evidence, starting with Stellr and CIS commerce. Keep credit, payment and cash-posting execution in their domain services. | One authorized renewal, event, invoice lookup and timeout recovery work on the selected account. Future software, fulfillment and finance agents can use the same supported APIs and semantics. | Architecture + CIS API / Stellr / Commerce / Finance-AR |
| **A7** | **External AI ingress and notifications.** Reference portal/BFF edge, session binding, signed-in step-up, safe notification links, file ingress policy, external messaging approvals and tenant-aware channel integration. | Use email as notification and the signed-in portal for approvals. Future external projects reuse the ingress and identity pattern even when they choose different channels and UI. | Architecture + External Hosting/Identity + Notification Center |
| **A8** | **Evidence, observability and incident response.** Publish correlation fields, approved redaction and evidence storage, access/retention rules, cross-service trace lookup, alert routing, replay/restore expectations and escalation. | Trace one renewal end to end, including approval, downstream operation, reconciliation and authorized evidence review. Future projects reuse the same data contracts and operational integrations. | Architecture + SRE/Security + Audit/Log Services |
| **A9** | **Release and AI evaluation baseline.** Supported DEV/UAT/PROD paths, versioning and rollback for workflow/model/tool configuration, representative test identities and a shared conformance suite for tenancy, tool permissions, release/recovery and safe output. | Gate the first MyCTO rollout with a deployment/restore drill and common negative cases. Other AI teams run the same controls with their domain fixtures and model evaluation scenarios. | Architecture + Dev Studio/Release Engineering + AI Quality/Security |

**Sequence.** Standardize A1–A3 before authorizing live changes, alongside the selected A6 provider contract. Use A4/A5 and A7–A9 as initial release requirements scoped to the actual pilot data, surfaces and runtime. Personal memory, additional channels and new providers extend the standards when their own features enter scope. Adoption should use a documented interface or template, with a second AI project onboarding as evidence of portability. Deprecation, versioning and support belong to the shared capability owner.

## Full-scope ownership allocation

| Original region | Original engineering hours | Architecture-led capability hours | MyCTO-specific hours | Architecture share at midpoint |
|---|---:|---:|---:|---:|
| AI Core | 504–808 | 274–428 | 230–380 | 54% |
| Context Engine | 260–406 | 150–234 | 110–172 | 58% |
| Integration | 332–532 | 197–320 | 135–212 | 60% |
| Channels | 286–440 | 106–167 | 180–273 | 38% |
| Governance | 328–498 | 230–348 | 98–150 | 70% |
| External | 138–218 | 65–103 | 73–115 | 47% |
| **Total** | **1,848–2,902** | **1,022–1,600** | **826–1,302** | **55% architecture / 45% MyCTO** |

The split assigns hours already in the original estimate to the proposed accountabilities. The Architecture column includes standardization design, enablement, conformance and foundational work originally embedded in component ranges. Dedicated service owners deliver shared domain changes under that architecture. Product-side hours cover MyCTO integration and behavior even when they consume reusable services. The midpoint estimate is **1,311 / 2,375 = 55.2%**, paired low and high cases give 55.3% and 55.1%, and those endpoints are planning scenarios. These figures are judgment-based allocations, with overlapping work and unpriced platform implementation still subject to the build-time review. The separate **112–208h** allowance below funds platform **validation** for the narrower pilot. It does not measure the full-scope ownership share or price building the standards.

### Net-new build versus extension

| Scope | Net-new build | Extend existing capability | Reuse, configuration and other non-build effort |
|---|---:|---:|---:|
| **Full December 1 estimate** | **55%** | **32%** | **13%** |
| Architecture-led work | **32%** | **51%** | **17%** |
| MyCTO-specific work | **84%** | **8%** | **9%** |

Percentages are rounded independently. The full-scope denominator is the original **2,375h midpoint**. The Architecture and MyCTO rows use their own midpoints of **1,311h** and **1,064h**. The full-scope midpoint allocates approximately **1,311h net new**, **749h extension** and **315h configuration or other non-build effort**. The net-new total and the Architecture-led total happen to round to the same hours. Ownership and build type are separate dimensions.

**Classification rule.** Net new means a new owned capability or substantive application artifact, including a MyCTO workflow, adapter, portal or case model built on existing infrastructure. An extension changes a supported service or existing capability, such as adding a Graph operation to the shared proxy or expanding an existing approval contract. Reuse and configuration include access, migration/configuration, validation, and small allowances for deferred or manual items. Shared examples that move effort toward extension include the event outbox, Agent Bridge approval outcomes and AR cash posting. Existing case patterns and runtime primitives still leave the MyCTO implementation to build.

**How the estimate was derived.** Each ownership slice in the 40 cards and six regional allowances below was weighted at its midpoint. For mixed slices, planning shares were assigned in quarter increments by work type. For example, the Architecture share of orchestration assumes an even mix of new durable execution and extensions to existing workflow/event/approval primitives. The MyCTO share is new journey logic. Vault work is predominantly existing capability setup, with the Architecture estimate carrying an extension allowance for runtime binding. These are effort estimates pending service-owner validation. If an existing shared pattern cannot be extended, its affected slice moves to net new and may change the total.

For reference, the original labels give **5 of 40 cards marked New (12.5%)** and **28 marked Extend (70%)**. Those are card counts. Several cards marked Extend include a new MyCTO artifact, which is why this review also classifies the underlying hours.

### Allocation by component and cross-cutting work

Each row shows paired-endpoint hours and the work being assigned. Architecture-led entries specify the reusable outputs. The adjacent disposition tables carry the source citations and reuse limitations.

| Component or regional allowance | Architecture-led standard or proof | Architecture hours | MyCTO-specific work | MyCTO hours |
|---|---|---:|---|---:|
| **AI Core** | | | | |
| Router | A1/A5/A9 runtime entry, identity and common tool/eval checks | 8–14 | Intent and case handoff for Sam/Maria | 32–50 |
| Workflow orchestrator | A2/A3 shared case execution pattern, outbox, approvals, retry/replay | 82–116 | Journey state/step rules, deadlines and compensation decisions | 34–52 |
| Compute | A5/A9 supported runtime and release setup | 4–8 | App artifacts costed with their components | 0–0 |
| Shared LLM | A5 approved model, client, budget and processing defaults | 6–12 | MyCTO model configuration | 2–4 |
| Onboarding & Discovery | A1/A7 customer identity and onboarding authority pattern | 8–14 | MyCTO intake, role UX and onboarding steps | 16–26 |
| Proactive Monitor | A1/A2/A6 scheduled identity, event and provider-read contract | 12–20 | Seat trigger, freshness rule and notification criteria | 20–36 |
| Advisor & Configure | A4/A5/A6 trusted reads, provenance and tool scoping | 10–18 | Approved bundle rules and customer advice | 30–46 |
| Transact | A2/A3/A6 safe execution boundary and outcomes | 10–14 | Workflow binding to approved commercial operations | 6–10 |
| Eligibility & Credit | A1/A6 reusable authorized credit and eligibility interfaces | 12–20 | Policy integration and MyCTO exception behavior | 12–20 |
| Quote & Order Validation | A3/A6 standardized offer version, authority and provider evidence | 20–32 | Offer presentation, product checks and rerouting | 12–24 |
| Fulfilment Tracking | A6/A8 normalized status and evidence | 8–16 | Journey completion and customer status rules | 8–16 |
| Billing & Settlement | A3/A6/A8 approved AR integration and reconciliation contract | 24–38 | MyCTO case display, proposed-match handoff and exceptions | 16–26 |
| Exception Resolution | A2/A8 manual takeover, policy-safe retry and evidence pattern | 18–28 | MyCTO cases, queues and decision guidance | 22–36 |
| AI Core regional allowance | A1/A3/A5/A8/A9 common auth, traces, approval and evaluation | 52–78 | Product scenarios, per-flow alerts and app evidence | 20–34 |
| **Context Engine** | | | | |
| Context Assembler | A1/A4 reusable authorized slice pattern, minimization and provenance | 48–72 | MyCTO slice definitions and product-specific data logic | 32–48 |
| Tenant profile & inventory | A1/A4 scoped storage, identity and retention interfaces | 20–30 | MyCTO schema and inventory snapshots | 28–42 |
| Long-context memory | A4/A5 isolated storage/retrieval, erasure and runtime memory policy | 30–48 | MyCTO summaries and memory integration if included | 10–16 |
| Retrieval index | A4/A9 environment isolation and owned corpus onboarding | 8–16 | Product corpus and relevance evals | 8–16 |
| Q2C record | A2/A6/A8 reusable lineage and lifecycle evidence conventions | 14–22 | MyCTO Q2C stages, views and references | 18–26 |
| Context regional allowance | A1/A4/A8 shared access checks, lifecycle and evidence | 30–46 | Slice conformance tests, instrumentation and operational checks | 14–24 |
| **Integration** | | | | |
| Microsoft connector | A1/A4/A6 supported Graph/Stellr access, lifecycle and connector conformance | 64–104 | MyCTO field mapping, synchronization and operation binding | 48–72 |
| Commerce adapter | A2/A3/A6 owned transaction contracts, retry and read-back | 52–86 | Selected rail mapping and user journey integration | 44–70 |
| Manual fulfilment | A2/A8 shared task, takeover and reconciliation conventions | 22–36 | MyCTO routing, forms and task disposition | 18–28 |
| Future connectors | A6 common interface and conformance boundary | 3–6 | MyCTO backlog scope | 1–2 |
| N-03 read-only MCP | A1/A5 tool authorization, schema and service identity defaults | 28–44 | Product tool definitions and app configuration if needed | 12–20 |
| Integration regional allowance | A1/A2/A6/A8 connector auth, lifecycle, reliability and telemetry | 28–44 | Per-rail tests, app instrumentation and alerts | 12–20 |
| **Channels** | | | | |
| Teams | A1/A7 tenant-aware external bot and publishing/sign-in pattern | 30–45 | MyCTO manifest, messages, cards and channel flow | 38–59 |
| Web portal / N-11 | A1/A7/A9 secure external ingress, session and app release template | 28–44 | MyCTO portal, forms, statuses and application handlers | 68–104 |
| Email and push | A3/A7 link safety, notification identities and delivery conventions | 14–24 | MyCTO templates, cadence and reminders | 22–32 |
| Live meeting agent | Deferred work. Reusable media ingress would use A4/A5/A7 | 0–0 | Document MyCTO scope boundary | 2–4 |
| Ops Console | A1/A7/A8 reusable staff authorization, evidence and queue components | 14–22 | Case views, disposition actions and journey screens | 38–56 |
| Channels regional allowance | A1/A3/A7/A8 edge controls, delivery trace and link/ingress conformance | 20–32 | Product-specific negative tests and instrumentation | 12–18 |
| **Governance** | | | | |
| Identity & SSO | A1/A5 standard identity, tenant and service credential contracts | 28–44 | Product roles, app bindings and onboarding UX integration | 6–10 |
| Consent & least privilege | A1/A4/A5 common purpose grants, revocation and policy hooks | 34–50 | MyCTO purposes, UX and feature checks | 14–22 |
| Tenant isolation | A1/A4/A9 standard resource enforcement and conformance | 24–36 | MyCTO resource and data checks | 4–6 |
| Vault | A5/A9 standardized runtime secret binding and rotation | 10–16 | App credential inventory and configuration | 2–4 |
| Policy & approvals | A3 shared immutable evidence and authority semantics | 22–34 | MyCTO roles, thresholds, gates and decision tables | 18–26 |
| Audit | A8 shared audit transport, retention and integrity | 38–54 | Product event fields, timeline and Ops view | 18–26 |
| Monitoring | A8/A9 common telemetry, alert routing and incident interface | 18–30 | MyCTO SLIs, views and recovery runbook | 8–12 |
| AI guardrails | A5/A8/A9 common gateway and policy coverage plus shared evaluations | 24–36 | Facts/offer validation and product scenarios | 16–26 |
| Governance regional allowance | A1/A4/A8/A9 common release, threat/control baseline and recertification | 32–48 | MyCTO-specific safety evidence and release participation | 12–18 |
| **External systems** | | | | |
| Customer M365 tenant | A1/A4/A6 standardized GDAP, permissions and revocation | 18–27 | MyCTO onboarding guides, flow and data needs | 10–15 |
| TD SYNNEX commerce & billing | A3/A6 approved account/payment/tax and AR service contracts | 30–48 | MyCTO commerce policy integration and customer flow | 30–48 |
| Vendors & distribution | A6 shared product entitlement and status contract where needed | 6–10 | MyCTO bundle/allow-list selection and delivery criteria | 16–24 |
| On-site & partners | A2/A8 reuse handoff and evidence template if needed | 1–2 | MyCTO routing and partner-specific form | 5–8 |
| External regional allowance | A4/A6/A8 common egress, evidence and service conformance | 10–16 | Contract-specific watchdogs and case instrumentation | 12–20 |

### Cross-check against the design logic findings

| Deep red-team finding | Architecture-led standard and use-case boundary |
|---|---|
| RT-01, RT-02, RT-06, RT-14 · customer identity and all execution principals | **A1/A4/A5.** Central shared enforcement across user, scheduled, support and orchestrator calls. MyCTO supplies case membership, product access and authorized contexts. |
| RT-03, RT-04, RT-10, RT-15 · gate scope, waits, monetary drift and retry | **A2/A3/A6/A8.** Standard durable actions, evidence and controlled reconciliation. MyCTO supplies the allowed operation sequence, offer and exception rules. |
| RT-05, RT-17, RT-18 · channel identity, independent approval and email link handling | **A1/A3/A7.** Standard session, step-up and link handling with approval authority verified at action time. MyCTO chooses channels and designs the operator/owner experience. |
| RT-07, RT-08, RT-09, RT-22 · commercial eligibility, risk, cash and channel constraints | **A1/A3/A6/A8.** Existing Finance, Credit, Commerce and Compliance domains own authoritative shared check and posting interfaces. Venture and domain policy owners decide what is allowed. MyCTO integrates approved rules and task routes. |
| RT-11, RT-12 · Sam/Maria viability | **A4/A6.** Standard role, route and evidence contracts apply across projects. Signal selection, bundle, outcome promise and pilot scope remain product work. |
| RT-13, RT-16 · tool/input safety and model data processing | **A4/A5/A9.** Shared runtime policy, allowed data paths and conformance. MyCTO adds rules and tests for its prompts, sources and outputs. |
| RT-19, RT-20, RT-21 · consent, propagation and deletion | **A1/A4/A8.** Standard purpose, revocation, deletion and evidence governance. MyCTO defines its permitted data uses and implements the user-facing grant/revoke flow. |
| RT-23 and estimate/method findings · cost, capacity and evidence | **A5/A8/A9.** Shared quotas, usage units, cost/trace reporting, release evidence and reference sizing assumptions. MyCTO owns forecast volumes, pricing, support demand and outcomes. |

The deep red-team note is used here for coverage of findings, including claims it marks for verification. See [deep design-logic review](010-mycto-cis-deep-red-team.md). The estimates here allocate ownership of work. They do not establish legal conclusions, live controls, Jira status or new platform delivery dates.

## Build-time validation

- **Verified arithmetic.** The 40 card headings sum to **1,594–2,504h**. The six regional allowances for security, observability and evaluation sum to **254–398h**. Combined, they reproduce **1,848–2,902h**. N-03 is counted once inside Integration. The 39 chart components include three gap/manual cards. The API count also includes an event family and is distinct from the count of independently operated services. [Original estimate and API tables](../cis-build/001-mycto-cis-build-assessment.md)
- **Itemized evidence varies by region.** The AI Core has 12 of 13 cards with a headline range and work items without their own hour allocations. The Orchestrator's four itemized tasks add to 116–168h. Most other regions have line-item estimates that add up, but some lines assume a capability that is still open, such as Knowledge Service purge or an Aggregate secret binding. The bands also straddle rubric thresholds. For example, 68–104h for Teams overlaps M and L, 16–32h for retrieval overlaps S and M, and 6–10h on-site exceeds the XS ceiling at the high end.
- **Count shared work once.** The original puts client setup/allow-lists in AI Core, Integration and Governance, and says the Governance CI check replaces earlier checks. It requests 11 credential pairs against a router plus nine listed journey agents, with some steps designated deterministic. It includes gate binding in N-01, channels, policy and commerce. It prices tenant checks, GDAP role/revoke, retry/read-back, audit event transport, and inventory/Ops screens in multiple places. Keep the common mechanism, per-edge integration and negative testing as separately owned line items.
- **Separate missing work from contingency.** N-04 implementation is excluded. A live payment path assumes the right hosted contract and does not settle orchestration of expiry, reversal, charge and reconciliation. Confirm whether the 24–40h of Graph route work prices an app adapter or a shared provider change. Pay down unknowns with named evidence gates for external identity, tenant enforcement, memory lifecycle, release environment and account/credit. Record any platform delivery as its own dependency.
- **Validate the logic before adding engineers.** Under the original 90 productive engineering hours/week assumption, the headline effort gives roughly 20.5–32.2 capacity weeks. That division does not account for platform lead time, release windows or sequential proofs. The CIS versus Foundry deck uses different channel scope and agent counts, and the CIS platform estimate includes unresolved work. Compare the same pilot, data boundary, production controls and owner obligations before using the percentage difference. [CIS vs Foundry comparison](../platform/005-mycto-cis-vs-foundry-comparison.md)

### Proposed controlled pilot · MyCTO implementation

Assumption for sizing. One US region, one supported Stellr renewal rail, two pilot customers, email plus authenticated portal, one router, deterministic business steps, simple Ops queue, and structured case history. Sam starts with unassigned seats and a gated renewal on the selected rail. Maria starts from a typed request and an approved bundle with indicative pricing and an Ops handoff for a formal quote. Executable hardware quotes/orders, card processing, personal vector memory, Teams distribution, person-level inactivity, Google/HRIS, Intune and on-site dispatch stay outside this scope. Payment remains with the existing channel and owner. Use read-back evidence before representing a renewal as applied or savings as achieved.

| Pod package | Hours | Basis and done condition |
|---|---:|---|
| App/runtime setup and router | 32–56 | Provision and smoke supported environments, create one typed router and two handoffs, and verify bounded intent scenarios. |
| Durable case, gate and event workflow | 104–160 | Case state and transition tests, version-bound approvals, expiry/resume, and duplicate/stale/unknown result handling. Assumes an approved shared outbox template and existing deployment path. |
| Customer membership, inventory and slices | 80–128 | Pod-owned onboarding/mapping, role lifecycle, snapshots/freshness, narrow case views and product-specific consent. Assumes the central customer principal and service entitlement are proven. |
| Stellr adapter and read-back | 136–216 | Inventory/renewal reads, one gated write, status and invoice mapping, operation reconciliation, two-customer conformance and provider errors. Assumes supported UAT operations and a production path. |
| Portal, email and Ops surfaces | 96–160 | Signed-in intake/status/approval forms, email prompts, a bounded internal queue, and required evidence screens. |
| Journey rules and gates | 80–128 | Sam trigger and effective-date/offer checks, Maria bundle/quote and manual handoff rules, and approval, reject and exception states. App rules consume operations from the adapter. |
| App audit, trace and operations | 64–104 | Case evidence, trace correlation, application alerting, reporting and runbook, over shared tooling. |
| Integrated acceptance and release | 96–160 | Two-customer boundary tests, retry/recovery and rollback drills, journey evaluation, pilot release preparation and fix allowance. Package-local unit/conformance checks stay with their builders. |
| **MyCTO subtotal** | **688–1,112** | Engineering effort assuming the platform validation gates pass. |

### Platform and domain-owner validation allowance

| Proof package | Hours | Owning teams and output |
|---|---:|---|
| Account identity and entitlements | 24–40 | Architecture, Identity, Customer Master and Stellr prove customer/actor propagation and entitlement in the selected model. |
| Runtime, release, event and approval reuse | 24–48 | Dev Studio, Workflow/Event and Agent Bridge demonstrate reusable execution and approval paths and decide whether a service change is needed. |
| Supported rail and recovery | 24–48 | Stellr/Commerce/Finance walk the actual renewal, read-back and failure semantics with identity and Ops. |
| Data, audit and security contract | 20–36 | Security, Privacy and platform data/telemetry owners approve minimal pilot data, enforceable boundaries, and evidence. |
| Production readiness and ownership | 20–36 | Architecture, hosting and SRE review target environment, continuity and ongoing ownership with domain and pod operators. |
| **Platform/service-owner validation subtotal** | **112–208** | Design, review and conformance work. No new shared platform capability is priced here. |

**Combined engineering allowance for this scoped pilot and its validation is 800–1,320h.** Shared service implementation is a separate workstream when validation finds a missing capability. The platform owners need to estimate an actual interface change, including release and ongoing support, before it enters the schedule. If the shared identity or safe-write proof fails, move the corresponding flow to read-only evidence or hold it for the dependency. Those are scope changes to record before presenting a date.

### Additions to size after a scope decision

| Capability | Starting evidence or allowance | Sizing boundary |
|---|---|---|
| Teams | Original 68–104h card | Re-estimate after proving deployment to a customer tenant and deciding signed-in portal links versus native approvals. |
| Second commerce rail and hands-free Maria ordering | Original two-rail 96–156h adapter includes pieces already in the pilot | Estimate the incremental second rail, CPO authorization/quote-to-order, tax, evidence, manual recovery and partial commercial outcomes together. A cross-rail case may fail one operation after the other commits. |
| Assigned-but-idle seats and device coverage | Original 24–40h proxy-route line includes several routes. `CLOUD-28062` is a Partner Center integration cited at 80–120h in its Confluence analysis. | Start with one agreed signal and prove the exact route and provider permission. Size per-user workload evidence separately from aggregate insights, then size Intune and enrollment separately. [Microsoft ASPX Growth analysis](https://confluence.synnex.com/pages/viewpage.action?pageId=761900836) |
| Personal memory, uploads and transcripts | Original 40–64h memory and 12–16h portal transcript line | Estimate purpose/consent UX, ingress controls, approved store/isolated retrieval, deletion and support after deciding data scope. Knowledge owners estimate any missing platform primitive. |
| Payments, AR and complex fulfilment | Original payment adapter 24–40h excludes N-04 implementation and leaves the commercial rail open | Finance and AR validate supported capture/refund/matching interfaces and approvals. Price product integration separately from a new service contract or operational policy. |
| Google/HRIS, on-site and other providers | Original cards allocate interfaces/manual routing | Require the chosen provider, customer authority, inputs, failure model and operations expectation for each estimate. |

## What to bring to the architecture review

1. **An architecture decision on the boundary.** Put Architecture and the named service owners on one diagram that shows the actual owner/operator, scheduled workload and staff identities, their tenant bindings, draft/commit boundaries, audit and operational owners. Mark every remaining assumption on the affected interface.
2. **An evidence walk-through in order.** First prove two fresh customers under the chosen account model. Then demonstrate a version-bound renewal and a lost-response recovery with operational read-back. Show an account or grant revocation before a later step executes. Record service/environment, request IDs, actor and expected versus observed effects.
3. **An ownership and estimate decision.** Confirm the pilot and material exclusions, the cases that deserve independent AI agents, shared capabilities that have an owner and a delivery plan, any work to keep manual, and which reportable milestones can occur while dependencies are pending.

The validation is based on Confluence, the prior Lucid/CIS KB evidence and the published effort breakdown. NDP-8311 is UAT evidence, and the other deployment reports apply to their stated products and environments. MyCTO deployment and downstream writes remain untested. Jira current-user authentication failed again on direct reads of NDP-8311, NDP-7270 and NDP-7491. The proposed scope and owner assignments in this note are review positions. [Prior evidence and Jira limitation](009-mycto-cis-architecture-red-team.md#evidence-and-follow-through)
