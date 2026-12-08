---
tags:
  - fde
  - mycto
source: https://claude.ai/artifact/RhQ6K6G8oA5gfJqqLdAC5q
updated: 2026-12-01
---
> Converted from the Claude artifact [MyCTO CIS Build Assessment](https://claude.ai/artifact/RhQ6K6G8oA5gfJqqLdAC5q). Inline code labels mark build type: `Reuse`, `Extend`, `New`, `Gap`. Summary: [[002-mycto-cis-executive-summary]].

# MyCTO CIS Build Assessment

> **Reconciled planning estimate.** Allow **740–1,200 h** for the architecture audit’s core scope (including WebChat/Teams and confirmed execution), **34–36%** below its original baseline of 1,152–1,814 h. Allow **1,410–2,270 h** for the full six-region scope, **22–24%** below 1,848–2,902 h. Both ranges are low-confidence engineering allowances and exclude calendar waits. The original component estimates below document the December 1 assessment. Live Jira and the audit strengthen the case for reusing Stellr inventory and sync, quote REST routes, AR matching and external storefront precedents. They also surface release and integration work for authorization, approval/recovery and write verification. The reconciled rubric counts 8 of 20 capabilities with reusable primitives (40%), 5 awaiting a release or target-use proof (25%), and 7 needing new shared or application work (35%). [Reconciliation and estimate basis](https://chatgpt.com/space/page_f0d68c65a26c81918fdd90ff2cdf6f9f)

How feasible each component of the aspirational MyCTO architecture is to build in the current CIS ecosystem with Dev Studio, and how much work it takes. All six regions are assessed (Channels and External together in run 5).

- **Regions completed:** 6 / 6
- **Last updated:** 2026-12-01 · Run 5 (Channels + External)
- **Source chart:** [Lucid, page 1 "MVP Architecture"](https://lucid.app/lucidchart/042d477d-7b02-4a31-b08b-3d137e2e63ee/edit)
- **CIS build drawing:** [Same doc, page "1.1 - MVP in CIS"](https://lucid.app/lucidchart/042d477d-7b02-4a31-b08b-3d137e2e63ee/edit)

Sources, in priority order: Atlassian Confluence (primary), CIS API KB MCP and the "TD Synnex Partner API and MCP Capabilities" PDF (gap checks only, PDF read from run 3 [X1]). Jira could not be read in any run (see P-01). The `res/` inventory folder is still empty (P-02). Azure items in the chart are treated as capability needs and mapped to CIS equivalents. The Lucid page 2 drawing is suspended (all items deleted on 2026-12-01, free-plan limit); this page is the record.

## Original effort by region

| # | Region | Components | Reuse | Extend | New | New APIs / MCPs | Hours (min–max) | Feasibility |
|---|---|---|---|---|---|---|---|---|
| 1 | AI Core | 13 | 2 | 11 | 0 | 4 | 504–808 | Yes. 4 components Partial (identity, signals, remittance matching). |
| 2 | Context Engine | 5 | 1 | 3 | 1 | 2 | 260–406 | Yes. Tenant profile is Partial (tenant key P-03, Graph feed). Memory erasure has no CIS API yet (P-16). |
| 3 | Integration | 4 | 0 | 3 | 0 | 2 | 332–532 | Partial. Users, licences, seats, quote and order paths exist (Digital Bridge / Stellr, acpop-service). Gaps: commercial account for micro-SMB (P-21), Intune devices (P-23). Future connectors deferred (1 Gap). |
| 4 | Channels | 5 | 0 | 3 | 1 | 1 | 286–440 | Yes for email, portal and Ops Console. Partial: Teams distribution into micro-SMB tenants (P-38); no native push (P-41). Live meeting agent deferred (1 Gap). |
| 5 | Governance | 8 | 1 | 5 | 2 | 2 | 328–498 | Yes for mechanisms (Vault, GSSO, guardrails, Decision Rules, Alert Center). Partial: owner identity (P-30), gate thresholds (P-33), groundedness check to build (P-35). Consent registry and decision audit are new builds. |
| 6 | External | 4 | 0 | 3 | 0 | 0 | 138–218 | Partial. Contracts exist for GDAP, payment, tax, tracking. Open business decisions: account model (P-21), payment method (P-43), vendor resale rights (P-44). On-site dispatch is manual (1 Gap). |
|  | Total (completed regions) | 39 | 4 | 28 | 4 | 11 | 1,848–2,902 |  |

AI Core hours = 432–696h for the 13 components plus 72–112h of region-wide security, observability and evaluation work. Context Engine hours = 216–336h for the 5 components plus 44–70h of region-wide security and observability work. Integration hours = 252–404h for the 4 chart components, plus 40–64h to build N-03 (contract from AI Core), plus 40–64h of region-wide security and observability work. Integration's Reuse/Extend/New columns add to 3 because Future connectors is a deferred Gap; later connectors (about 40–80h each) are not counted. Governance hours = 284–432h for the 8 components plus 44–66h of programme-level security (threat model, pen test, recertification, sign-off) and governance observability. Channels hours = 254–390h for the 5 components plus 32–50h of security and observability. External hours = 116–182h for the 4 contracts plus 22–36h of security and observability; External covers contracts and adapters only, and the adapter plumbing itself is counted in Integration (N-07, N-08). Channels and External each have one deferred or manual Gap, so their Reuse/Extend/New columns add to one less than the component count. Governance also holds the consolidated security register for all regions; per-region security hours stay in their regions. The N-01 `q2c` and N-06 `myctoTenantMember` extensions are not counted as new APIs. Lead times for platform approvals (LLM key, AgentForge/Agent Builder tenant, MCP client IDs) are calendar time and are not counted in hours.

## Decisions and mappings

| ID | Date | Region | Decision | Rationale |
|---|---|---|---|---|
| D-01 | 2026-11-30 | AI Core | Azure OpenAI → **CIS AI Gateway** (LLM access, budgets, guardrails). | AI Gateway is the CIS middleware between agents and LLMs (OpenAI, Azure AI, on-prem) with management, security and monitoring [C12]. Guardrails already run Content Safety checks plus custom rules [C10]. |
| D-02 | 2026-11-30 | AI Core | Azure Container Apps / App Service → **CIS Kubernetes via Dev Studio DP/DO + OneTool NDP**; agent runtime = **Agent Builder tenant** (AI Workflow engine by default, AgentForge engine where needed). | Dev Studio deploys workflows, events and components through DP/DO [C23][C25]. Agent Builder is multi-tenant and supports both AI Workflow and AgentForge engines [C8]. Resolves the chart's "Compute OPEN" tag pending platform-team confirmation. |
| D-03 | 2026-11-30 | AI Core | Durable Functions / Service Bus → **Dev Studio Workflow (BPM) + Human Task node + Dev Studio Events + Schedule**. | CIS guidance: "AI handles understanding and interaction; Workflow handles rules, execution, and control" [C3]. Human Task nodes pause for approval [C13]; events trigger workflows [C16]. |
| D-04 | 2026-11-30 | AI Core | Long waits (fulfilment, settlement, owner approval) are **not** held as parked human-task workflows. Case state lives in a new `mycto-case-service`; workflows resume on events. | CIS governance calls using human-task workflows as pause nodes "extremely bad design" after one business accumulated more than 10,000 pending tasks [C14]. |
| D-05 | 2026-11-30 | AI Core | MyCTO gets its **own Agent Builder / AgentForge tenant**. The PartnerFirst-Commerce 8-sub-agent tenant is precedent only, not reused. | Tenants are the isolation unit [C7][C8]. The PartnerFirst tenant serves resellers with a different identity model [C1]; sharing would widen blast radius. |
| D-06 | 2026-11-30 | AI Core | Entra app registration per agent → **one AI Gateway client ID + one MCP client ID per agent** (`ai_df_mycto_*`, `mcp_df_mycto_*`). | Least-privilege identity per agent. Today client IDs are issued per tenant [C1][C9]; per-agent issuance must be confirmed with the AI/MCP Gateway team (P-04). |
| D-07 | 2026-11-30 | AI Core | Customer scope (custNo) is injected by the MCP **parameterHandler from the caller's token**, never supplied by the LLM. | MCP Framework supports `parameterHandler` sourcing `custNo` from UserInfo [C9]. Stops an agent from requesting another customer's data even under prompt injection. |
| D-08 | 2026-11-30 | AI Core | Transact and Eligibility & Credit run as **deterministic workflow steps**; the LLM only explains results. | Keeps the money path free of model judgement, same split as the Flagship Agent where the AI node "does not directly create CRM records" [C3]. |
| D-09 | 2026-11-30 | AI Core | Proposed: unmatched remittance is **auto-posted only on exact match**; otherwise routed to an AR human queue. Needs owner sign-off. | The chart says Billing & Settlement handles unmatched remittance with no human gate. That conflicts with the brief's rule that every step changing money keeps a human gate (P-08). |
| D-10 | 2026-11-30 | All | Lucid page "1.1 - MVP in CIS" keeps page 1's arrangement but scales each region 1.35× (AI Core spans x 1260–3555, y 260–1610). Later regions are placed relative to it rather than at page 1 coordinates. | CIS labels (equivalent, build type, size, hours) do not fit page 1's box sizes at a readable font size. |
| D-11 | 2026-12-01 | Context Engine | Azure Database for PostgreSQL → **regional MySQL tables exposed through a Dev Studio CRUD Service** (API type BACK-END only) for the tenant profile and tech inventory. | CRUD Service generates REST APIs over MySQL tables and records an audit log of every change automatically [C30]. PostgreSQL does not appear in Atlassian as a CIS standard store; CIS documents MySQL, Sybase, MongoDB and ES [C30][C28][C34]. Relational shape (tenant → users → licences → devices) suits MySQL. |
| D-12 | 2026-12-01 | Context Engine | Azure AI Search → **Knowledge Service (Elasticsearch kNN + fusion) + Workflow Knowledge Base Node**. Resolves the chart's OPEN tag: the MVP index holds **shared, non-tenant content only** (catalog and bundle guides, licence rules, policy). | Knowledge indexes are isolated per knowledgeId and company (`ak_${knowledgeId}_${companyName}`), not per customer, and retrieval filters are supplied by the caller [C27]. Keeping tenant data out of the shared index removes a cross-tenant leak path; tenant facts come from the profile store through the Assembler. |
| D-13 | 2026-12-01 | Context Engine | Long-context memory = **two tiers**: Redis for the live conversation (Flagship pattern, 12h) and one new knowledgeId `mycto_memory` for transcripts and decisions, with `tenantRef` as a mandatory keyword field. Not one index per tenant. | Precedent: `sales_ai_assistant_chat_memory` index and sales-ai-service chat-history persistence in Knowledge Service [C35][K8]; Redis memory in the Flagship Agent [C3]. A per-tenant knowledgeId does not scale to micro-SMB volumes, so isolation is enforced by the Assembler injecting the tenant filter (P-14). |
| D-14 | 2026-12-01 | Context Engine | Q2C transaction record = **a `q2c` sub-resource of N-01 mycto-case-service** holding references to CIS records (quote, order, tracking, invoice, remittance), not copies. Chart connectors "6 · shipment" and "7 · settlement" from Fulfilment and Billing are re-routed: the agents propose, the orchestrator writes. | CIS order, invoice, payment and tracking services are already systems of record [K3][K4][K5][K6][K10]. Agents writing stores directly breaks the isolation rule (agents talk only through the orchestrator) (P-19). |
| D-15 | 2026-12-01 | Context Engine | Context Assembler (Azure Data Factory icon) → **Dev Studio Aggregate Service script** (aggrConfig engine, Internal access scope), exposed as N-05 and callable only by the orchestrator. The chart's "read / write stores" is narrowed to **read-only**. | Aggregate Service composes multiple APIs in a script and has engine and access-scope controls [C32][C33]. The AI Gateway's customer-data-access AGGREGATE rule already runs identity-aware checks on Aggregate Service (precedent only) [C31]. One reader and one writer make the audit trail simple. |
| D-16 | 2026-12-01 | All | Lucid page 2: Context Engine region placed below AI Core at x 1258–3556, y 1869–2614 (container `5qIRgm2L4PlQ`), same 1.35× scale. New-API boxes sit at the top of the region so connectors from the AI Core edge run straight down. | Keeps the page-1 arrangement (Context Engine under AI Core) and avoids connectors crossing AI Core shapes. |
| D-17 | 2026-12-01 | Integration | Chart connectors "1/6 · provision" (Journey agents → Graph connector) and "5 · quote & order" (Quote & Order Validation → commerce adapter) are **re-routed through the orchestrator**. Agents propose; the orchestrator calls N-07 / N-08 with a gate token. | Same rule as D-14: agents talk only through the orchestrator, and every step that spends money or changes a tenant keeps a human gate. Digital Bridge's own `submit_order` tool is meant for use "only after the user has reviewed and explicitly approved" [C44] (P-25). |
| D-18 | 2026-12-01 | Integration | N-03 `mycto_mcp_server` is **read-only**. The R1 contract tools that write (`order.submit`, `subscription.changeRenewal`, `quote.createDraft`) become orchestrator calls to N-08. The `graph.*` reads become N-07 calls whose results reach agents only as N-05 slices. | TD SYNNEX MCP tools are labelled Read or Write, and Write tools "require explicit approval before use" [X1]. Keeping writes out of MCP lets the gate token be checked server-side in one place (D-08). It also keeps tenant inventory on the slice path built in R2 (D-15). |
| D-19 | 2026-12-01 | Integration | MS Graph / Entra / Intune → **Stellr (StreamOne) Microsoft-tenant APIs through digital-bridge-service** for users, licences, groups, seats and GDAP consent. The **MicrosoftApiProxy aggregate / outbound-api-proxy** covers Graph reads that Stellr lacks (devices, SKU usage, sign-in activity). MVP does not register its own multi-tenant Entra app. | These paths exist and were exercised in UAT [C44][C45][C39][C38]. GDAP is the consent model TD SYNNEX already uses for customer tenants [C44][C41]. A new Entra app would add per-tenant consent, a secrets path and a security review with no extra capability for MVP. |
| D-20 | 2026-12-01 | Integration | Commerce adapter OPEN tag → **two rails behind one facade (N-08)**. Hardware and bundle quote/order go through **acpop-service CPO** (`/api/cpo/create/flow`, then `/api/cpo/{cpoId}/poToSo`), which is the CIS quote ("Webquote where available"). M365 seat changes go through **Stellr subscriptions** (create, changeSeats, renew). Partner API order-status and invoice calls cover read-back. The commercial account MyCTO transacts under stays open (P-21). | `create/flow` is idempotent under a CREATE_PO lock and can auto-convert to an order [K13]. Stellr exposes changeSeats and async operation status [C44]. Partner API covers SubmitPO, order status and invoices [X1]. The rail decision is sequenced after demand and digital experience by the venture team (business case brief). |
| D-21 | 2026-12-01 | Integration | Supervised manual fulfilment = a **Human Task work item on an AMIS queue** with a reconciliation step before the case resumes. The Ops Console screen itself is built in Channels (R4). | The work is real human work, not a parked pause, so it fits Human Task guidance [C13][C14]. AMIS pages and queue columns are configurable in Dev Studio [C48][C49]. |
| D-22 | 2026-12-01 | Integration | Future connectors (Google Workspace, QuickBooks / Gusto, RMM, security tools) are **out of MVP scope**. Only the adapter interface is defined now; later connectors follow the Connector Bridge pattern. | The chart marks them "(Future)". CIS has a documented 5-phase connector method that names QuickBooks [C47] and a running Connector Bridge for ConnectWise, Autotask, ServiceNow and HubSpot [C46]. |
| D-23 | 2026-12-01 | Governance | Entra ID → **three identity planes**. Owners sign in through login-portal / GSSO external accounts bound to a tenantRef in N-06 (`myctoTenantMember`). Staff use GSSO → Entra AD with SPY roles. Agents and services use per-agent AI Gateway / MCP clients and per-service keys. No separate customer identity provider for MVP. | login-portal already provides OAuth2 / OIDC with token rotation and revocation, and GSSO is the CIS account store for external users [C55][C54]. CIS services already authenticate this way [C53]. A second identity provider would duplicate account recovery, MFA and audit. Account type for micro-SMB owners still open (P-30). |
| D-24 | 2026-12-01 | Governance | Consent → **new N-09 consent registry** (CRUD Service, BACK-END) with a deny-by-default check called by the orchestrator, the Assembler and memory ingest. GDAP status is mirrored from N-07; Stellr stays the source of truth. | No consent store exists in CIS [K17]. The chart requires "Meeting consent verified first; else nothing ingested" (page 3). One registry lets one revocation stop every use of the data. |
| D-25 | 2026-12-01 | Governance | Key Vault → **CIS Vault**: one `mycto` vault per environment, one vault detail per identity, two named owners, expiry mail to the pod list. No secret values in p1helper or Dev Studio scripts. | CIS Vault is built on Azure Key Vault and HashiCorp, with owner isolation, expiry reminders and an SDK [C56][C57]. The AI Gateway already reads credentials from it [C62][C31]. |
| D-26 | 2026-12-01 | Governance | Policy & approvals → **Dev Studio Decision Rules** for gate routing and thresholds (SPY title lookup), Human Task for the human step, N-01 token for the binding. Each gate record stores ruleKey and version. **Auto-approve is out of MVP**, with no code path. Exact-match remittance posting (D-09) is the only non-human money step and needs sponsor sign-off. | The Decision Rule component supports cumulative threshold tiers and SPY approver lookup [C58][C34]. The chart marks auto-approve "Future". Storing the rule version makes each approval replayable. |
| D-27 | 2026-12-01 | Governance | Audit log → **new N-10 append-only audit service** on a Dev Studio MongoDB component, with a hash chain per case. Existing logs (log-service traces, Data_Change, Agent Builder Activity Logs, AI Gateway logs) are **linked by ID, not copied**. Payload snapshots are redacted at end of retention; hashes are kept. | Each existing log covers one layer [C19][C59][C8][C9]; none gives a single ordered, tamper-evident case timeline. Linking avoids a second copy of prompts and personal data. Redacting while keeping hashes balances erasure against audit (P-32). |
| D-28 | 2026-12-01 | Governance | AI guardrails → **AI Gateway Guardrails**: Prompt Shield ENFORCE on the router and any agent that reads customer text; other agents AUDIT in UAT and ENFORCE before PROD. "Verified facts vs assumptions" → **deterministic claims validator in the orchestrator** (each fact must cite its slice source; prices must match N-08), not an LLM judge. | Guardrail modes are per bot, client and model [C62]. No groundedness guardrail exists in CIS [K19]. A deterministic check keeps the decision outside the model, as D-08 does for money. |
| D-29 | 2026-12-01 | All | Security is consolidated in a **single register in R5**. Per-region security hours stay where they were counted; R5 adds only programme items (threat model, pen test, recertification, release sign-off). MyCTO AI Gateway clients must run with AAD log enforcement enabled. | The brief makes Governance the consolidation point. AI Gateway log enforcement is off by default and TestAs sessions can otherwise view prompts [C62] (P-37). |
| D-30 | 2026-12-01 | Channels | All customer channels share **one backend, N-11 `mycto-channel-bff`** (Aggregate Service, External scope, behind login-portal). The Teams bot, portal and email landing pages reach the router and orchestrator only through it; tenantRef comes from the session. | One place to enforce tenant scope, consent and step-up for every channel. Aggregate Service supports an External access scope [C32]. Stops the portal calling AgentForge threads directly through ext-common-component [C68][C70]. |
| D-31 | 2026-12-01 | Channels | Teams app = **a MyCTO multi-tenant Teams bot** on the AgentForge Teams Bot integration, with approval cards through Notification Center action buttons. The Digital Bridge Teams app is precedent only. | AgentForge and Notification Center already support Teams [C68][C67][K20]. Digital Bridge serves resellers with a different identity model and is installed by custom upload [C46][C69] (P-38). |
| D-32 | 2026-12-01 | Channels | Web portal = **a new external P1 app** on the EC domain using login-portal, WbChat and exempt-login pages. Owner approvals are made on the portal; email and Teams link to it. | LEAP agentic renewals proves the emailed-link → public offer-page pattern on P1 [C71][C72]. One approval page keeps the offer hash and audit in one place. |
| D-33 | 2026-12-01 | Channels | Email approval links are **exempt-login tokens bound to gate ID + offerHash**, single use and short-lived. The token allows viewing only; Approve or Decline needs a signed-in owner or an emailed verification code. Test environments redirect all mail to a capture inbox. | Exempt-login and verification-code proxy login exist [C72][C73][C74]. A spend decision should not rest on possession of a forwarded email. Email override is LEAP's mandatory safeguard [C71]. |
| D-34 | 2026-12-01 | Channels | "Mobile push" in MVP = **Teams mobile notifications and email**. No native MyCTO mobile app. | Notification Center's MOBILE channel targets the TD SYNNEX Raptor app [C67]. A native app is a separate product (P-41). |
| D-35 | 2026-12-01 | Channels | Live meeting agent is **out of MVP**. Consented async transcript upload covers hiring-intent capture. | The chart marks it "(Future)". Only a personal prototype exists [C75]. |
| D-36 | 2026-12-01 | Channels | Ops / Specialist Console = **AMIS pages and Human Task queues on MyCIS**, reading N-05 ops slices and the N-10 timeline; actions go through the orchestrator. | AMIS and Human Task are the CIS internal work-queue tools [C48][C49][C13]; staff already sign in through GSSO → Entra AD [C54]. |
| D-37 | 2026-12-01 | External | Customer-tenant contract = **a fixed GDAP role template** (no Global Administrator; device and report roles only when their routes exist), a CSP relationship via Stellr, a throttling contract and an offboarding step. Two synthetic tenants for testing. | Stellr exposes customer roles and GDAP assignment [C76][C77][C44]. Least privilege in the customer tenant answers the chart's "no unrestricted admin" (D-28). |
| D-38 | 2026-12-01 | External | Proposed payment rail: **card on file through credit-cc and FirstData tokenisation**, authorised at owner approval and captured at shipment or activation; hosted capture so MyCTO is outside card-data scope. Net terms only when credit approves. Needs venture sign-off (P-43). | CIS already tokenises, bills and refunds cards for end customers [K24][C83]. Authorising at approval binds money to the approved offer; capturing at shipment matches the "invoice → payment matched" step. |
| D-39 | 2026-12-01 | External | Tax on offers comes from **tax-service through the quote**; no separate tax engine. | tax-service and the P1 TAX API already compute sales-order tax with Avalara rates [K23][C79]. The approval page must show exact tax (page 3). |
| D-40 | 2026-12-01 | External | Vendor resale rights enforced by a **catalog allow-list decision rule** until a vendor-authorisation API exists; the MVP bundle uses only SKUs confirmed for direct sale. | No resale-rights API or list was found [K25]. A rule keeps the check deterministic and versioned (D-26). |
| D-41 | 2026-12-01 | External | On-site work = **manual dispatch request** from the Ops Console to TD SYNNEX Services; the partner network is out of MVP. | No dispatch API or US on-site catalogue was found [C82]. The partner is OPEN on the chart. |

## What needs an answer

| ID | Region | Problem / question | Impact | Owner |
|---|---|---|---|---|
| P-01 | All | Jira MCP failed with "Invalid header-based Jira token or configuration" in runs 1–5 (last checked 2026-12-01). No Jira keys could be checked for existing builds. Confluence pages cite DBRIDGE-*, LAER-* and NDO-* keys that could not be opened. | Possible missed in-flight work; citations are Confluence + KB (+ PDF from run 3) only. | User (re-auth Jira MCP) |
| P-02 | All | `data-reqs/res/` ecosystem inventory is still empty (checked run 3). From run 3 the brief points at the "TD Synnex Partner API and MCP Capabilities" PDF instead, which was read [X1]. | Gap checks used CIS API KB + PDF. | User |
| P-03 | AI Core | How is a micro-SMB end customer identified in CIS? The MCP tenant scoping uses `custNo`/`systemNo` from the token [C9]; an end-user on the direct-commerce rail may not have a CIS customer number. | Blocks tenant isolation design, credit checks and onboarding. | Venture team (demand side) + CIS customer master |
| P-04 | AI Core | Can AI Gateway and MCP Gateway issue client IDs per agent rather than per tenant? | Without it, agents in the tenant share one identity (violates isolation rule). | AI / MCP Gateway team (contacts on P1 AgentForge page) |
| P-05 | AI Core | Which engine for each agent: AI Workflow Agent Node or AgentForge (DeerFlow)? Chart marks Compute as OPEN. | Affects runtime, memory model and estimates for Advisor and Exception agents. | Pod + platform team |
| P-06 | AI Core | Model availability differs by engine: Agent Node lists gemini-2.x/3 and gpt-4o/4.1-mini [C4]; AgentForge tenants run gpt-5.4-mini / gpt-5.6-terra [C1]. | Prompt quality and cost assumptions. | AI Gateway team |
| P-07 | AI Core | UAT LLM budget defaults to $50 per client per month [C11]. With per-agent clients, load and eval runs will hit the cap. | Testing throughput; needs a budget request. | Pod lead |
| P-08 | AI Core | Chart: "Unmatched remittance handled by Billing & Settlement agent (no human gate)". Conflicts with the human-gate rule. | Financial control and audit risk. | Finance / AR owner + sponsor |
| P-09 | AI Core | No remittance-matching API found in KB; payment-service exposes only a paged remittance query [K5]. | Billing & Settlement needs a new API (N-04). | FinOps (finops-ai tenant is in Dev [C1]) |
| P-10 | AI Core | Source of the "hiring intent" signal for Proactive Monitor is undefined. Unused-seat signals can come from Graph; hiring intent cannot. | Maria journey trigger may need to be conversational only for MVP. | Pod |
| P-11 | AI Core | Agent Builder supports Test only after deploy, and only in DEV/UAT [C8]. | Slow iteration; offline eval harness added to estimate. | Pod |
| P-12 | AI Core | Conversation memory pattern uses Redis with 12h default retention [C3]. Retention and residency for consented transcript uploads are not defined. | Privacy / residency. R2 put long-term memory in a regional Knowledge Service index (D-13); retention policy still open and erasure is blocked by P-16. R5 proposes per-class retention with redaction (D-27) but the periods are still open (P-32). | Governance + Legal |
| P-13 | AI Core | Live eligibility check is marked OPEN on the chart. | Eligibility & Credit estimate assumes a stub rule set. | Venture team |
| P-14 | Context Engine | CIS stores isolate data per company / region namespace (Mongo `${db}_${company}` [C28], knowledge index `ak_${knowledgeId}_${companyName}` [C27]), not per customer. Per-tenant isolation has to be built in the application layer (Assembler, N-06, N-01). | A bug in tenant-filter injection exposes another customer's data. R5 adds one shared `tenantGuard`, an end-to-end cross-tenant suite and a pen test. | Pod (design) + Governance review (R5) |
| P-15 | Context Engine | Knowledge Base Node "currently queries UAT knowledge data" through AI Gateway [C29]. PROD retrieval path not confirmed. | Retrieval and memory reads may not work against PROD data. | AI Gateway / Knowledge Service team |
| P-16 | Context Engine | No delete or purge API for Knowledge Service documents: the Knowledge Services page lists save, retrieval, vectorize and index only [C27], and the KB has no knowledge-service entries [K12]. | Cannot honour retention limits or erasure requests for `mycto_memory`. Blocks PROD use of long-term memory for personal data. | Knowledge Service team + Governance |
| P-17 | Context Engine | Refresh cadence and source of truth for the M365 inventory (Graph sync) are undefined. | Stale inventory gives wrong seat counts and wrong recommendations (Sam journey). R3 proposes a nightly N-07 sync plus a sync after every change and before every recommendation (max age 24h). Source of truth = Stellr / Graph; N-06 is a cache. Needs confirmation. | Pod |
| P-18 | Context Engine | Embedding model for the new knowledgeIds: existing ones use `text-embedding-ada-002` or `gemini-embedding-001` [C27]. | Retrieval quality and the cost of re-embedding later. | AI Gateway team |
| P-19 | Context Engine | Chart draws Fulfilment and Billing writing straight to the Q2C record ("6 · shipment", "7 · settlement"). That conflicts with the rule that agents talk only through the orchestrator. | Re-routed through the orchestrator in D-14; the chart owner needs to confirm. | Pod |
| P-20 | Context Engine | CRUD Service queryForm accepts filters on any column [C30]. Exposed beyond the Assembler and orchestrator, a caller could query other tenants' rows. | N-06 must be BACK-END only, service-key restricted and never registered as an MCP tool. | Pod + platform team |
| P-21 | Integration | Which commercial account does MyCTO transact under? Digital Bridge, Stellr and Partner API calls are reseller-scoped: the customer account "is injected from the reseller token" [C44], and Stellr paths carry `{resellerNo}` [C44][X1]. A direct micro-SMB rail needs either a TD SYNNEX house reseller account with end customers under it or a direct-commerce account model. A related PACE page notes that the Ion APIs "may not tell reseller orders apart from end-customer orders yet" [C50]. | Blocks the N-08 account mapping, credit, tax and invoicing. Linked to P-03. | Venture team (rail decision) + Digital Bridge / Stellr owners [C46] |
| P-22 | Integration | Stellr tool reliability. In the 2026-09-02 UAT retest, 5 Stellr-backed tools had zero happy-path success: `assign_cloud_microsoft_user_licenses`, `get_cloud_billing_summary`, `create/terminate_cloud_microsoft_gdap_relationship`, `renew_cloud_subscription`. All passed on later retests with different test data. PFC `update_quote` and WebService `search_orders` also failed [C45]. | Provisioning and renewal steps may fail in ways that look like success (HTTP 200 with no change). N-07 / N-08 must verify every write by reading it back. | Pod (regression suite) + Digital Bridge team |
| P-23 | Integration | No CIS API for Intune managed devices or Autopilot. Stellr lightweight user management covers users, licences, roles and groups only [X1]. MicrosoftApiProxy Graph routes cover users, groups, role assignments and secure score, with no `deviceManagement` route [C39]. KB has nothing [K14]. | Device inventory needs new outbound Graph routes plus an Intune read role in GDAP. Without them the inventory has users and licences only. | Pod + API Service Team (outbound routes) |
| P-24 | Integration | Tenant consent friction. GDAP requests must be accepted in the customer tenant. Autopilot registration via Partner Center needs a user "with Global Administrator permissions" to accept TD SYNNEX as CSP [C41]. Micro-SMB owners may not know which account holds that role. | Onboarding drop-off; seat and device steps blocked until consent is accepted. | Pod (onboarding UX) + Channels (R4) |
| P-25 | Integration | Chart draws Journey agents → Graph connector ("1/6 · provision") and Quote & Order Validation → commerce adapter ("5 · quote & order") as direct calls. | Re-routed through the orchestrator in D-17; the chart owner needs to confirm. | Pod |
| P-26 | Integration | Per-user activity data for "unused seats" (Sam journey). MicrosoftApiProxy has partner-level M365 usage (`M365_getUsageCurrent`) and tenant entitlements [C39], but no per-user last-activity route. Stellr user lists show assigned licences, not activity [C44]. | Unused-seat detection needs a new Graph reports route (licence assigned + no activity in N days). Linked to P-10. | Pod + API Service Team |
| P-27 | Integration | The chart's "zero-touch enrolment" is an assumption. The only TD SYNNEX device enrolment found is a DACH service (Autopilot Harvest / Harvest & Match / White Glove, Apple ADE) booked by service SKU on a sales order, released by the C&I team, with no production tracking during processing [C41]. No US or API equivalent was found [K14]. | Maria's laptops ship without enrolment, or enrolment is a manual service step. MVP treats it as manual (fallback queue). | Venture team + C&I / SCM |
| P-28 | Integration | Quote writes on the MCP path are not reliable: `update_quote` echoed input without saving in UAT (BUG-QT-02) [C45], and `create_quote` is not in the published 53-tool list [C44]. | N-08 creates quotes server-side with acpop-service `create/flow` [K13], not through MCP. | Pod |
| P-29 | Integration | Who works the manual fulfilment queue (order desk, cloud ops, C&I), and to what SLA? | Fallback tasks age with no owner. Links to the gate-authority roster open in AI Core (Exception agent). | Venture team + operations leads |
| P-30 | Governance | How does a micro-SMB owner get a CIS identity? GSSO / login-portal accounts are EC user accounts tied to reseller customer accounts [C54]; no end-customer account type was found. Teams SSO (R4) must map to the same binding. | Blocks sign-in, owner approval and the tenantRef claim. Linked to P-03 and P-21. | Venture team + IT Service API team (login-portal / GSSO) |
| P-31 | Governance | Consent purposes, terms text and lawful basis (tenant access, transcript ingest, proactive monitoring, contact) are not defined. No CIS consent store exists [K17]. | N-09 can be built, but its purposes and terms need legal sign-off before PROD. | Legal / Privacy + Pod |
| P-32 | Governance | Audit retention versus erasure: how long to keep audit events and slice snapshots, and what to do when a customer asks for erasure (P-16). | Sets N-10 retention classes and the redaction job. | Legal + Finance + Governance |
| P-33 | Governance | Gate thresholds and roster: credit policy, margin floor, refund / credit-memo threshold, signing authority, on-site partner (chart "Jake: OPEN"). | Decision rules can't be finished without them. | Venture team + Finance + Sales management |
| P-34 | Governance | Security-incident route: chart says "TD SYNNEX Services 24x7". No CIS runbook for this was found. The only 24x7 SOC found is a DACH subcontractor [C65]. | No defined hand-off for a cross-tenant leak or compromised credential. | Security / TD SYNNEX Services |
| P-35 | Governance | CIS guardrails cover injection and harm, plus custom rules, but not groundedness [K19]. The claims validator must be built and can only check structured claims. | Free text may still state a guess confidently. Mitigated by showing unsourced claims as assumptions and by red-team tests. | Pod + AI Gateway team |
| P-36 | Governance | The Vault SDK is documented for Java and Python [C56]. Whether Dev Studio Aggregate scripts (N-05, N-07, N-08) can read vault details directly is not documented. | May need a small Java service or a platform-provided secret binding for the aggregate adapters. | API Service team (apiservice) |
| P-37 | Governance | AI Gateway log AAD enforcement is off by default; TestAs sessions can view prompt and response logs unless enabled [C62]. | Customer conversations visible to impersonated sessions. | AI Gateway team |
| P-38 | Channels | How does a MyCTO Teams app get into a micro-SMB's tenant? TD SYNNEX Teams apps are installed by uploading a custom package [C69], and no store-publishing process was found [K21]. Small tenants may block custom apps or the owner may not be an admin. | Teams may be unavailable for some customers; the portal and email must work alone. | Pod + Digital Bridge team (Teams app experience) |
| P-39 | Channels | Mapping a Teams user (customer tenant ID, Entra user) to the login-portal identity and tenantRef binding. Linked to P-30. | Without it the bot can't tell who is allowed to approve. | IT Service API team + Pod |
| P-40 | Channels | Spend-approval emails to small businesses are a phishing target. Sender domain, DMARC and wording for external customers are not defined. | Trust and fraud risk on the approval step. | Security + Notification Center owners |
| P-41 | Channels | No native mobile push for MyCTO: Notification Center MOBILE targets the TD SYNNEX Raptor app [C67]. | "Mobile push" becomes Teams mobile and email for MVP. | Venture team (product scope) |
| P-42 | Channels | No documented standard for a new external customer-facing app on P1. LEAP went live as a non-P1 exception [C71]. | Architecture approval needed before the portal build starts. | CIS architecture + Pod |
| P-43 | External | Payment method is OPEN on the chart: card on file, invoice / net terms, or both; who is merchant of record; PCI ownership. | Blocks the payment adapter and the approval page's terms. | Venture team + Finance + Credit |
| P-44 | External | Vendor resale rights: which Dell, Lenovo, Apple and Microsoft products may TD SYNNEX sell directly to an end customer? No API or list found [K25]. | Decides the MVP bundle catalog. | Vendor management + Venture team |
| P-45 | External | Drop-ship (vendor-direct) orders may only report "Completed / shipped" with no delivery confirmation [C81]. | Fulfilment Tracking and "verify & report" may stall on vendor-direct lines. | Pod + Operations |
| P-46 | External | On-site work: no dispatch API or US on-site catalogue found; local partner (Jake) OPEN; contracts, insurance and SLAs undefined. | On-site steps stay manual. | Venture team + TD SYNNEX Services |
| P-47 | External | New micro-SMB tenants need a CSP relationship and a Stellr customer record under an account that is still undecided (P-21). | Licence purchases blocked until the account model is set. | Venture team + Stellr owners |

## Component assessments

### 1 · AI Core

*13 components · 504–808h · run 1 · 2026-11-30*

Scope taken from page 1 of the chart: everything inside the "AI Core - Azure" container (MyCTO Agent, Workflow Orchestrator, Compute, Azure OpenAI, four journey agents, the four-agent Q2C pipeline, Exception Resolution agent) and the 12 connectors that touch it. The note "Unmatched remittance: handled by Billing & Settlement agent (no human gate)" is assessed under Billing & Settlement.

| Component | CIS equivalent | Build | Feasible | Size | Hours | Conf. |
|---|---|---|---|---|---|---|
| MyCTO Agent (router) | AI Workflow, routing pattern + Redis memory | `Extend` | Yes | M | 40–64 | Med |
| Workflow Orchestrator | Dev Studio BPM workflow + Human Task + Events + new case service | `Extend` | Yes | L | 116–168 | Low–Med |
| Compute | CIS K8s via Dev Studio DP/DO; Agent Builder tenant | `Reuse` | Yes | XS | 4–8 | High |
| Azure OpenAI (shared LLM) | AI Gateway + Guardrails | `Reuse` | Yes | S | 8–16 | Med |
| Onboarding & Discovery | Agent template + Skills (Graph, consent tools) | `Extend` | Partial | M | 24–40 | Med |
| Proactive Monitor | Scheduled workflow + decision rules + Agent Node | `Extend` | Partial | M | 32–56 | Low |
| Advisor & Configure | Agent template on catalog/price MCP tools | `Extend` | Yes | M | 40–64 | Med |
| Transact | Deterministic workflow step, gate-token checked | `Extend` | Yes | S | 16–24 | Med |
| Eligibility & Credit | Decision rules + customer-service credit info | `Extend` | Partial | M | 24–40 | Med |
| Quote & Order Validation | AI Workflow (Flagship Agent pattern) | `Extend` | Yes | M | 32–56 | Med |
| Fulfilment Tracking | Event-driven workflow on order + tracking services | `Extend` | Yes | S | 16–32 | Med |
| Billing & Settlement | Workflow on invoice/payment services + new matching API | `Extend` | Partial | M | 40–64 | Low |
| Exception Resolution agent | AI Workflow classifier + Human Task escalation | `Extend` | Yes | M | 40–64 | Med |
| Region-wide: security, observability, evaluation harness |  |  |  |  | 72–112 | Med |
| AI Core total |  |  |  |  | 504–808 |  |

#### New APIs / MCPs introduced in this region

| ID | Name | Purpose | Inputs → outputs | Caller | Auth | Built in |
|---|---|---|---|---|---|---|
| N-01 | `mycto-case-service` (REST API) `New` | System of record for each MyCTO workflow case: state, gate records, correlation ID, idempotency keys. | `POST /cases` {tenantRef, caseType, intent, conversationId} → {caseId, state}; `POST /cases/{id}/transitions` {event, idempotencyKey} → {state}; `POST /cases/{id}/gates` {gateType, offerHash, approverRole} → {gateId, token}; `POST /gates/{id}/decision` {token, decision} → {state}; `GET /cases/{id}` | Orchestrator (write); Router (create, read own); Exception agent (read); Ops Console (read) | Service token per caller; tenantRef injected from token, not body | AI Core |
| N-02 | `mycto.*` event contracts (Dev Studio Events) `New` | Decouple router → orchestrator and resume long waits. | `mycto.intent.submitted`, `mycto.gate.decided`, `mycto.order.shipped`, `mycto.invoice.settled`, `mycto.exception.cleared`; each carries caseId + traceId | Router, Channels, Integration adapters → Orchestrator | Dev Studio event registration + consumer approval [C17] | AI Core |
| N-03 | `mycto_mcp_server` (MCP, per-agent tool sets) `New` | Expose existing CIS APIs as MCP tools grouped into per-agent Skills with allow-lists. | One tool per API [C9]; custNo via parameterHandler; outputs per outputSchema | Journey agents (via MCP Gateway) | `mcp_df_mycto_<agent>` client per agent | Contract here; built in Integration (R3) as read-only (D-18, card) |
| N-04 | `remittance-match` (REST API) `New` | Propose and (on exact match) apply remittance-to-invoice matches. | `POST /remittances/{id}/match-proposals` → [{invoiceNo, amount, confidence, rule}]; `POST /match-proposals/{id}/apply` {gateToken?} | Billing & Settlement agent | Per-agent client; apply requires exact-match rule or gate token | Owner TBD (FinOps), see P-09 |

#### MyCTO Agent (router) `Extend` · M · 40–64h · Med

- **What it does:** Conversational router: understands intent, explains, recommends. Receives Teams messages and portal requests/transcripts (steps 1–2) and hands intent to the orchestrator.
- **Azure → CIS:** Azure Bot Services + Azure OpenAI → Dev Studio AI Workflow with an Agent Node using the Routing Pattern, called by the Teams bot (Channels, R4).
- **Existing coverage:** Routing Pattern documented with a router prompt that outputs only `{agent_id, confidence, reason}` [C2]. Flagship Agent shows multi-turn memory (`loadAgentMemory`/`addAgentMemory` in Redis, 12h), deterministic validation after the AI node, and a Teams-formatted response node [C3]. CIS AI Troubleshooting Agent runs a Teams bot on AgentForge [C24].
- **Feasibility:** Yes. Pattern and runtime exist; the router prompt, intent schema and handoff are new.
- **Build type:** Extend (new workflow on existing platform)
- **New APIs/MCPs:** Uses N-01 (create case) and N-02 (`mycto.intent.submitted`).
- **Work items:**
    - Intent taxonomy and JSON schema (hire staff, licence change, status, report, explain).
    - Router AI Workflow: initVar → loadMemory → Agent Node (routing) → parse/validate → emit event or answer.
    - Explanation responses drawn only from the context slice the orchestrator provides.
    - Confidence threshold and clarifying-question branch.
    - Unit prompts + 30 golden conversations for the two journeys (Maria, Sam).
- **Isolation design:** No business tools. Allowed: `case.create`, `case.get` (own conversation only), emit N-02 event. Cannot invoke journey agents. Own AI Gateway client `ai_df_mycto_router`. Memory keyed by tenantRef + conversationId.
- **Observability:** Log intent, confidence, chosen workflow, caseId; propagate caseId and workflow traceId into the event; Agent Builder Activity Log Request ID [C8]; AI Gateway request log per client.
- **Effort:** M · 40–64h · Med. Assumes Teams bot plumbing is counted in Channels and the Flagship workflow can be copied as a starting point.
- **Dependencies:** Channels (Teams app, portal); Context Engine (Context Assembler slice for explanations); N-01, N-02.
- **Problems:** P-03 (who the end customer is), P-06 (model choice).

#### Workflow Orchestrator `Extend` · L · 116–168h · Low–Med

- **What it does:** Deterministic state machine: approval gates, state, retry, escalation; writes the audit log. Invokes agents (1·3·6), requests owner approval (4), releases approved orders to the Q2C pipeline (5), routes exceptions.
- **Azure → CIS:** Durable Functions + Service Bus → Dev Studio Workflow (BPM) + Human Task node + Dev Studio Events + Schedule, with case state in N-01.
- **Existing coverage:** Workflow + Human Task node for approvals [C13]; human-task-service create API and bpm-service Complete Task [C15]; events trigger workflows [C16][C17]; workflow/schedule/event alert mail governance [C18]; AgentForge can be called from a workflow script via `WE_ScriptHelper.getThreadIdForAgentForge` / `waitResultForAgentForge` [C6]. KB search found no case or agent-orchestration API [K7].
- **Feasibility:** Yes. Engine exists. Multi-day cases need a state store because parking human-task workflows is discouraged [C14].
- **Build type:** Extend (workflows) + New API (N-01)
- **New APIs/MCPs:** N-01 `mycto-case-service`, N-02 event contracts.
- **Work items:**
    - N-01 case service: schema, state transitions, idempotency, gate records with offer hash (40–64h).
    - Two journey workflows (Maria: hire → bundle → eligibility/quote → approval → order → fulfil → bill → verify; Sam: unused seats → reduction → sign-off → approval → renewal change → apply → bill → verify), one sub-flow per step (48–64h).
    - Gate binding: approval token tied to exact offer hash; reject on any change (16–24h).
    - Retry policy per step (idempotent steps only), timeouts, escalation to Exception agent (12–16h).
- **Isolation design:** Only the orchestrator invokes agents and passes each one a context slice (from Context Assembler, R2) as workflow variables. Agents return proposals; the orchestrator performs writes. Own identity; no LLM in the orchestrator.
- **Observability:** Every transition writes an audit event {caseId, step, actor, input hash, output hash, gate decision}; workflow traceId visible through log-service `/api/traces/{traceId}` (workflow and event-flow views) [C19]; alert mail on failures [C18]; metrics: cases by state, gate wait time, retries, escalations.
- **Effort:** L · 116–168h · Low–Med. Assumes 2 journeys only, no compensation logic beyond cancel-before-release, and that the audit store itself is built in Governance (R5).
- **Dependencies:** Context Engine (slices, Q2C record), Channels (email/push approvals, Ops Console), Governance (audit log store), Integration (adapters emit N-02 events).
- **Problems:** Human task volume at micro-SMB scale (one gate per order); approval UX for external owners (Channels).

#### Compute `Reuse` · XS · 4–8h · High

- **What it does:** Hosts the agents and orchestrator. Marked OPEN on the chart.
- **Azure → CIS:** Azure Container Apps / App Service → CIS Kubernetes through Dev Studio DP/DO and OneTool NDP; Agent Builder tenant with an engine instance (`deer-flow-<tenant>` for AgentForge).
- **Existing coverage:** Dev Studio deployment workflow and roles [C23]; NDP + DP binding flow [C25]; AgentForge tenant request table and engine deployment form [C1]; Agent Builder engines [C8].
- **Feasibility:** Yes
- **Build type:** Reuse
- **New APIs/MCPs:** None
- **Work items:**
    - Dev Studio project + DP/DO setup; OneTool NDP.
    - Agent Builder / AgentForge tenant request (tenant name, admins, engine, MCP client).
    - Environment promotion checklist DEV → UAT → PROD.
- **Isolation design:** Dedicated tenant (D-05); no shared engine with PartnerFirst tenants.
- **Observability:** Platform metrics in Grafana / VictoriaMetrics [C20]; deployment history in Agent Builder Deployment log [C8].
- **Effort:** XS · 4–8h · High. Calendar lead time for tenant approval not counted.
- **Dependencies:** Platform team approval.
- **Problems:** P-05 engine choice.

#### Azure OpenAI (shared LLM) `Reuse` · S · 8–16h · Med

- **What it does:** Shared LLM for all agents.
- **Azure → CIS:** Azure OpenAI → CIS AI Gateway (Azure and Google models behind one gateway) with Guardrails.
- **Existing coverage:** AI Gateway [C12]; LLM key process, UAT $50/client/month default budget, PROD approval path [C11]; Guardrails: Shield Prompt, Analyze Text, custom rules, detection events, alert rules, and a **Cross-Customer Data Access Detection** rule [C10]; NDP-8333 added custom model config for the Agent Node [C21].
- **Feasibility:** Yes
- **Build type:** Reuse (configuration)
- **New APIs/MCPs:** None
- **Work items:**
    - Apply LLM keys for DEV/UAT/PROD; one client per agent (D-06).
    - Guardrail policy for the MyCTO clients: Enforce on prompt shield, Enforce on cross-customer rule.
    - Alert rules to the pod mailbox; budget request for UAT eval load.
- **Isolation design:** Per-agent client IDs give per-agent budgets, policies and usage attribution.
- **Observability:** AI Gateway request logs (queryable via `ai_gateway_log_mcp`) [C9]; guardrail detection events + email alerts [C10].
- **Effort:** S · 8–16h · Med. Approval lead time not counted.
- **Dependencies:** Governance (AI guardrails region shape maps here too).
- **Problems:** P-04, P-06, P-07.

#### Onboarding & Discovery `Extend` · M · 24–40h · Med

- **What it does:** Step 1: sign-up and consent, discover the customer's M365 tenant (users, licences, devices) and build the tenant profile.
- **Azure → CIS:** Entra app registration icon → Agent Builder agent template + Skills; Graph reads through the Integration connector.
- **Existing coverage:** Agent template + Skills + MCP binding model [C8]. No CIS build for M365 tenant discovery found in Confluence; MS Graph connector is Integration (R3).
- **Feasibility:** Partial. Agent is straightforward; depends on P-03 (customer identity) and the Graph connector.
- **Build type:** Extend
- **New APIs/MCPs:** Tools in N-03: `graph.readTenantInventory`, `consent.record` (contracts; built in R3/R5).
- **Work items:**
    - Agent template + system prompt + Skill "discover tenant".
    - Map Graph inventory to tenant profile proposal (returned to orchestrator, not written directly).
    - Consent check before any Graph call.
    - Golden tests on 3 sample tenants.
- **Isolation design:** Read-only Graph scopes for the one consented tenant; no write tools; profile written by orchestrator via Context Engine.
- **Observability:** Log consent ID used, Graph scopes called, items discovered; caseId on every call.
- **Effort:** M · 24–40h · Med. Assumes Graph connector and consent store exist.
- **Dependencies:** Integration (Graph connector), Governance (consent), Context Engine (tenant profile).
- **Problems:** P-03.

#### Proactive Monitor `Extend` · M · 32–56h · Low

- **What it does:** Step 2 trigger: spots unused seats (Sam) or hiring intent (Maria) and opens a case.
- **Azure → CIS:** Azure Monitor alerts icon → Dev Studio Schedule + decision rules, with an Agent Node only to word the finding.
- **Existing coverage:** Schedules and cron workflows run in Dev Studio (e.g. NDP-9260 schedule change) and have alert-mail governance [C18]; AgentForge alert-center RCA agent is precedent for alert reasoning [C1].
- **Feasibility:** Partial. Unused-seat detection from licence data is feasible; hiring-intent signal has no source (P-10).
- **Build type:** Extend
- **New APIs/MCPs:** Tools in N-03: `graph.licenseUsage`, `graph.userChanges` (read). Emits `mycto.intent.submitted` (N-02).
- **Work items:**
    - Scheduled workflow per tenant batch.
    - Decision rules: unused seat = no sign-in N days; thresholds configurable.
    - LLM summary of the finding for the owner.
    - Rate limit: max one proactive prompt per tenant per week.
- **Isolation design:** Iterates tenants in the orchestrator; each run gets one tenant slice. Read-only tools.
- **Observability:** Metrics: signals found, cases opened, owner acceptance rate; schedule failure alerts.
- **Effort:** M · 32–56h · Low. Signal definitions not agreed.
- **Dependencies:** Integration (Graph), Context Engine (tenant list, inventory).
- **Problems:** P-10.

#### Advisor & Configure `Extend` · M · 40–64h · Med

- **What it does:** Step 3: recommends a bundle (Maria) or seat reduction (Sam) and configures it.
- **Azure → CIS:** Advisor icon → Agent Builder template with catalog and price Skills.
- **Existing coverage:** Flagship Agent `searchProducts` tool and candidate disambiguation [C3]; business MCP servers `mdm_mcp_server` (PROD), `price_mcp_server` (UAT), `dbg_mcp_server` (PROD) [C9]; PartnerFirst-Commerce tenant covers discover → configure/quote (precedent) [C1].
- **Feasibility:** Yes
- **Build type:** Extend
- **New APIs/MCPs:** Tools in N-03: `catalog.search`, `price.get`, `bundle.rules`.
- **Work items:**
    - Bundle rule set for the hiring journey (device + licence + setup).
    - Seat-reduction logic respecting renewal terms.
    - Agent template + Skills; structured recommendation output.
    - Evaluation set of 20 scenarios.
- **Isolation design:** Read-only catalog/price tools; returns a proposal; cannot create quotes or orders.
- **Observability:** Log recommendation, alternatives considered, rule IDs, prices used with timestamp.
- **Effort:** M · 40–64h · Med. Assumes price MCP reaches PROD.
- **Dependencies:** Integration (commerce adapter / MCP tools), Context Engine (inventory slice).
- **Problems:** Micro-SMB pricing model and vendor resale rights (External).

#### Transact `Extend` · S · 16–24h · Med

- **What it does:** Step 5: releases the approved order (Maria) or submits the renewal change (Sam).
- **Azure → CIS:** Marketplace icon → deterministic Dev Studio workflow step (D-08).
- **Existing coverage:** order-service create/validate [K4]; order-highway batch order creation starts a workflow [K4]. Approval-gated creation precedent in Flagship (`PENDING_APPROVAL` quote card) [C3][C22].
- **Feasibility:** Yes
- **Build type:** Extend
- **New APIs/MCPs:** Tools in N-03: `order.submit`, `subscription.changeRenewal`; both require a valid gate token from N-01.
- **Work items:**
    - Gate-token check: offer hash at approval = offer hash at submit.
    - Idempotent submit with case idempotency key.
    - Failure path to Exception agent.
- **Isolation design:** Only component allowed to call write tools for orders; no LLM in path.
- **Observability:** Audit event with gate ID, offer hash, order number, CIS traceId.
- **Effort:** S · 16–24h · Med.
- **Dependencies:** Integration (commerce adapter), Channels (approval).
- **Problems:** Payment method open (chart).

#### Eligibility & Credit `Extend` · M · 24–40h · Med

- **What it does:** Step 3/5: checks eligibility and credit; credit outside policy → Credit team.
- **Azure → CIS:** Compliance icon → Dev Studio decision rules + credit APIs; Human Task to Credit team.
- **Existing coverage:** `GET /api/customers/{custNos}/creditInfo` and `POST /api/customers/creditInfo/queryForm` on customer-service [K1]; credit-cc and credit-form services exist [K2]; finops-ai AgentForge tenant (Credit, AR, AP, GL) in Dev, precedent [C1].
- **Feasibility:** Partial. Credit data exists for CIS customers; micro-SMB end users may have none (P-03); live eligibility is OPEN (P-13).
- **Build type:** Extend
- **New APIs/MCPs:** Tools in N-03: `credit.getInfo`, `eligibility.check` (stub until P-13).
- **Work items:**
    - Decision rule set (pass / refer / decline).
    - Refer path: Human Task to Credit team with case context.
    - LLM explanation of outcome for the owner.
- **Isolation design:** Read-only credit tools; custNo from token (D-07).
- **Observability:** Rule ID + inputs + outcome per check; referral SLA metric.
- **Effort:** M · 24–40h · Med.
- **Dependencies:** Integration, Channels (Ops Console for Credit team).
- **Problems:** P-03, P-13.

#### Quote & Order Validation `Extend` · M · 32–56h · Med

- **What it does:** Step 5: builds and validates the quote and order; margin exceptions → Sales manager.
- **Azure → CIS:** Offers icon → AI Workflow following the Flagship Agent pattern.
- **Existing coverage:** Flagship Agent: completeness check, `parseAIResult` validation, `calculateQuotationTotals` margin calc, approval threshold branch, quote card [C3]; Agent Bridge approval threshold and Quote Preview [C7]; NDP-5241 quote-card persistence (precedent) [C22].
- **Feasibility:** Yes
- **Build type:** Extend
- **New APIs/MCPs:** Tools in N-03: `quote.createDraft`, `order.validate`, `price.get`.
- **Work items:**
    - Adapt Flagship nodes to MyCTO quote (end customer = micro-SMB).
    - Margin threshold → Sales manager Human Task.
    - Produce offer hash for the owner gate.
- **Isolation design:** Creates drafts only; cannot release orders.
- **Observability:** Quote ID, totals, margin %, threshold result, offer hash.
- **Effort:** M · 32–56h · Med.
- **Dependencies:** Integration (commerce adapter), Channels (Sales manager queue).
- **Problems:** Customers negotiating displayed price (noted in brief) not handled in MVP.

#### Fulfilment Tracking `Extend` · S · 16–32h · Med

- **What it does:** Step 6: tracks shipment and provisioning; writes shipment to the Q2C record; API failure → supervised manual fulfilment.
- **Azure → CIS:** Data Box icon → event-driven workflow on order and tracking services.
- **Existing coverage:** `GET /api/tracking/trackInfo`, `POST /api/tracking/actualDeliveryDate` [K3]; order-service status [K4]; PartnerFirst Order Tracking chatbot (precedent) [C26].
- **Feasibility:** Yes
- **Build type:** Extend
- **New APIs/MCPs:** Tools in N-03: `order.status`, `tracking.trackInfo`; consumes `mycto.order.shipped` (N-02).
- **Work items:**
    - Event consumer + fallback poll.
    - Slip detection → proactive owner notice.
    - Trigger provisioning step (Graph) via orchestrator.
- **Isolation design:** Read-only order/tracking tools for the case's order numbers only.
- **Observability:** Shipment events with tracking number, carrier, ETA deltas.
- **Effort:** S · 16–32h · Med.
- **Dependencies:** Integration, Context Engine (Q2C record), External (vendors).
- **Problems:** Vendor drop-ship status coverage unknown.

#### Billing & Settlement `Extend` `Gap: no-gate remittance` · M · 40–64h · Low

- **What it does:** Step 7: invoice → payment matched (Maria); invoice vs approval (Sam). Chart: handles unmatched remittance without a human gate.
- **Azure → CIS:** Cost Management icon → workflow on invoice and payment services + new matching API.
- **Existing coverage:** invoice-service [K6]; payment-service paged remittance query only [K5]; finops-ai tenant (precedent) [C1]. No matching API found (P-09).
- **Feasibility:** Partial. Invoice-vs-approval check is feasible; remittance matching needs N-04; auto-handling without a gate is not feasible under the ground rules (D-09).
- **Build type:** Extend + New API (N-04)
- **New APIs/MCPs:** N-04 `remittance-match`; tools `invoice.get`, `remittance.query`.
- **Work items:**
    - Invoice vs approved offer hash comparison.
    - Match proposal flow; exact match auto-apply; else AR Human Task.
    - Settlement write-back to Q2C record.
- **Isolation design:** Read invoice/remittance for the case only; apply requires exact-match rule or gate token.
- **Observability:** Every proposal and apply logged with rule and confidence; daily unmatched count alert.
- **Effort:** M · 40–64h · Low. Excludes building N-04 itself.
- **Dependencies:** FinOps owner for N-04, Context Engine (Q2C record), Governance (audit).
- **Problems:** P-08, P-09; payment method open.

#### Exception Resolution agent `Extend` · M · 40–64h · Med

- **What it does:** Classifies exceptions, retries, escalates to the gate authority with full context, resumes on clearance.
- **Azure → CIS:** Help and Support icon → AI Workflow classifier + Human Task escalation to the Ops Console.
- **Existing coverage:** CIS AI Troubleshooting Agent (routing + super/sub patterns, Teams bot) [C2][C24]; human-task-service create/complete [C15]; alert-center RCA agent in devops-ai tenant [C1].
- **Feasibility:** Yes
- **Build type:** Extend
- **New APIs/MCPs:** Uses N-01 (read case), N-02 (`mycto.exception.cleared`).
- **Work items:**
    - Exception taxonomy: credit, margin, API failure, shipment slip, payment mismatch.
    - Classifier Agent Node + routing table to gate authority.
    - Retry only whitelisted idempotent steps.
    - Escalation payload builder (case history + evidence).
- **Isolation design:** Read own case; create human task; request retry through orchestrator. No business write tools.
- **Observability:** Exception class, retry count, time to clearance; escalation linked to caseId.
- **Effort:** M · 40–64h · Med.
- **Dependencies:** Channels (Ops Console), Governance.
- **Problems:** Gate authority roster per exception type not defined.

#### Security: what must be built (AI Core)

| Requirement | CIS mechanism | Build item | Hours |
|---|---|---|---|
| Per-tenant data isolation | MCP `parameterHandler` injects custNo from token [C9]; AI Gateway cross-customer custom rule [C10] | Configure parameterHandler on every N-03 tool; enable cross-customer rule in Enforce; negative tests per agent | 8–12 |
| Least-privilege tools | Skills bind tool subsets; Agent Node picks MCP tools per node [C5][C8] | Per-agent allow-list (table on each card); CI check that no agent template binds write tools except Transact | 6–10 |
| No agent-to-agent calls | Agents invoked only by orchestrator sub-flows | No "invoke agent" tool in any Skill; review gate in Agent Builder deployment [C8] | 2–4 |
| Scoped context slices | Workflow variables passed into Agent Node | Slice contract with Context Assembler (R2); agents have no store tools | counted in R2 |
| Separate identities | AI Gateway client + MCP client per agent (D-06) | Request 11 client pairs; rotate keys; secrets in CIS vault (R5) | 6–10 |
| Human gates on spend/change | Human Task + N-01 gate token bound to offer hash | Gate enforcement tests: changed offer, replayed token, expired token | 6–8 |
|  |  | Subtotal | 28–44 |

#### Traceability / observability (AI Core)

| Concern | Design | Where it lands in CIS |
|---|---|---|
| Correlation | `caseId` created by N-01 at first intent; carried in every event, workflow variable, MCP call header and AI Gateway request metadata. Workflow `traceId` stored on each case transition. | N-01 case record; log-service `/api/traces/{traceId}` assembles workflow, HTTP and event-flow spans from Elasticsearch [C19] |
| Agent runs | Agent Builder Activity Logs record Request ID, template, instance, user, model, tool name, input/output per event [C8]. | Agent Builder Dashboard |
| LLM calls | Per-agent client logs; guardrail detection events. | AI Gateway logs (`ai_gateway_log_mcp`) [C9]; Guardrail dashboard + email alerts [C10] |
| Metrics | Cases by state, gate wait time, retries, escalations, LLM tokens per agent, tool error rate. | Grafana / VictoriaMetrics [C20] |
| Alerts | Workflow/schedule/event failure mail to pod group; guardrail threshold alerts; stuck-case alert (state age > SLA). | Dev Studio alert mail [C18]; Alert Center MCP [C9] |
| Audit / replay | Each orchestrator transition writes {caseId, step, actor (agent ID or human), inputs hash, outputs hash, model + version, prompt template version, gate decision}. A reviewer replays a decision by reading the case timeline and opening the linked Request ID and traceId. | Audit store built in Governance (R5) |

Build items: correlation-ID propagation and audit event emission 16–24h; Grafana dashboard + alert rules 12–20h (28–44h). Offline evaluation harness (golden conversations per agent, rerun on every template version) 16–24h. Together with security: 72–112h.

#### Citations (AI Core)

- [C1] [P1 AgentForge](https://confluence.synnex.com/pages/viewpage.action?pageId=756381063): tenants, MCP/AI Gateway client IDs, models, PartnerFirst-Commerce and finops-ai tenants
- [C2] [Multiple AI Agents Development Patterns](https://confluence.synnex.com/pages/viewpage.action?pageId=745661028)
- [C3] [01 AI Workflow](https://confluence.synnex.com/pages/viewpage.action?pageId=751958097) (agent_bridge_flagship)
- [C4] [AI Workflow](https://confluence.synnex.com/pages/viewpage.action?pageId=578527336): Agent Node models, sync/async
- [C5] [Agent Node](https://confluence.synnex.com/pages/viewpage.action?pageId=743016566): Function Call vs MCP Tools, Max Tool Calls
- [C6] [05.11.23 How to Trigger Agent Forge in Workflow](https://confluence.synnex.com/pages/viewpage.action?pageId=807562234)
- [C7] [Agent Bridge](https://confluence.synnex.com/pages/viewpage.action?pageId=750785401)
- [C8] [02 Agent Builder](https://confluence.synnex.com/pages/viewpage.action?pageId=750805268): tenants, Skills, deployment approval, Activity Logs
- [C9] [MCP Framework](https://confluence.synnex.com/spaces/ID/pages/633813454/MCP+Framework): gateway endpoints, parameterHandler, tool registration, MCP server lists
- [C10] [0000 AI Gateway Guardrails Introduction](https://confluence.synnex.com/pages/viewpage.action?pageId=812790048)
- [C11] [000 How to Apply LLM API Key](https://confluence.synnex.com/spaces/ID/pages/761909889/000+How+to+Apply+LLM+API+Key)
- [C12] [000 AI Architecture](https://confluence.synnex.com/pages/viewpage.action?pageId=457175562)
- [C13] [09 Workflow Human task User Guide](https://confluence.synnex.com/pages/viewpage.action?pageId=275269131)
- [C14] [07 Human Task Workflow Governance](https://confluence.synnex.com/pages/viewpage.action?pageId=505363122)
- [C15] [Workflow Human Task Transfer](https://confluence.synnex.com/pages/viewpage.action?pageId=254286935) (search excerpt: human-task-service create, bpm-service complete)
- [C16] [06.0 Event Triggers Workflow and Aggregate Service](https://confluence.synnex.com/pages/viewpage.action?pageId=286359922) (search excerpt)
- [C17] [22.01 Configuration of event in dev-studio](https://confluence.synnex.com/pages/viewpage.action?pageId=562313140) (search excerpt)
- [C18] [00.008 Governance Workflow/Schedule/Event Alert Mail](https://confluence.synnex.com/pages/viewpage.action?pageId=651749749) (search excerpt)
- [C19] [Log Service KB](https://confluence.synnex.com/pages/viewpage.action?pageId=734227791): `/api/traces/{traceId}`
- [C20] [MCP No.10004 Grafana](https://confluence.synnex.com/pages/viewpage.action?pageId=704621238) (search excerpt: VictoriaMetrics observability stack)
- [C21] [NDP-8333: Production Deployment Statement](https://confluence.synnex.com/pages/viewpage.action?pageId=807563290) (precedent only)
- [C22] [NDP-5241: Production Deployment Statement](https://confluence.synnex.com/pages/viewpage.action?pageId=782639356) (precedent only)
- [C23] [00 Dev Studio Deployment Workflow](https://confluence.synnex.com/pages/viewpage.action?pageId=532952125) (search excerpt)
- [C24] [CIS AI Troubleshooting Agent](https://confluence.synnex.com/pages/viewpage.action?pageId=705275538) (search excerpt)
- [C25] [Auto Triage: Dev Studio Deployment](https://confluence.synnex.com/pages/viewpage.action?pageId=793518043) (search excerpt)
- [C26] [AI ChatBot - Order Tracking](https://confluence.synnex.com/pages/viewpage.action?pageId=635995892) (precedent, search excerpt)
- [K1] CIS API KB · customer-service · `GET /api/customers/{custNos}/creditInfo`, `POST /api/customers/creditInfo/queryForm`
- [K2] CIS API KB · credit-cc, credit-form, credit-service (resolved as candidates; APIs not listed this run)
- [K3] CIS API KB · tracking-service · `GET /api/tracking/trackInfo`, `POST /api/tracking/actualDeliveryDate`
- [K4] CIS API KB · order-service, sales-order, order-highway `POST /api/order/batchOrderCreation`
- [K5] CIS API KB · payment-service · `POST /api/order/payment/page/remittance/queryForm` (only remittance API returned)
- [K6] CIS API KB · invoice-service (resolved; batch generate APIs)
- [K7] CIS API KB search "agent orchestration case state machine workflow instance correlation id": no matching service. Not found in Atlassian/KB.

### 2 · Context Engine

*5 components · 260–406h · run 2 · 2026-12-01*

Scope taken from page 1 of the chart: everything inside the "Context Engine - data plane" container (Context Assembler / Injector, Tenant profile & tech inventory, Long-context memory, Retrieval index [OPEN], Q2C transaction record) and the 5 connectors that touch it: Orchestrator ⇢ Assembler ("context in (scoped)"), Assembler ⇢ AI Core, Assembler ⇄ stores ("read / write stores"), Fulfilment ⇢ Q2C record ("6 · shipment"), Billing ⇢ Q2C record ("7 · settlement").

**Main finding:** every store has a CIS home. The work is the per-tenant isolation layer: CIS isolates data by company or region, not by customer (P-14), so the Assembler is the one place that enforces it.

| Component | CIS equivalent | Build | Feasible | Size | Hours | Conf. |
|---|---|---|---|---|---|---|
| Context Assembler / Injector | Dev Studio Aggregate Service script, exposed as N-05 | `Extend` | Yes | L | 80–120 | Med |
| Tenant profile & tech inventory | Regional MySQL + Dev Studio CRUD Service (N-06) | `New` | Partial | M | 48–72 | Med |
| Long-context memory | Redis (live) + Knowledge Service knowledgeId `mycto_memory` | `Extend` | Yes | M | 40–64 | Med |
| Retrieval index | Knowledge Service + Knowledge Base Node (shared corpus) | `Reuse` | Yes | S | 16–32 | Med |
| Q2C transaction record | N-01 `q2c` sub-resource referencing CIS records | `Extend` | Yes | M | 32–48 | Med |
| Region-wide: security and observability |  |  |  |  | 44–70 | Med |
| Context Engine total |  |  |  |  | 260–406 |  |

#### Azure term → CIS mapping (this region)

| Chart term | Capability need | CIS equivalent | Source |
|---|---|---|---|
| Azure Data Factory (Assembler icon) | Compose data from several stores per request | Dev Studio Aggregate Service (aggrConfig engine, Internal scope) | [C32][C33][C34] |
| Azure Database for PostgreSQL | Relational tenant store with REST access | Regional MySQL + CRUD Service (BACK-END). PostgreSQL: not found in Atlassian as a CIS store. | [C30][C34] |
| Azure AI Search | Vector / hybrid retrieval | Knowledge Service (Elasticsearch kNN, reciprocal rank fusion) + Knowledge Base Node | [C27][C29][C37] |
| (none named) Long-context memory | Conversation, transcript and decision history | Redis agent memory + Knowledge Service memory index | [C3][C35][K8] |
| (none named) Q2C record | Lifecycle record across quote → settlement | N-01 sub-resource; CIS order / invoice / payment / tracking services remain systems of record | [K3][K4][K5][K6][K10] |

#### New APIs / MCPs introduced in this region

| ID | Name | Purpose | Inputs → outputs | Caller | Auth | Built in |
|---|---|---|---|---|---|---|
| N-05 | `mycto-context-assembler` (Aggregate Service endpoint) `New` | Return the scoped context slice one agent may see for one case step. | `POST /aggregate-service/api/aggregate/mycto_context_slice` {caseId, agentId, sliceId, query?} → {sliceId, tenantRef, fields{…}, memory[…], retrieval[…], q2c{…}, sliceHash, sources[]} | Workflow Orchestrator only | Orchestrator service key; tenantRef read from the N-01 case, never from the body | Context Engine |
| N-06 | `mycto-tenant-profile` (CRUD Service, BACK-END) `New` | Store and read tenant profile and M365 inventory. | Generated CRUD [C30]: `POST/PUT /api/myctoTenant`, `/api/myctoTenantUser`, `/api/myctoLicence`, `/api/myctoDevice`; `POST …/queryForm` (always with `tenantRef=eq.`) | Orchestrator (write, from Onboarding proposal and Graph sync); Assembler (read) | Two service keys (write / read); not registered in MCP Gateway (P-20) | Context Engine |
| N-01 ext | `mycto-case-service` · `/cases/{id}/q2c` `Extend` | Q2C lifecycle references per case. | `PUT /cases/{id}/q2c/{stage}` {stage: eligibility \| offer \| order \| shipment \| settlement, refs{quoteId, orderNo, orderType, trackingNo, invoiceNo, remittanceId}, status, evidenceHash, idempotencyKey} → {stage, version}; `GET /cases/{id}/q2c` | Orchestrator (write); Assembler and Ops Console (read) | As N-01; tenantRef from token | Context Engine (on N-01 from AI Core) |

Data contracts, not APIs: knowledgeIds `mycto_memory` (fields tenantRef, caseId, conversationId, agentId, messageType, text, vector, entryDateTime, consentId, retentionClass) and `mycto_offer_corpus`, both applied through the Knowledge Service process [C27].

#### Context Assembler / Injector `Extend` · L · 80–120h · Med

- **What it does:** Builds a scoped context slice for each agent call, tenant-isolated ("scoped context per agent call"). The chart has it reading and writing all stores and feeding "context in (scoped)" back to AI Core.
- **Azure → CIS:** Azure Data Factory → Dev Studio Aggregate Service script (aggrConfig engine, Internal access scope), exposed as N-05. Narrowed to **read-only**; the orchestrator does all writes (D-15).
- **Existing coverage:** Aggregate Service is a PROD Dev Studio component type [C34][C33] with engine and access-scope controls [C32]. The AI Gateway forwards the original user identity to Aggregate Service under allow-listed headers and stops cross-customer requests before they reach the model (precedent only, NDP-8790) [C31]. Workflows already pass context to Agent Nodes as variables [C3]. KB gap check: no context-assembly or slice API exists [K7].
- **Feasibility:** Yes
- **Build type:** Extend (new aggregate on existing service) + New API N-05
- **New APIs/MCPs:** N-05 `mycto-context-assembler`.
- **Work items:**
    - Slice catalogue: one definition per agent (router + 9 journey agents) listing allowed stores and fields (16–24h).
    - Aggregate scripts per slice reading N-06, Knowledge Service (memory, retrieval) and N-01 `q2c` (32–48h).
    - Field minimisation and PII redaction (hash names/emails unless the slice needs them) (8–12h).
    - Token budget: truncation and recency/score ranking of memory and retrieval hits (8–12h).
    - Unit tests plus negative cross-tenant tests for every slice (16–24h).
- **Isolation design:** Callable only with the orchestrator's service key. tenantRef comes from the case record (looked up by caseId), never from the request. agentId → sliceId allow-list is checked before any read. No write paths. Agents never see store identifiers, only the slice payload.
- **Observability:** One audit event per call: {caseId, traceId, agentId, sliceId, tenantRef, stores read, fields returned, retrieval scores, sliceHash, size, latency}. Metrics: p95 latency, empty-slice rate, denied requests.
- **Effort:** L · 80–120h · Med. Assumes ≤10 slice definitions, the shared aggregate-service engine is enough (no dedicated engine), and Internal access scope.
- **Dependencies:** AI Core (orchestrator is the only caller, N-01 case lookup); Governance (audit store).
- **Problems:** P-14, P-20.

#### Tenant profile & tech inventory `New` · M · 48–72h · Med

- **What it does:** Per-tenant business profile and M365 tech inventory (users, licences, devices), built at onboarding and refreshed from Graph.
- **Azure → CIS:** Azure Database for PostgreSQL → regional MySQL tables + Dev Studio CRUD Service, API type BACK-END (D-11).
- **Existing coverage:** CRUD Service generates REST APIs over MySQL/Sybase tables and records an audit log automatically, queryable through log-service Data_Change [C30]. CRUD Service, MongoDB and ES Schema are PROD component types [C34]. customer-service holds the CIS customer master and profiles, but no tech inventory [K9]. Gap check: no store of end-customer M365 inventory was found in Atlassian or the KB [K9].
- **Feasibility:** Partial. The store is simple; the tenant key depends on P-03 and the data depends on the Graph connector (R3).
- **Build type:** New
- **New APIs/MCPs:** N-06 `mycto-tenant-profile`.
- **Work items:**
    - Data model: tenant, tenant_user, licence, device, consent reference, source, refreshedAt (8–12h).
    - DDL through DBA + CRUD Service config, BACK-END, change log on (8–12h).
    - Snapshot upsert and merge with soft delete (users and seats disappear) (12–16h).
    - Read-only Amis page for the Ops Console (8–12h).
    - Tests and retention rule (12–20h).
- **Isolation design:** tenantRef in every table's key. Write key held by the orchestrator only, read key by the Assembler only. Never exposed as an MCP tool (P-20). Every queryForm must carry `tenantRef=eq.`, enforced in the Assembler.
- **Observability:** CRUD data-change log on every write [C30]; inventory freshness (age of refreshedAt) metric; diff counts per sync.
- **Effort:** M · 48–72h · Med. Assumes a regional MySQL schema can be granted; Graph field mapping is built in Integration (R3).
- **Dependencies:** P-03 tenant key; Integration (Graph sync); Governance (consent record); AI Core Onboarding (proposal source).
- **Problems:** P-03, P-14, P-17, P-20.

#### Long-context memory `Extend` · M · 40–64h · Med

- **What it does:** Keeps conversations, transcripts and decisions so MyCTO remembers the business across sessions.
- **Azure → CIS:** No Azure service named on the chart. Two tiers (D-13): Redis agent memory for the live conversation [C3] + Knowledge Service knowledgeId `mycto_memory` for long-term history [C27]. Any AgentForge agent uses "Facts in current thread only" memory [C36] and is not the long-term store.
- **Existing coverage:** `sales_ai_assistant_chat_memory` index with agentName, user, conversationId, message and vector fields [C35]. sales-ai-service persists chat memory to Knowledge Service (`AgentProxyChatMemory#save2KnowledgeService`) and pages it back by conversationId [K8]. file-service holds uploaded files and Knowledge Service vectorizes them by fileId [C27][K11].
- **Feasibility:** Yes. Erasure has no API yet (P-16).
- **Build type:** Extend
- **New APIs/MCPs:** None. New knowledgeId contract `mycto_memory`.
- **Work items:**
    - Apply knowledgeId and mapping in DEV/UAT/PROD (4–8h).
    - Write path from the orchestrator: turns, decisions, transcript chunks (file-service → vectorize → index) (12–20h).
    - Decision summary written at case close (LLM via AI Gateway) (8–12h).
    - Retention purge schedule (depends on P-16) (8–12h).
    - Memory queries used by the Assembler, plus tests (8–12h).
- **Isolation design:** One index; tenantRef is a mandatory keyword. Every query is built by the Assembler with the tenant filter injected server-side. Agents never query memory. Redis keys are prefixed with tenantRef + conversationId.
- **Observability:** Embedding and summary calls in AI Gateway logs [C9]; writes per case; purge job report.
- **Effort:** M · 40–64h · Med. Assumes Knowledge Service accepts a new knowledgeId in the US namespace.
- **Dependencies:** Channels (transcript upload); Governance (retention, consent); AI Core router (turn capture).
- **Problems:** P-12, P-15, P-16, P-18.

#### Retrieval index `Reuse` · S · 16–32h · Med

- **What it does:** Searchable index for grounding recommendations. Marked OPEN on the chart.
- **Azure → CIS:** Azure AI Search → Knowledge Service (Elasticsearch kNN with reciprocal rank fusion) + Workflow Knowledge Base Node (Top K ≤ 10, score threshold) (D-12).
- **Existing coverage:** Knowledge Services API (save, advanced retrieval, vectorize, index) and 10 registered knowledgeIds, some in PROD [C27]; Knowledge Base Node for RAG workflows [C29]; RAG Service listed as PROD on the Knowledge Platform page [C37]; AI Knowledge Base Management is a PROD component type [C34].
- **Feasibility:** Yes for a shared corpus. OPEN resolved as a proposal: no tenant data in this index.
- **Build type:** Reuse (configuration and content)
- **New APIs/MCPs:** None. knowledgeId `mycto_offer_corpus`.
- **Work items:**
    - Apply knowledgeId (2–4h).
    - Curate and ingest the corpus: bundle guides, licence rules, policy, FAQs (8–16h).
    - Evaluation set of 20 queries; tune Top K and threshold (4–8h).
    - Re-index schedule (2–4h).
- **Isolation design:** Contains no tenant data, so there is no cross-tenant path. Read through the Assembler (or a KB Node inside an orchestrator sub-flow) only.
- **Observability:** Retrieval hits and scores recorded in the slice audit event; AI Gateway request logs.
- **Effort:** S · 16–32h · Med. Assumes content owners supply the source documents.
- **Dependencies:** AI Core Advisor & Configure (main consumer); External (vendor content rights).
- **Problems:** P-15, P-18.

#### Q2C transaction record `Extend` · M · 32–48h · Med

- **What it does:** One record per transaction: eligibility › offer › order › shipment › settlement. The chart shows Fulfilment (6 · shipment) and Billing (7 · settlement) writing it.
- **Azure → CIS:** No Azure service named → `q2c` sub-resource of N-01 holding references to CIS records, not copies (D-14).
- **Existing coverage:** order-service current, history and archive aggregate queries [K10][K4]; invoice-service [K6]; payment-service remittance query [K5]; tracking-service [K3]. Gap check: no Q2C timeline or case API [K7][K10].
- **Feasibility:** Yes
- **Build type:** Extend (on N-01)
- **New APIs/MCPs:** N-01 extension `/cases/{id}/q2c`.
- **Work items:**
    - Stage schema with references, status and timestamps (8–12h).
    - Write endpoint with idempotency and stage-order validation (8–12h).
    - Live-status resolvers for step 8 "verify & report" (order, tracking, invoice, payment) (12–16h).
    - Tests (4–8h).
- **Isolation design:** Fulfilment and Billing return proposals; the orchestrator writes. Reads go through the Assembler or the Ops Console only. tenantRef comes from the case.
- **Observability:** Each stage write is an audit event carrying the source-system reference; stage dwell-time metrics; alert when the invoice differs from the approved offer hash.
- **Effort:** M · 32–48h · Med. Assumes N-01 is built in AI Core.
- **Dependencies:** AI Core (N-01, Fulfilment, Billing); Integration adapters; Governance (audit).
- **Problems:** P-19.

#### Security: what must be built (Context Engine)

| Requirement | CIS mechanism | Build item | Hours |
|---|---|---|---|
| Per-tenant data isolation | None native: CIS isolates by company namespace [C27][C28]. Built here: tenantRef on every record, filter injected by the Assembler. | Shared tenant-filter helper for aggregate scripts; cross-tenant negative tests per slice and per store | 8–12 |
| Least privilege | CRUD Service BACK-END API type [C30]; Aggregate Internal access scope [C32] | N-05, N-06 and N-01 `q2c` callable by service key only; none registered in MCP Gateway | 4–6 |
| No direct agent store access | Agents get slices as workflow variables [C3] | CI check: no Skill or MCP tool targets knowledge-service, N-06 or `q2c` | 2–4 |
| Scoped context slices | N-05 slice allow-list | Allow-list review and approval step for each new slice | 2–4 |
| Separate identities | Service keys; AI Gateway client per caller (D-06) | Separate keys for orchestrator (write) and Assembler (read); Assembler's own AI Gateway client for embedding calls | 2–4 |
| Retention and erasure | CRUD delete; Redis TTL; Knowledge Service has no delete API (P-16) | Erase-by-tenantRef job across MySQL, Redis and `mycto_memory` | 6–8 |
|  |  | Subtotal | 24–38 |

#### Traceability / observability (Context Engine)

| Concern | Design | Where it lands in CIS |
|---|---|---|
| Correlation | caseId and workflow traceId passed in N-05 request headers; aggregate script logs under the same traceId. | log-service `/api/traces/{traceId}` [C19] |
| Slice audit / replay | One event per slice read {caseId, agentId, sliceId, tenantRef, stores, fields, retrieval scores, sliceHash}. The slice payload is kept with the event, so a reviewer sees exactly what the agent saw when it made a decision. | Audit store (Governance, R5) |
| Data changes | Every profile and inventory write is captured automatically; memory writes log docId + caseId; `q2c` writes are N-01 transitions. | CRUD Service change log via log-service Data_Change [C30]; N-01 audit events |
| LLM / embedding calls | Embedding and summary calls under the Assembler's own client. | AI Gateway logs [C9] |
| Metrics | Assembler p95 latency, slice size, empty-slice rate, cross-tenant denials (0 outside tests), inventory age, memory size per tenant, purge backlog. | Grafana / VictoriaMetrics [C20] |
| Alerts | Any cross-tenant denial in PROD; inventory older than SLA; purge job failure; aggregate script error rate. | Alert Center [C9]; Dev Studio alert mail [C18] |

Build items: slice audit event and payload snapshot 8–12h; dashboards and alerts 8–12h; freshness and purge monitors 4–8h (20–32h). With security: 44–70h.

#### Citations (Context Engine)

- [C27] [RAG Services / Knowledge Services](https://confluence.synnex.com/pages/viewpage.action?pageId=532946059): knowledge API (save, advanced retrieval, vectorize, index), knowledge list, index naming, embedding models
- [C28] [039 Mongo Database](https://confluence.synnex.com/pages/viewpage.action?pageId=554923079): regional database naming per company
- [C29] [Knowledge Base Node](https://confluence.synnex.com/pages/viewpage.action?pageId=743016557): Top K, score threshold, "currently queries UAT knowledge data"
- [C30] [004 CRUD Service](https://confluence.synnex.com/pages/viewpage.action?pageId=247743368): generated REST, MySQL/Sybase, automatic audit log, queryForm expressions, BACK-END API type
- [C31] [NDP-8790: Production Deployment Statement](https://confluence.synnex.com/pages/viewpage.action?pageId=806195424) (precedent only): identity-aware customer-data-access AGGREGATE rule
- [C32] [11 Aggregate Multi Engine](https://confluence.synnex.com/pages/viewpage.action?pageId=641398519): aggregate engines, Internal/External/Multi access scope
- [C33] [10 Aggregate Service](https://confluence.synnex.com/pages/viewpage.action?pageId=457166818): component creation
- [C34] [03 Component](https://confluence.synnex.com/pages/viewpage.action?pageId=403713110): Dev Studio component types and status (Aggregate, CRUD, MongoDB, ES Schema, AI Knowledge Base Management)
- [C35] [knowledge No.10011 sales_ai_assistant_chat_memory](https://confluence.synnex.com/pages/viewpage.action?pageId=559495138): memory index mapping (precedent)
- [C36] [005 Devops - AgentForge User Guide](https://confluence.synnex.com/pages/viewpage.action?pageId=793512798): agent memory "Facts in current thread only"
- [C37] [Knowledge Platform](https://confluence.synnex.com/pages/viewpage.action?pageId=782643914): Graph, RAG and KB service status
- [K8] CIS API KB · sales-ai-service · `GET /public/api/chat/history/{conversationId}`: chat memory persisted in Knowledge Service (precedent)
- [K9] CIS API KB · customer-service API list and search "Microsoft 365 tenant licence subscription seats inventory": customer master only, no tech-inventory store. Not found in Atlassian/KB.
- [K10] CIS API KB · order-service · current / history / archive order aggregate queries; no Q2C timeline API
- [K11] CIS API KB · file-service (resolved; fileId storage used by Knowledge Service vectorize)
- [K12] CIS API KB · knowledge-service: no documented APIs in the KB; search for knowledge delete / purge found none. Not found in Atlassian/KB.

### 3 · Integration

*4 components + N-03 build · 332–532h · run 3 · 2026-12-01*

Scope taken from page 1 of the chart: everything inside the "Integration" container (Microsoft Graph / Entra / Intune connector "authorized tenant scopes", TD SYNNEX commerce adapter "catalog, quote, order [CIS / Webquote where available]" tagged OPEN, Supervised manual fulfilment fallback "worked via Ops Console", Future connectors "(Future)") and the 6 connectors that touch it: Journey agents → Graph connector ("1/6 · provision"), Graph connector → Customer M365 tenant ("Graph API (scoped)"), Quote & Order Validation → commerce adapter ("5 · quote & order"), commerce adapter → TD SYNNEX commerce & billing ("5/7 · order & invoice"), commerce adapter → Vendors ("6 · fulfil & ship"), commerce adapter → manual fallback ("API failure / mismatch"). The external systems themselves are assessed in R6. This run also builds N-03, whose contract came from AI Core.

**Main finding:** most of the plumbing already exists. Digital Bridge's 53 MCP tools wrap Stellr (M365 users, licences, GDAP, seats), PartnerFirst (catalog, quotes, customers) and the Partner API (orders, status, invoices) [C44]. acpop-service creates quotes idempotently [K13]. The work is a thin orchestrator-only facade per rail, with tenant mapping and write verification. The blockers are commercial and data gaps, not plumbing: which account a micro-SMB buys under (P-21), and no CIS API for Intune devices or per-user activity (P-23, P-26).

| Component | CIS equivalent | Build | Feasible | Size | Hours | Conf. |
|---|---|---|---|---|---|---|
| Microsoft Graph / Entra / Intune connector | Stellr Microsoft-tenant APIs via digital-bridge-service + MicrosoftApiProxy / outbound Graph routes, behind N-07 | `Extend` | Partial | L | 112–176 | Med–Low |
| TD SYNNEX commerce adapter [OPEN] | acpop-service CPO quote → order + Stellr subscriptions + Partner API reads, behind N-08 | `Extend` | Partial | L | 96–156 | Med–Low |
| Supervised manual fulfilment fallback | Human Task work item on an AMIS queue + reconciliation sub-flow | `Extend` | Yes | M | 40–64 | Med |
| Future connectors (Future) | Connector Bridge pattern, deferred; adapter interface only | `Gap (deferred)` | No (MVP) | XS | 4–8 | High |
| N-03 `mycto_mcp_server` build (carried from AI Core) | MCP Framework tool registration, read-only | `New` | Yes | M | 40–64 | Med |
| Region-wide: security and observability |  |  |  |  | 40–64 | Med |
| Integration total |  |  |  |  | 332–532 |  |

#### Azure term → CIS mapping (this region)

| Chart term | Capability need | CIS equivalent | Source |
|---|---|---|---|
| Entra Connect icon / Microsoft Graph | Read and change users, licences and groups in the customer's M365 tenant | Stellr lightweight user management (users, licences, groups) and subscriptions through digital-bridge-service; Graph reads through the MicrosoftApiProxy aggregate or outbound-api-proxy | [C44][X1][C39][C38] |
| "authorized tenant scopes" (Entra app consent) | Customer authorises TD SYNNEX to act in its tenant | GDAP relationship create / list / terminate (Stellr); Partner Center `grantCustomerAppConsent` route also exists | [C44][C39] |
| Intune | Device inventory and enrolment | **Gap.** No CIS API. New outbound Graph routes needed; Autopilot exists only as a manual DACH C&I service. | [K14][C41][C39] |
| API Connections icon (commerce adapter) | Catalog, quote, order, status, invoice against TD SYNNEX commerce | Aggregate Service facade N-08 over acpop-service CPO, Stellr subscriptions, Partner API | [K13][C44][X1][C32] |
| Dashboard icon (manual fallback) | Human work queue with context | Human Task + AMIS queue page | [C13][C14][C15][C48][C49] |
| Logic Apps Custom Connector (future connectors) | Pluggable third-party SaaS connectors | Connector Bridge workflows + Outbound API registration in Dev Studio | [C46][C47][C43] |
| (implied) Key Vault for connector credentials | Store reseller OAuth clients and Graph tokens | Digital Bridge security framework vaults; final owner Governance (R5) | [C46][C51] |

#### New APIs / MCPs introduced in this region

| ID | Name | Purpose | Inputs → outputs | Caller | Auth | Built in |
|---|---|---|---|---|---|---|
| N-07 | `mycto-m365-connector` (Aggregate Service endpoints, Internal scope) `New` | One orchestrator-facing contract for the customer's M365 tenant: inventory, consent, changes. | `POST …/aggregate/mycto_m365_inventory` {caseId} → {users[{id, upn, licences[], lastActivity}], licences[{skuId, purchased, assigned}], groups[], devices[], snapshotHash, sources[]}; `POST …/mycto_m365_consent` {caseId, action: request \| status \| terminate} → {relationshipId, status, roles[], expiresAt}; `POST …/mycto_m365_change` {caseId, gateToken, op: createUser \| assignLicence \| changeSeats, payload, idempotencyKey} → {operationId, status, verified} | Workflow Orchestrator only (sync schedule, Onboarding, Proactive Monitor and provisioning steps run inside orchestrator sub-flows) | Orchestrator service key. customerNo / tenantId resolved from the case tenantRef via N-06, never from the body. Downstream: Stellr OAuth client (read and write split) and a MyCTO Graph client token, both held in the vault | Integration |
| N-08 | `mycto-commerce-adapter` (Aggregate Service endpoints, Internal scope) `New` | One orchestrator-facing contract for quote, order, subscription and status across the CPO and Stellr rails. | `quote.create` {caseId, lines[], idempotencyKey} → {cpoId, totals, offerHash}; `quote.get` {caseId, cpoId} → {status, lines, totals, expiresAt}; `order.submit` {caseId, gateToken, cpoId \| subscriptionChange} → {orderNo \| operationId, verified}; `status.get` {caseId} → {order, shipments[], invoices[], subscription}; emits N-02 `mycto.order.shipped`, `mycto.invoice.settled`, `mycto.integration.failed` | Workflow Orchestrator only (Transact, Quote & Order Validation, Fulfilment and Billing steps) | Orchestrator service key; gate token + offerHash re-checked server-side on every write; account (custNo / euNo / Stellr customerNo) resolved from tenantRef | Integration |
| N-02 ext | `mycto.integration.failed`, `mycto.fulfilment.manualCompleted` `Extend` | Route adapter failures to the fallback queue and resume the case after manual work. | {caseId, traceId, op, failureClass: retryable \| mismatch \| hard, downstreamRef, evidence}; {caseId, taskId, operator, downstreamRef, notes} | N-07 / N-08 → Orchestrator; Ops Console completion → Orchestrator | Dev Studio event registration [C17] | Integration (on N-02 from AI Core) |

N-03 `mycto_mcp_server` is built here but was counted as a new MCP in AI Core. Its tool list is now read-only (D-18).

#### Microsoft Graph / Entra / Intune connector `Extend` · L · 112–176h · Med–Low

- **What it does:** Reads and changes the customer's Microsoft 365 tenant within "authorized tenant scopes": users, licences, Entra, Intune, devices. Used at onboarding (step 1), for unused-seat signals (step 2), and to provision users and licences after an order (step 6).
- **Azure → CIS:** Entra Connect / Microsoft Graph → Stellr Microsoft-tenant APIs through digital-bridge-service for users, licences, groups, seats and GDAP. MicrosoftApiProxy / outbound-api-proxy covers Graph reads that Stellr lacks. Intune → gap (D-19).
- **Existing coverage:** Digital Bridge `dbg_connectors` tools backed by `stellr-reseller-api`: `list_cloud_microsoft_users`, `create_cloud_microsoft_user`, `assign_cloud_microsoft_user_licenses`, `list_cloud_microsoft_groups`, `list/create/terminate_cloud_microsoft_gdap_relationship`, `get_cloud_subscriptions`, `update_cloud_subscription` (changeSeats, changePlan, suspend, activate), `get_subscription_operation_status`, `get_cloud_customer_profile` (Microsoft tenant id) [C44]. Stellr 2.8.1 also documents Google users and Microsoft group owner/member APIs [X1]. The MicrosoftApiProxy aggregate (`microsoft_pac_proxy_api`, ~290 DONE routes) exposes Partner Center customers, subscriptions, cart/checkout, provisioning status and `grantCustomerAppConsent`; Graph users, groups, role assignments and secure score; and M365 tenant subscriptions, entitlements and usage. Calls take `innerClientId` / `innerTenantId` [C39]. Outbound-api-proxy Graph pattern with a per-application client token [C38]. Internal MCP resolves Copilot users through Graph (precedent) [C40]. Gap: no Intune or Autopilot API in Atlassian or KB [K14]. The KB has no digital-bridge-service or stellr-reseller-api docs [K15].
- **Feasibility:** Partial. Users, licences, groups, seats and consent: Yes. Device inventory: needs new Graph routes (P-23). Per-user activity for unused seats: needs a new route (P-26). Zero-touch enrolment: not available as an API (P-27).
- **Build type:** Extend + New API N-07
- **New APIs/MCPs:** N-07 `mycto-m365-connector`. New outbound routes registered through Dev Studio Outbound API [C43]: Graph `subscribedSkus`, `deviceManagement/managedDevices` (read), per-user activity report.
- **Work items:**
    - Consent flow: GDAP request with minimum roles, status tracking, expiry reminders, terminate on offboarding; consent reference stored on N-06 (16–24h).
    - Inventory read via Stellr endpoints (users, licences, groups, subscriptions, tenant id), normalised to the N-06 model (16–24h).
    - New outbound Graph routes for devices, SKU usage and user activity; role mapping in GDAP; throttling and retry (429) handling (24–40h).
    - Change operations (create user, assign licence, changeSeats) with gate-token check, operationId polling and read-back verification (24–40h).
    - Sync schedule: nightly, after every change, and before every recommendation; diff → N-06 upsert (answers P-17) (16–24h).
    - Regression suite in UAT covering the 5 Stellr tools that failed on 2026-09-02 (P-22) (16–24h).
- **Isolation design:** Only the orchestrator can call N-07. customerNo / tenantId come from the case's tenantRef via N-06, never from an agent or the LLM. Writes need an N-01 gate token. Read and write use separate downstream clients. GDAP requests only the roles the journey needs (user and licence admin; Intune read only if devices are in scope). Agents see inventory only through N-05 slices (D-18).
- **Observability:** Per call: {caseId, traceId, op, customerNo, downstream requestId / operationId, latency, result, verified}. Inventory snapshotHash and diff counts per sync. GDAP status and expiry date per tenant. Graph 429 count.
- **Effort:** L · 112–176h · Med–Low. Assumes Stellr endpoints are usable under the MyCTO commercial account (P-21), at most 3 new Graph routes, customers accept GDAP, and UAT retests of the 5 failed Stellr tools pass.
- **Dependencies:** Context Engine N-06 (upsert target, tenant mapping); AI Core orchestrator, Onboarding, Proactive Monitor, Fulfilment (provision); Governance (consent record, vault); External (customer M365 tenant).
- **Problems:** P-17, P-21, P-22, P-23, P-24, P-26, P-27.

#### TD SYNNEX commerce adapter [OPEN] `Extend` · L · 96–156h · Med–Low

- **What it does:** Catalog, quote and order "[CIS / Webquote where available]". Receives "5 · quote & order"; sends "5/7 · order & invoice" to TD SYNNEX commerce & billing and "6 · fulfil & ship" to vendors; hands "API failure / mismatch" to the manual fallback. Tagged OPEN on the chart.
- **Azure → CIS:** API Connections → Aggregate Service facade N-08 over acpop-service CPO (the CIS quote), Stellr subscriptions and Partner API read-back (D-20).
- **Existing coverage:** acpop-service `POST /api/cpo/create/flow`: idempotent quote create under a CREATE_PO lock, same `idempotentId` returns the same cpoId, optional `autoConvert`; related `POST /api/cpo/{cpoId}/poToSo` [K13]. Digital Bridge tools: `product_search`, `get_product_price`, availability, technotes, alternatives, `get_spa_for_product`, `get_quote_detail`, `get_quote_summary`, `submit_order` (SubmitPO, "only after the user has reviewed and explicitly approved"), `get_order_status`, `search_invoices` / `get_invoices`, `get_credit`, `create_customer`, `create_cloud_subscription` [C44]. Partner API: OAuth tokens valid 2h, SubmitPO, GetOrderStatus, GetPOList (14-day window), invoices, freight. Ion API v3: customers, carts, orders, provisioning templates [X1]. Connector Bridge already syncs quotes and POs with ConnectWise, Autotask, ServiceNow and HubSpot (precedent) [C46]. The LEAP Salesforce-to-CIS/WebQuote quote API shows an external system creating CIS quotes with region routing (precedent only) [C52].
- **Feasibility:** Partial. The mechanics exist; the commercial account MyCTO transacts under is open (P-21, P-03). OPEN tag resolved for mechanics only (D-20).
- **Build type:** Extend + New API N-08
- **New APIs/MCPs:** N-08 `mycto-commerce-adapter`; N-02 additions.
- **Work items:**
    - Account mapping: tenantRef → custNo / euNo (CPO) and Stellr customerNo; create the end customer at onboarding with the existing create-customer endpoint (16–24h).
    - `quote.create` on `create/flow` with idempotentId = caseId:step; offerHash over lines, prices, terms and expiry (24–40h).
    - `order.submit`: re-check gate token and offerHash, then `poToSo` (hardware) or Stellr create / changeSeats (cloud); poll operationId; read back the order or subscription to verify (24–40h).
    - Status and invoice read-back → emit `mycto.order.shipped` / `mycto.invoice.settled`; fallback poll (16–24h).
    - Failure classification (retryable, mismatch, hard) → `mycto.integration.failed` with evidence (8–16h).
    - Price and availability re-read at submit time; any drift from offerHash → new owner gate (8–12h).
- **Isolation design:** Only the orchestrator can call N-08. Agents read quotes and prices through N-03 read tools or slices; no write tool exists on MCP (D-18). Account identifiers come from tenantRef, never from the agent. Every write is bound to the exact approved offer (gate token + offerHash).
- **Observability:** cpoId, orderNo, subscription operationId, downstream requestId and offerHash on every call; failure class; submit latency; drift rejections; read-back mismatch count.
- **Effort:** L · 96–156h · Med–Low. Assumes one hardware rail (CPO) and one cloud rail (Stellr), US region only, no payment capture (payment method is open on the chart).
- **Dependencies:** AI Core (Transact, Quote & Order Validation, Fulfilment, Billing); Context Engine (N-01 `q2c` references); Channels (approval → gate token); External (commerce & billing, vendors); venture team (rail decision).
- **Problems:** P-21, P-22, P-28; payment method open.

#### Supervised manual fulfilment fallback `Extend` · M · 40–64h · Med

- **What it does:** On "API failure / mismatch" from the commerce adapter, a person completes the fulfilment step by hand, worked through the Ops Console.
- **Azure → CIS:** Dashboard icon → Human Task work item on an AMIS queue + reconciliation sub-flow (D-21). The console screen is Channels (R4).
- **Existing coverage:** Human Task node and governance [C13][C14]; human-task-service create and bpm-service complete [C15]; AMIS page creation in Dev Studio [C48] and configurable AMIS queue columns [C49]. The Exception Resolution agent (R1) classifies and escalates. Manual-provisioning precedent: Device Enrollment Services run as a manual C&I work order with a block-and-release step [C41].
- **Feasibility:** Yes
- **Build type:** Extend
- **New APIs/MCPs:** N-02 additions `mycto.integration.failed`, `mycto.fulfilment.manualCompleted`.
- **Work items:**
    - Task template and payload: case, failed operation, request, error, suggested action, links to CIS records (8–12h).
    - Queue configuration and routing by failure class (order desk, cloud ops, C&I) (8–12h).
    - Completion contract: operator enters the downstream reference; orchestrator resumes (8–12h).
    - Reconciliation: re-query order / subscription status and require a downstream reference before the case closes (8–16h).
    - SLA timers, escalation and notifications (8–12h).
- **Isolation design:** Operators see only the task's case slice. Completion goes through the orchestrator (no direct `q2c` writes). Operator identity is recorded. Manual completion can only carry out the already approved offer: no new spend without a new gate.
- **Observability:** Task created / claimed / completed timestamps; SLA breaches; reason codes; downstream reference captured; manual rate per failure class.
- **Effort:** M · 40–64h · Med. Assumes the Ops Console UI is counted in R4 and at most 3 queues.
- **Dependencies:** Channels (Ops Console UI); AI Core (orchestrator, Exception agent); N-08.
- **Problems:** P-29.

#### Future connectors (Future) `Gap (deferred)` · XS · 4–8h · High

- **What it does:** Google Workspace, QuickBooks / Gusto, RMM, security tools. Marked "(Future)" on the chart.
- **Azure → CIS:** Logic Apps Custom Connector → Connector Bridge pattern: outbound API registration, connector metadata and auth, sync workflow (D-22).
- **Existing coverage:** Connector Bridge workflows for ConnectWise, Autotask, ServiceNow and HubSpot; connector console in AMIS [C46]. A 5-phase connector method that names QuickBooks (OAuth 2.0): API research 30%, outbound registration 5%, auth and metadata 5%, feature development 40%, testing 20% [C47]. Stellr lightweight user management covers Google customer users and licences for resale tenants [X1]. Gusto, RMM and security-tool connectors: not found in Atlassian/KB.
- **Feasibility:** No for MVP (out of scope by the chart). Feasible later with the Connector Bridge pattern.
- **Build type:** Gap (deferred)
- **New APIs/MCPs:** None now.
- **Work items:**
    - Write the adapter interface that N-07 and N-08 already follow (operation contract, consent reference, idempotency, failure event) so later connectors plug in (4–8h).
- **Isolation design:** Later connectors must follow the same rules: orchestrator-only, per-tenant consent, credentials in the vault.
- **Observability:** Same audit schema as N-07 / N-08.
- **Effort:** XS · 4–8h · High for MVP. Each later connector is roughly M 40–80h (Low confidence), not counted.
- **Dependencies:** Governance (consent per connector); External.
- **Problems:** None for MVP.

#### N-03 `mycto_mcp_server` build (carried from AI Core) `New` · M · 40–64h · Med

- **What it does:** Gives journey agents the read tools in their allow-lists, one Skill per agent. The contract was set in AI Core; this run builds it.
- **Azure → CIS:** No Azure term. MCP Framework + MCP Gateway [C9].
- **Existing coverage:** Tool registration in Dev Studio, `parameterHandler` custNo injection and per-client gateway keys [C9]. The same backends are already exposed as tools by Digital Bridge, which gives tested endpoints and descriptions to copy (precedent) [C44].
- **Feasibility:** Yes
- **Build type:** New MCP server on the existing framework
- **New APIs/MCPs:** About 12 read tools: `catalog.search` (ecx-part-service partSearch), `product.details` / `alternatives` (technotes), `price.get` (PriceAvailability), `spa.get`, `quote.get` (quote info / summary), `order.status` (GetPOStatus), `tracking.trackInfo` [K3], `invoice.get`, `credit.getInfo` [K1], `eligibility.check` (stub, P-13) [C44].
- **Work items:**
    - Tool registration and outputSchema per tool (16–24h).
    - `parameterHandler` configuration for custNo from the token (4–8h).
    - Per-agent Skills and allow-lists matching the AI Core cards (8–12h).
    - Tests, including negative cross-customer calls (12–20h).
- **Isolation design:** Read-only; no write tool on the server (D-18). custNo from token (D-07). One MCP client per agent (D-06, P-04).
- **Observability:** MCP Gateway and AI Gateway request logs per client [C9]; tool error rate and latency.
- **Effort:** M · 40–64h · Med. Assumes private APIs can be registered without new backend code.
- **Dependencies:** AI Core (agent allow-lists); P-21 (custNo for micro-SMB).
- **Problems:** P-04, P-21.

#### Security: what must be built (Integration)

| Requirement | CIS mechanism | Build item | Hours |
|---|---|---|---|
| Least privilege / write path | TD SYNNEX MCP Write tools need explicit approval [X1]; Aggregate Internal access scope [C32] | N-03 read-only; N-07 / N-08 Internal scope, orchestrator key only; gate token + offerHash re-verified server-side on every write; CI check that no Skill binds a write tool | 6–10 |
| Per-tenant isolation | Stellr scopes calls by resellerNo from the token plus a customerNo parameter [C44]; nothing per tenant natively | Resolve tenantRef → customerNo / euNo / tenantId server-side from N-06; reject a request whose account ≠ the case tenant; negative tests | 6–10 |
| Customer-tenant consent | GDAP relationships (create / list / terminate) [C44]; Partner Center app consent route [C39] | Minimum GDAP roles; expiry tracking; terminate on offboarding; consent ID on N-06 | 4–8 |
| Separate identities and secrets | Digital Bridge vaults and OAuth2 [C46]; credentials kept in a vault [C51]; Graph client token issued per application by the API Service Team [C38] | Separate downstream clients for N-07 read, N-07 write and N-08; secrets in the vault (R5); rotation runbook | 4–6 |
| Egress control | Outbound API proxy: only registered OAP routes [C38][C42] | Own MyCTO route prefix; no free-form URLs in any adapter | 2–4 |
| Idempotency and replay safety | `create/flow` idempotentId [K13]; Stellr operationId [C44] | idempotencyKey = caseId:step on every write; duplicate-submit and replayed-token tests | 2–4 |
|  |  | Subtotal | 24–42 |

#### Traceability / observability (Integration)

| Concern | Design | Where it lands in CIS |
|---|---|---|
| Correlation | caseId and workflow traceId sent as headers to N-07 / N-08. Adapters log the downstream requestId (Digital Bridge returns one per call [C45]), Stellr operationId, cpoId and orderNo against the case. | log-service `/api/traces/{traceId}` [C19]; N-01 `q2c` references |
| Outbound calls | Each OAP route logs request and response status; failures alert the mailbox for the route prefix. | Outbound API alert mail per prefix (e.g. OAP_SOLV → StellrDXMonitor) [C42] |
| Audit / replay | Every write records {caseId, gateId, offerHash, op, request hash, downstream IDs, read-back result, operator if manual}. A reviewer goes case timeline → gate → adapter call → downstream record. | Audit store (Governance, R5) |
| Metrics | Success and error rate per route and tool; Graph 429 throttles [C38]; p95 latency; fallback rate; manual task age; inventory age; GDAP status counts and expiries; read-back mismatches. | Grafana / VictoriaMetrics [C20] |
| Alerts | Manual task SLA breach; 3 consecutive failures on one route; inventory older than 48h; GDAP expiring within 14 days; offerHash drift at submit; any read-back mismatch. | Alert Center [C9]; Dev Studio alert mail [C18] |

Build items: adapter audit events and correlation 8–10h; dashboards and alerts 6–8h; freshness and GDAP-expiry monitors 2–4h (16–22h). With security: 40–64h.

#### Citations (Integration)

- [C38] [002- Microsoft Graph API](https://confluence.synnex.com/pages/viewpage.action?pageId=290249627): outbound-api-proxy `OAP_ITS_007_MSGRAPH_*` routes, `applicationName` + `oapGraphClientToken` from the API Service Team, 429/504 throttling notes
- [C39] [021 API Client- microsoftapiproxy-test](https://confluence.synnex.com/pages/viewpage.action?pageId=477079417): MicrosoftApiProxy routes via aggregate `microsoft_pac_proxy_api` (Partner Center, Graph, Azure management, M365 insights); no deviceManagement, subscribedSkus or license-assign routes
- [C40] [Internal MCP Server — OAuth 2.0 / MS Graph with Copilot Studio](https://confluence.synnex.com/pages/viewpage.action?pageId=750787635) (precedent)
- [C41] [Device Enrollment Services](https://confluence.synnex.com/pages/viewpage.action?pageId=810818488) (DACH): Autopilot and Apple ADE service SKUs, Partner Center authorisation by a Global Administrator, manual C&I process
- [C42] [001 Outbound API management](https://confluence.synnex.com/pages/viewpage.action?pageId=228545656): alert mailboxes per API-name prefix
- [C43] [23. Outbound Api](https://confluence.synnex.com/pages/viewpage.action?pageId=477074573): applying outbound APIs through Dev Studio (search excerpt)
- [C44] [MCP Tools List and Spy Resource Config](https://confluence.synnex.com/pages/viewpage.action?pageId=785811727): 53 `dbg_connectors` tools with digital-bridge-service and backend endpoints
- [C45] [MCP Tools Zero Success List (UAT 2026-09-02)](https://confluence.synnex.com/pages/viewpage.action?pageId=777776608): 12 of 53 tools with no happy-path success, later retests, tool-to-backend mapping (WebService, PFC, Stellr)
- [C46] [020 Digital Bridge](https://confluence.synnex.com/pages/viewpage.action?pageId=626148439): components, security framework (API gateways, secure vaults, OAuth2), connector workflows, owners and support mailbox
- [C47] [020.008 Connector Integration Work Breakdown](https://confluence.synnex.com/pages/viewpage.action?pageId=694763355): 5-phase connector method incl. QuickBooks
- [C48] [Amis Page Creation - User Guide](https://confluence.synnex.com/pages/viewpage.action?pageId=780939659) (search excerpt)
- [C49] [<RQCEN-216> AMIS Configurable Support for Queue Columns](https://confluence.synnex.com/pages/viewpage.action?pageId=588907654) (search excerpt)
- [C50] [StreamOne](https://confluence.synnex.com/pages/viewpage.action?pageId=813483987) (PACE space): "The Ion APIs may not tell reseller orders apart from end-customer orders yet" (search excerpt)
- [C51] [External MCP OAuth 2.0 with Copilot Studio](https://confluence.synnex.com/pages/viewpage.action?pageId=750789380): keep Digital Bridge credentials in a secure vault (search excerpt)
- [C52] [<LEAP-37> LEAP Canada Salesforce-to-CIS Quote API Integration](https://confluence.synnex.com/pages/viewpage.action?pageId=812778097): quotes in US and Canada CIS/WebQuote with region routing (precedent only, search excerpt)
- [K13] CIS API KB · acpop-service · `POST /api/cpo/create/flow` (idempotent quote create, CREATE_PO lock, `autoConvert`); related `POST /api/cpo/{cpoId}/poToSo`, `POST /api/ai/cpo`
- [K14] CIS API KB search "Intune managed devices autopilot device enrollment": no matching API. Not found in Atlassian/KB (Atlassian has only the manual DACH service [C41]).
- [K15] CIS API KB search "digital-bridge-service stellr-reseller-api": no service docs (only login-service Digital Bridge account APIs). Documented in Confluence [C44] and the PDF [X1] only.
- [X1] "TD Synnex Partner API and MCP Capabilities" PDF (`0-read/tech/api-mcp/`): MCP tools labelled Read / Write, with Write needing explicit approval; Partner API (OAuth 2h, SubmitPO, GetPOList 14-day window, order status, invoices, freight); Stellr Comprehensive Reseller API 2.8.1 (subscriptions, GDAP, lightweight user management for Google and Microsoft); Ion API v3 (customers, carts, orders, provisioning templates)

### 4 · Channels

*5 components · 286–440h · run 5 · 2026-12-01*

Scope taken from page 1 of the chart: the 5 shapes inside the "Experience Channels" container (Microsoft Teams app "chat & approvals", Web portal "chat, approvals, status, reports, transcript upload (consented, async)", Email / mobile push "owner approval requests", Live meeting agent "(Future)", Ops / Specialist Console "internal web app: exception queue + full context"). Eight connectors touch it. From People: "chat & requests" (operator), "1 · sign up, consent" (owner), "work exceptions" (TD SYNNEX Ops). To People: "4 · approve / decline". To AI Core: "messages" and "2 · requests, transcript". From AI Core: "4 · approval request ⇄ decision" and "escalate case + context". Plus the Ops Console → "Partner network (on-site dispatch)". Page 3–4 journey cards add detail: the email → web portal approval, "email + secure form" for starter details, and the portal views for Sam.

**Main finding:** every channel has a CIS building block. Notification Center sends email, Teams and web notifications, with Teams action buttons. AgentForge has a Teams bot and a web-chat component. The LEAP agentic-renewals project already sends emailed links to a public offer page with no login. AMIS and Human Task cover the Ops Console. The new work is a customer-facing portal for micro-SMB owners, and getting a Teams app into tenants TD SYNNEX doesn't control (P-38). One backend in front of all channels (N-11) keeps tenant scope server-side.

| Component | CIS equivalent | Build | Feasible | Size | Hours | Conf. |
|---|---|---|---|---|---|---|
| Microsoft Teams app | AgentForge Teams Bot integration + Notification Center TEAMS action buttons, MyCTO multi-tenant bot | `Extend` | Partial | L | 68–104 | Med–Low |
| Web portal | New external app on the EC domain: login-portal, WbChat + ext-common-component, exempt-login offer pages, file-service | `New` | Yes | L | 96–148 | Med–Low |
| Email / mobile push | Notification Center (MAIL, TEAMS, WEBAPP) + mail-service + exempt-login links; native push deferred | `Extend` | Partial | M | 36–56 | Med |
| Live meeting agent (Future) | Deferred; consented async transcript upload covers MVP | `Gap (deferred)` | No (MVP) | XS | 2–4 | High |
| Ops / Specialist Console | AMIS pages + Human Task queues on MyCIS; N-05 ops slice + N-10 timeline | `Extend` | Yes | M | 52–78 | Med |
| Region-wide: security and observability |  |  |  |  | 32–50 | Med |
| Channels total |  |  |  |  | 286–440 |  |

#### Azure term → CIS mapping (this region)

| Chart term | Capability need | CIS equivalent | Source |
|---|---|---|---|
| Teams icon / Azure Bot Service | Chat and approval cards inside Teams | AgentForge Teams Bot integration; Notification Center TEAMS channel with action-button callbacks; Digital Bridge Teams app as precedent | [C68][C67][K20][C46][C69] |
| App Service (web portal) | Customer-facing web app | New P1 app on the EC domain. Sign-in via login-portal / GSSO; chat via WbChat + ext-common-component; tokenised public pages via exempt-login | [C68][C70][C55][C71][C73] |
| Communication Services / Notification Hubs | Email and push | Notification Center (MAIL, WEBAPP, MOBILE, TEAMS) and mail-service. MOBILE targets the TD SYNNEX Raptor app, so native push for MyCTO is a **gap** (deferred) | [C67][K20][C72] |
| Live meeting agent | Real-time meeting participant | Deferred. Precedent only: Teams media-bot prototype | [C75] |
| Ops / Specialist Console | Internal exception work queue with context | AMIS pages, queue columns, Human Task inbox (MyCIS, Entra SSO) | [C48][C49][C13][C46] |

#### New APIs / MCPs introduced in this region

| ID | Name | Purpose | Inputs → outputs | Caller | Auth | Built in |
|---|---|---|---|---|---|---|
| N-11 | `mycto-channel-bff` (Aggregate Service, External access scope, behind login-portal) `New` | One backend for the Teams bot, web portal and email links. Every customer action reaches the router or orchestrator only through it. | `POST /chat` {text, attachmentRef?} → {replyRef}; `GET /cases`, `GET /cases/{id}/status`; `GET /gates/{id}/offer` → {items, tax, terms, total, offerHash}; `POST /gates/{id}/decision` {decision, offerHash, stepUpProof} → {state}; `POST /uploads` {purpose: transcript \| starter_details, fileId} → {accepted, consentId}; `POST /consents` {purpose, scope, termsVersion} | Teams bot, web portal, email landing pages | Session from login-portal (owner / member binding, D-23) or exempt-login token for read-only offer views; tenantRef from session, never the body; per-channel client keys | Channels |

#### Microsoft Teams app `Extend` · L · 68–104h · Med–Low

- **What it does:** Chat and approvals inside Teams for the operator (Sam) and the owner. Carries "messages" to the MyCTO agent and returns approval requests.
- **Azure → CIS:** Teams app / Bot Service → MyCTO Teams bot on the AgentForge Teams Bot integration, with approval cards sent through Notification Center (D-31).
- **Existing coverage:** AgentForge offers four integration routes, including a Teams Bot [C68]. Notification Center supports a TEAMS channel [C67], and action-button callbacks are stored via `PUT /api/channelType/{channelType}/actionalButton` [K20]. Digital Bridge already ships a TD SYNNEX Teams app and bot (digital-bridge-bot) [C46]. It is installed by uploading a custom app package [C69].
- **Feasibility:** Partial. The bot plumbing exists. Distributing the app into micro-SMB tenants TD SYNNEX doesn't administer has no documented process (P-38). Mapping a Teams user to a MyCTO tenant is new (P-39).
- **Build type:** Extend
- **New APIs/MCPs:** Uses N-11.
- **Work items:**
    - Multi-tenant bot registration, app manifest, SSO to login-portal and binding to N-06 `myctoTenantMember` (16–24h).
    - Message handler: customer tenant ID + user → tenantRef via N-06; text and attachments forwarded to the router through N-11 (16–24h).
    - Adaptive cards for approvals, bound to gate ID + offerHash; decision posted through N-11 and recorded with the Notification Center button callback (12–20h).
    - Distribution: Teams store submission or an admin-install guide for the owner's tenant (16–24h).
    - Tests: two synthetic tenants, card tampering, stale cards (8–12h).
- **Isolation design:** The bot has no business tools. It forwards to N-11 with the caller's tenant binding. A card is valid only for its gate, offer hash and approver role. A user in an unbound tenant gets onboarding only.
- **Observability:** Message received / reply sent with caseId and traceId; card shown, clicked and decided; bot errors per tenant; Notification Center trace IDs.
- **Effort:** L · 68–104h · Med–Low. Assumes AgentForge's Teams Bot integration can be reused for a separate MyCTO bot identity, and the store review is calendar time.
- **Dependencies:** Governance (identity binding D-23, consent N-09); AI Core (router); External (customer tenant admin, P-38).
- **Problems:** P-38, P-39.

#### Web portal `New` · L · 96–148h · Med–Low

- **What it does:** Sign-up and consent, chat, the approval page ("exact items, tax, terms" → Approve / Decline), status, reports, the secure form for new starters, and consented async transcript upload.
- **Azure → CIS:** App Service web app → new P1 external app on the EC domain, with login-portal sign-in, WbChat and ext-common-component for chat, and exempt-login tokens for emailed pages (D-32).
- **Existing coverage:** WbChat builds web chat into P1 apps, and ext-common-component exposes AgentForge threads on the external EC domain [C68][C70]. login-portal / GSSO for sign-in [C55][C54]. LEAP agentic renewals is a working precedent of a customer-facing AI app on P1: it emails a link to a public offer page (`/external/choose/*`, exempt login), and the recipient selects, declines or requests changes [C71][C72][C73]. file-service stores uploads [K11].
- **Feasibility:** Yes. All parts exist. The app is new, and LEAP was built as a non-P1 exception, so the standard for a new external customer app needs architecture approval (P-42).
- **Build type:** New
- **New APIs/MCPs:** N-11 `mycto-channel-bff`.
- **Work items:**
    - Portal shell on the EC domain, login-portal sign-in, tenant binding, sign-up with consent capture into N-09 (16–24h).
    - Chat: WbChat through N-11 to the router, not straight to AgentForge threads, so tenantRef stays server-side (12–20h).
    - Recommendation and approval pages: items, tax, terms, total, offer hash; Approve / Decline / Adjust; Sam's sign-off list (20–32h).
    - Status and reports: case status, Q2C stages, verified results and savings (from N-05 slices) (16–24h).
    - Transcript upload: N-09 consent check, then file-service, then async memory ingest (R2) (12–16h).
    - Secure starter-details form: tokenised link, field validation, personal-data handling (8–12h).
    - Accessibility, error states, end-to-end tests (12–20h).
- **Isolation design:** The browser never sees another tenant's IDs. All reads go through N-11, which uses N-05 customer slices. Exempt-login tokens open one gate's read-only view. Approving needs a signed-in owner or a verification code (D-33).
- **Observability:** Page and API errors; approval funnel (sent → opened → decided); upload accepted / rejected by consent; caseId on every request; decisions written to N-10.
- **Effort:** L · 96–148h · Med–Low. Assumes one language, desktop and mobile web, and no payment form (payment capture is in R6).
- **Dependencies:** Governance (N-09, identity, N-10); Context Engine (N-05, memory ingest); External (tax and payment display, R6).
- **Problems:** P-42, P-24, P-31.

#### Email / mobile push `Extend` · M · 36–56h · Med

- **What it does:** Owner approval requests ("1 decision: equip 3 new hires · reason · total [Approve] [Decline]"), status, invoice and report notices.
- **Azure → CIS:** Communication Services / Notification Hubs → Notification Center (MAIL, TEAMS, WEBAPP) and mail-service. Mobile push → Teams mobile notifications for MVP (D-34).
- **Existing coverage:** Notification Center sends to WebApp, Email, Mobile and Teams after a topic request, with delivery tracing and a retention period per topic [C67]. Its API takes `topicId`, `channelTypes` and `recipients` / `custNos`, and returns a MAIL trace [K20]. Exempt-login URL generation and token parsing are on the gateway [C72][C73]. An exempt proxy login with a verification-code email exists [C74]. LEAP redirects all email to a capture inbox in test [C71]. The MOBILE channel targets the TD SYNNEX Raptor app [C67].
- **Feasibility:** Partial. Email and Teams: yes. Native push to a micro-SMB phone: no MyCTO app (P-41).
- **Build type:** Extend
- **New APIs/MCPs:** None. Uses N-11 landing pages.
- **Work items:**
    - Notification topic for MyCTO (MAIL, TEAMS, WEBAPP), sender domain and retention (2–4h).
    - Templates: approval request, sign-off request, status, invoice check, verify-and-report (12–16h).
    - One-time approval link: exempt-login token bound to gate ID + offerHash, single use, short expiry; step-up by login or emailed code (12–20h).
    - Delivery trace into N-10; reminder and escalation when a gate request isn't opened in time (6–10h).
    - Email override / capture inbox in DEV and UAT (LEAP pattern) (4–6h).
- **Isolation design:** Emails carry no prices or personal data beyond the summary line. Details open on the portal. Tokens hold only the gate ID, never the tenantRef in clear.
- **Observability:** Notification IDs, MAIL trace (sent, opened, clicked) [K20]; link use and expiry; time from request to decision per gate.
- **Effort:** M · 36–56h · Med.
- **Dependencies:** Governance (gate roster D-26, step-up identity); AI Core (N-01 gates).
- **Problems:** P-40, P-41.

#### Live meeting agent (Future) `Gap (deferred)` · XS · 2–4h · High

- **What it does:** An agent that joins the owner's meetings live. The chart marks it "(Future)".
- **Azure → CIS:** Out of MVP (D-35). The consented async transcript upload in the portal covers Maria's "hiring intent" capture.
- **Existing coverage:** A personal-space prototype documents Teams media bots, Entra app registration and real-time translation [C75] (precedent only). No CIS service found.
- **Feasibility:** No for MVP.
- **Build type:** Gap (deferred)
- **New APIs/MCPs:** None
- **Work items:**
    - Record the boundary: a future meeting agent produces the same transcript upload (purpose `transcript_ingest`, consent ref) as the portal (2–4h).
- **Isolation design:** When built, it needs its own identity and the same N-09 meeting consent before any audio is processed.
- **Observability:** None for MVP.
- **Effort:** XS · 2–4h · High.
- **Dependencies:** Governance (consent).
- **Problems:** None for MVP.

#### Ops / Specialist Console `Extend` · M · 52–78h · Med

- **What it does:** Internal web app for TD SYNNEX Ops and specialists: exception queue with full context, manual fulfilment, gate decisions for credit / margin / refund, on-site dispatch.
- **Azure → CIS:** Internal web app → AMIS pages and Human Task queues on MyCIS (D-36).
- **Existing coverage:** AMIS page creation [C48] and configurable queue columns [C49]; Human Task inbox [C13]; the Digital Bridge Connector Console is an AMIS precedent [C46]. MyCIS staff sign in through GSSO → Entra AD [C54].
- **Feasibility:** Yes
- **Build type:** Extend
- **New APIs/MCPs:** None. Reads an `ops` slice from N-05 and the N-10 timeline.
- **Work items:**
    - Exception and manual-fulfilment queue page: filters, SLA, claim (12–16h).
    - Case view: N-05 ops slice, N-10 timeline and replay, Q2C references (16–24h).
    - Actions through the orchestrator: complete manual fulfilment (R3), resolve exception, decide credit / margin / refund gates (R5 roster) (12–20h).
    - On-site dispatch request form to TD SYNNEX Services (R6 contract) (8–12h).
    - SPY roles per action; every view and action written to N-10 (4–6h).
- **Isolation design:** Staff see one case at a time through `tenantGuard`. Bulk export is off. Actions go through the orchestrator, never straight to stores.
- **Observability:** Queue age, claim time, SLA breaches, actions per operator, audited views.
- **Effort:** M · 52–78h · Med.
- **Dependencies:** AI Core (Exception agent, N-01); Integration (fallback D-21); Governance (N-10, roster); External (dispatch).
- **Problems:** P-29, P-46.

#### Security: what must be built (Channels)

| Requirement | CIS mechanism | Build item | Hours |
|---|---|---|---|
| Per-tenant isolation at the edge | login-portal session; N-11 resolves tenantRef server-side | Teams tenant / user → tenantRef mapping tests; cross-tenant card and link replay tests | 4–8 |
| Token-bound links | Exempt-login tokens [C72][C73]; verification-code proxy login [C74] | Single use, expiry, bound to gate + offerHash; step-up for Approve; replay and forwarding tests | 4–6 |
| Web protections | CSRF and SPY filter on `/public/api` and pages [C53] | Input validation, CSRF, rate limiting on public endpoints | 4–6 |
| Uploads | file-service [K11] | Type and size limits, malware scan before ingest, consent check first | 4–6 |
| Phishing resistance | Notification Center sender settings [C67] | Fixed sender domain, no credential prompts in email, owner education text | 4–6 |
|  |  | Subtotal | 20–32 |

#### Traceability / observability (Channels)

| Concern | Design | Where it lands in CIS |
|---|---|---|
| Correlation | N-11 adds caseId and traceId to every channel request; Teams activity ID and notification ID stored against the case. | log-service `/api/traces/{traceId}` [C19]; N-10 |
| Delivery and engagement | Sent, opened, clicked per notification; card clicks; link use and expiry. | Notification Center trace [K20][C67] |
| Audit / replay | Each decision records channel, user, step-up method, offerHash shown and offerHash decided. | N-10 |
| Metrics | Request → decision time per gate; abandonment; portal and bot error rates; upload rejections; queue age in the console. | Grafana / VictoriaMetrics [C20] |
| Alerts | Bot unavailable; mail bounces over threshold; approval link failures; console SLA breaches. | Alert Center [C60] |

Build items: channel events and correlation 6–10h; dashboards and alerts 6–8h (12–18h). With security: 32–50h.

#### Citations (Channels)

- [C67] [41 Notification Center](https://confluence.synnex.com/pages/viewpage.action?pageId=670732827): WebApp, Email, Mobile (Raptor), Teams; topic request; SDK; retention per topic
- [C68] [006 AgentForge Integrate with P1 Service/App](https://confluence.synnex.com/pages/viewpage.action?pageId=807554103): SDK, internal / external common component, WbChat UI component, Teams Bot
- [C69] [Digital Bridge Teams AdOn](https://confluence.synnex.com/pages/viewpage.action?pageId=592535679): install by uploading a custom app package
- [C70] [NDP-8271: Production Deployment Statement](https://confluence.synnex.com/pages/viewpage.action?pageId=807551687) (search excerpt): ext-common-component agent thread endpoints
- [C71] [NDP-7016 Production Deployment Statement](https://confluence.synnex.com/pages/viewpage.action?pageId=756376149): LEAP agentic renewals; emailed offer, public `/external/choose/*` page via exempt login, email override, agents on Hold, no payment processing (precedent)
- [C72] [agenticrenewals-apis](https://confluence.synnex.com/pages/viewpage.action?pageId=761889014): send-mail API, exempt-login URL generation and token parsing
- [C73] [for-exempt-login](https://confluence.synnex.com/pages/viewpage.action?pageId=626141112) (search excerpt): exemption login URL
- [C74] [NDP-7508: Production Deployment Statement](https://confluence.synnex.com/pages/viewpage.action?pageId=785810675) (search excerpt): exempt proxy login with verification-code mail
- [C75] [Voice Bots](https://confluence.synnex.com/pages/viewpage.action?pageId=756416328) (personal space, search excerpt): Teams media bot prototype (precedent only)
- [K20] CIS API KB · notification-center · `POST /api/notification` (topicId, channelTypes, recipients / custNos), `PUT /api/channelType/{channelType}/actionalButton` (Teams action-button callbacks), `POST /api/channelType/MAIL/notificationTrace`
- [K21] Atlassian search "AppSource" / "Teams admin center": no TD SYNNEX process for publishing a Teams app to customer tenants. Not found in Atlassian/KB.

### 5 · Governance

*8 components · 328–498h · run 4 · 2026-12-01*

Scope taken from page 1 of the chart: the 8 tiles inside the "Platform Controls & Governance - applies to every layer" container (Entra ID "identity & SSO", Consent & least privilege "explicit, scoped access", Tenant isolation "per-customer data & creds", Azure Key Vault "secrets, scoped credentials", Policy & approvals "owner approves every spend; auto-approve = Future", Audit log "every agent action & decision", Azure Monitor / App Insights "observability & incidents", AI guardrails "verified facts vs assumptions; no unrestricted admin"). The container has no connectors; it applies to every layer. The "Mandatory human gates" box next to it is assessed under Policy & approvals, because it is the gate roster that tile enforces. The Orchestrator's "writes audit log" note (AI Core) is the audit log's main caller. This run also brings together the security items from regions 1–3 (security register).

**Main finding:** CIS already has the platform controls: CIS Vault for secrets, login-portal / GSSO for identity, AI Gateway guardrails with per-client modes, log-service traces and change capture, and Alert Center. Two things don't exist and must be built: a **consent registry** (none found in Atlassian or the KB) and an **append-only decision audit** that ties the existing logs to each case. The hard questions are business ones: how a micro-SMB owner gets an identity (P-30), consent purposes and lawful basis (P-31), audit retention versus erasure (P-32), and the gate thresholds and approvers (P-33).

| Component | CIS equivalent | Build | Feasible | Size | Hours | Conf. |
|---|---|---|---|---|---|---|
| Entra ID: identity & SSO | login-portal OAuth2 / OIDC + GSSO (external users), Entra AD via GSSO (staff), AI Gateway / MCP client IDs + service keys (agents) | `Extend` | Partial | M | 34–54 | Med–Low |
| Consent & least privilege | New consent registry N-09 (CRUD Service) + GDAP state + least-privilege access matrix | `New` | Yes | M | 48–72 | Med |
| Tenant isolation | Shared `tenantGuard` contract across N-01, N-05–N-10 + end-to-end cross-tenant suite | `Extend` | Yes | M | 28–42 | Med |
| Azure Key Vault | CIS Vault (vault-service + Vault SDK) | `Reuse` | Yes | S | 12–20 | Med–High |
| Policy & approvals + Mandatory human gates | Dev Studio Decision Rules (SPY approver lookup) + Human Task + N-01 gates | `Extend` | Partial | M | 40–60 | Med |
| Audit log | New append-only audit service N-10 (MongoDB component) linking log-service, Agent Builder and AI Gateway records | `New` | Yes | M | 56–80 | Med–Low |
| Azure Monitor / App Insights | log-service traces + Grafana / VictoriaMetrics + Alert Center + Ops Center | `Extend` | Yes | M | 26–42 | Med |
| AI guardrails | AI Gateway Guardrails (Prompt Shield, Text Analyze, custom rules) + new claims validator in the orchestrator | `Extend` | Partial | M | 40–62 | Med |
| Region-wide: security consolidation and observability |  |  |  |  | 44–66 | Med |
| Governance total |  |  |  |  | 328–498 |  |

#### Azure term → CIS mapping (this region)

| Chart term | Capability need | CIS equivalent | Source |
|---|---|---|---|
| Entra ID (Entra ID Protection icon) | Sign-in and SSO for owners, staff and services | login-portal OAuth2 / OIDC gateway with refresh-token rotation and revocation; GSSO (PingOne) for external accounts; internal users sent to Entra AD by GSSO; services and agents use Dev Studio inbound API keys and AI Gateway / MCP client IDs | [C53][C54][C55][C9] |
| Entra Identity Roles & Administrators (Consent & least privilege) | Explicit consent records and scoped access | Roles: SPY roles, Agent Builder Skills, AI Gateway Admin / Client Owner / Agent Owner roles. Consent records: **gap** (N-09). M365 tenant consent: GDAP (Stellr) | [C53][C8][C62][C44][K17] |
| Tenant Properties (Tenant isolation) | Keep each customer's data and credentials apart | No native per-customer isolation (P-14). Built in the application layer: tenantRef from token, parameterHandler, Assembler filter, adapter account resolution | [C9][C27][C28][C31] |
| Azure Key Vault | Secrets and scoped credentials | CIS Vault: vault-service, owner-isolated vault details, Vault SDK (Java / Python), expiry reminder mail | [C56][C57][K18] |
| Policy (Azure Policy icon) | Approval rules and gate routing | Dev Studio Decision Rule component with SPY title lookup; Human Task; N-01 gate tokens | [C34][C58][C13] |
| Audit log | Record of every agent action and decision | Parts exist: log-service traces, Data_Change capture, Agent Builder Activity Logs, AI Gateway logs. Per-case decision audit: **gap** (N-10) | [C19][C59][K16][C8][C9] |
| Azure Monitor / App Insights | Metrics, traces, alerts, incidents | log-service traces; Grafana / VictoriaMetrics; Alert Center (SDK, REST, mail collector); Ops Center; Dev Studio alert mail | [C19][C20][C60][C61][C66][C18] |
| Content Safety (AI guardrails) | Prompt-injection and harm filtering; grounded answers | AI Gateway Guardrails (Azure Content Safety Prompt Shield and Text Analyze behind the gateway; DISABLED / AUDIT / ENFORCE per bot, client or model) and custom rules. Groundedness check: **gap** | [C62][C63][C10][K19] |

#### New APIs / MCPs introduced in this region

| ID | Name | Purpose | Inputs → outputs | Caller | Auth | Built in |
|---|---|---|---|---|---|---|
| N-09 | `mycto-consent-registry` (CRUD Service, BACK-END) `New` | One record per consent: who agreed to what, for which purpose and scope, until when; plus a deny-by-default check. | Generated CRUD [C30] on `myctoConsent` {consentId, tenantRef, subjectRef, purpose: tenant_access \| transcript_ingest \| proactive_monitoring \| contact, scope[], termsVersion, grantedBy, grantedAt, expiresAt, revokedAt, evidenceRef, sourceSystem}; check endpoint (Aggregate, Internal) `mycto_consent_check` {caseId, purpose, scope} → {allowed, consentId, expiresAt} | Orchestrator (write: grant from Channels, revoke, GDAP mirror from N-07); Orchestrator, Assembler N-05 and memory ingest (check) | Separate write and check service keys; tenantRef from the case, never the body; not registered in MCP Gateway | Governance |
| N-10 | `mycto-audit` (append-only audit service) `New` | One tamper-evident timeline per case that links to the existing platform logs. | `POST /audit/events` {eventId, caseId, traceId, tenantRef, actorType: agent \| human \| service, actorId, action, inputsHash, outputsHash, payloadRef?, model, promptVersion, ruleKey, ruleVersion, gateId?, links{agentRequestId, aiGatewayRequestId, downstreamIds[]}} → {seq, hash, prevHash}; `GET /audit/cases/{caseId}/timeline`; `GET /audit/events/{eventId}`; `POST /audit/verify` {caseId} → {intact, brokenAt?} | Write: Orchestrator, N-05, N-07, N-08, N-09 (one key each). Read: Ops Console reviewers and auditors (SPY role) | Write-only service keys per caller; read through SPY role `mycto.audit.read`; no update or delete endpoint | Governance |
| N-06 ext | `mycto-tenant-profile` · `/api/myctoTenantMember` `Extend` | Bind a signed-in person to a tenant and a role. | {tenantRef, loginId (login-portal / GSSO subject), role: owner \| approver \| member, status, verifiedAt} | Orchestrator (write at onboarding); login-portal claims mapping (read) | As N-06 | Governance (on N-06 from Context Engine) |

#### Entra ID: identity & SSO `Extend` · M · 34–54h · Med–Low

- **What it does:** Sign-in and single sign-on for everyone and everything that touches MyCTO: owners, staff, services and agents.
- **Azure → CIS:** Entra ID → three identity planes (D-23). **Owners**: login-portal OAuth2 / OIDC accounts federated to GSSO. **Staff**: GSSO, which sends internal users to Entra AD, with SPY roles for approvers and operators. **Agents and services**: one AI Gateway client and one MCP client per agent (D-06), plus Dev Studio inbound API keys per service.
- **Existing coverage:** CIS security model: stateless `/api` services on OAuth JWT; `/public/api` and pages on OAuth SSO plus the SPY filter [C53]. GSSO manages user accounts and passwords for ECX, Digital Bridge, Connector Bridge and other apps. Internal users go to Entra AD, and compliant devices skip MFA [C54]. login-portal has stateful refresh-token rotation, reuse detection and RFC 7009 revocation. An MCP OAuth2 flow for external users is in coding [C55]. GSSO publishes audit events (password, MFA and access events) [C64][C55].
- **Feasibility:** Partial. GSSO test scenarios cover reseller login accounts and EC user accounts tied to one or many customer accounts [C54]. No end-customer (micro-SMB owner) account type was found (P-30, linked to P-03 and P-21).
- **Build type:** Extend
- **New APIs/MCPs:** N-06 ext `myctoTenantMember` (owner / approver / member binding).
- **Work items:**
    - Owner identity: login-portal client registration for MyCTO, GSSO account creation path, binding of login subject to tenantRef in N-06, tenantRef claim on tokens (14–22h).
    - Staff roles in SPY: `mycto.approver.*`, `mycto.ops`, `mycto.audit.read`, `mycto.admin` (6–10h).
    - Agent and service identity register: 11 agent client pairs, service keys for N-01 and N-05 to N-10, owner and rotation date for each, all stored in CIS Vault (8–12h).
    - Token lifecycle: revoke refresh tokens on offboarding, role change or consent revocation (6–10h).
- **Isolation design:** Every token carries one tenantRef, and a person in two tenants gets two bindings, never a merged scope. Agents never use a human token. Services never share keys. TestAs sessions are blocked from MyCTO log views (P-37).
- **Observability:** Sign-in, refresh-reuse and revocation events (login-portal, GSSO audit events) linked to tenantRef; binding changes written to N-10.
- **Effort:** M · 34–54h · Med–Low. Assumes GSSO can create external accounts for non-reseller users. If it can't, a separate identity path is needed and this grows to L.
- **Dependencies:** Channels (Teams SSO and web portal login map to the same binding); Context Engine (N-06); AI Core (D-06 client IDs, P-04).
- **Problems:** P-30, P-04, P-37.

#### Consent & least privilege `New` · M · 48–72h · Med

- **What it does:** Explicit, scoped access: nothing is read or changed without a recorded consent, and every identity has only the access its job needs. Chart page 3: "Meeting consent verified first; else nothing ingested".
- **Azure → CIS:** Entra roles and admin consent → N-09 consent registry (D-24), GDAP for the M365 tenant, SPY roles and Skills allow-lists for access.
- **Existing coverage:** No consent registry in CIS: the KB has no consent API [K17], and Atlassian only has EMEA marketing permissions in SAP CRM, which don't apply here. Tenant consent: GDAP create, list and terminate via Stellr [C44]. Access controls: SPY roles [C53], Skills bind tool subsets [C8], AI Gateway Admin / Client Owner / Agent Owner roles with per-agent data scoping [C62].
- **Feasibility:** Yes. The CRUD and Aggregate patterns are standard. Consent purposes and terms need legal input (P-31).
- **Build type:** New
- **New APIs/MCPs:** N-09 `mycto-consent-registry`.
- **Work items:**
    - N-09 data model and CRUD Service, BACK-END API type (12–18h).
    - Deny-by-default check used by the orchestrator before each step, by N-05 before building a slice, and by memory ingest before a transcript is stored (12–18h).
    - Revocation flow: stop ingestion, terminate GDAP via N-07, start the R2 erase-by-tenantRef job, write to N-10 (10–14h).
    - Mirror GDAP status from N-07 into N-09. Stellr stays the source of truth (4–6h).
    - Least-privilege access matrix (agent → tools, slices, keys; service → keys) generated from configuration. One CI check replaces the separate R1–R3 checks (10–16h).
- **Isolation design:** Only the orchestrator writes consents. Channels capture the owner's action and send it through the orchestrator. A consent belongs to one tenantRef. The check returns only allowed / denied, never other tenants' records.
- **Observability:** Every grant, revoke, expiry and denied check goes to N-10. Metrics: denials per purpose, GDAP expiries due, consents near expiry.
- **Effort:** M · 48–72h · Med. Assumes 4 purposes and that the consent UI is counted in R4.
- **Dependencies:** Channels ("1 · sign up, consent", transcript upload, revoke UI); Integration (N-07 GDAP); Context Engine (N-05, memory, erasure job).
- **Problems:** P-31, P-16, P-24.

#### Tenant isolation `Extend` · M · 28–42h · Med

- **What it does:** Per-customer data and credentials: no customer's data, context or credentials reach another customer.
- **Azure → CIS:** Tenant Properties → application-layer `tenantGuard`. CIS isolates by company and region, not by customer (P-14).
- **Existing coverage:** MCP parameterHandler injects custNo from the token [C9]. The AI Gateway customer-data-access rule is precedent [C31]. AI Gateway log queries are owner-isolated, and cross-tenant queries returned empty in 12 test scenarios [C62]. Regions 1–3 each built their own filter (parameterHandler, Assembler filter, adapter account resolution).
- **Feasibility:** Yes
- **Build type:** Extend
- **New APIs/MCPs:** None. One shared contract.
- **Work items:**
    - `tenantGuard` contract: tenantRef taken only from the token or case, checked against every resource. One shared aggregate-script include and one Java filter used by N-01 and N-05 to N-10 (12–16h).
    - End-to-end cross-tenant suite: two synthetic tenants through every journey, API, log view and Ops Console screen (12–20h). Per-API negative tests stay in their regions.
    - Isolation evidence pack for the security review (4–6h).
- **Isolation design:** Per-customer credentials: none for MVP. Stellr calls run under the reseller token with a customerNo parameter, and no customer secrets are held (D-19). If a per-customer secret is ever needed, it gets its own vault detail keyed by tenantRef.
- **Observability:** Every guard denial is logged with caller and tenantRef. Any denial in PROD raises an alert (R2) and a security incident (Monitor).
- **Effort:** M · 28–42h · Med. Assumes per-API negative tests are already counted in R1–R3.
- **Dependencies:** All regions; Channels (Ops Console views must apply the guard).
- **Problems:** P-14, P-20.

#### Azure Key Vault `Reuse` · S · 12–20h · Med–High

- **What it does:** Stores secrets and scoped credentials.
- **Azure → CIS:** Azure Key Vault → CIS Vault (D-25).
- **Existing coverage:** CIS Vault is based on Azure Key Vault and hosted on-premises in Kubernetes. It has an admin tool, a key management tool, P1 Vault Services APIs over HashiCorp Vault, and a Vault SDK that encrypts transfer. Vaults are requested from apiservice; each vault detail has owners and an expiry date, and reminder mail goes out before expiry. Code reads secrets through a Dev Studio inbound API and the Java or Python SDK. "test-as" login is not allowed [C56][C57]. The AI Gateway reads Vault metadata for its credential-expiry dashboard [C62], and outbound-ai-proxy takes provider credentials from Vault [C31]. Not documented in the KB [K18].
- **Feasibility:** Yes
- **Build type:** Reuse
- **New APIs/MCPs:** None
- **Work items:**
    - Request a `mycto` vault per environment, with two named owners and the SPY role `p1.amis.vault_management` (2–3h).
    - Secret inventory and key names `mycto_<service>_<credential>`: Stellr read and write clients, Partner API client, Graph client token, AI Gateway and MCP client secrets, service keys (2–4h).
    - Vault SDK in the Java services. A pattern is still needed for Aggregate scripts (N-05, N-07, N-08) (4–8h, P-36).
    - Rotation runbook, expiry mail to the pod list, one rotation drill in UAT (4–5h).
- **Isolation design:** One vault detail per identity, so no shared credential. Vault details are visible only to their owners [C57]. No secret values in p1helper ConfigMaps or Dev Studio scripts.
- **Observability:** Vault request IDs logged for every read [C56]; expiry reminders; rotations recorded in N-10.
- **Effort:** S · 12–20h · Med–High.
- **Dependencies:** Integration (N-07, N-08 credentials); AI Core (client secrets).
- **Problems:** P-36.

#### Policy & approvals + Mandatory human gates `Extend` · M · 40–60h · Med

- **What it does:** "Owner approves every spend; auto-approve = Future". Routes each exception to the right human (chart "Mandatory human gates" box).
- **Azure → CIS:** Azure Policy icon → Dev Studio Decision Rules for routing and thresholds; Human Task for the human step; N-01 gate tokens bound to the offer hash (D-26).
- **Existing coverage:** Decision Rule is a Dev Studio component type [C34]. Rules hold decision tables with cumulative tiers and resolve approvers from SPY by title, as in the budget-approver example [C58]. Human Task [C13], governance [C14]. N-01 gates and tokens (R1).
- **Feasibility:** Partial. The mechanism exists. The thresholds and approver roster don't (P-33).
- **Build type:** Extend
- **New APIs/MCPs:** None. Decision rules `mycto.gate.rule.route`, `mycto.margin.rule.threshold`, `mycto.refund.rule.threshold`.

<br>• Gate catalogue: the 7 chart gates, with trigger, approver role, SLA and timeout behaviour (8–12h). <br>• Three decision rules with SPY approver lookup (16–24h). <br>• Each gate record stores ruleKey and rule version, so a replay shows which policy applied (4–6h). <br>• Policy change control: rule changes go through Dev Studio deployment approval by two named approvers [C23] (4–6h). <br>• Boundary tests for every threshold (8–12h).

| Gate (chart) | Approver | CIS mechanism | Status |
|---|---|---|---|
| Owner approves every spend | Tenant owner (N-06 member role) | N-01 gate token + offerHash; Channels approval | Defined (R1) |
| Credit / account outside policy | Credit team | Eligibility & Credit rule → Human Task | Policy open (P-13, P-33) |
| Margin / price exception | Sales manager | `mycto.margin.rule.threshold` → Human Task | Threshold open (P-33) |
| Order API failure / shipment mismatch | Manual fulfilment queue | R3 fallback (D-21) | Queue owner open (P-29) |
| Refund / credit memo over threshold | Signing authority | `mycto.refund.rule.threshold` → Human Task | Threshold and roster open (P-33) |
| On-site work | TD SYNNEX Services partners | Exception agent → Human Task | Partner open (chart "Jake: OPEN") |
| Security incident | TD SYNNEX Services 24x7 | Alert Center → incident hand-off (Monitor) | Runbook not found (P-34) |

- **Work items:**
- **Isolation design:** Approvers see only the case slice for their gate. A gate token binds one case, one offer hash and one approver role. Auto-approve has no code path in the MVP. The only non-human money step is exact-match remittance posting (D-09), which needs sponsor sign-off (P-08).
- **Observability:** Every gate opened, decided or timed out goes to N-10 with ruleKey and version. Metrics: gate wait time per type, timeouts, overrides.
- **Effort:** M · 40–60h · Med. Assumes the business gives the thresholds and roster. The approval screens are R4.
- **Dependencies:** AI Core (N-01, Exception agent); Channels (approval UI); Venture team and Finance (thresholds).
- **Problems:** P-08, P-33, P-34, P-29.

#### Audit log `New` · M · 56–80h · Med–Low

- **What it does:** Records every agent action and decision, so a human can replay why something happened.
- **Azure → CIS:** Audit log → N-10 `mycto-audit` (D-27). Existing platform logs are linked by ID, not copied.
- **Existing coverage:** log-service traces assemble workflow, HTTP and event spans [C19]. Data Capture records before and after snapshots of entity changes into `LOG.data_capture_change_log` [C59][K16]. CRUD Service writes an audit log automatically [C30]. Agent Builder Activity Logs hold the Request ID, tool, input and output [C8]. AI Gateway logs hold prompts and guardrail results [C9][C62]. None of these gives one ordered, tamper-evident timeline per case.
- **Feasibility:** Yes
- **Build type:** New
- **New APIs/MCPs:** N-10 `mycto-audit`.
- **Work items:**
    - Schema and storage: a Dev Studio MongoDB component [C34], write-once collection, TTL by retention class (10–14h).
    - Ingest endpoint with a hash chain per case, idempotent on eventId (14–20h).
    - Shared emitter contract for the R1–R3 emitters. Their wiring is counted in those regions (6–8h).
    - Timeline and replay query that links traceId, Agent Builder Request ID, AI Gateway request and Data_Change rows (12–16h).
    - Retention and redaction job: payload snapshots redacted at end of retention, hashes kept (8–12h).
    - Nightly integrity check of every open case's chain (6–10h).
- **Isolation design:** One write-only key per caller; no update or delete. Reads only through the SPY role, and every read is itself audited. Events carry tenantRef, and the timeline query applies `tenantGuard`. Slice snapshots (R2) hold personal data and follow the consent and retention class.
- **Observability:** Ingest rate, lag, rejected events, chain-check failures (alert), redaction backlog.
- **Effort:** M · 56–80h · Med–Low. Assumes MongoDB is acceptable for an append-only store. The replay screen is R4.
- **Dependencies:** All regions (emitters); Channels (Ops Console replay view); Legal (retention, P-32).
- **Problems:** P-32, P-12, P-16.

#### Azure Monitor / App Insights `Extend` · M · 26–42h · Med

- **What it does:** Observability and incident handling across the whole system.
- **Azure → CIS:** Azure Monitor / App Insights → log-service traces, Grafana / VictoriaMetrics, Alert Center, Ops Center.
- **Existing coverage:** Trace assembly [C19]. Grafana on VictoriaMetrics, used after Alert Center triage [C20]. Alert Center takes alerts by SDK, REST or mail collector [C60]; its MCP server queries alerts and call chains [C66]. Ops Center is the global operations tool with alert messages [C61]. Dev Studio workflow, schedule and event alert mail [C18]. Each region's dashboards and alerts are already counted in that region.
- **Feasibility:** Yes
- **Build type:** Extend
- **New APIs/MCPs:** None
- **Work items:**
    - SLOs per journey and one MyCTO overview dashboard on top of the region dashboards (8–12h).
    - Alert Center integration: severity, de-duplication and routing for all MyCTO alerts (6–10h).
    - Incident runbooks for 7 failure classes (LLM outage, adapter outage, stuck cases, cross-tenant denial, guardrail spike, token reuse, secret expiry) and an on-call rota (8–12h).
    - Security-incident hand-off to TD SYNNEX Services 24x7 (4–8h, P-34).
- **Isolation design:** Dashboards show aggregates. Drill-down to tenant data goes through the Ops Console with `tenantGuard`. Prompts stay in AI Gateway logs behind AAD enforcement (P-37).
- **Observability:** This is the observability layer itself. Incident timeline entries go to N-10 when an incident touches a case.
- **Effort:** M · 26–42h · Med.
- **Dependencies:** All regions; TD SYNNEX Services (security incidents).
- **Problems:** P-34.

#### AI guardrails `Extend` · M · 40–62h · Med

- **What it does:** "Verified facts vs assumptions; no unrestricted admin". Blocks unsafe input and stops agents presenting guesses as facts or taking admin powers.
- **Azure → CIS:** Content Safety → AI Gateway Guardrails, plus a deterministic claims validator in the orchestrator (D-28).
- **Existing coverage:** outbound-ai-proxy runs Prompt Shield (injection) and Text Analyze (harm) before the model call. Mode is DISABLED, AUDIT or ENFORCE per bot, client or model. ENFORCE returns HTTP 400 without exposing the policy, and results go to `prompt_shield_result` / `text_analyze_result` [C62]. Custom rules and detection events also exist [C63][C10]. No groundedness or fact-check guardrail was found [K19].
- **Feasibility:** Partial. Input safety exists. "Verified facts vs assumptions" has to be built.
- **Build type:** Extend
- **New APIs/MCPs:** None. Structured output contract `claims[]` {text, kind: fact | assumption, sourceRef}.
- **Work items:**
    - Guardrail modes per client: Prompt Shield ENFORCE on the router and on any agent that reads customer text; AUDIT then ENFORCE for the others before PROD (4–6h).
    - Custom rules: cross-customer references, personal data in outputs, binding price or commitment language, requests for admin scope (8–12h).
    - Claims contract and validator: every fact must cite a source in its slice; prices and quantities must match the N-08 quote; anything unsourced is shown to the owner as an assumption (16–24h).
    - No unrestricted admin: GDAP role allow-list without Global Administrator; no admin tools in any Skill; CI check (4–8h).
    - Red-team set (injection via transcripts, email replies, tenant names) added to the R1 evaluation harness (8–12h).
- **Isolation design:** Guardrail mode is set per agent client, so one agent's tuning can't weaken another. The validator runs in the orchestrator, outside the model's control.
- **Observability:** Guardrail detections per client [C10]; validator rejections per agent; assumption rate per journey; red-team pass rate per template version.
- **Effort:** M · 40–62h · Med.
- **Dependencies:** AI Core (agent output schema, evaluation harness); Integration (N-08 quote for price checks; GDAP roles in N-07).
- **Problems:** P-35, P-37.

#### Security: what must be built (Governance)

The Governance cards above are security controls in their own right, and their hours sit in the component rows. This table adds only programme-level work that no single region owns.

| Requirement | CIS mechanism | Build item | Hours |
|---|---|---|---|
| Threat model across all regions | None specific; NDP deployment statements carry risk tables [C62][C55] | STRIDE plus agent abuse cases (prompt injection, tool misuse, cross-tenant leakage, gate bypass) over the full architecture | 12–16 |
| Independent testing | Not found in Atlassian/KB for MyCTO-type systems | External pen test support and a fix allowance before PROD | 12–20 |
| Access recertification | SPY roles; vault owners; GDAP relationships | Quarterly review of identities, keys, SPY roles and GDAP roles, with removals logged to N-10 | 4–6 |
| Release sign-off | NDP production deployment statements with IT Leader and QC Leader approval [C55] | Security section in each MyCTO deployment statement, checked against the register below | 4–6 |
|  |  | Subtotal | 32–48 |

#### Consolidated security register (regions 1–3 + 5)

| Requirement | Built where | Hours counted in | Status / residual risk |
|---|---|---|---|
| Per-tenant data isolation | R1 parameterHandler; R2 Assembler filter + CRUD restrictions; R3 adapter account resolution; R5 `tenantGuard` + end-to-end suite | R1 8–12 · R2 8–12 · R3 6–10 · R5 28–42 | Designed. No native support (P-14); queryForm exposure (P-20). |
| Least-privilege tools | R1 Skill allow-lists; R2 BACK-END / Internal scope; R3 read-only N-03 + Internal adapters; R5 access matrix + single CI check | R1 6–10 · R2 4–6 · R3 6–10 · R5 (in Consent) | Designed. |
| No agent-to-agent calls | R1 no invoke-agent tool; R2 no store tools; R3 re-routed connectors (D-17) | R1 2–4 · R2 2–4 | Designed. Chart owner to confirm re-routes (P-19, P-25). |
| Scoped context slices | R2 N-05 slice allow-list + approval; R5 consent check in N-05 | R2 2–4 · R5 (in Consent) | Designed. |
| Separate identities | R1 client pair per agent; R2 split keys; R3 split downstream clients; R5 identity register + Vault | R1 6–10 · R2 2–4 · R3 4–6 · R5 (in Identity, Vault) | Blocked on per-agent client IDs (P-04). |
| Human gates on spend / change | R1 gate token + offerHash; R3 server-side re-check; R5 decision rules + roster | R1 6–8 · R3 (in write path) · R5 (in Policy) | Mechanism designed. Thresholds and roster open (P-33). Remittance exception (P-08). |
| Secrets | R5 CIS Vault | R5 12–20 | Ready. Aggregate-script access unclear (P-36). |
| Consent | R3 GDAP lifecycle; R5 N-09 | R3 4–8 · R5 48–72 | New build. Purposes and lawful basis open (P-31). |
| Retention and erasure | R2 erase-by-tenantRef job; R5 audit redaction | R2 6–8 · R5 (in Audit) | Blocked: no Knowledge Service delete (P-16); retention periods open (P-12, P-32). |
| Egress control | R3 MyCTO OAP route prefix | R3 2–4 | Designed. |
| Idempotency / replay safety | R3 idempotencyKey + token replay tests; R5 audit hash chain | R3 2–4 · R5 (in Audit) | Designed. |
| AI input / output safety | R1 AI Gateway guardrails + cross-customer rule; R5 modes, custom rules, claims validator, red team | R1 (in isolation row) · R5 40–62 | Groundedness has to be built (P-35). Log access (P-37). |
| Audit trail | R1–R3 emitters; R5 N-10 | R1 16–24 (obs) · R2 8–12 (obs) · R3 8–10 (obs) · R5 56–80 | New build. Retention vs erasure (P-32). |
| Threat model, pen test, recertification, sign-off | R5 programme items | R5 32–48 | Planned. |

Dedicated security hours per region: R1 28–44, R2 24–38, R3 24–42, R5 32–48 programme items. On top of that, R5's 8 components (284–432h) are controls in their own right. No hours are double counted: rows that say "(in …)" point to hours counted once elsewhere.

#### Traceability / observability (Governance)

| Concern | Design | Where it lands in CIS |
|---|---|---|
| Correlation | caseId and traceId on every governance event (consent check, gate decision, audit write). Identity events carry tenantRef and login subject. | log-service `/api/traces/{traceId}` [C19]; N-10 |
| Governance changes | Consent grant and revoke, decision-rule deploys (ruleKey and version), vault rotations, SPY role changes, guardrail mode changes, audit reads. | N-10; Data_Change [K16]; GSSO audit events [C64] |
| Audit / replay | A reviewer opens a case timeline in N-10. Each event links to the slice snapshot (R2), the Agent Builder Request ID [C8], the AI Gateway request and guardrail result [C62], the gate record with rule version, and downstream IDs (R3). `/audit/verify` proves the chain is intact. | N-10; Ops Console replay view (R4) |
| Metrics | Consent denials per purpose; gate wait and timeout per type; guardrail detections and validator rejections per agent; chain-check status; vault secrets near expiry; recertification overdue. | Grafana / VictoriaMetrics [C20] |
| Alerts | Any audit chain break; any cross-tenant denial in PROD; guardrail ENFORCE spike; refresh-token reuse detected [C55]; secret expiring within 14 days [C56]; gate timeout over SLA. | Alert Center [C60]; Dev Studio alert mail [C18]; Services 24x7 for security incidents (P-34) |

Build items: governance events into N-10 6–8h; governance dashboard and alerts 6–10h (12–18h). With the security programme items: 44–66h.

#### Citations (Governance)

- [C53] [11 Security](https://confluence.synnex.com/pages/viewpage.action?pageId=77240916): CIS service protection (`/api` OAuth JWT; `/public/api` and pages OAuth SSO + SPY filter), CSRF, security context propagation
- [C54] [021 GSSO](https://confluence.synnex.com/pages/viewpage.action?pageId=626151696): P1 login portal switch to GSSO, account management in GSSO, internal users to Entra AD, test scenarios for reseller and EC user accounts
- [C55] [NDP-7993 Production Deployment Statement](https://confluence.synnex.com/pages/viewpage.action?pageId=785811630): login-portal OAuth2 / OIDC, refresh-token rotation and reuse detection, RFC 7009 revocation, MCP OAuth2 external user, GSSO phase 2 and audit event sync
- [C56] [23 CIS Vault](https://confluence.synnex.com/pages/viewpage.action?pageId=459027917): components, vault request process, owners, expiry reminders, inbound API, Java / Python SDK
- [C57] [448092 (vault-service guide)](https://confluence.synnex.com/pages/viewpage.action?pageId=487845825): admin and owner roles; owners see only their own vault details
- [C58] [Decision Rule Generation With Skill](https://confluence.synnex.com/pages/viewpage.action?pageId=750799571): decision tables with cumulative tiers, SPY title approver lookup, Dev Studio Decision Editor
- [C59] [19 Datacapture for Audit Data](https://confluence.synnex.com/pages/viewpage.action?pageId=77244573): snx-base-datacapture, before / after snapshots, log-service Data_Change APIs
- [C60] [Alert center Work items](https://confluence.synnex.com/pages/viewpage.action?pageId=301614645) (search excerpt): Alert Center SDK, REST API, mail collector
- [C61] [12. Ops Center](https://confluence.synnex.com/pages/viewpage.action?pageId=286370305) (search excerpt): global IT operations tool, alert messages
- [C62] [NDP-6759: Production Deployment Statement](https://confluence.synnex.com/pages/viewpage.action?pageId=764787175): AI Gateway guardrail preflight (Prompt Shield, Text Analyze, DISABLED / AUDIT / ENFORCE per bot, client, model), multi-tenant RBAC, AAD enforcement flag (default off), Vault credential-expiry dashboard
- [C63] [NDP-7776: Production Deployment Statement](https://confluence.synnex.com/pages/viewpage.action?pageId=786980941) (search excerpt): AI Gateway Guardrails custom rules, rule catalogue, detection events
- [C64] [gsso-audit-events](https://confluence.synnex.com/pages/viewpage.action?pageId=793535250) (search excerpt): GSSO password, MFA and user-access event types
- [C65] [Subcontractor: Secuinfra](https://confluence.synnex.com/pages/viewpage.action?pageId=745653738) (DACH, search excerpt): 24x7 SOC and incident response subcontractor. Only security-incident service found; not a CIS runbook.
- [C66] [MCP No.10011 alert-center](https://confluence.synnex.com/pages/viewpage.action?pageId=745650911) (search excerpt): Alert Center MCP tools
- [K16] CIS API KB · log-service · `POST /api/changeLog`, `POST /api/changeLogs`, `POST /api/changeLog/queryForm`, `POST /api/dataCaptureLogs/queryFormByAppAndBizRefKey` (`LOG.data_capture_change_log`)
- [K17] CIS API KB search "customer consent record privacy opt-in data processing agreement": no consent API. Not found in Atlassian/KB (Atlassian has EMEA marketing permissions in SAP CRM only, which doesn't apply here).
- [K18] CIS API KB search "vault secret credential encrypt store retrieve": no vault-service docs (only config-service / file-service password fields). Documented in Confluence [C56][C57] only.
- [K19] CIS API KB search "guardrails groundedness hallucination check AI response verification" and Atlassian search "groundedness": no groundedness or fact-check guardrail. Not found in Atlassian/KB.

### 6 · External

*4 components · 138–218h · run 5 · 2026-12-01*

Scope taken from page 1 of the chart: the 4 shapes inside the "External Systems" container (Customer Microsoft 365 tenant "users, licences, Entra, Intune, devices", TD SYNNEX commerce & billing "[direct-commerce rail; end-user accounts, credit, tax]", both tagged OPEN; Vendors & distribution "Dell, Lenovo, Apple, Microsoft: ship & provision [vendor resale rights]"; On-site & partners "TD SYNNEX Services on-site; local partners (e.g. Jake) OPEN; via Ops Console"). Four connectors touch it: from Integration "Graph API (scoped)", "5/7 · order & invoice" and "6 · fulfil & ship", and from the Ops Console "Partner network (on-site dispatch)". Per the brief, this region covers only the **contracts and adapters** to these systems, not the systems themselves. The adapters' plumbing was counted in R3 (N-07, N-08); this run adds what each external party must agree to or provide, and the parts of the contract R3 didn't cover (payment, tax, account creation, vendor rights, dispatch).

**Main finding:** CIS already runs most of the external contracts: Stellr GDAP with role lists, card tokenisation and billing (credit-cc, FirstData), sales-order tax, customer-master creation, and shipment tracking. Three things block MVP more than code does: who the micro-SMB buys from (P-21), how they pay (P-43), and which vendor products TD SYNNEX may sell straight to an end customer (P-44). On-site work has no system contract at all; it is a manual hand-off for MVP.

| Component | CIS contract / adapter | Build | Feasible | Size | Hours | Conf. |
|---|---|---|---|---|---|---|
| Customer Microsoft 365 tenant [OPEN] | GDAP role template + CSP relationship via Stellr; Graph throttling contract (adapter N-07) | `Extend` | Partial | M | 28–42 | Med |
| TD SYNNEX commerce & billing [OPEN] | customer-service account, credit-cc + FirstData payment, tax-service, invoice-service (adapter N-08 + payment extension) | `Extend` | Partial | L | 60–96 | Med–Low |
| Vendors & distribution | Catalog allow-list (decision rule), tracking-service, Stellr for Microsoft | `Extend` | Partial | M | 22–34 | Med–Low |
| On-site & partners [OPEN] | Manual dispatch request to TD SYNNEX Services from the Ops Console; no API | `Gap (manual)` | No (API) | XS | 6–10 | Med |
| Region-wide: security and observability |  |  |  |  | 22–36 | Med |
| External total |  |  |  |  | 138–218 |  |

#### Azure term → CIS mapping (this region)

| Chart term | Capability need | CIS equivalent | Source |
|---|---|---|---|
| Microsoft 365 / Entra / Intune (customer tenant) | Delegated, scoped admin access to the customer's tenant | Stellr GDAP relationship and Microsoft roles per customer; Partner Center consent by a Global Administrator | [C76][C77][C44][C41] |
| Direct-commerce rail (end-user accounts, credit, tax) | Account, credit, tax and payment for an end customer | customer-service create customer and credit info; credit-cc and creditcard-firstdata-service (tokenise, bill, refund); tax-service sales-order tax; invoice-service | [K22][K1][K24][K23][C79][K6][C83] |
| Vendors (ship & provision, resale rights) | Ship hardware, provision licences, sell only what is permitted | Orders and tracking in CIS; Microsoft via Stellr. Resale-rights list or API: **gap** | [K3][K4][C44][K25] |
| On-site & partners | Dispatch on-site work | **Gap.** No dispatch API found; manual request to TD SYNNEX Services | [C82] |

#### New APIs / MCPs introduced in this region

| ID | Name | Purpose | Inputs → outputs | Caller | Auth | Built in |
|---|---|---|---|---|---|---|
| N-08 ext | `mycto-commerce-adapter` · payment and tax operations `Extend` | Show tax on the offer; authorise payment at approval; capture at shipment or activation; refund through the gate. | `tax.quote` {caseId, cpoId, shipTo} → {taxLines, taxTotal}; `payment.methodToken` {caseId, hostedTokenRef} → {paymentRef}; `payment.authorize` {caseId, gateToken, amount, offerHash} → {authId}; `payment.capture` {caseId, orderNo} → {captureId}; `payment.refund` {caseId, gateToken, amount} → {refundId} | Workflow Orchestrator only | As N-08. The portal hands over only a hosted token reference; card numbers never pass through MyCTO | External (on N-08 from Integration) |

#### Customer Microsoft 365 tenant [OPEN] `Extend` · M · 28–42h · Med

- **What it does:** The micro-SMB's own tenant: users, licences, Entra, Intune, devices. Reached by "Graph API (scoped)" from N-07.
- **Contract:** The customer accepts a GDAP relationship with a fixed, least-privilege role set, and a CSP relationship so subscriptions can be bought (D-37). TD SYNNEX respects Graph throttling and ends access on offboarding.
- **Existing coverage:** Stellr reseller API exposes Microsoft roles per customer and GDAP customer assignment [C76][C77]; GDAP create / list / terminate tools [C44]. Partner Center authorisation needs a Global Administrator in the customer tenant [C41]. Graph 429 / 504 throttling notes [C38].
- **Feasibility:** Partial. Users and licences: yes. Devices and activity need extra roles and routes that don't exist yet (P-23, P-26). New tenants need a CSP relationship under an account that is still undecided (P-47, P-21).
- **Build type:** Extend
- **New APIs/MCPs:** None (adapter is N-07).
- **Work items:**
    - GDAP role template: the minimum Entra roles for users and licences, plus read roles for devices and reports only when P-23 / P-26 routes are built; no Global Administrator. Security sign-off (6–10h).
    - Tenant prerequisites and CSP relationship: customer record in Stellr under the chosen account, relationship invite, acceptance check (8–12h).
    - Throttling contract: backoff, retry budget, nightly sync window (4–6h).
    - Two synthetic test tenants for the R5 cross-tenant suite (6–8h).
    - Offboarding: terminate GDAP, end the relationship, confirm no residual access (4–6h).
- **Isolation design:** One GDAP relationship per tenant, roles from the template only, expiry tracked in N-09. Access is under TD SYNNEX's partner identity, never stored customer credentials.
- **Observability:** GDAP status and expiry per tenant; 429 counts; relationship changes into N-10.
- **Effort:** M · 28–42h · Med.
- **Dependencies:** Integration (N-07); Governance (consent N-09, role sign-off); Channels (onboarding guidance, P-24).
- **Problems:** P-47, P-21, P-23, P-24, P-26.

#### TD SYNNEX commerce & billing [OPEN] `Extend` · L · 60–96h · Med–Low

- **What it does:** The direct-commerce rail: end-user accounts, credit, tax, orders and invoices ("5/7 · order & invoice"). Pages 3–4 add "pays via the payment rail (method OPEN)".
- **Contract:** The micro-SMB gets a CIS account under the chosen model (P-21). Tax is shown on every offer. Payment is authorised when the owner approves and captured at shipment or activation (D-38, D-39). Invoices follow the normal CIS invoice flow.
- **Existing coverage:** customer-service creates a customer master with credit, addresses and contacts [K22] and returns credit info [K1]. Digital Bridge can create end customers under a reseller (`PUT /api/reseller/{resellerNo}/eu`) [C78]. credit-cc bills and refunds stored cards; creditcard-firstdata-service tokenises cards [K24]. CIS keeps payment-gateway cards for US end customers [C83]. tax-service computes sales-order tax [K23], and the P1 TAX API uses Avalara rates [C79]. PCI DSS obligations are listed for the payment gateway [C80]. invoice-service [K6].
- **Feasibility:** Partial. The services exist. The account model (P-21) and payment method (P-43) are business decisions still open.
- **Build type:** Extend
- **New APIs/MCPs:** N-08 ext: `tax.quote`, `payment.*`.
- **Work items:**
    - Account contract: create or link the micro-SMB in customer-service or as an end customer under a house reseller, per P-21; credit profile defaults (16–24h).
    - Payment adapter: hosted card tokenisation, authorise at approval, capture at ship or activation, refund through the R5 gate (24–40h).
    - Tax on the offer through tax-service, so the approval page shows exact tax (8–12h).
    - Invoice and payment-matched contract feeding Billing & Settlement (N-04, R1) (8–12h).
    - PCI scope review: confirm hosted tokenisation keeps MyCTO out of card-data scope (4–8h).
- **Isolation design:** Payment tokens are stored by account in credit-cc, never in MyCTO stores or slices. Authorise and refund need a gate token. The authorised amount must equal the approved offer total.
- **Observability:** Auth, capture, refund and failure events into N-10 with gate ID; auth-to-capture age; tax-calc failures.
- **Effort:** L · 60–96h · Med–Low. Assumes card on file is the MVP payment method and US tax only.
- **Dependencies:** Integration (N-08); Governance (gate roster, PCI, audit); Channels (portal shows tax and hosts tokenisation); Venture team (P-21, P-43).
- **Problems:** P-21, P-43, P-03.

#### Vendors & distribution `Extend` · M · 22–34h · Med–Low

- **What it does:** Dell, Lenovo, Apple and Microsoft ship and provision ("6 · fulfil & ship"), subject to vendor resale rights.
- **Contract:** MyCTO sells only SKUs TD SYNNEX may sell to that end customer (D-40). Shipment status reaches the case through CIS order and tracking records. Microsoft licences come through Stellr (R3).
- **Existing coverage:** tracking-service track info and delivery date [K3]; order-service [K4]; Stellr subscriptions for Microsoft [C44]. Vendor-direct (drop-ship) orders can show only "Completed / shipped" to the customer [C81]. No resale-rights API or list was found [K25].
- **Feasibility:** Partial. Shipping and tracking: yes. Resale rights: unknown (P-44). Drop-ship visibility: limited (P-45).
- **Build type:** Extend
- **New APIs/MCPs:** None. Decision rule `mycto.catalog.rule.allowed`.
- **Work items:**
    - MVP catalog allow-list: bundle SKUs per vendor, kept as a decision rule (8–12h).
    - Resale-rights check in Eligibility & Credit using that rule until a vendor API exists (6–10h).
    - Shipment contract: what counts as shipped / delivered per vendor and fulfilment type, including drop-ship (8–12h).
- **Isolation design:** No vendor sees tenant data beyond the ship-to on the order. Vendor portals are not accessed by agents.
- **Observability:** Status age per order; drop-ship orders without delivery confirmation; blocked SKUs.
- **Effort:** M · 22–34h · Med–Low. Assumes vendor rights are confirmed by the business, not coded per vendor programme.
- **Dependencies:** AI Core (Eligibility, Fulfilment); Integration (N-08 `status.get`); Context Engine (offer corpus).
- **Problems:** P-44, P-45, P-27.

#### On-site & partners [OPEN] `Gap (manual)` · XS · 6–10h · Med

- **What it does:** On-site work by TD SYNNEX Services or local partners (e.g. Jake, OPEN), dispatched from the Ops Console.
- **Contract:** MVP: a dispatch request (case, site, task, contact, window) sent from the Ops Console to TD SYNNEX Services; completion recorded by the operator (D-41). Partner network out of MVP.
- **Existing coverage:** Only DACH Professional Services and an external Services Hub were found [C82]. No dispatch API or US on-site catalogue was found.
- **Feasibility:** No API. Manual hand-off only.
- **Build type:** Gap (manual)
- **New APIs/MCPs:** None
- **Work items:**
    - Dispatch request template, routing address, SLA and completion fields in the Ops Console task (6–10h).
- **Isolation design:** The request carries only what the visit needs (site, contact, task). No tenant credentials are shared.
- **Observability:** Dispatch requested / completed in N-10; age of open dispatches.
- **Effort:** XS · 6–10h · Med.
- **Dependencies:** Channels (Ops Console); Governance (gate roster "On-site work"); Venture team (partners).
- **Problems:** P-46.

#### Security: what must be built (External)

| Requirement | CIS mechanism | Build item | Hours |
|---|---|---|---|
| Least privilege in the customer tenant | Stellr GDAP roles [C76] | Role template review each quarter (with R5 recertification) | 2–4 |
| Card data out of scope | FirstData tokenisation [K24]; PCI obligations [C80] | Hosted capture only; scope evidence for the PCI owner | 4–6 |
| Data shared with third parties | None specific found | Technical annex for vendors and partners: what data leaves, why, retention | 4–6 |
| Egress | Outbound API proxy routes [C38][C42] | Add tax, payment and Stellr routes to the MyCTO prefix inventory | 2–4 |
|  |  | Subtotal | 12–20 |

#### Traceability / observability (External)

| Concern | Design | Where it lands in CIS |
|---|---|---|
| Correlation | Every external call logs caseId, traceId and the external reference (Stellr operationId, authId, captureId, tracking number, dispatch ID). | log-service [C19]; N-01 `q2c` references; N-10 |
| External SLAs | Synthetic checks on Stellr, Partner API, tax, payment gateway and Graph. | Grafana / VictoriaMetrics [C20]; Alert Center [C60] |
| Audit / replay | Payment auth, capture and refund tie back to the gate and offer hash; GDAP changes tie back to consent. | N-10 |
| Alerts | Payment auth failure spike; capture missing 48h after ship; GDAP expiring; tax-calc errors; drop-ship order with no delivery after SLA. | Alert Center [C60]; outbound alert mail [C42] |

Build items: external synthetic checks 6–10h; payment and GDAP events into N-10 4–6h (10–16h). With security: 22–36h.

#### Citations (External)

- [C76] [06- Stellr reseller API](https://confluence.synnex.com/pages/viewpage.action?pageId=325798632) (search excerpt): customer Microsoft roles endpoints
- [C77] [082 cloudsolv.stellr-vendor-process.flow.microsoftgdaprelationshipprocessor](https://confluence.synnex.com/pages/viewpage.action?pageId=283016007) (search excerpt): GDAP customer assignment
- [C78] [Digital Bridge MCP Tools Test Guide](https://confluence.synnex.com/pages/viewpage.action?pageId=776417187) (search excerpt): end-customer create / update under a reseller
- [C79] [NDP-6973 Production Deployment Statement](https://confluence.synnex.com/pages/viewpage.action?pageId=776418007) (search excerpt): P1 TAX API, Avalara tax rate
- [C80] [006 External Compliance Obligations](https://confluence.synnex.com/pages/viewpage.action?pageId=539424103) (search excerpt): PCI DSS for payment card data and payment gateway
- [C81] [Eurolog Integration](https://confluence.synnex.com/pages/viewpage.action?pageId=812808111) (PACE, search excerpt): vendor-direct orders show only "Completed / shipped"
- [C82] [Professional Services](https://confluence.synnex.com/pages/viewpage.action?pageId=810822590) (DACH, search excerpt): service specialists and external Services Hub
- [C83] [NDP-9126 Deployment Review Check List](https://confluence.synnex.com/pages/viewpage.action?pageId=810817534) (search excerpt): payment-gateway cards for a US end customer
- [K22] CIS API KB · customer-service · `POST /api/customer` (create customer master with credit, addresses, contacts); login-service external accounts resolve reseller accounts by loginId
- [K23] CIS API KB · tax-service · sales-order tax `getTaxRateAndTaxable` (US, CA and others)
- [K24] CIS API KB · credit-cc (`POST /api/creditcard/processing/creditCustomer`, `POST /api/cron/creditcard/bill/orderNo/{orderNo}/orderType/{orderType}`) and creditcard-firstdata-service (`POST /api/token`, token deletion)
- [K25] CIS API KB search "vendor authorization reseller authorized to sell brand restriction" and Atlassian search: no vendor resale-authorization API or list. Not found in Atlassian/KB.

## Dependencies between regions

```mermaid
flowchart LR
    AI[AI Core]
    CE[Context Engine]
    INT[Integration]
    CH[Channels]
    GOV[Governance]
    EXT[External]
    VEN([Venture team / Finance]):::open
    FIN([FinOps]):::open
    TDS([TD SYNNEX Services]):::open

    AI -->|slice contract N-05, Q2C writes| CE
    AI -->|N-07 / N-08 via orchestrator| INT
    AI -->|Teams, portal, approvals, exception queue| CH
    AI -->|audit, consent, vault, guardrails| GOV
    AI -.->|N-04 remittance match, P-09| FIN
    CE -->|inventory sync to N-06| INT
    CE -->|transcript upload to memory| CH
    CE -->|consent, retention, audit, tenantGuard| GOV
    CE -->|shipment and billing status| EXT
    INT -->|manual queue, GDAP guidance| CH
    INT -->|vault, GDAP consent, audit| GOV
    INT -->|GDAP, commerce, vendors| EXT
    INT -.->|commerce rail, P-21| VEN
    GOV -->|identity, consent capture, approvals, audit view| CH
    GOV -->|GDAP without Global Admin| EXT
    GOV -.->|gate thresholds P-33, remittance P-08| VEN
    GOV -.->|24x7 incident hand-off, P-34| TDS
    CH -->|tax, card tokenisation| EXT
    CH -.->|Teams install, P-38| EXT
    EXT -->|PCI evidence, payment events| GOV
    EXT -.->|on-site partner network, P-46| TDS

    classDef open stroke-dasharray: 5 4
```

Solid arrows are defined dependencies; dotted arrows are still open. The table below has the detail.

| From | To | Dependency | Chart connector | Status |
|---|---|---|---|---|
| AI Core · Orchestrator, all agents | Context Engine | Context Assembler slice contract per agent; tenant profile and inventory; long-context memory for router | Orchestrator ⇢ Context Assembler; Context Assembler ⇢ AI Core | Contract defined in R2 (N-05, D-15) |
| AI Core · Fulfilment, Billing | Context Engine | Q2C record writes: shipment (6), settlement (7), verify & write back (8) | 6 · shipment; 7 · settlement | Contract defined in R2 (N-01 `q2c`, re-routed via orchestrator, D-14) |
| Context Engine · Tenant profile | Integration | MS Graph inventory sync (users, licences, devices) feeding N-06 upserts; refresh cadence (P-17) | – (implied by Onboarding / Graph) | Defined in R3: N-07 inventory → N-06 upsert, nightly + after change + before recommendation; devices blocked by P-23 |
| Context Engine · Q2C record | Integration / External | Vendor and commerce shipment and billing status reaching the orchestrator through adapters | 6 · shipment; 7 · settlement | Defined: R3 N-08 `status.get` + N-02 events; R6 tracking and drop-ship contract (D-40, P-45) |
| Context Engine · Memory | Channels | Web-portal transcript upload → file-service fileId → Knowledge Service vectorize into `mycto_memory` | 2 · requests, transcript | Defined in R4: portal upload → N-09 consent → file-service → memory ingest |
| Context Engine · all stores | Governance | Consent ID on profile; retention and erasure policy (P-12, P-16); audit store for slice-read events; security review of tenant-filter enforcement (P-14) | Governance row | Defined in R5: N-09 consent check in N-05 (D-24), N-10 audit (D-27), `tenantGuard` + pen test. Retention periods open (P-32); erasure blocked (P-16) |
| AI Core · Journey agents | Integration | MS Graph / Entra / Intune connector tools (read inventory, provision) | 1/6 · provision | Defined in R3: N-07 called by the orchestrator, not agents (D-17); inventory reaches agents via N-05 slices (D-18) |
| AI Core · Quote & Order | Integration | TD SYNNEX commerce adapter; N-03 MCP tool registration | 5 · quote & order | Defined in R3: N-08 via the orchestrator (D-17, D-20); N-03 built read-only (D-18) |
| AI Core · Router | Channels | Teams app messages; web portal requests and transcript upload | messages; 2 · requests, transcript | Defined in R4: Teams bot and portal through N-11 (D-30–D-32) |
| AI Core · Orchestrator | Channels | Email / push approval request and decision callback into N-01 gate | 4 · approval request ⇄ decision | Defined in R4: email / Teams → portal approval, token + step-up (D-33) |
| AI Core · Exception agent | Channels | Ops / Specialist Console exception queue | escalate case + context | Defined in R4: AMIS queue and case view (D-36) |
| AI Core · all | Governance | Audit log store, consent records, secrets vault, guardrail policy ownership, tenant isolation review | Governance row | Defined in R5: N-10 (D-27), N-09 (D-24), CIS Vault (D-25), guardrail modes + claims validator (D-28), decision rules (D-26). Per-agent client IDs still open (P-04) |
| AI Core · Billing | FinOps (owner TBD) | N-04 remittance-match API | – | Open (P-09) |
| Integration · Manual fallback | Channels | Ops Console work-queue screen for manual fulfilment tasks (claim, complete with downstream reference) | API failure / mismatch; "worked via Ops Console" | Defined in R4: Ops Console queue and completion action (D-36) |
| Integration · N-07 | Channels | GDAP acceptance guidance for the owner during onboarding (who holds Global Admin) | – | Defined in R4: onboarding step in the portal; distribution friction remains (P-24) |
| Integration · N-07, N-08 | Governance | Vault for Stellr / Partner API OAuth clients and the Graph client token; GDAP consent record and expiry policy; egress allow-list; audit store for adapter writes | Governance row | Defined in R5: CIS Vault (D-25; aggregate access P-36), GDAP mirrored in N-09, N-10 writes. Egress stays in R3 |
| Integration · N-07 | External | Customer M365 tenant: GDAP acceptance, Graph roles, throttling limits | Graph API (scoped) | Defined in R6: GDAP role template, CSP relationship, throttling, offboarding (D-37); P-47 |
| Integration · N-08 | External | TD SYNNEX commerce & billing (account model, credit, tax) and vendors (ship & provision, drop-ship status) | 5/7 · order & invoice; 6 · fulfil & ship | Defined in R6: payment and tax (D-38, D-39), vendor allow-list (D-40); account model still P-21 |
| Integration · N-08 | Venture team | Commerce rail decision: house reseller account vs direct-commerce account for micro-SMB | – | Open (P-21) |
| Governance · Identity | Channels | Teams SSO and web portal sign-in map to the N-06 `myctoTenantMember` binding and tenantRef claim | – (all Channels) | Defined in R4 via N-11 session binding; Teams mapping open (P-39) |
| Governance · N-09 consent | Channels | Consent capture at sign-up, meeting-transcript consent, revoke screen; all through the orchestrator | 1 · sign up, consent; 2 · requests, transcript | Defined in R4: portal sign-up, upload and revoke through N-11 |
| Governance · Policy | Channels | Approval screens for owner, credit, margin and refund gates (Email / push, Ops Console) | 4 · approval request ⇄ decision | Defined in R4: portal approval page, Teams cards, Ops Console gate actions |
| Governance · N-10 audit | Channels | Ops Console case timeline and replay view (SPY role `mycto.audit.read`) | – | Defined in R4: Ops Console case view (D-36) |
| Governance · Guardrails | External | GDAP role allow-list without Global Administrator in the customer M365 tenant | Graph API (scoped) | Defined in R6: GDAP role template without Global Administrator (D-37) |
| Governance · Policy | Venture team / Finance | Gate thresholds and approver roster; remittance exception sign-off | – | Open (P-33, P-08) |
| Governance · Monitor | TD SYNNEX Services | 24x7 security-incident hand-off | – | Open (P-34) |
| Channels · Teams app | External | Install and consent in the customer's tenant (store or admin upload) | – | Open (P-38) |
| Channels · Web portal | External | Tax on the offer and hosted card tokenisation | – | Defined in R6 (D-38, D-39); payment method open (P-43) |
| External · Payment | Governance | PCI scope evidence; payment events in N-10; refund gate | – | Defined in R6 / R5 |
| External · On-site | Venture team / TD SYNNEX Services | Partner network, contracts and SLAs | Partner network (on-site dispatch) | Open (P-46) |
