---
tags:
  - fde
  - mycto
  - redteam
model: opus
group: G1
updated: 2026-12-07
---
# Opus capability red team: G1

Path shorthands: `011` = proj/mycto/011-mycto-cis-build-validation-and-ownership.md; `CBA` = repo/MyCTO CIS Build Assessment.html (as extracted in cap/_evidence/g1.md#7); `HTML` = repo/MyCTO Venture Components and Data Exposure.html; `P7v2` = repo/diagrams/P7v2_cis_architecture_spec.md; `common` = cap/_evidence/common.md; `RT-arch` / `RT-plat` = proj/redteam/001-synthesis-arch.md / 002-synthesis-platform.md. All [C##]/[K##] are "captured by an earlier run, not re-verified".

## Section 1: Component assessments

### G1-01 Web portal
- **Claimed:** shared capability "External web hosting, login portal, chat widget, UI components (A7)" · status Needs extension · A-item A7
- **Required capability:** 
  - An approved hosting path for a new external, customer-facing app on the EC domain (P7v2#Cards "new external app behind login-portal (GSSO)").
  - Sign-in for a micro-SMB owner who is not a reseller user, including self/assisted sign-up at consumer-like scale (HTML end-user-direct column; common#P-30).
  - Chat widget that talks to MyCTO's BFF, not directly to AgentForge threads (common#D-30).
  - Governed upload ingress for transcripts and starter details (consent first, type/size limits, malware scan) (RT-arch#ARCH-20; pack#7 Security table "Uploads").
- **Named CIS component(s):** new external app behind login-portal (GSSO), WbChat, ext-common-component, exempt-login, file-service → Fit: Partial (the UI and hosting parts are the right building blocks; the end-customer sign-in and the external-app standard are not there).
- **Exists:**
  - WbChat web chat for P1 apps; ext-common-component exposes AgentForge threads on the external EC domain (Cited: [C68][C70]).
  - login-portal OAuth2/OIDC with token rotation and revocation; GSSO external account store (Cited: [C55][C54]).
  - Customer-facing AI app precedent: LEAP agentic renewals emails a link to a public /external/choose/* page via exempt login (Cited: [C71][C72][C73]).
  - file-service stores uploads (Cited: [K11]).
  - CSRF and SPY filter on /public/api (Cited: [C53], pack#7 Security table).
- **Missing / unproven:**
  - Missing: an end-customer (non-reseller) account type in GSSO/login-portal. Accounts are "EC user accounts tied to reseller customer accounts" (Cited: [C54] via common#P-30). This is the core of the end-user-direct need and sits with Identity (G3-01), but the portal cannot ship without it.
  - Missing: a documented standard for a new external customer-facing P1 app. LEAP went live as a non-P1 exception (Cited: [C71] via common#P-42). Needs CIS Architecture approval, which is a contract change, not configuration.
  - Unproven: self-service or invited sign-up at micro-SMB volume (None: no doc shows login-portal self-registration for external non-reseller users).
  - Unproven: WbChat pointed at a non-AgentForge backend (N-11). ext-common-component's documented purpose is direct AgentForge thread access, which D-30 forbids (Local doc: common#D-30; no doc shows WbChat's backend is configurable).
  - Missing: malware scanning before ingest. The CBA lists it as a build item but names no CIS scanning service (Local doc: pack#7 Security table "Uploads").
- **End-user-direct covered:** Partial (hosting, chat UI and exempt links work for anyone with a link; signed-in identity for a non-reseller owner does not exist).
- **Status verdict:** Confirmed Needs extension (proof needed). The external-app standard and the WbChat retargeting both need owner action. The end-customer account type is a G3-01 dependency, so it is not counted here.
- **% present:** 50%
- **Extension:** S · 24-48h · builder CIS Architecture + EC/P1 platform owners (external-app standard and hosting approval, about 12-20h), WbChat/AgentForge component owner (backend retargeting proof, about 4-12h), file-service/Security (scan-before-ingest, about 8-16h). 011#6 books 28-44h Architecture for "A1/A7/A9 secure external ingress, session and app release template" on this row. I moved the session/BFF share to G1-04 to avoid counting it twice.
- **Foundry delta:** Worse. Foundry consumer mode, self-signup, external licensing at 10k-100k and federation are unproven, and OSDK hosting is static only (RT-plat#PLAT-01).
- **Consistency:** HTML Needs extension / 011 New MyCTO (reuse EC hosting, login-portal, UI components) / CBA New / A7 → flag: CBA "New" describes the app, while HTML describes the shared layer. These readings are compatible, but CBA's "Feasible: Yes. All parts exist" (pack#7 Web portal) contradicts P-30 and P-42 in the same document.
- **Confidence:** M

### G1-02 Microsoft Teams app
- **Claimed:** shared capability "Bot runtime and publishing" · status Needs extension · A-item none in HTML (011 maps it to A1/A7)
- **Required capability:**
  - A bot runtime for a separate MyCTO bot identity (P7v2#Cards "AgentForge Teams bot").
  - Distribution or installation into each micro-SMB's own Teams tenant, which TD SYNNEX does not administer (common#P-38).
  - Mapping Teams user and tenant to the end-customer binding (tenantRef) (common#P-39).
  - Offer links that open the portal. There is no approval in Teams (P7v2#Cards; RT-arch#ARCH-10).
- **Named CIS component(s):** AgentForge Teams bot → Fit: Partial (the runtime fits; "publishing" to customer tenants does not exist, and the only shipped Teams app, Digital Bridge, is reseller-scoped).
- **Exists:**
  - AgentForge Teams Bot integration route (Cited: [C68]).
  - Notification Center TEAMS channel and action-button callbacks (Cited: [C67][K20]).
  - Digital Bridge Teams app/bot as a precedent, installed by custom package upload (Cited: [C46][C69]).
  - CIS AI Troubleshooting Agent runs a Teams bot on AgentForge (Cited: [C24]).
- **Missing / unproven:**
  - Missing: any process to publish a Teams app to customer tenants (AppSource / Teams admin center). The search found none (Cited: [K21]). The "publishing" half of the HTML's shared capability is therefore unsupported.
  - Unproven: whether the AgentForge Teams Bot integration can host a separate multi-tenant MyCTO bot identity. The CBA explicitly assumes this (Local doc: pack#7 Teams card "Effort ... Assumes").
  - Missing: Teams user to tenantRef mapping (Local doc: common#P-39). It depends on the end-customer identity type (common#P-30).
  - Unproven: whether micro-SMB tenants allow custom apps at all (Local doc: common#P-38).
- **End-user-direct covered:** No (all evidence is internal or reseller-facing; no customer-tenant distribution path).
- **Status verdict:** Change to External / deferred. 011#5 Channels disposes "Defer in the proposed pilot". If it is reinstated, it is Needs extension at best, and the distribution part is a New shared build because nothing exists ([K21]).
- **% present:** 30%
- **Extension:** (if reinstated) M · 50-90h · builder Architecture/AgentForge owner 30-45h (011#6 "tenant-aware external bot and publishing/sign-in pattern") + Digital Bridge Teams team or M365 platform owner 20-45h for a store/admin-install process. Pilot cost: 0h.
- **Foundry delta:** Foundry has no Teams runtime. P6v2 already puts Teams "later via Copilot Studio", which matches 011 and is more consistent than P7v2 (RT-arch#ARCH-09).
- **Consistency:** HTML Needs extension / 011 Defer / CBA Extend (Feasible: Partial) / no A-item in HTML (011 uses A1/A7) → flag: HTML and P7v2 treat Teams as MVP, but 011 defers it (RT-plat#PLAT-11). HTML gives no A-item, even though 011#6 charges A1/A7 work to it.
- **Confidence:** H

### G1-03 Email / mobile push
- **Claimed:** shared capability "Notification service" · status Exists · A-item none in HTML (011 maps it to A3/A7)
- **Required capability:**
  - Email to external micro-SMB users who are neither staff nor reseller contacts, from a trusted sender domain (HTML end-user-direct column; common#P-40).
  - View-only approval links bound to gate and offerHash, single use and short-lived, with step-up to decide (common#D-33; P7v2#Cards "approval-request links (view-only)").
  - Delivery trace and reminders (pack#7 Email card).
  - Mobile push, as the component name says.
- **Named CIS component(s):** Notification Center (mail-service) → Fit: Partial (right for email; there is no mobile push; the safe-link part is not part of Notification Center).
- **Exists:**
  - Notification Center MAIL, TEAMS, WEBAPP and MOBILE channels with topic request, delivery trace and per-topic retention (Cited: [C67]).
  - POST /api/notification takes topicId, channelTypes and recipients / custNos, with a MAIL trace (Cited: [K20]).
  - Exempt-login URL on the gateway (Cited: [C73]) and verification-code proxy login (Cited: [C74]).
  - Capture-inbox override in test (LEAP pattern) (Cited: [C71]).
- **Missing / unproven:**
  - Missing: mobile push for MyCTO. MOBILE targets the TD SYNNEX Raptor app (Cited: [C67]). D-34 redefines "mobile push" as Teams mobile notifications, but Teams is deferred (G1-02), so the pilot has no mobile push at all (Local doc: common#D-34, 011#5).
  - Unproven: sending to arbitrary external addresses with no custNo. The API addresses "recipients / custNos" (Cited: [K20]), and micro-SMB owners may have no custNo (common#P-03).
  - Missing: sender domain, DMARC and anti-phishing conventions for spend emails to non-reseller customers. The owner is Security + Notification Center (Local doc: common#P-40).
  - Unproven as a shared service: the exempt-login token generation and parsing that LEAP uses lives in `agenticrenewals-apis`, which is LEAP's application API, not a platform service (Cited: [C72]). Gate and offerHash binding and single use are new (pack#7 Email work items, 12-20h).
- **End-user-direct covered:** Partial (delivery mechanics exist; external addressing, sender trust and safe-link reuse are unproven or missing).
- **Status verdict:** Change to Needs extension. A sender domain/DMARC for a new external audience needs Notification Center and Security owner action. Addressing without custNo needs proof, and the safe-link pattern needs to be lifted out of LEAP into a shared service. Email delivery alone would be Exists.
- **% present:** 60%
- **Extension:** S · 16-36h · builder Notification Center owner + Security (sender domain, DMARC, external recipients, about 6-12h), Architecture / API gateway owner (shared exempt-link service from the LEAP code, about 10-24h). 011#6 books 14-24h Architecture for "A3/A7 link safety, notification identities".
- **Foundry delta:** Worse. Automate email needs provisioned recipients with Viewer on the automation, which risks shared automation history, and P6v2 dropped the Notification Center route (RT-plat#PLAT-32).
- **Consistency:** HTML Exists / 011 Configure Notification Center + New MyCTO templates / CBA Extend (Feasible: Partial) / no A-item in HTML (011: A3/A7) → flag: HTML "Exists" disagrees with CBA "Extend", and 011's own 14-24h Architecture allocation exceeds the 16h Exists ceiling.
- **Confidence:** M

### G1-04 Channel gateway (BFF)
- **Claimed:** shared capability "Edge gateway and session binding (A7)" · status Needs extension · A-item A7
- **Required capability:**
  - One external-scope backend that every channel uses; tenantRef comes from the session and never from the body (common#D-30; P7v2#Cards "session & identity binding").
  - Validation of the login-portal session for an end-customer principal and binding it to a tenant membership (N-06) (common#D-23).
  - Step-up for Approve, rate limiting, CSRF and per-channel client keys (pack#7 N-11 row, Security table).
- **Named CIS component(s):** Aggregate Service, external scope → Fit: Partial (Aggregate Service is an API-composition script engine; its use as a session-binding public edge is not documented).
- **Exists:**
  - Aggregate Service with engine and access-scope controls, including an External scope (Cited: [C32][C33] via common#D-15, D-30).
  - login-portal sessions and tokens (Cited: [C55]).
  - SPY/CSRF filtering on public APIs (Cited: [C53]).
  - Identity-aware AGGREGATE rule on AI Gateway, as a precedent only (Cited: [C31] via common#D-15).
- **Missing / unproven:**
  - Unproven: Aggregate Service scripts validating a login-portal end-user token and deriving tenantRef server-side (RT-plat#PLAT-08 "Aggregate Service as session-binding BFF unproven").
  - Missing: the end-customer principal the BFF must bind (Cited: [C54] via common#P-30). This is a G3-01 dependency.
  - Unproven: script-side secret binding for per-channel client keys (Local doc: common#P-36).
  - Missing: any CBA work item or hours for N-11 itself. The Web portal and Teams cards say "Uses N-11" or "New APIs: N-11", but neither lists a build line for it (Local doc: pack#7 Web portal and Teams cards).
- **End-user-direct covered:** No (binding an end-customer session is exactly the unproven part).
- **Status verdict:** Confirmed Needs extension (proof needed). Aggregate Service exists, but the session-binding edge pattern needs Architecture and Aggregate Service owner proof. The routes themselves are venture-layer work.
- **% present:** 40%
- **Extension:** M · 40-80h · builder Architecture + API Service team (Aggregate Service) about 28-44h (011#6 Web portal "A1/A7/A9 secure external ingress, session" share, moved here) + IT Service API team (login-portal token validation in scripts) about 12-36h. The MyCTO routes are additional pod work and were never costed in the CBA.
- **Foundry delta:** No BFF. The OSDK app calls the Ontology with the user's token, and binding relies on markings/object policies (RT-plat#PLAT-01). The HTML correctly marks this row "CIS only".
- **Consistency:** HTML Needs extension / 011 no own row (folded into Web portal "New MyCTO portal and edge handlers") / CBA New API N-11 with no hours / A7 → flag: this component has no costed line in either 011 or the CBA. The HTML lists it, but the estimates do not cost it as a component.
- **Confidence:** M

### G1-05 Ops / Specialist Console
- **Claimed:** shared capability "Case queue and views, Human Task" · status Exists · A-item none
- **Required capability:**
  - An internal queue and case view for exceptions and manual fulfilment, with staff SSO (P7v2#Cards "case queue; scoped context; authorized audit-timeline read; records disposition").
  - Case-scoped staff access: one case at a time, no bulk export (pack#7 Ops card "Isolation design"; RT-arch#ARCH-34).
  - Actions routed through the Orchestrator (common#D-36).
  - Lookups for end customers who may not have a reseller custNo (HTML end-user-direct "Supporting end customers directly").
- **Named CIS component(s):** AMIS / MyCIS pages + Human Task → Fit: Right (this is the CIS internal work-queue tooling).
- **Exists:**
  - AMIS page creation and configurable queue columns (Cited: [C48][C49]).
  - Human Task inbox and create/complete APIs (Cited: [C13][C15]).
  - Digital Bridge Connector Console as an AMIS precedent (Cited: [C46]).
  - Staff sign-in through GSSO → Entra AD (Cited: [C54]).
- **Missing / unproven:**
  - Unproven: row- or case-scoped access in AMIS. No doc shows AMIS restricting a staff user to an assigned case. The CBA delegates this to tenantGuard and N-05 slices (None for the AMIS-native control; Local doc: pack#7 Ops card).
  - Missing (not a capability gap): queue owner, staffing and SLA (Local doc: common#P-29; RT-plat#PLAT-40).
  - Missing: the N-10 audit timeline the console reads is a new build in G3 (Local doc: common#D-27).
- **End-user-direct covered:** Partial (the tooling is audience-neutral; customer lookups keyed by custNo may not resolve direct micro-SMB customers, common#P-03).
- **Status verdict:** Confirmed Exists. AMIS and Human Task are Dev Studio low-code configuration with no owner contract change. Case scoping is enforced in MyCTO's own slice/tenantGuard layer, which is counted in G2/G3.
- **% present:** 70%
- **Extension:** None · 0-8h · builder MyCTO pod (AMIS configuration). SPY role setup with the IAM owner is a ticket, not a build.
- **Foundry delta:** Workshop queues are documented, but scoped staff access is unproven (RT-plat#A-02, PLAT-40). This is the same issue.
- **Consistency:** HTML Exists / 011 New MyCTO (reuse framework and human-task mechanics) / CBA Extend (Feasible Yes) / no A-item → consistent. CBA "Extend" and 011 "New MyCTO" describe the venture screens (52-78h), and the shared layer is reuse.
- **Confidence:** H

### G1-06 Live meeting agent (Future)
- **Claimed:** shared capability "–" · status External / deferred · A-item none
- **Required capability:**
  - Not in MVP. Consented async transcript upload in the portal covers Maria's hiring-intent capture (common#D-35).
  - When it is built: a meeting-capture consent before any audio is processed, and its own identity (pack#7 Live meeting card).
- **Named CIS component(s):** none ("Not in MVP") → Fit: Unclear (no component is named; only a personal prototype exists).
- **Exists:**
  - A personal-space Teams media-bot prototype, as a precedent only (Cited: [C75]).
- **Missing / unproven:**
  - Missing: any CIS media/meeting service (Cited: [C75] search found none).
  - Missing: the consent purpose for meeting capture (Local doc: common#P-31).
- **End-user-direct covered:** N/A (deferred).
- **Status verdict:** Confirmed External / deferred.
- **% present:** 0%
- **Extension:** None · 0h for MVP (011 books 2-4h of MyCTO documentation) · builder MyCTO pod.
- **Foundry delta:** same
- **Consistency:** HTML External / deferred / 011 Defer / CBA Gap (deferred) / none → consistent.
- **Confidence:** H

### G1-07 Shared LLM
- **Claimed:** shared capability "Model access, budgets, Prompt Shield (A5)" · status Exists · A-item A5
- **Required capability:**
  - Approved models per chosen engine in DEV, UAT and PROD, with budgets sized for evaluation load (P7v2#Cards "approved models via AI Gateway"; common#P-06, P-07).
  - Per-agent clients for least privilege and attribution (common#D-06).
  - Prompt Shield ENFORCE on agents that read customer text, and AAD log enforcement so TestAs sessions can't read prompts (common#D-28, D-29).
  - Processing and retention terms that cover end-customer (non-reseller) data (HTML end-user-direct column; RT-plat#PLAT-12).
- **Named CIS component(s):** AI Gateway approved models → Fit: Right.
- **Exists:**
  - AI Gateway in front of Azure and Google models (Cited: [C12]).
  - LLM key process, $50/client/month UAT default budget and a PROD approval path (Cited: [C11]).
  - Guardrails: Shield Prompt, Analyze Text, custom rules and a Cross-Customer Data Access rule (Cited: [C10]). Modes can be set per bot, client and model (Cited: [C62]).
  - Custom model configuration for the Agent Node (Cited: [C21]).
- **Missing / unproven:**
  - Unproven: client IDs issued per agent rather than per tenant (Cited: [C1][C9] via common#P-04). D-06 depends on this, and it is a gateway-team change if granted.
  - Unproven: data terms, retention and region for end-customer conversation data (None: no doc addresses processing terms for non-reseller customer data; RT-plat#PLAT-12).
  - Inconsistent: model availability differs by engine (Agent Node lists gemini/gpt-4o/4.1-mini; AgentForge tenants list gpt-5.4-mini / gpt-5.6-terra) (Cited: [C4][C1] via common#P-06).
  - Missing: a groundedness guardrail (Cited: [K19] via common#P-35). It is correctly treated as a build (claims validator) in G3-08.
- **End-user-direct covered:** Partial (the mechanics are audience-neutral; data terms for end-customer data are unproven).
- **Status verdict:** Change to Needs extension (proof needed). Configuration covers the base case. However, per-agent clients (P-04) need a gateway-team change, and the end-customer data terms need an AI Platform/Legal decision. Both are owner actions, not configuration.
- **% present:** 80%
- **Extension:** S · 8-24h · builder AI Gateway team (per-agent clients, budget raise, AAD log enforcement) + Legal/AI Platform (data-terms confirmation, calendar time). 011#6 books 6-12h Architecture + 2-4h MyCTO.
- **Foundry delta:** AIP/BYOM enablement, region, data terms and quotas for external SMB data are also unproven (RT-plat#PLAT-33). The risk is similar, with a different owner (Palantir contract).
- **Consistency:** HTML Exists / 011 Configure / CBA Reuse (configuration) / A5 → flag (minor): all three call it configuration, but 011's own platform-gap row ("AI execution and tooling policy ... does not prove one set of production policies", pack#4) and P-04 imply owner work.
- **Confidence:** M

### G1-08 Compute
- **Claimed:** shared capability "Hosting and deployment" · status Exists · A-item none (011 maps it to A5/A9)
- **Required capability:**
  - A supported runtime for the chosen agent engine, workflows, the case service and connectors, deployed through Dev Studio DP/DO and OneTool NDP (P7v2#Cards "Compute ... OPEN 5").
  - Promotion through DEV, UAT and PROD and rollback that is safe for in-flight cases (011#4 "External ingress, release and SRE").
  - A dedicated Agent Builder/AgentForge tenant (common#D-05).
- **Named CIS component(s):** Kubernetes via Dev Studio / OneTool NDP + Agent Builder tenant → Fit: Right.
- **Exists:**
  - Dev Studio deployment workflow and roles; NDP + DP binding flow (Cited: [C23][C25]).
  - AgentForge tenant request and engine deployment form (Cited: [C1]); Agent Builder engines (Cited: [C8]).
  - Grafana/VictoriaMetrics platform metrics (Cited: [C20]).
- **Missing / unproven:**
  - Unproven: engine choice, which is still OPEN (Local doc: common#P-05; P7v2 OPEN 5).
  - Missing: a documented deployment path for the external edge and for rollback of stateful in-flight cases (Local doc: 011#4 "External ingress, release and SRE"). This is attributed to G1-01/G1-04/A2 rather than counted here.
  - Unproven: Agent Builder testing only after deploy and only in DEV/UAT (Cited: [C8] via common#P-11). This is a velocity issue, not a capability gap.
- **End-user-direct covered:** N/A (internal hosting).
- **Status verdict:** Confirmed Exists for internal hosting. The CBA's "High" confidence is overstated while the engine is OPEN, and the external-edge hosting gap must not be hidden under this row.
- **% present:** 80%
- **Extension:** None · 4-8h · builder Dev Studio/NDP platform (tenant and project provisioning) + MyCTO pod (manifests). This matches 011#6 (4-8h Architecture).
- **Foundry delta:** Foundry Functions/compute modules are provisioned per enrollment. There is no engine choice, but compute-module egress needs its own approval (Model knowledge).
- **Consistency:** HTML Exists / 011 Configure (Extend if landing zone unsupported) / CBA Reuse / A-item none in HTML (011 A5/A9) → consistent, with conditional caveat from 011.
- **Confidence:** M

### G1-09 MyCTO Agent (router)
- **Claimed:** shared capability "Conversational agent runtime" · status Exists · A-item none (011 maps it to A1/A5/A9)
- **Required capability:**
  - A multi-turn conversational runtime with memory keyed by tenantRef + conversationId (pack#7 Router card "Isolation design").
  - Accepting an end-customer principal relayed by the BFF, rather than a staff or reseller user (common#P-03; RT-arch#ARCH-01).
  - An intent event to the Orchestrator and a correlated reply path with wait limits (P7v2#Open items 24).
  - Its own AI Gateway client and no business tools (pack#7 Router card).
- **Named CIS component(s):** Agent Builder agent + Skills (engine OPEN) → Fit: Right (the runtime is the right capability; the CBA card actually specifies a Dev Studio AI Workflow with an Agent Node, see Consistency).
- **Exists:**
  - Multi-tenant Agent Builder with AI Workflow and AgentForge engines, Skills and Activity Logs (Cited: [C8]).
  - Routing Pattern with structured {agent_id, confidence, reason} output (Cited: [C2]).
  - Flagship Agent Redis memory (12h), deterministic validation after the AI node and a Teams response node (Cited: [C3]).
  - A Teams bot on AgentForge in production use (CIS AI Troubleshooting Agent) (Cited: [C24]).
- **Missing / unproven:**
  - Unproven: how an Agent Builder agent receives and trusts an end-customer identity. The PartnerFirst tenant "serves resellers with a different identity model" (Cited: [C1] via common#D-05). No doc shows an external end-user principal (RT-arch#ARCH-01).
  - Unproven: a correlated reply path from the Orchestrator back into the live conversation, with dispatch wait limits (Local doc: P7v2#Open items 24).
  - Unproven: engine choice (Local doc: common#P-05).
- **End-user-direct covered:** Partial (the runtime is audience-neutral; end-user identity propagation is unproven, and the plain-language persona is venture work).
- **Status verdict:** Confirmed Exists. The runtime needs provisioning and configuration only. Identity binding is attributed to G1-04/G3-01 and the reply path to A2, so it must not be re-counted here.
- **% present:** 70%
- **Extension:** S · 8-14h · builder AI Platform (tenant and runtime provisioning) per 011#6 ("A1/A5/A9 runtime entry, identity and common tool/eval checks", 8-14h). Router logic is 32-50h of MyCTO work.
- **Foundry delta:** AIP Chatbot tool confirmation is not owner-bound approval, and proposal-only behaviour is not enforced (RT-plat#PLAT-30). Weaker on the approval boundary; similar on runtime.
- **Consistency:** HTML Exists / 011 New MyCTO on existing Agent Builder runtime / CBA Extend ("new workflow on existing platform") / no A-item → flag: the runtime differs between artifacts. The CBA card is "Dev Studio AI Workflow with an Agent Node using the Routing Pattern" (pack#7 Router card), while the HTML and P7v2 say "Agent Builder agent + Skills". Same platform family, but a different engine and memory model (common#P-05).
- **Confidence:** M

### G1-10 Workflow Orchestrator
- **Claimed:** shared capability "Agent orchestration and routing, durable workflow, dedupe, timeouts, sole writer (A2)" · status Needs extension · A-item A2
- **Required capability:**
  - Durable multi-day cases (fulfilment, settlement, owner approval) that resume on events, not parked Human Tasks (common#D-04).
  - Durable operation records, consumer dedupe, timeouts, controlled replay and reconciliation of unknown outcomes before retry (011#3 A2; RT-arch#ARCH-02).
  - Offer-bound, single-use approval tokens; the Orchestrator is the only writer to the case and the connectors (P7v2#Cards "sole writer ... offer-bound approval tokens"; RT-arch#ARCH-13).
  - Dispatch of intent to agents on demand, with correlated replies (P7v2#Workflow Orchestrator inset; Open items 24).
- **Named CIS component(s):** Dev Studio Workflow + Schedule + Decision Rules → Fit: Partial (the engine is right; the durable case/operation layer, N-01, does not exist and must be built).
- **Exists:**
  - Dev Studio Workflow with a Human Task node for approvals; human-task-service create and bpm-service Complete Task (Cited: [C13][C15]).
  - Events trigger workflows; event registration and consumer approval (Cited: [C16][C17]).
  - Workflow/schedule/event alert mail (Cited: [C18]).
  - Calling AgentForge from a workflow script (getThreadIdForAgentForge / waitResultForAgentForge) (Cited: [C6]).
  - MySQL outbox setup and an idempotent-consumer requirement (Cited: CIS Event Driven Guide, 011#4).
  - Agent Bridge quote-approval outcome/outbox in UAT evidence (Cited: NDP-8311 UAT report, 011#5).
- **Missing / unproven:**
  - Missing: any case or agent-orchestration API (Cited: [K7] "no matching service").
  - Missing: a durable state store for long waits. Parking Human Task workflows is "extremely bad design" (Cited: [C14] via common#D-04). N-01 is new.
  - Missing: durable operation records, ambiguous-outcome semantics and reconciliation, replay controls and resume across deployments (Local doc: 011#4 "Workload execution, outbox and recovery" acceptance not yet met).
  - Unproven: the synchronous/async reply path between the dispatcher and the router (Local doc: P7v2#Open items 24).
  - Misleading description: "sole writer" is a MyCTO architecture rule, and "routing" duplicates the router. Neither is a shared capability.
- **End-user-direct covered:** N/A (internal only; the HTML end-user-direct cell is blank, which is correct).
- **Status verdict:** Confirmed Needs extension (proof needed), at the boundary of New shared build. The engine exists, but the A2 durable-execution layer (case/operation store, reconciliation, replay) does not. If N-01 is built MyCTO-only, this row is really Venture-only on top of a reused engine. The HTML should split it into "engine (Exists)" and "A2 durable execution (New shared build)".
- **% present:** 40%
- **Extension:** L · 82-116h · builder Architecture + Workflow/Event platform (011#6 "A2/A3 shared case execution pattern, outbox, approvals, retry/replay"). MyCTO adds 34-52h for journey rules. The CBA's 116-168h covers both, plus N-01 at 40-64h.
- **Foundry delta:** Automate runs as its owner, staged proposals are creator-only for 24h and concurrency is unshown (RT-plat#PLAT-06). The idempotency problem is the same; the identity problem is different.
- **Consistency:** HTML Needs extension / 011 New MyCTO state model on CIS Workflow/Events (Architecture-led A2/A3 82-116h) / CBA Extend + New API N-01 / A2 → flag: 011 calls the row "New MyCTO" but books most hours as Architecture-led shared work. The HTML says "Needs extension", while the largest piece (N-01) is new.
- **Confidence:** M

### G1-11 Exception Resolution agent
- **Claimed:** shared capability "Exception classification, escalation, resume" · status Exists · A-item none (011 maps it to A2/A8)
- **Required capability:**
  - Classify failures, escalate to the right gate authority with full context, and resume the case on clearance (P7v2#Cards "resumes workflow on clearance").
  - Retry only idempotent steps, where the Orchestrator re-executes and the agent recommends (RT-arch#ARCH-06).
  - Manual takeover and evidence (011#6 "A2/A8 manual takeover, policy-safe retry and evidence pattern").
- **Named CIS component(s):** AI Workflow classifier + Human Task → Fit: Partial (classification and escalation fit; "resume" and policy-safe retry are not a shared primitive).
- **Exists:**
  - Routing and super/sub patterns, and the CIS AI Troubleshooting Agent precedent (Cited: [C2][C24]).
  - human-task-service create and complete (Cited: [C15]).
  - Alert-center RCA agent in the devops-ai tenant (Cited: [C1]).
- **Missing / unproven:**
  - Missing: a shared resume-after-clearance primitive. It depends on the A2 durable execution layer (Local doc: 011#4; same gap as G1-10).
  - Missing: policy-safe retry for effectful steps with unknown outcomes (Local doc: RT-arch#ARCH-02, ARCH-06).
  - Missing (not a capability): the gate-authority roster per exception type (Local doc: common#P-33).
- **End-user-direct covered:** N/A (internal only).
- **Status verdict:** Change to Needs extension. 011#6 books 18-28h of Architecture-led A2/A8 work, which exceeds the 16h Exists ceiling. "Resume" relies on capability that does not exist yet. Classification is a MyCTO taxonomy, not a shared capability.
- **% present:** 50%
- **Extension:** S · 18-28h · builder Architecture + Workflow/Event platform (manual-takeover and retry pattern). Count it inside A2 rather than separately if A2 is built as one package.
- **Foundry delta:** AIP Logic + Workshop. Same pattern gap (Model knowledge).
- **Consistency:** HTML Exists / 011 New MyCTO (reuse Human Task and AMIS) / CBA Extend / no A-item in HTML (011 A2/A8) → flag: HTML "Exists" contradicts the 011 Architecture hours and the CBA "Extend".
- **Confidence:** M

### G1-12 Onboarding & Discovery agent
- **Claimed:** shared capability "Agent skill runtime; M365 discovery reads" · status Exists · A-item none (011 maps it to A1/A7)
- **Required capability:**
  - Create or link the end-customer record for a direct micro-SMB, under whatever commercial account MyCTO uses (HTML end-user-direct column; common#P-21, P-47; RT-arch#ARCH-08).
  - The SMB admin accepts GDAP from TD SYNNEX; consent is checked before any tenant read (common#P-24, D-24).
  - M365 discovery reads (users, licences, groups, devices) produce an inventory proposal (P7v2#Journey agents "consent check; inventory proposal").
  - A restricted bootstrap state before link, GDAP and consent are verified (RT-arch#ARCH-32).
- **Named CIS component(s):** Agent Builder Skill → Fit: Partial (the agent runtime is right, but the hard shared capability is end-customer onboarding and account linking, which the named component does not provide).
- **Exists:**
  - Agent templates, Skills and MCP binding (Cited: [C8]).
  - Stellr Microsoft-tenant APIs for users, licences, groups, seats and GDAP via digital-bridge-service, exercised in UAT (Cited: [C44][C45] via common#D-19).
  - MicrosoftApiProxy Graph reads for users, groups, role assignments and secure score (Cited: [C39]).
- **Missing / unproven:**
  - Missing: an end-customer identity/record model for direct micro-SMBs. Stellr paths carry {resellerNo}, and the customer account "is injected from the reseller token" (Cited: [C44] via common#P-21). See also common#P-03 and P-47.
  - Missing: device inventory. There is no Intune/deviceManagement route (Cited: [C39][K14] via common#P-23).
  - Unproven: GDAP acceptance by a micro-SMB owner. Partner Center needs a Global Administrator user (Cited: [C41] via common#P-24).
  - Unproven: Stellr write reliability on GDAP create (5 tools had zero happy-path success in one UAT retest) (Cited: [C45] via common#P-22).
  - Missing: a consent store (Cited: [K17] via common#D-24). This is G3-02.
- **End-user-direct covered:** No (every proven path is reseller-scoped).
- **Status verdict:** Change to Needs extension. The HTML's shared-capability text leaves out the hardest part, end-customer create/link under a house account, which needs Customer Master, Stellr and Identity owner changes. 011#5 itself says "Extend shared ... if owner identity, account linking or entitlement is missing", and all three are missing.
- **% present:** 40%
- **Extension:** S · 8-24h in this row · builder Architecture (011#6 "A1/A7 customer identity and onboarding authority pattern", 8-14h) + Customer Master owner (create/link contract proof). The larger account-model, GDAP and device-route work is counted in G2-06, G3-01, G3-11 and G3-13. Don't double count it here.
- **Foundry delta:** The end-customer object and link are modelled in the Ontology, but GDAP still runs through Stellr and the same account question applies (Local doc: RT-plat#PLAT-01, PLAT-23 referenced in 002#185).
- **Consistency:** HTML Exists / 011 New MyCTO + conditional Extend shared / CBA Extend (Feasible: Partial) / no A-item in HTML (011 A1/A7) → flag: HTML "Exists" disagrees with the CBA's "Partial" and with 011's condition, which is triggered.
- **Confidence:** H

### G1-13 Advisor & Configure agent
- **Claimed:** shared capability "Catalog and pricing reads; recommendation runtime" · status Exists · A-item none (011 maps it to A4/A5/A6)
- **Required capability:**
  - Catalog and price reads in PROD, bound to the customer from the caller identity (P7v2#Journey agents "catalog / pricing reads"; common#D-07).
  - **End-user sell price**, not reseller buy price (HTML end-user-direct column).
  - Only products TD SYNNEX may sell directly, as a vendor allow-list (common#D-40, P-44; RT-plat#PLAT-29).
  - An agent runtime that returns a proposal only (pack#7 Advisor card).
- **Named CIS component(s):** Agent Builder Skill + catalog/price MCP servers → Fit: Partial (the read tools exist but return reseller-context prices; resale rights and end-user pricing are absent).
- **Exists:**
  - mdm_mcp_server (PROD), price_mcp_server (UAT only) and dbg_mcp_server (PROD) (Cited: [C9]).
  - Flagship searchProducts tool and candidate disambiguation (Cited: [C3]).
  - PartnerFirst-Commerce discover → configure/quote, as a reseller-facing precedent (Cited: [C1]).
- **Missing / unproven:**
  - Unproven: price_mcp_server in PROD. The CBA estimate "Assumes price MCP reaches PROD" (Cited: [C9]; Local doc: pack#7 Advisor card).
  - Missing: an end-customer sell-price source or price list. No doc names one, and every price path is keyed to custNo/reseller (None; common#P-21, P-03).
  - Missing: a resale-rights API or list (Cited: [K25] via common#D-40). It is replaced by a MyCTO allow-list rule with no owner (RT-plat#PLAT-29).
- **End-user-direct covered:** No (the reads return reseller-context data; end-user price and resale rights are missing).
- **Status verdict:** Change to Needs extension. A Pricing/Commerce owner must provide an end-customer price (or a house-account price plus approved margin policy) and promote price MCP to PROD. Vendor management must own the allow-list data. These are contract changes. The recommendation runtime alone would be Exists.
- **% present:** 40%
- **Extension:** M · 40-90h · builder Pricing/Commerce owner (end-customer price contract, price MCP PROD promotion, 24-60h) + Architecture (011#6 "A4/A5/A6 trusted reads, provenance and tool scoping", 10-18h) + Vendor management (allow-list data, calendar time). Bundle rules are 30-46h of MyCTO work.
- **Foundry delta:** Same pricing and resale-rights gap; P6v2 omits resale rights from its Open items (RT-plat#PLAT-29).
- **Consistency:** HTML Exists / 011 New MyCTO, reuse deterministic pricing reads / CBA Extend (Feasible Yes) / no A-item in HTML (011 A4/A5/A6) → flag: all three understate this. The CBA marks it "Feasible: Yes" while its own Problems line cites "Micro-SMB pricing model and vendor resale rights" (pack#7 Advisor card).
- **Confidence:** M

### G1-14 Transact
- **Claimed:** shared capability "Deterministic workflow step; quote and order APIs" · status Exists · A-item none (011 maps it to A2/A3/A6)
- **Required capability:**
  - Quotes and orders placed **for an end customer**, not by a reseller, under a decided commercial account (HTML end-user-direct column; common#P-21).
  - A deterministic, LLM-free step that checks offerHash at approval against offerHash at submit and submits idempotently (common#D-08; pack#7 Transact card).
  - Read-back to confirm the outcome, because Stellr can return HTTP 200 with no change (common#P-22).
  - A clear role: P7v2 says Transact "prepares quote and order for approval", while the CBA says it "releases the approved order" (P7v2#Journey agents; pack#7 Transact card).
- **Named CIS component(s):** Dev Studio Workflow (deterministic) → Fit: Partial (the workflow step is right; the quote and order APIs exist only for reseller-scoped accounts).
- **Exists:**
  - order-service create/validate and order-highway batch order creation (Cited: [K4]).
  - acpop-service create/flow, idempotent under a CREATE_PO lock, auto-converting to an order (Cited: [K13] via common#D-20).
  - Stellr changeSeats and async operation status (Cited: [C44]).
  - Approval-gated creation precedent: Flagship PENDING_APPROVAL quote card (Cited: [C3][C22]).
- **Missing / unproven:**
  - Missing: the commercial account and rail for direct micro-SMB orders. Ion APIs "may not tell reseller orders apart from end-customer orders yet" (Cited: [C44][C50] via common#P-21).
  - Missing: a supported application identity for automated submit (Local doc: 011#5 Transact "once the application identity and rail are supported").
  - Unproven: quote write via MCP. update_quote echoed input without saving, and create_quote is not in the published tool list (Cited: [C45][C44] via common#P-28).
  - Missing: unknown-outcome and read-back semantics per operation (Local doc: 011#4; RT-arch#ARCH-02).
  - Inconsistent: the role of Transact (prepare versus release) and whether quote creation is a "read" (RT-arch#ARCH-12).
- **End-user-direct covered:** No (every order path found is reseller-scoped).
- **Status verdict:** Change to Needs extension. Commerce owners must support end-customer orders under an account model and specify idempotency/outcome semantics per operation. Most of those hours belong to G2-08 Commerce adapter and G3-10, not here.
- **% present:** 40%
- **Extension:** S · 10-14h in this row (011#6 "A2/A3/A6 safe execution boundary and outcomes") · builder Architecture + Commerce owners. The account model and adapter contracts (52-86h Architecture in 011#6) are counted in G2-08 and G3-10.
- **Foundry delta:** Foundry has no pre-approval Create Quote Action on P6v2 (RT-plat#PLAT-28). Same rail and account gap.
- **Consistency:** HTML Exists / 011 New MyCTO + shared pattern needed / CBA Extend / no A-item in HTML (011 A2/A3/A6) → flag: HTML "Exists" ignores the P-21 blocker that the CBA itself raises, and the HTML's "quote and order APIs" are reseller-scoped.
- **Confidence:** H

### G1-15 Proactive Monitor
- **Claimed:** shared capability "Scheduled detection and rules" · status Exists · A-item none (011 maps it to A1/A2/A6)
- **Required capability:**
  - MVP baseline: acquired versus assigned seats via Stellr, on a schedule, across many micro-SMB tenants (P7v2#Journey agents "MVP: acquired vs assigned seats (via Stellr)").
  - A scheduled service identity allowed to read every consented tenant with nothing else, and nudges posted under the right customer (RT-arch#ARCH-01; HTML must-stay-internal column).
  - Optional later: per-user activity and hiring intent (common#P-10, P-26).
  - Respect for customer-selected areas of help and consent (RT-arch#ARCH-36).
- **Named CIS component(s):** Dev Studio Schedule + Decision Rules → Fit: Right (for the MVP baseline; Partial if idle-seat detection is kept in scope).
- **Exists:**
  - Dev Studio schedules and cron workflows with alert-mail governance (Cited: [C18]).
  - Decision Rule component with threshold tiers (Cited: [C58] via common#D-26).
  - Stellr assigned licences and seats (Cited: [C44]).
- **Missing / unproven:**
  - Missing: a per-user last-activity route. MicrosoftApiProxy has only partner-level usage (Cited: [C39][C44] via common#P-26; RT-plat#PLAT-16). The CBA card's rule "unused seat = no sign-in N days" depends on it, while P7v2 narrows the MVP to purchased minus assigned.
  - Missing: a hiring-intent signal source (Local doc: common#P-10).
  - Missing: a scheduled/service identity contract for unattended cross-tenant reads (Local doc: RT-arch#ARCH-01; 011#6 "A1/A2/A6 scheduled identity, event and provider-read contract").
- **End-user-direct covered:** Partial (seat counts per tenant are readable through Stellr under the reseller model; direct nudging and the per-user data of SMB staff are unproven).
- **Status verdict:** Change to Needs extension (proof needed). The engine exists, but the scheduled service identity and provider-read contract are an owner change, and 011 books 12-20h of Architecture for them, above the Exists ceiling.
- **% present:** 60%
- **Extension:** S · 12-20h · builder Architecture + Identity/GSSO (scheduled service identity) + Stellr owner (bulk-read contract). The per-user activity route is conditional G2-06 work and is not counted here.
- **Foundry delta:** Automate + Functions. The scheduled-identity issue is the same (Automate runs as its owner, RT-plat#PLAT-06).
- **Consistency:** HTML Exists / 011 New MyCTO, per-user activity conditional shared / CBA Extend (Feasible Partial, confidence Low) / no A-item in HTML (011 A1/A2/A6) → flag: the HTML's end-user-direct cell names "per-user activity of SMB staff", which is out of the MVP baseline (P7v2) and has no route (P-26). The CBA's decision rule assumes sign-in data, which contradicts P7v2.
- **Confidence:** M

## Section 2: A-item assessments

### A2 Durable AI workflow execution
- **Claimed:** HTML A-table "Durable AI workflow execution: agent orchestration and routing" · MyCTO proof "Routing table, journeys, case states" · end-user-direct "–" · owner Architecture + Workflow/Event Platform. The HTML A-table carries no status; the component it backs (G1-10) is "Needs extension".
- **Required capability (011#3):** a packaged workflow/outbox pattern with versioned events, consumer dedupe, durable operation records, timeouts, controlled replay, handoff and recovery on deployment, and a rule for how adapter outcomes reconcile before retry. Proof: a restarted renewal resumes once after a duplicate or missing callback.
- **Named CIS component(s):** Dev Studio Workflow / Events / Schedule + Human Task → Fit: Partial (the engine and outbox guide fit; the durable operation/case layer is absent).
- **Exists:**
  - Workflow engine, Human Task, event triggers and alert mail (Cited: [C13][C15][C16][C17][C18]).
  - MySQL outbox setup and the idempotent-consumer rule (Cited: CIS Event Driven Guide, 011#4).
  - Agent Bridge approval outcome/outbox in UAT (Cited: NDP-8311, 011#5).
- **Missing / unproven:**
  - Missing: a case or orchestration service (Cited: [K7]).
  - Missing: durable operation records, ambiguous-outcome reconciliation, replay controls and upgrade/resume (Local doc: 011#4; RT-arch#ARCH-02).
  - Misleading label: the HTML A-table title adds "agent orchestration and routing", which is not in 011's definition. Routing is MyCTO's router and dispatcher, not a durable-execution primitive.
- **End-user-direct covered:** N/A
- **Status verdict:** Needs extension (proof needed), bordering New shared build for the case/operation store.
- **% present:** 40%
- **Extension:** L · 110-160h · builder Architecture + Workflow/Event platform. This is the sum of the A2 shares in 011#6: Orchestrator 82-116, Exception 18-28 and Transact 10-14, deduplicated against the adapter retry/read-back already in G2-08.
- **Foundry delta:** The Automate owner identity and 24h creator-only proposals add an identity problem on top (RT-plat#PLAT-06).
- **Consistency:** HTML A-table (no status) / 011 Architecture + Workflow/Event / CBA N-01 + N-02 New in AI Core → flag: the CBA prices N-01 as a MyCTO case service, while 011 treats the same pattern as an Architecture-led shared capability. Nobody has decided whether N-01 is shared or venture.
- **Confidence:** M

### A5 AI runtime, model and tool control
- **Claimed:** HTML A-table · MyCTO proof "MyCTO tool set and prompts" · end-user-direct "Per-call end-customer binding on tools" · owner AI/MCP Gateway + Dev Studio + Security.
- **Required capability (011#3):** standard runtime provisioning, environment and model entitlements, workload-scoped tool allow-lists, a governed read/write boundary, approved secret binding, budgets, processing constraints and coverage across input paths. Proof: a workload cannot reach unapproved tools or customer data.
- **Named CIS component(s):** AI Gateway + Guardrails + MCP Framework/Gateway + Agent Builder Skills + CIS Vault → Fit: Partial.
- **Exists:**
  - AI Gateway, budgets and Guardrails (Cited: [C10][C11][C12][C62]).
  - MCP parameterHandler injecting custNo from the caller's token (Cited: [C9] via common#D-07).
  - Skills bind tool subsets per node (Cited: [C5][C8]).
  - CIS Vault with SDK (Cited: [C56][C57]).
- **Missing / unproven:**
  - Missing: per-call **end-customer** binding. parameterHandler sources custNo/systemNo from UserInfo, and a direct micro-SMB may have no custNo (Cited: [C9] via common#P-03). The binding key (tenantRef) is MyCTO's own (P-14).
  - Unproven: per-agent client IDs (common#P-04).
  - Unproven: secret binding from Dev Studio Aggregate scripts (common#P-36).
  - Unproven: one production policy set across runtime, background, model and tool calls (Local doc: 011#4 "AI execution and tooling policy").
  - Missing: a groundedness guardrail (Cited: [K19]). It is built as a claims validator in G3-08.
- **End-user-direct covered:** No (the binding primitive keys on reseller custNo).
- **Status verdict:** Needs extension. The gateway and MCP owners must accept a non-custNo principal (or tenantRef) in parameterHandler and issue per-agent clients.
- **% present:** 50%
- **Extension:** M · 40-80h · builder AI/MCP Gateway team (parameterHandler principal, per-agent clients, 20-40h) + Security/API Service (script secret binding, 8-16h) + Architecture (policy matrix and test harness, 12-24h). This includes the G1-07 and G1-09 shared shares, so count it once here, not on top of them.
- **Foundry delta:** Ontology markings/object policies provide per-object binding natively, but AIP model terms are unproven (RT-plat#PLAT-33). Better on binding, same on terms.
- **Consistency:** HTML A-table / 011 AI/MCP Gateway + Dev Studio + Security / CBA "Reuse" for Shared LLM and Compute → flag: the CBA treats the components under A5 as Reuse, while 011 and the HTML A-table say the binding is unsolved.
- **Confidence:** M

### A7 External AI ingress and notifications
- **Claimed:** HTML A-table · MyCTO proof "Portal UX and templates" · end-user-direct "Micro-SMB sign-up, sessions, uploads, email to non-staff users" · owner Architecture + External Hosting/Identity + Notification Center.
- **Required capability (011#3):** a reference portal/BFF edge, session binding, signed-in step-up, safe notification links, file ingress policy, external messaging approvals and tenant-aware channel integration.
- **Named CIS component(s):** login-portal/GSSO + EC hosting + WbChat + Aggregate Service (External) + exempt-login + Notification Center + file-service → Fit: Partial.
- **Exists:** login-portal/GSSO (Cited: [C55][C54]); LEAP external-page precedent (Cited: [C71][C72][C73]); verification-code login (Cited: [C74]); Notification Center (Cited: [C67][K20]); Aggregate External scope (Cited: [C32]); file-service (Cited: [K11]).
- **Missing / unproven:**
  - Missing: an end-customer account type (common#P-30).
  - Missing: an external P1 app standard (common#P-42).
  - Unproven: BFF session binding (RT-plat#PLAT-08).
  - Missing: an external sender domain/DMARC (common#P-40).
  - Missing: upload scanning service (pack#7 Security table).
  - Missing: a Teams tenant distribution path (Cited: [K21]).
  - Safe links exist only inside LEAP's application API (Cited: [C72]).
- **End-user-direct covered:** Partial (link-based, view-only access works; signed-in end-customer identity does not).
- **Status verdict:** Needs extension, bordering New shared build. No reference external edge exists, and the only precedent shipped as an exception.
- **% present:** 40%
- **Extension:** L · 80-160h (pilot, Teams excluded) · builder Architecture + EC/P1 hosting + API Service team (edge standard and BFF session-binding proof) + IT Service API team (login-portal in BFF) + Notification Center/Security (sender, safe links) + file-service/Security (scan). This is the sum of the shared-side hours in G1-01 (24-48), G1-03 (16-36) and G1-04 (40-80), so don't add it to them. 011#6 books 62-100h Architecture across Web portal, Email and the Channels regional allowance, plus 30-45h for Teams if reinstated. The end-customer account type itself is G3-01.
- **Foundry delta:** Worse (consumer mode and external email unproven, RT-plat#PLAT-01, PLAT-32).
- **Consistency:** HTML A-table / 011 Architecture + External Hosting/Identity + Notification Center / CBA "Feasible: Yes" for Web portal → flag: the CBA's "all parts exist" conflicts with P-30/P-42 in the same document, and the HTML rates the Email component under this A-item "Exists".
- **Confidence:** M

## Section 3: Summary table

| ID | Component | HTML status | Your status | Fit | % present | Size | Hours | Builder | EU-direct | Conf |
|---|---|---|---|---|---|---|---|---|---|---|
| G1-01 | Web portal | Needs extension | Needs extension (proof needed) | Partial | 50% | S | 24-48 | CIS Architecture + EC/P1 owners + WbChat owner + file-service/Security | Partial | M |
| G1-02 | Microsoft Teams app | Needs extension | **External / deferred** | Partial | 30% | None (pilot); M if reinstated | 0 (50-90) | AgentForge/Architecture + Digital Bridge Teams team | No | H |
| G1-03 | Email / mobile push | Exists | **Needs extension** | Partial | 60% | S | 16-36 | Notification Center + Security + Architecture | Partial | M |
| G1-04 | Channel gateway (BFF) | Needs extension | Needs extension (proof needed) | Partial | 40% | M | 40-80 | Architecture + API Service (Aggregate) + IT Service API (login-portal) | No | M |
| G1-05 | Ops / Specialist Console | Exists | Exists | Right | 70% | None | 0-8 | MyCTO pod | Partial | H |
| G1-06 | Live meeting agent (Future) | External / deferred | External / deferred | Unclear | 0% | None | 0 | MyCTO pod (2-4h doc) | N/A | H |
| G1-07 | Shared LLM | Exists | **Needs extension** (proof needed) | Right | 80% | S | 8-24 | AI Gateway team + Legal/AI Platform | Partial | M |
| G1-08 | Compute | Exists | Exists | Right | 80% | None | 4-8 | Dev Studio/NDP + MyCTO pod | N/A | M |
| G1-09 | MyCTO Agent (router) | Exists | Exists | Right | 70% | S | 8-14 | AI Platform | Partial | M |
| G1-10 | Workflow Orchestrator | Needs extension | Needs extension (borders New shared build) | Partial | 40% | L | 82-116 | Architecture + Workflow/Event platform | N/A | M |
| G1-11 | Exception Resolution agent | Exists | **Needs extension** | Partial | 50% | S | 18-28 | Architecture + Workflow/Event platform | N/A | M |
| G1-12 | Onboarding & Discovery agent | Exists | **Needs extension** | Partial | 40% | S | 8-24 | Architecture + Customer Master owner | No | H |
| G1-13 | Advisor & Configure agent | Exists | **Needs extension** | Partial | 40% | M | 40-90 | Pricing/Commerce owner + Architecture + Vendor mgmt | No | M |
| G1-14 | Transact | Exists | **Needs extension** | Partial | 40% | S | 10-14 | Architecture + Commerce owners | No | H |
| G1-15 | Proactive Monitor | Exists | **Needs extension** (proof needed) | Right | 60% | S | 12-20 | Architecture + Identity/GSSO + Stellr owner | Partial | M |
| A2 | Durable AI workflow execution | – (no status column) | Needs extension (borders New shared build) | Partial | 40% | L | 110-160 | Architecture + Workflow/Event platform | N/A | M |
| A5 | AI runtime, model and tool control | – | Needs extension | Partial | 50% | M | 40-80 | AI/MCP Gateway + Security/API Service + Architecture | No | M |
| A7 | External AI ingress and notifications | – | Needs extension (borders New shared build) | Partial | 40% | L | 80-160 | Architecture + EC/P1 + API Service + IT Service API + Notification Center/Security | Partial | M |

Counts:
- **Components by my status:** Exists 3, Needs extension 10, New shared build 0, Venture-only 0, External / deferred 2.
- **HTML counts:** Exists 10, Needs extension 4, External / deferred 1.
- **Changed vs HTML:** 8 of 15 (G1-02, 03, 07, 11, 12, 13, 14, 15). Seven moved from Exists to Needs extension, and one moved from Needs extension to External / deferred.
- **A-items:** Needs extension 3. The HTML A-table has no status column, so none are "changed".
- **Fit:** Right 5, Partial 9, Wrong 0, Unclear 1. All 3 A-items are Partial.

Hours note: A-item hours are sums of component shares (A2 ≈ G1-10 + G1-11 + G1-14; A5 includes the G1-07 and G1-09 shares; A7 ≈ G1-01 + G1-03 + G1-04). Do not add A-items to components.

## Section 4: Cross-cutting findings

### 4.1 Wrong or misleading "shared capability" descriptions
1. **G1-02 "Bot runtime and publishing".** There is no publishing process to customer tenants ([K21]), and the only shipped Teams app is reseller-scoped and installed by custom upload ([C46][C69]). Half the label has no evidence.
2. **G1-10 and the A2 title.** "Agent orchestration and routing ... sole writer" mixes a MyCTO architecture rule ("sole writer") and the router's job ("routing") into a durable-execution capability. 011#3's A2 definition has neither. The genuinely shared part, durable operation records and reconciliation, is not named.
3. **G1-12 "Agent skill runtime; M365 discovery reads".** This leaves out the hardest shared need, end-customer create/link and GDAP under a house account (common#P-21, P-47). The HTML puts that need in the end-user-direct column but still rates the row Exists.
4. **G1-13 "Catalog and pricing reads" and G1-14 "quote and order APIs".** These exist only in reseller context (custNo/resellerNo injection, [C44][C9]). They are read as end-customer-capable, which they are not (common#P-21, P-03).
5. **G1-03 "Email / mobile push".** There is no mobile push in the pilot. Native push targets the Raptor app ([C67]), and D-34's substitute (Teams mobile) disappears when Teams is deferred (011#5). The safe-link capability lives in LEAP's application API ([C72]), not in "Notification service".
6. **G1-11 "... resume".** Resume is not a shared primitive. It depends on the A2 layer that does not exist ([K7], 011#4).
7. **Cross-group (outside G1, noted only):** HTML G2 "Order & case status" claims "Case and state service pattern · Exists" (HTML line 288). That contradicts [K7] (no case/orchestration service) and [C14], and it contradicts this group's G1-10, where the case service N-01 is new.

### 4.2 Components missing from the table
1. **The four Q2C pipeline agents are missing.** Eligibility & Credit, Quote & Order Validation, Fulfilment Tracking and Billing & Settlement are in the CBA AI Core (pack#7 AI Core table) and still costed in 011#5 as New MyCTO (24-40 + 32-56 + 16-32 + 40-64 = 112-192h). The HTML has no rows for them. P7v2 folds them into "TD SYNNEX Commerce Backbone (Q2C) ... Q2C exceptions handled inside", and the HTML rates that backbone "Exists" (HTML line 304). Either TD SYNNEX Q2C owns them, which makes the 011 hours wrong, or MyCTO builds them, which leaves the HTML missing four rows and hides N-04 remittance matching (common#P-09).
2. **No governed upload/file-ingress row** (consent first, quarantine, scan) (RT-arch#ARCH-20). It is hidden inside G1-01, and the CBA names no scanning service.
3. **No row for the AI evaluation harness.** The CBA has 16-24h, and 011's A5 proof requires "test harness". It has no capability status anywhere.
4. **No row for the scheduled/service identity** that Proactive Monitor and the Orchestrator need (RT-arch#ARCH-01). It may sit in G3-01, but no G1 row points to it.
5. **The Channel gateway (BFF) is in the table but has no costed line** in the CBA (N-11 "built in Channels", with no work item) or in 011 (folded into Web portal "edge handlers").

### 4.3 Double counting
1. **Idempotency, retry and read-back** appear in four places in 011#6: Orchestrator (A2/A3, 82-116h), Transact (A2/A3/A6, 10-14h), Exception (A2/A8, 18-28h) and Commerce adapter (A2/A3/A6, 52-86h). 011#5 Transact itself says "Count them once." Up to 162-244h of Architecture hours touch the same pattern.
2. **External ingress and session.** These are counted in 011#6 Web portal (28-44h, "secure external ingress, session"), in the Channels regional allowance (20-32h, "edge controls ... ingress conformance") and in the CBA Channels security table (20-32h, "per-tenant isolation at the edge"). Three buckets cover one edge.
3. **Offer-bound gate tokens.** These are built in the Orchestrator (16-24h), the Email link (12-20h), the Teams cards (12-20h), the Transact gate check, and again in G3 Policy & approvals (D-26). The token should be one shared primitive (A3) costed once.
4. **N-01 case service.** This is 40-64h inside the CBA Orchestrator, while the HTML also lists it as G2 "Order & case status · New MyCTO case service". Check that G2 does not cost it again.

### 4.4 Systematic over-statement of "Exists"
- 10 of 15 G1 rows are "Exists" in the HTML. Seven of those 10 fail the brief's own test: more than 16h of shared work in 011#6, or an owner contract change, or a blank end-user-direct path. In my verdicts only 3 survive (Ops Console, Compute, router runtime).
- The pattern is consistent: "Exists" is given when the **CIS runtime** exists (Agent Builder, Dev Studio Workflow, Notification Center), even when the **end-user-direct cell in the same row** names a need that nothing satisfies (Onboarding, Advisor, Transact, Proactive). The status and end-user-direct columns contradict each other row by row.
- The CBA has the opposite failure in the Channels region. "Feasible: Yes. All parts exist" for Web portal sits beside P-30 (no end-customer account type) and P-42 (no external-app standard) in the same document. Its AI Core "Reuse" for Shared LLM and Compute is right for the base case but silent on P-04.
- Under-statement: none found. No G1 row should be "New shared build" outright. A2 and A7 border it, because the only precedents (LEAP, Agent Bridge outbox) shipped as exceptions or are in UAT.

### 4.5 Items that hold up
1. **Ops Console on AMIS + Human Task is Exists** ([C48][C49][C13][C54]). It is the right tool, needs configuration only, and all four labels agree.
2. **Compute on Dev Studio DP/DO + NDP + Agent Builder tenant is Exists** ([C23][C25][C1][C8]). The only caveat is the open engine choice (P-05).
3. **The Shared LLM on AI Gateway is the right capability.** Prompt Shield, custom rules and a Cross-Customer Data Access rule exist and are configurable per client ([C10][C62]). Only per-agent clients and data terms are open.
4. **The router runtime exists** (Agent Builder multi-tenant, Routing Pattern, Flagship memory: [C8][C2][C3]).
5. **D-04 is well-founded.** Long waits must not be parked Human Tasks ([C14]), which is why the Orchestrator really is "Needs extension" and not "Exists".
6. **Approvals in the portal only, with view-only email links (D-33, P7v2 route 3), are backed by evidence:** exempt-login ([C73]), verification-code login ([C74]) and the LEAP precedent ([C71]).
7. **Live meeting agent deferral** is consistent across the HTML, 011, the CBA and P7v2.
8. **The Web portal "Needs extension"** label is right for the shared layer (hosting and UI exist; the external-app standard and end-customer identity do not).
9. **The Proactive Monitor MVP baseline** "purchased minus assigned via Stellr" (P7v2) is feasible with existing reads ([C44]). The CBA's sign-in-based rule is not (P-26). Narrowing the MVP was the right call.


