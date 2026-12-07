---
tags:
  - fde
  - mycto
  - redteam
model: gemini
group: G1
updated: 2026-12-07
---
# Gemini capability red team: G1

## Section 1: Component assessments

### G1-01 Web portal
- **Claimed:** shared capability "External web hosting, login portal, chat widget, UI components (A7)" · status Needs extension · A-item A7
- **Required capability:**
  - External customer-facing web hosting and ingress on the EC domain for micro-SMB owners (Maria) and operators (Sam) (P1v2#Cards, P7v2#Cards).
  - End-user-direct sign-up and sign-in bound to a micro-SMB customer (not a reseller account), with step-up auth for spend approvals (P7v2#Cards, D-32, D-33).
  - Embedded web chat widget routed through the BFF (`N-11`) rather than direct browser-to-AgentForge thread calls so `tenantRef` stays server-side (D-30).
  - Consent-gated, quarantined file upload for async transcripts (Maria hiring intent) and starter details (P7v2#Cards, ARCH-20).
- **Named CIS component(s):** New external app behind login-portal (GSSO) (CBA also cites WbChat, ext-common-component, exempt-login, file-service) → Fit: Partial (login-portal, WbChat, exempt-login and file-service exist for reseller EC apps, but no approved standard exists for external customer-facing P1 apps and GSSO lacks a micro-SMB end-customer account type).
- **Exists:**
  - `login-portal` / GSSO OAuth2/OIDC sign-in with token rotation and revocation for EC users (Cited: [C54], [C55]).
  - `WbChat` UI component and `ext-common-component` for embedding AgentForge chat in P1 apps (Cited: [C68], [C70]).
  - `exempt-login` public offer-page pattern proven in LEAP agentic renewals (`/external/choose/*`) and verification-code proxy login (Cited: [C71], [C72], [C73], [C74]).
  - `file-service` for upload storage (Cited: [K11]).
- **Missing / unproven:**
  - Missing: approved standard for hosting a new external customer-facing app on P1; LEAP went live as a non-P1 exception (Cited: [C71]; Local doc: common.md#P-42).
  - Missing: micro-SMB end-customer account type and consumer-scale self-signup in GSSO / login-portal; current accounts are EC reseller accounts (Cited: [C54]; Local doc: common.md#P-30, redteam/002-synthesis-platform.md#PLAT-08).
  - Unproven: routing `WbChat` through a custom BFF (`N-11`) instead of direct `ext-common-component` AgentForge thread calls (Local doc: g1.md#Web portal, D-30).
  - Unproven: upload quarantine, malware scanning, and consent-before-persistence enforcement on `file-service` (Local doc: redteam/001-synthesis-arch.md#ARCH-20, g1.md#Security: what must be built (Channels)).
- **End-user-direct covered:** No (GSSO/login-portal accounts are reseller-bound EC accounts and there is no approved external customer-facing P1 hosting standard).
- **Status verdict:** Confirmed Needs extension (primitives exist, but Architecture, External Hosting and Identity/GSSO must approve/extend the external ingress template, end-customer account model, and BFF-backed chat/upload pattern; proof needed).
- **% present:** 50%
- **Extension:** M · 40–70h · builder both (Architecture + External Hosting/Identity 28–44h for approved external P1 ingress template, end-customer login/step-up, and upload quarantine policy; MyCTO pod 12–26h for WbChat-to-BFF proof and shared ingress wiring, excluding 68–104h MyCTO portal UX).
- **Foundry delta:** Worse on end-user-direct: OSDK static hosting + Foundry OAuth for 10k–100k external micro-SMB users ("consumer mode") is unverified and a potential licensing/platform blocker (P6v2#Cards, redteam/002-synthesis-platform.md#PLAT-01).
- **Consistency:** HTML Needs extension / 011 New MyCTO (reuse approved EC hosting, login, UI) / CBA New · A7 → flag: CBA marks New (venture app) and 011 assumes reuse of "approved EC hosting", contradicting P-42 (no standard external P1 app hosting pattern exists).
- **Confidence:** H

### G1-02 Microsoft Teams app
- **Claimed:** shared capability "Bot runtime and publishing" · status Needs extension · A-item none (011 maps to A1/A7)
- **Required capability:**
  - Multi-tenant Teams bot runtime for Sam (operator) and Maria (owner) to chat and receive view-only approval links that open the portal (P7v2#Cards, ARCH-10).
  - Cross-tenant distribution into external micro-SMB M365 tenants TD SYNNEX does not administer (AppSource or guided install) (P7v2#Open items OPEN 2, P-38).
  - Mapping an external customer's Teams Entra user and tenant ID to the MyCTO `tenantRef` and `login-portal` identity (P-39).
- **Named CIS component(s):** AgentForge Teams bot (CBA adds Notification Center TEAMS action buttons) → Fit: Partial (bot runtime and Teams notifications exist, but cross-tenant external publishing and external Teams-user-to-end-customer identity mapping do not).
- **Exists:**
  - `AgentForge Teams Bot` integration route documented (Cited: [C68]).
  - `Notification Center` TEAMS channel with action-button callback API (`PUT /api/channelType/{channelType}/actionalButton`) (Cited: [C67], [K20]).
  - `digital-bridge-bot` precedent for a TD SYNNEX Teams app/bot installed via custom package upload (Cited: [C46], [C69]).
- **Missing / unproven:**
  - Missing: any TD SYNNEX AppSource or Teams Admin Center publishing process for external customer tenants (Cited: [K21]; Local doc: common.md#P-38).
  - Missing: external Teams Entra user + tenant ID mapping to `login-portal` / `tenantRef` (Local doc: common.md#P-39).
  - Unproven: reusing AgentForge's Teams Bot integration for a dedicated multi-tenant MyCTO bot identity routed through `N-11` BFF rather than direct to AgentForge (Local doc: g1.md#Microsoft Teams app, D-30, D-31).
  - Missing (scope conflict): 011 and the Dec 4 review defer Teams from the pilot, yet P7v2 leaves Sam with no Web portal path if Teams is dropped (Local doc: redteam/001-synthesis-arch.md#ARCH-09, redteam/002-synthesis-platform.md#PLAT-11).
- **End-user-direct covered:** No (custom package sideloading fails in micro-SMB tenants without IT admins or with custom apps blocked, and no external user-to-customer identity mapping exists).
- **Status verdict:** Confirmed Needs extension (if kept in MVP: bot runtime exists, but multi-tenant publishing and external identity binding are missing/unproven; note 011 recommends `External / deferred` for the pilot).
- **% present:** 40%
- **Extension:** M · 40–65h · builder both (AI Platform / AgentForge + Identity/GSSO 30–45h for multi-tenant bot hook, external Teams SSO-to-GSSO binding, and AppSource/publishing governance; MyCTO pod 10–20h for BFF routing proof).
- **Foundry delta:** Deferred on Foundry: P6v2 marks Teams as "(later; grey)" via external Teams / Copilot Studio with user OAuth (OPEN 1) and gives Operator a Web portal path.
- **Consistency:** HTML Needs extension / 011 Defer (New MyCTO if selected; maps A1/A7) / CBA Extend · HTML A-item none → flag: 011 defers Teams while HTML/P7v2 keep it in MVP; HTML omits A7 mapping; HTML claims "publishing" as an existing shared capability to extend when no publishing process exists ([K21]).
- **Confidence:** H

### G1-03 Email / mobile push
- **Claimed:** shared capability "Notification service" · status Exists · A-item none (011 maps to A3/A7)
- **Required capability:**
  - Send approval requests, reminders, status, invoice and report notices to external micro-SMB owners (Maria) and operators (Sam) (P1v2#Cards, P7v2#Cards).
  - View-only, single-use, short-lived approval links bound to `gateId + offerHash` that open the portal for signed-in decision (no approve-by-email) (P7v2#Cards, D-33, ARCH-10).
  - Phishing-resistant external sender domain/DMARC and delivery tracing into audit (`N-10`), plus DEV/UAT capture-inbox override (P-40, D-33).
  - Mobile push (deferred to Teams mobile / email in MVP) (D-34, P-41).
- **Named CIS component(s):** Notification Center (CBA adds `mail-service` and exempt-login links) → Fit: Partial (email delivery, topics, and tracing fit well, but the `MOBILE` channel targets TD SYNNEX's internal/reseller Raptor app—Wrong for micro-SMBs—and external SMB sender domain/DMARC plus non-reseller safe link patterns are unproven).
- **Exists:**
  - `Notification Center` supports MAIL, WEBAPP, TEAMS and MOBILE topics with SDK, retention, and `POST /api/channelType/MAIL/notificationTrace` (Cited: [C67], [K20]).
  - `mail-service`, `exempt-login` URL/token utilities, verification-code proxy login, and LEAP test capture-inbox override (Cited: [C71], [C72], [C73], [C74]).
- **Missing / unproven:**
  - Missing: native mobile push for micro-SMB customers; Notification Center `MOBILE` targets the TD SYNNEX Raptor app only (Cited: [C67]; Local doc: common.md#P-41).
  - Missing / unproven: external micro-SMB sender domain, DMARC/SPF, and anti-phishing policy for spend-approval emails; Notification Center's `recipients / custNos` contract is unproven for external end customers without a CIS `custNo` (Cited: [K20]; Local doc: common.md#P-40, P-03).
  - Unproven: restricting `exempt-login` tokens to single-use, offer-hash-bound, view-only access with mandatory signed-in step-up (LEAP's precedent allowed offer choices directly via exempt login) (Cited: [C71], [C72]; Local doc: common.md#D-33).
- **End-user-direct covered:** Partial (email delivery works, but external SMB sender trust/DMARC, non-`custNo` recipient routing, and mobile push are not covered).
- **Status verdict:** Change to Needs extension (HTML claims Exists, but external sender domain/DMARC, non-`custNo` routing proof, and reusable single-use view-only gate-link/step-up controls exceed 16h of config-only work and require Notification Center + Security owner involvement; native mobile push is deferred).
- **% present:** 70%
- **Extension:** S · 16–28h · builder both (Notification Center + Security 14–24h for external sender domain/DMARC, non-`custNo` topic verification, and safe view-only link/step-up standard; MyCTO pod 2–4h for topic onboarding).
- **Foundry delta:** Worse on Foundry: Automate notifications require provisioned Foundry recipients with Viewer access on the automation (cross-tenant history exposure risk and no pre-signup invite channel) unless routed to CIS Notification Center (P6v2#Cards, redteam/002-synthesis-platform.md#PLAT-32).
- **Consistency:** HTML Exists / 011 Configure (plus 14–24h Arch A3/A7) / CBA Extend · HTML A-item none → flag: HTML rates Exists and omits A7, conflicting with CBA (Extend, Partial feasibility) and 011 (14–24h Architecture work for A3/A7 link safety and notification identities).
- **Confidence:** H

### G1-04 Channel gateway (BFF)
- **Claimed:** shared capability "Edge gateway and session binding (A7)" · status Needs extension · A-item A7
- **Required capability:**
  - Single external-facing BFF (`N-11 mycto-channel-bff`) fronting Web portal, Teams bot, and email landing pages behind `login-portal` (P7v2#Cards, D-30).
  - Server-side resolution of `tenantRef` from verified end-customer session (never trusting client-supplied customer IDs) plus consent and step-up checks (P7v2#Cards, D-30, ARCH-01).
  - Edge protections (CSRF, rate limiting, input validation) and `caseId`/`traceId` correlation on all channel requests (g1.md#Security: what must be built (Channels)).
- **Named CIS component(s):** Aggregate Service, external scope (CIS only) → Fit: Partial (Aggregate Service supports External access scope and API composition, but its use as a full multi-channel, session-binding external BFF for micro-SMB end customers is unproven).
- **Exists:**
  - `Dev Studio Aggregate Service` with `External` access scope and engine controls (Cited: [C32], [C33]).
  - `login-portal` OAuth2/OIDC session auth and CSRF/SPY filters on `/public/api` (Cited: [C53], [C55]).
  - Precedent for identity-aware `AGGREGATE` rule on Aggregate Service in AI Gateway (Cited: [C31]).
- **Missing / unproven:**
  - Missing: `N-11 mycto-channel-bff` service and any approved CIS reference pattern for an external end-customer BFF (Local doc: g1.md#New APIs / MCPs, common.md#P-42).
  - Missing: end-customer session-to-`tenantRef` resolution (blocked on GSSO external owner account type and Teams user mapping) (Local doc: common.md#P-30, P-39, redteam/002-synthesis-platform.md#PLAT-08).
  - Unproven: Aggregate Service suitability for full BFF duties (session binding, step-up verification, file-upload proxying, Teams webhook ingress, rate limiting) and whether Aggregate scripts can read CIS Vault secrets directly (Local doc: redteam/002-synthesis-platform.md#PLAT-08, common.md#P-36).
- **End-user-direct covered:** No (session binding currently serves reseller EC accounts; end-customer session binding and Teams-to-portal mapping do not exist).
- **Status verdict:** Confirmed Needs extension (Aggregate Service and login-portal primitives exist, but an external end-customer BFF pattern, session-to-`tenantRef` binding, and script secret access require platform extension and proof; proof needed).
- **% present:** 40%
- **Extension:** M · 40–64h · builder both (Architecture + API Service / Identity 24–40h for external BFF pattern approval, end-customer session-to-`tenantRef` contract, Vault secret binding P-36, and edge controls; MyCTO pod 16–24h for N-11 implementation and cross-tenant negative tests).
- **Foundry delta:** CIS-only component: Foundry omits a separate BFF card; the OSDK app calls Foundry APIs/Actions/Chatbot directly with user OAuth (P6v2#Cards), moving edge-binding risk into OSDK + Foundry SSO (PLAT-01).
- **Consistency:** HTML Needs extension / 011 merged into Web portal (New MyCTO + 28–44h Arch A1/A7/A9) / CBA merged as N-11 inside Web portal (New) · A7 → flag: HTML splits Channel gateway (BFF) into its own row while CBA and 011 fold N-11 into Web portal, creating double-counting risk if hours are summed across rows.
- **Confidence:** H

### G1-05 Ops / Specialist Console
- **Claimed:** shared capability "Case queue and views, Human Task" · status Exists · A-item none
- **Required capability:**
  - Internal web console for TD SYNNEX Ops and specialists to work exception queues, manual fulfilment fallback tasks, internal gate approvals (credit/margin/refund), and on-site dispatch requests (P1v2#Cards, P7v2#Cards, D-36).
  - Case-scoped context view (`N-05` ops slice) and authorized audit-timeline read (`N-10`), with bulk export disabled and staff reads restricted to assigned cases (P7v2#Cards, ARCH-34).
  - Staff SSO via Entra AD with SPY role enforcement, routing all actions back through the Orchestrator rather than writing stores directly (D-36, g1.md#Ops / Specialist Console).
- **Named CIS component(s):** AMIS / MyCIS pages (CBA adds Human Task queues) → Fit: Right (AMIS + Human Task on MyCIS with Entra SSO and SPY roles is the CIS internal work-queue framework, with Digital Bridge Connector Console as precedent).
- **Exists:**
  - `AMIS` page creation and configurable queue columns on MyCIS (Cited: [C48], [C49]).
  - `Human Task` inbox and `human-task-service` create / `bpm-service` complete APIs (Cited: [C13], [C15]).
  - `Digital Bridge Connector Console` as a running AMIS precedent, plus staff sign-in via `GSSO -> Entra AD` with SPY roles (Cited: [C46], [C54]).
- **Missing / unproven:**
  - Unproven: enforcing case-scoped staff read authorization (`tenantGuard` / no bulk export) in AMIS pages so staff cannot read outside assigned cases (Local doc: redteam/001-synthesis-arch.md#ARCH-34, redteam/002-synthesis-platform.md#PLAT-40).
  - Missing (operational, not shared platform): named Ops staffing, SLA, and gate-authority roster for manual fulfilment and exception queues (Local doc: common.md#P-29, P-33, redteam/002-synthesis-platform.md#PLAT-40).
  - Missing (external): on-site dispatch API / US catalogue; remains a manual request form in MVP (Cited: [C82]; Local doc: common.md#P-46, D-41).
- **End-user-direct covered:** N/A (internal TD SYNNEX staff console only; supporting end customers directly is an operational/staffing concern rather than an end-user-facing platform gap).
- **Status verdict:** Confirmed Exists (AMIS, Human Task, MyCIS Entra SSO, and SPY roles exist and are reusable via configuration; building MyCTO's case views, disposition forms, and `N-05`/`N-10` wiring is MyCTO venture-layer work, 52–78h per CBA/011).
- **% present:** 90%
- **Extension:** None · 0–8h · builder MyCIS / AMIS platform (routine queue/page registration and SPY role configuration; the 52–78h of MyCTO screens and actions is venture layer).
- **Foundry delta:** Same: Workshop app + Actions provides equivalent internal queue and case-view primitives (P6v2#Cards; staffing and scoped staff access remain equally unproven per PLAT-40).
- **Consistency:** HTML Exists / 011 New MyCTO (reuse AMIS and Human Task) / CBA Extend · HTML A-item none → consistent (HTML evaluates the shared framework = Exists; 011/CBA evaluate the MyCTO screens built on it).
- **Confidence:** H

### G1-06 Live meeting agent (Future)
- **Claimed:** shared capability "–" · status External / deferred · A-item none
- **Required capability:**
  - Out of MVP scope (P1v2#Cards, P7v2#Cards, D-35); consented async transcript upload in the Web portal covers Maria's hiring-intent capture for MVP.
  - Future capability would require a real-time Teams media bot, Entra app registration, and pre-capture meeting consent (`N-09`).
- **Named CIS component(s):** Not in MVP → Fit: Right (properly deferred out of MVP; no CIS service exists).
- **Exists:**
  - Personal-space `Voice Bots` Teams media-bot prototype exists as precedent only, not a CIS service (Cited: [C75]).
- **Missing / unproven:**
  - Missing: production CIS live-meeting bot service and real-time meeting-consent capture (Cited: [C75]; Local doc: g1.md#Live meeting agent (Future)).
- **End-user-direct covered:** N/A (deferred out of MVP).
- **Status verdict:** Confirmed External / deferred (consistently deferred across P1v2, P6v2, P7v2, 011, and CBA).
- **% present:** 0%
- **Extension:** None · 0h · builder None (deferred; 2–4h in CBA/011 is MyCTO scope-boundary documentation only).
- **Foundry delta:** Same (deferred/grey on P6v2).
- **Consistency:** HTML External / deferred / 011 Defer / CBA Gap (deferred) · HTML A-item none → consistent.
- **Confidence:** H

### G1-07 Shared LLM
- **Claimed:** shared capability "Model access, budgets, Prompt Shield (A5)" · status Exists · A-item A5
- **Required capability:**
  - Unified LLM gateway for all MyCTO agents with approved Azure/Google models, per-agent client IDs and budgets, Prompt Shield and cross-customer guardrails, and AAD log enforcement enabled (P7v2#Cards, D-01, D-06, D-28, D-29).
  - Data-processing, residency, and retention terms covering external micro-SMB end-customer prompts and transcripts (HTML end-user-direct; PLAT-12).
- **Named CIS component(s):** AI Gateway approved models (CBA adds AI Gateway Guardrails) → Fit: Right (AI Gateway + Guardrails is the CIS LLM middleware, though per-agent client issuance, engine-model parity, and external SMB data terms are unproven).
- **Exists:**
  - `CIS AI Gateway` fronting Azure OpenAI, Google, and on-prem models with management, monitoring, and `ai_gateway_log_mcp` logs (Cited: [C9], [C12]).
  - LLM key application process ($50/client/month UAT default, PROD approval path) and Agent Node custom model config (NDP-8333) (Cited: [C11], [C21]).
  - `AI Gateway Guardrails`: Shield Prompt, Analyze Text, custom rules, detection events, alerts, and Cross-Customer Data Access Detection rule (Cited: [C10], [C62]).
- **Missing / unproven:**
  - Unproven: whether AI Gateway can issue client IDs per agent (`ai_df_mycto_*`) rather than per tenant—current practice is per tenant (Cited: [C1], [C9]; Local doc: common.md#P-04).
  - Unproven: model parity across engines (`gemini-2.x/3`, `gpt-4o/4.1-mini` on Agent Node [C4] vs `gpt-5.4-mini / gpt-5.6-terra` on AgentForge [C1]) and sufficient UAT/PROD quota above $50/client/month (Cited: [C1], [C4], [C11]; Local doc: common.md#P-06, P-07, redteam/002-synthesis-platform.md#PLAT-12).
  - Unproven: data-processing/retention terms for external micro-SMB customer data; AAD log enforcement is off by default, allowing TestAs sessions to view prompts unless explicitly enabled (Cited: [C62]; Local doc: common.md#P-37, redteam/002-synthesis-platform.md#PLAT-12).
  - Missing: groundedness guardrail in CIS; requires a separate deterministic claims validator build (Cited: [K19]; Local doc: common.md#D-28, P-35).
- **End-user-direct covered:** No (external end-customer data terms, retention, and default-off AAD log enforcement are unproven/unaddressed).
- **Status verdict:** Change to Needs extension (proof needed: per-agent client ID issuance [P-04], engine-model-quota matrix [P-06/P-07], AAD log enforcement [P-37], and external SMB data terms [PLAT-12] require AI Gateway + Security owner confirmation/extension; EST-13 flags `Reuse` as hiding open proofs).
- **% present:** 70%
- **Extension:** S · 12–24h · builder both (AI Gateway + Security 8–16h for per-agent client issuance proof/extension, model/quota matrix, AAD log enforcement, and external SMB data-terms confirmation; MyCTO pod 4–8h for client/guardrail onboarding).
- **Foundry delta:** Similar gap: AIP model / BYOM enablement, region, quotas, and data terms for external micro-SMB data are equally unproven on Foundry (P6v2 OPEN 3, redteam/002-synthesis-platform.md#PLAT-33).
- **Consistency:** HTML Exists / 011 Configure (with platform proofs + 6–12h Arch A5) / CBA Reuse · A5 → flag: HTML (Exists) and CBA (Reuse) hide open platform proofs (P-04, P-06, P-07, P-37, EST-13) that 011 explicitly flags.
- **Confidence:** H

### G1-08 Compute
- **Claimed:** shared capability "Hosting and deployment" · status Exists · A-item none (011 maps to A5/A9)
- **Required capability:**
  - Managed Kubernetes hosting and CI/CD deployment for MyCTO's orchestrator, BFF, and new APIs (`N-01..N-11`), plus a dedicated Agent Builder / AgentForge tenant (P7v2#Cards, D-02, D-05).
  - Approved environment promotion (DEV -> UAT -> PROD), private egress, supported secret injection, and stateful-workflow rollback for in-flight cases (g1.md#4. 011 platform gaps).
- **Named CIS component(s):** Kubernetes via Dev Studio / OneTool NDP (CBA adds Agent Builder tenant) → Fit: Right (Dev Studio DP/DO + OneTool NDP + Agent Builder tenant is CIS's standard runtime and deployment stack, though the agent engine choice and full external-edge deployment path remain open).
- **Exists:**
  - `Dev Studio` deployment workflow (DP/DO) and `OneTool NDP` binding flow to CIS Kubernetes (Cited: [C23], [C25]).
  - `Agent Builder` multi-tenant runtime supporting AI Workflow and AgentForge (`deer-flow-<tenant>`) engines, with tenant request forms and deployment logs (Cited: [C1], [C8]).
  - Platform metrics in `Grafana / VictoriaMetrics` (Cited: [C20]).
- **Missing / unproven:**
  - Unproven: which agent engine (AI Workflow Agent Node vs AgentForge/DeerFlow) is approved for each MyCTO agent—marked `OPEN 5` on P7v2 (Local doc: common.md#P-05, P7v2#Open items OPEN 5).
  - Unproven: full production landing zone for MyCTO's external edge + application services + in-flight stateful workflow rollback, private egress, and secret injection (Local doc: g1.md#4. 011 platform gaps, redteam/003-synthesis-estimates.md#EST-13).
  - Missing: pre-deploy local testing in Agent Builder (Test works only post-deploy in DEV/UAT) (Cited: [C8]; Local doc: common.md#P-11).
- **End-user-direct covered:** N/A (internal compute/hosting infrastructure; external ingress is assessed under G1-01 and G1-04).
- **Status verdict:** Change to Needs extension (proof needed: K8s + Dev Studio + Agent Builder exist, but engine choice [P-05], external-edge landing zone, secret injection, and stateful-workflow rollback are unproven; EST-13 flags `Reuse` as hiding open proofs).
- **% present:** 80%
- **Extension:** S · 12–24h · builder both (Platform / Dev Studio / SRE 8–16h to confirm agent engine landing zone, private egress, secret injection, and stateful rollback; MyCTO pod 4–8h for tenant request and promotion setup).
- **Foundry delta:** Simpler on compute: Foundry Functions + AIP Logic host agent logic as managed logical capabilities without K8s deployment or a dual-engine choice (P6v2#Cards).
- **Consistency:** HTML Exists / 011 Configure (Extend shared if unsupported; maps A5/A9) / CBA Reuse · HTML A-item none → flag: HTML (Exists, no A-item) and CBA (Reuse, 4–8h) understate the open engine choice (P-05) and landing-zone proofs flagged in 011 and EST-13.
- **Confidence:** H

### G1-09 MyCTO Agent (router)
- **Claimed:** shared capability "Conversational agent runtime" · status Exists · A-item none (011 maps to A1/A5/A9)
- **Required capability:**
  - Conversational front-door agent talking directly to non-technical micro-SMB owners (Maria) and operators (Sam), classifying intent and explaining proposals from orchestrator-provided context slices (P1v2#Cards, P7v2#Cards).
  - Multi-turn conversation memory keyed by `tenantRef + conversationId`, emitting `mycto.intent.submitted` events (`N-02`) without directly writing cases or calling business tools (P7v2#Conventions, g1.md#MyCTO Agent (router)).
  - Correlated async reply path returning Orchestrator/journey-agent results to the active chat turn with timeout, duplicate, and late-result handling (P7v2#Open items OPEN 24).
- **Named CIS component(s):** Agent Builder agent + Skills (CBA adds AI Workflow Routing Pattern + Redis memory) → Fit: Right (Agent Builder + AI Workflow Routing Pattern + Redis memory is the CIS conversational runtime, though engine selection and correlated async reply handling are open).
- **Exists:**
  - `Agent Builder` multi-tenant agent runtime with Skills, deployment approval, and Activity Logs (Cited: [C8]).
  - `AI Workflow` Routing Pattern (`{agent_id, confidence, reason}`), deterministic post-AI validation, and Flagship Agent Redis memory (`loadAgentMemory`/`addAgentMemory`, 12h default) (Cited: [C2], [C3]).
  - `CIS AI Troubleshooting Agent` precedent running a Teams bot on AgentForge (Cited: [C24]).
- **Missing / unproven:**
  - Unproven: agent engine choice (`AI Workflow` vs `AgentForge`) and correlated reply path from Orchestrator back to the chat turn (`OPEN 5`, `OPEN 24`) (Local doc: P7v2#Open items OPEN 5, OPEN 24, common.md#P-05).
  - Unproven: per-agent AI Gateway client ID (`ai_df_mycto_router`) and `tenantRef`-isolated Redis memory keying for external micro-SMB end customers (Local doc: common.md#P-03, P-04, P-12).
  - Missing (architecture): no drawn context-slice delivery path into MyCTO Agent on P1v2/P7v2 (Local doc: redteam/001-synthesis-arch.md#ARCH-23).
- **End-user-direct covered:** Partial (conversational runtime handles natural-language dialogue, but non-reseller `tenantRef` memory isolation and external data retention are unproven).
- **Status verdict:** Change to Needs extension (proof needed: conversational runtime exists, but correlated async reply handling [OPEN 24], engine choice [OPEN 5], per-agent identity [P-04], and `tenantRef`-scoped memory require platform confirmation/extension; 011 allocates 8–14h Architecture for A1/A5/A9 runtime entry and checks).
- **% present:** 80%
- **Extension:** S · 12–24h · builder both (AI Platform / Architecture 8–14h for runtime entry, engine/identity proof, and correlated-reply contract; MyCTO pod 4–10h for `tenantRef`-keyed Redis memory proof, excluding 32–50h MyCTO intent/prompt build).
- **Foundry delta:** Different risk: AIP Chatbot (Chatbot Studio) provides conversational runtime and function tools, but Chatbot tool confirmation is not owner-bound approval and does not cover function tools, leaving proposal-only enforcement unproven (P6v2#Cards, redteam/002-synthesis-platform.md#PLAT-30).
- **Consistency:** HTML Exists / 011 New MyCTO (on existing runtime + 8–14h Arch A1/A5/A9) / CBA Extend · HTML A-item none → flag: HTML rates Exists and omits A5, hiding OPEN 5, OPEN 24, P-04, and 011's Architecture allocation.
- **Confidence:** H

### G1-10 Workflow Orchestrator
- **Claimed:** shared capability "Agent orchestration and routing, durable workflow, dedupe, timeouts, sole writer (A2)" · status Needs extension · A-item A2
- **Required capability:**
  - Deterministic state machine and sole writer for all MyCTO cases, gates, and downstream connector writes (no LLM in orchestrator) (P1v2#Cards, P7v2#Cards, D-08, D-14, D-17).
  - Dynamic agent dispatcher (`intent -> agent`, called on demand via AgentForge or deterministic workflow step) with correlated reply handling (P7v2#Cards, P7v2#Open items OPEN 24).
  - Durable multi-day case state (`N-01 mycto-case-service`, `N-02` versioned events) because parking Human Tasks for multi-day waits is explicitly prohibited (D-04, [C14]).
  - Outbox/consumer deduplication, at-least-once idempotent execution, timeouts, controlled replay, and unknown-outcome reconciliation before retry (A2 definition, ARCH-02).
  - Immutable offer-hash-bound approval tokens with single consumption, revalidation at execute, and approve/decline/revision race protection (ARCH-13).
- **Named CIS component(s):** Dev Studio Workflow + Schedule + Decision Rules (CBA adds Human Task + Dev Studio Events + new `N-01 mycto-case-service`) → Fit: Partial (BPM Workflow, Events, Schedule, Decision Rules, and Human Task exist as primitives, but CIS has no case-state/agent-orchestration service [K7], multi-day human-task waits are banned [C14], and the durable outbox/reconciliation/replay/gate spine does not exist as a shared capability).
- **Exists:**
  - `Dev Studio Workflow (BPM)` + `Human Task` node + `human-task-service` create / `bpm-service` complete APIs (Cited: [C13], [C15]).
  - `Dev Studio Events` triggering workflows/aggregates, `Schedule` cron workflows, and alert-mail governance (Cited: [C16], [C17], [C18]).
  - `WE_ScriptHelper.getThreadIdForAgentForge` / `waitResultForAgentForge` for calling AgentForge from workflow scripts (Cited: [C6]).
  - `CIS Event Driven Guide` MySQL outbox and idempotent-consumer guidance, plus Agent Bridge UAT quote-approval outbox precedent (Cited: g1.md#4. 011 platform gaps, g1.md#5. 011 dispositions).
  - `log-service /api/traces/{traceId}` for workflow/event trace correlation (Cited: [C19]).
- **Missing / unproven:**
  - Missing: CIS case-state or agent-orchestration service (`N-01 mycto-case-service` and `N-02 mycto.*` event contracts are net-new builds) (Cited: [K7]; Local doc: common.md#D-04, g1.md#New APIs / MCPs).
  - Missing: packaged durable AI workflow execution pattern (A2) covering versioned events, consumer dedupe, durable operation records, unknown-outcome reconciliation, controlled replay, and in-flight upgrade/resume (Local doc: g1.md#3. 011 definitions, g1.md#4. 011 platform gaps, redteam/001-synthesis-arch.md#ARCH-02).
  - Missing / unproven: atomic exact-offer approval-to-execute binding, single consumption, and concurrent approve/decline/revision race handling (Local doc: redteam/001-synthesis-arch.md#ARCH-13).
  - Unproven: conversational dispatch wait limits and correlated reply path (`OPEN 24`), and Human Task volume scaling at micro-SMB volume (Local doc: P7v2#Open items OPEN 24, g1.md#Workflow Orchestrator).
- **End-user-direct covered:** Partial (internal orchestrator, but micro-SMB direct volume forbids parked human-task workflows [C14] and approval gates must bind to external end-customer identities).
- **Status verdict:** Confirmed Needs extension (Dev Studio BPM/Events/Schedule/Decision Rules/Human Task are real primitives, but building `N-01` and the A2 durable outbox/reconciliation/replay/gate spine is a large shared extension bordering on New shared build).
- **% present:** 40%
- **Extension:** M · 82–120h · builder both (Architecture + Workflow/Event Platform 82–116h per 011 for A2/A3 shared case-execution pattern, outbox, approvals, retry/replay, and unknown-outcome reconciliation; MyCTO pod builds 34–52h journey state/step rules and deadlines).
- **Foundry delta:** Different mechanics, similar gaps: Automate + Action types + Functions uses immutable Approval objects, but Automate runs as its owner (approval-to-execution identity split, PLAT-06), staged proposals expire in 24h, and Function -> AIP Logic conversational dispatch is unproven (P6v2 OPEN 4, OPEN 17).
- **Consistency:** HTML Needs extension / 011 New MyCTO + 82–116h Arch A2/A3 / CBA Extend + New API N-01 · A2 → consistent in direction, though CBA's `Extend` understates that `N-01` and the A2 recovery spine are net-new builds.
- **Confidence:** H

### G1-11 Exception Resolution agent
- **Claimed:** shared capability "Exception classification, escalation, resume" · status Exists · A-item none (011 maps to A2/A8)
- **Required capability:**
  - Classify operational failures (credit, margin, API failure, shipment slip, payment mismatch) and build case-scoped escalation payloads (P1v2#Cards, P7v2#Cards, g1.md#Exception Resolution agent).
  - Recommend (never directly execute) whitelisted idempotent retries through the Orchestrator, keeping LLM judgement off unknown-outcome money-moving retries (ARCH-06).
  - Escalate to the correct gate authority via Human Task / Ops Console and resume workflow on clearance with deterministic gate re-verification (P7v2#Cards, ARCH-06).
- **Named CIS component(s):** AI Workflow classifier + Human Task → Fit: Right (AI Workflow + Human Task + Troubleshooting/RCA precedents fit the runtime primitives, though the shared policy-safe retry and manual-takeover pattern is not packaged).
- **Exists:**
  - `AI Workflow` Agent Node classification patterns and `CIS AI Troubleshooting Agent` / `alert-center RCA agent` precedents (Cited: [C1], [C2], [C24]).
  - `Human Task` creation and completion APIs (`human-task-service`, `bpm-service`) (Cited: [C13], [C15]).
- **Missing / unproven:**
  - Missing: reusable shared pattern (A2/A8) for deterministic failure-class retry whitelisting, manual takeover, evidence packaging, and gate re-verification on resume (Local doc: redteam/001-synthesis-arch.md#ARCH-06, g1.md#6. 011 ownership allocation).
  - Missing (operational): defined gate-authority roster per exception type (Local doc: g1.md#Exception Resolution agent, common.md#P-33).
  - Missing (controls): P1v2/P7v2 omit governance badges (5, 6, 8) and LLM line on Exception Resolution agent despite LLM classification and retry authority risk (Local doc: redteam/001-synthesis-arch.md#ARCH-06).
- **End-user-direct covered:** N/A (internal exception triage and Ops escalation only).
- **Status verdict:** Change to Needs extension (HTML claims Exists, conflating raw AI Workflow + Human Task primitives with a ready-to-use classification/escalation/resume capability; 011 allocates 18–28h of Architecture A2/A8 work for the shared manual-takeover, policy-safe retry, and evidence pattern, and ARCH-06 flags LLM-driven retry as a High-severity risk).
- **% present:** 60%
- **Extension:** S · 18–28h · builder both (Architecture + Workflow Platform 18–28h per 011 for A2/A8 manual takeover, policy-safe retry whitelist, and evidence pattern; MyCTO pod builds 22–36h MyCTO failure classes and runbooks).
- **Foundry delta:** Same: AIP Logic + Workshop + Actions provides equivalent classification and human-queue primitives, with the same ARCH-06 retry/authority separation gap (P6v2#Cards).
- **Consistency:** HTML Exists / 011 New MyCTO + 18–28h Arch A2/A8 / CBA Extend · HTML A-item none → flag: HTML claims Exists with no A-item, contradicting 011's 18–28h Architecture A2/A8 allocation and ARCH-06.
- **Confidence:** H

### G1-12 Onboarding & Discovery agent
- **Claimed:** shared capability "Agent skill runtime; M365 discovery reads" · status Exists · A-item none (011 maps to A1/A7)
- **Required capability:**
  - Consented micro-SMB sign-up: create/link the end-customer record in CIS/ECX and Stellr, and guide the SMB Global Admin to accept GDAP + CSP relationship with TD SYNNEX (P1v2#Cards, P7v2#Cards, ARCH-08, P-24, P-47).
  - Enforce consent check (`N-09`) before any tenant read and handle restricted bootstrap state before link/GDAP/consent exist (D-24, ARCH-32).
  - Discover customer M365 tenant inventory (users, licences, groups, devices) and return a tenant-profile proposal to the Orchestrator (P7v2#Cards, g1.md#Onboarding & Discovery).
- **Named CIS component(s):** Agent Builder Skill (relying on M365 connector / Stellr / `MicrosoftApiProxy` for discovery reads) → Fit: Partial (Agent Builder Skill is Right for the agent shell, but "M365 discovery reads" and direct SMB onboarding/linking are incomplete/missing as a shared capability).
- **Exists:**
  - `Agent Builder` agent template + Skills + MCP binding model (Cited: [C8]).
  - `Stellr` (`digital-bridge-service`) user, licence, group, seat, and GDAP APIs exercised in UAT for reseller-managed tenants (Cited: [C44], [C45], [C76], [C77]).
  - `MicrosoftApiProxy` Graph routes for users, groups, role assignments, and secure score (Cited: [C39]).
- **Missing / unproven:**
  - Missing: any existing CIS M365 tenant-discovery service or agent ("No CIS build for M365 tenant discovery found in Confluence") (Local doc: g1.md#Onboarding & Discovery).
  - Missing: Intune managed-device / Autopilot discovery APIs—neither Stellr nor `MicrosoftApiProxy` exposes a `deviceManagement` route (Cited: [C39], [K14], [X1]; Local doc: common.md#P-23).
  - Missing: direct micro-SMB end-customer identity, CIS/ECX account create/link, and Stellr customer record creation under an undecided commercial account model (Local doc: common.md#P-03, P-21, P-30, P-47, redteam/001-synthesis-arch.md#ARCH-08).
  - Unproven: Stellr GDAP creation reliability (`create_cloud_microsoft_gdap_relationship` failed all happy-path tests in 2026-09-02 UAT before passing later with different test data) and bootstrap state before link/GDAP/consent are verified (Cited: [C45]; Local doc: common.md#P-22, redteam/001-synthesis-arch.md#ARCH-32).
- **End-user-direct covered:** No (direct SMB sign-up, end-customer record creation/linking, and non-technical SMB owner GDAP acceptance without a reseller are missing/unproven).
- **Status verdict:** Change to Needs extension (HTML claims Exists for "Agent skill runtime; M365 discovery reads", but M365 discovery lacks Intune device routes [P-23], no CIS tenant-discovery build exists, and direct SMB onboarding/linking lacks end-customer identity/account contracts [P-03, P-30, P-47, ARCH-08]; CBA rates Feasibility Partial).
- **% present:** 50%
- **Extension:** S · 16–30h · builder both (Architecture + Identity/Stellr 8–14h per 011 for A1/A7 end-customer identity and onboarding authority pattern; API Service team 8–16h for Intune/device Graph discovery routes—note connector implementation is in G2-06; MyCTO pod builds 16–26h onboarding flow).
- **Foundry delta:** Same core gaps: OSDK + Functions replaces Agent Builder Skill, while ECX customer create/link, accepted GDAP, and Intune device reads remain open prerequisites (P6v2 OPEN 7, ARCH-08).
- **Consistency:** HTML Exists / 011 New MyCTO + Extend shared if identity/linking missing (8–14h Arch A1/A7) / CBA Extend (Partial feasibility) · HTML A-item none → flag: HTML rates Exists and drops A1/A7 despite CBA Partial feasibility, missing Intune routes (P-23), and unsolved end-customer onboarding/linking (P-03, P-30, P-47).
- **Confidence:** H

### G1-13 Advisor & Configure agent
- **Claimed:** shared capability "Catalog and pricing reads; recommendation runtime" · status Exists · A-item none (011 maps to A4/A5/A6)
- **Required capability:**
  - Recommend hardware + cloud bundles (Maria) and M365 seat reductions respecting renewal terms (Sam) with verified explanations (P1v2#Cards, P7v2#Cards).
  - Read-only catalog and end-user sell-price lookups filtered strictly to products TD SYNNEX has vendor resale rights to sell directly to micro-SMBs, never exposing reseller buy price, margin, or unapproved SKUs (D-40, P-44, PLAT-29).
  - Return structured proposals to the Orchestrator without creating quotes or orders (P7v2#Cards, g1.md#Advisor & Configure).
- **Named CIS component(s):** Agent Builder Skill (CBA cites `mdm_mcp_server`, `price_mcp_server`, `dbg_mcp_server`) → Fit: Partial (Agent Builder Skill runtime and reseller catalog MCPs exist, but `price_mcp_server` is UAT-only, pricing is reseller buy-price rather than end-user sell-price, and no vendor direct-resale-rights API or allow-list exists).
- **Exists:**
  - `Agent Builder` template + Skills + MCP binding model (Cited: [C8]).
  - `Flagship Agent` `searchProducts` + disambiguation and `PartnerFirst-Commerce` discover -> configure/quote precedents (Cited: [C1], [C3]).
  - Business MCP servers: `mdm_mcp_server` (PROD), `dbg_mcp_server` (PROD), and `price_mcp_server` (UAT only) (Cited: [C9]).
- **Missing / unproven:**
  - Missing: vendor direct-resale-rights API or approved direct-sale SKU list; forces a manual allow-list decision rule (Cited: [K25]; Local doc: common.md#D-40, P-44, redteam/002-synthesis-platform.md#PLAT-29).
  - Missing / unproven: end-user micro-SMB sell-price model (CIS pricing is reseller-scoped) and `price_mcp_server` PROD availability (currently UAT only) (Cited: [C9]; Local doc: g1.md#Advisor & Configure, common.md#P-21).
  - Unproven: groundedness / deterministic claims validation ensuring recommended specs and prices match authoritative sources (Local doc: common.md#D-28, P-35).
- **End-user-direct covered:** No (CIS catalog/pricing APIs are reseller-facing with no end-user sell-price model and no direct-resale-rights filter).
- **Status verdict:** Change to Needs extension (HTML claims Exists for "Catalog and pricing reads; recommendation runtime", but `price_mcp_server` is UAT-only, end-user sell pricing and vendor resale-rights filtering do not exist [K25, PLAT-29], and 011 allocates 10–18h Architecture A4/A5/A6 for trusted reads, provenance, and tool scoping).
- **% present:** 60%
- **Extension:** S · 16–30h · builder both (Architecture + Commerce/Pricing 10–18h per 011 for A4/A5/A6 trusted reads, provenance, tool scoping, and `price_mcp_server` PROD promotion; Vendor Mgmt / Commerce 6–12h for direct-resale allow-list contract; MyCTO pod builds 30–46h bundle rules and advice).
- **Foundry delta:** Same core gaps: AIP Logic + Functions replaces Agent Builder Skill, while end-user sell pricing and vendor resale-rights filtering remain missing (P6v2 omits resale rights from Open items per PLAT-29).
- **Consistency:** HTML Exists / 011 New MyCTO + 10–18h Arch A4/A5/A6 / CBA Extend · HTML A-item none → flag: HTML rates Exists and omits A4/A5/A6 despite UAT-only pricing MCP, missing direct-resale rights (P-44, PLAT-29), and 011's Architecture allocation.
- **Confidence:** H

### G1-14 Transact
- **Claimed:** shared capability "Deterministic workflow step; quote and order APIs" · status Exists · A-item none (011 maps to A2/A3/A6)
- **Required capability:**
  - Deterministic workflow step (no LLM) preparing priced quotes/orders for owner approval (P1v2/P7v2) and executing approved order release (Maria: `acpop-service` CPO) or subscription renewal/seat change (Sam: Stellr) idempotently with gate-token/offer-hash verification and read-back confirmation (P7v2#Cards, D-08, D-17, D-20).
  - Execute quotes and orders for a direct micro-SMB end customer rather than a reseller (HTML end-user-direct, P-21).
- **Named CIS component(s):** Dev Studio Workflow (deterministic) (relying on `acpop-service` CPO, `order-service`, `order-highway`, and Stellr via Commerce adapter) → Fit: Partial (Dev Studio deterministic workflow and reseller-scoped order/subscription APIs exist, but quote-write contracts are unverified/broken on MCP, Stellr write tools had UAT reliability failures, and all commerce APIs are reseller-scoped with no end-customer account model).
- **Exists:**
  - `Dev Studio Workflow` deterministic step pattern keeping LLMs off the money path (Cited: [C3], [C13]; Local doc: common.md#D-08).
  - `acpop-service` CPO (`/api/cpo/create/flow`, `/api/cpo/{cpoId}/poToSo` with `CREATE_PO` lock), `order-service` create/validate, `order-highway` batch order creation, and `Stellr` subscriptions (`create`, `changeSeats`, `renew`) (Cited: [K4], [K13], [C44]).
  - `PENDING_APPROVAL` quote-card precedent in Flagship Agent (Cited: [C3], [C22]).
- **Missing / unproven:**
  - Missing: direct end-customer commercial account model—Digital Bridge, Stellr, and Partner API inject a reseller account from the reseller token (`{resellerNo}`), and Ion APIs may not distinguish reseller vs end-customer orders (Cited: [C44], [C50], [X1]; Local doc: common.md#P-21, P-47).
  - Unproven: `acpop-service` quote-write contract, auth, and bundle support for end-customer quotes; MCP `update_quote` failed in UAT (`BUG-QT-02`) and `create_quote` is absent from the published 53-tool list (Cited: [C44], [C45]; Local doc: common.md#P-28, redteam/002-synthesis-platform.md#PLAT-28).
  - Unproven: Stellr write reliability (`assign_cloud_microsoft_user_licenses` and `renew_cloud_subscription` had 0% happy-path in 2026-09-02 UAT before passing later) and unknown-outcome read-back (Cited: [C45]; Local doc: common.md#P-22, ARCH-02).
  - Inconsistent scope: P1v2/P7v2 define Transact as "prepares quote and order for approval" (proposal-only), whereas CBA defines Transact as Step 5 releasing the approved order (Local doc: P7v2#Cards vs g1.md#Transact, ARCH-12).
- **End-user-direct covered:** No (all underlying quote, order, and subscription APIs are reseller-scoped; direct micro-SMB commercial account, payment method, and invoicing are unsolved).
- **Status verdict:** Change to Needs extension (HTML claims Exists for "Deterministic workflow step; quote and order APIs", contradicting reseller-only commerce APIs [P-21], unverified quote-write contracts [P-28, PLAT-28], Stellr write reliability [P-22], and 011's 10–14h Architecture A2/A3/A6 allocation for safe execution boundaries).
- **% present:** 50%
- **Extension:** S · 10–20h · builder both (Architecture + Commerce/Stellr 10–14h per 011 for A2/A3/A6 safe execution boundary and quote-write verification—excluding N-08 Commerce adapter in G2-08 and commercial account model in G3-10; MyCTO pod builds 6–10h workflow binding).
- **Foundry delta:** Same core gaps: Functions (proposal-only; Orchestrator runs Action + webhook) replaces Dev Studio Workflow, with the same missing pre-approval Create Quote Action (PLAT-28) and reseller-only commerce APIs (P-21).
- **Consistency:** HTML Exists / 011 New MyCTO + 10–14h Arch A2/A3/A6 / CBA Extend · HTML A-item none → flag: HTML rates Exists and omits A2/A3/A6 despite unsolved end-customer commerce rails (P-21), unverified quote writes (PLAT-28), and role contradiction between P7v2 (prepares quote) and CBA (submits order).
- **Confidence:** H

### G1-15 Proactive Monitor
- **Claimed:** shared capability "Scheduled detection and rules" · status Exists · A-item none (011 maps to A1/A2/A6)
- **Required capability:**
  - Scheduled per-tenant detection spotting unused M365 seats (Sam: unassigned seats and assigned-but-idle per-user activity) and hiring-intent signals (Maria), opening a case via `N-02` (P1v2#Cards, P7v2#Cards, P-10, P-26).
  - Run under a non-interactive scheduled/service identity that binds `tenantRef` per tenant without a user session, while enforcing consent (`N-09`) and customer-selected areas of help before nudging SMBs directly (ARCH-01, ARCH-36).
- **Named CIS component(s):** Dev Studio Schedule + Decision Rules (CBA adds Agent Node for wording) → Fit: Partial (Schedule and Decision Rules exist for cron/rule execution, but per-user M365 activity routes, hiring-intent signals, and multi-tenant scheduled service-identity propagation are missing).
- **Exists:**
  - `Dev Studio Schedule` cron workflows (e.g. NDP-9260) and alert-mail governance (Cited: [C18]).
  - `Dev Studio Decision Rules` versioned rule engine (Cited: [C34], [C58]).
  - `Stellr` acquired-vs-assigned seat counts (covers unassigned seats only, not per-user inactivity) (Cited: [C44], [X1]).
  - `alert-center RCA agent` in `devops-ai` tenant as precedent for alert reasoning (Cited: [C1]).
- **Missing / unproven:**
  - Missing: per-user M365 last-activity route for Sam's assigned-but-idle detection—`MicrosoftApiProxy` only exposes partner-level aggregate usage (`M365_getUsageCurrent`), Stellr lacks activity data, and Graph `signInActivity` requires Entra P1 + new outbound routes + unconcealed reports (Cited: [C39], [C44]; Local doc: common.md#P-26, redteam/002-synthesis-platform.md#PLAT-16).
  - Missing: any automated signal source for Maria's hiring intent (falls back to conversational/transcript upload in MVP) (Local doc: common.md#P-10).
  - Missing / unproven: non-interactive scheduled/service identity propagating `tenantRef` safely across per-tenant batch runs (Local doc: redteam/001-synthesis-arch.md#ARCH-01, g1.md#6. 011 ownership allocation).
  - Missing: capturing and enforcing customer-selected areas of help / opt-in preferences before monitoring or nudging an SMB directly (Local doc: redteam/001-synthesis-arch.md#ARCH-36).
- **End-user-direct covered:** No (nudging micro-SMBs directly requires per-tenant opt-in preferences, scheduled `tenantRef` service identity, and per-user M365 activity data—none covered today).
- **Status verdict:** Change to Needs extension (HTML claims Exists for "Scheduled detection and rules", covering only the bare cron/rules engine while omitting scheduled multi-tenant service identity [ARCH-01], per-user activity routes [P-26/PLAT-16], and 011's 12–20h Architecture A1/A2/A6 allocation; CBA rates Feasibility Partial and Confidence Low).
- **% present:** 50%
- **Extension:** S · 16–30h · builder both (Architecture + Platform 12–20h per 011 for A1/A2/A6 scheduled identity, event, and provider-read contract; API Service team 4–10h for outbound Graph reports route if assigned-but-idle is in scope; MyCTO pod builds 20–36h seat rules and nudge policy).
- **Foundry delta:** Same core gaps: Automate (scheduled) + Functions replaces Dev Studio Schedule + Decision Rules, with the same missing per-user activity route (PLAT-16) and Automate service-owner identity issue (PLAT-06).
- **Consistency:** HTML Exists / 011 New MyCTO + conditional shared connector + 12–20h Arch A1/A2/A6 / CBA Extend (Partial feasibility, Low conf) · HTML A-item none → flag: HTML rates Exists and omits A2, conflicting with CBA (Partial feasibility, Low confidence), 011 (12–20h Architecture A1/A2/A6), and PLAT-16/ARCH-01.
- **Confidence:** H

## Section 2: A-item assessments

### A2 Durable AI workflow execution: agent orchestration and routing
- **Claimed:** shared capability "Durable AI workflow execution: agent orchestration and routing" · status unstated in A-table (mapped component G1-10 = Needs extension) · owner Architecture + Workflow/Event Platform
- **Required capability:**
  - Package the supported CIS workflow/outbox pattern with versioned events, consumer deduplication, durable operation records, timeouts, controlled replay, handoff, and recovery on deployment (g1.md#3. 011 definitions).
  - Define how adapter outcomes reconcile before retry so a lost downstream response or duplicate/out-of-order event applies one authorized change and shows reconciled state after restart (g1.md#4. 011 platform gaps, ARCH-02).
  - Support dynamic agent dispatch with correlated replies (`OPEN 24`) and exact-offer approval-to-execute binding with single consumption and race protection (P7v2#Cards, ARCH-13).
- **Named CIS component(s):** Dev Studio Workflow (BPM) + Dev Studio Events + Schedule + Decision Rules + Human Task + new `N-01 mycto-case-service` → Fit: Partial (BPM, Events, Schedule, Decision Rules, and Human Task exist as raw primitives, plus MySQL outbox guidance, but CIS has no packaged durable case-state, agent-orchestration, or outcome-reconciliation framework [K7]).
- **Exists:**
  - `Dev Studio Workflow (BPM)`, `Human Task`, `Dev Studio Events`, `Schedule`, and `Decision Rules` (Cited: [C13], [C15], [C16], [C17], [C18], [C58]).
  - `WE_ScriptHelper` AgentForge invocation from workflow scripts and `log-service` trace correlation (Cited: [C6], [C19]).
  - `CIS Event Driven Guide` MySQL outbox / idempotent-consumer guide and Agent Bridge UAT quote-approval outbox precedent (Cited: g1.md#4. 011 platform gaps, g1.md#5. 011 dispositions).
- **Missing / unproven:**
  - Missing: any CIS case-state or agent-orchestration service (`N-01`, `N-02`) (Cited: [K7]; Local doc: common.md#D-04).
  - Missing: packaged durable operation records, unknown-outcome reconciliation before retry, controlled replay, stateful in-flight rollback/upgrade, and policy-safe exception retry pattern (Local doc: g1.md#4. 011 platform gaps, redteam/001-synthesis-arch.md#ARCH-02, ARCH-06).
  - Missing / unproven: atomic offer-bound approval-to-execute lifecycle with single consumption and concurrent race handling (Local doc: redteam/001-synthesis-arch.md#ARCH-13).
  - Unproven: conversational dispatch wait limits and correlated reply path (`OPEN 24`) (Local doc: P7v2#Open items OPEN 24).
- **End-user-direct covered:** Partial (HTML A-table leaves End-user-direct blank `–`, missing that micro-SMB direct scale bans parked human-task workflows [C14] and requires external end-customer identity binding on approval gates and scheduled per-tenant runs).
- **Status verdict:** Change to New shared build (vs mapped G1-10 Needs extension: while Dev Studio primitives exist, [K7] confirms no durable AI case-orchestration, outbox-reconciliation, or replay layer exists in CIS; A2 must be built once as a new product-independent shared framework).
- **% present:** 30%
- **Extension:** L · 130–190h · builder both (Architecture + Workflow/Event Platform 100–144h across Orchestrator 82–116h + Exception 18–28h, overlapping with G1-10/G1-11/G1-14/G1-15; MyCTO pod 30–46h for first-proof renewal recovery and duplicate/missing-callback test harness).
- **Foundry delta:** Different primitives, similar build: Automate + Actions + Functions + Ontology write-intent records still lack proven approval-to-execution service identity (PLAT-06), unknown-outcome reconciliation (ARCH-02), and conversational Function -> AIP Logic dispatch (P6v2 OPEN 17).
- **Consistency:** HTML A-table omits status and maps only G1-10 (Needs extension) / 011 maps A2 across Orchestrator, Proactive, Transact, Exception, Commerce adapter / CBA Extend + New API N-01 → flag: HTML narrows A2 to one row and blanks out End-user-direct, understating that A2 is a net-new shared build spanning five components.
- **Confidence:** H

### A5 AI runtime, model and tool control
- **Claimed:** shared capability "AI runtime, model and tool control" · status unstated in A-table (mapped component G1-07 = Exists) · owner AI/MCP Gateway + Dev Studio + Security
- **Required capability:**
  - Standard runtime provisioning, environment and model entitlements, workload-scoped tool allow-lists, a governed read/write boundary, approved secret binding, budgets, processing constraints, and guardrail coverage across all input paths (g1.md#3. 011 definitions).
  - Per-call end-customer (`tenantRef`) binding on tools so no workload can reach unapproved tools or another customer's data (HTML A-table End-user-direct, g1.md#3. 011 definitions).
- **Named CIS component(s):** AI Gateway + Guardrails + Agent Builder / AgentForge + MCP Framework / MCP Gateway + CIS Vault → Fit: Partial (individual components exist, but they are not yet proven as one unified production policy stack with per-agent identities, end-customer `tenantRef` tool binding, script secret access, and external SMB data terms).
- **Exists:**
  - `AI Gateway` + `Guardrails` (Prompt Shield, custom cross-customer rule, budgets, request logs) (Cited: [C9], [C10], [C11], [C12], [C62]).
  - `Agent Builder` multi-tenant runtime, Skills, deployment approval, and Activity Logs (Cited: [C8]).
  - `MCP Framework` with `parameterHandler` (`custNo` from `UserInfo`) and `outputSchema`, plus `CIS Vault` (Cited: [C9], [C56], [C57]).
- **Missing / unproven:**
  - Unproven: per-agent AI Gateway and MCP client ID issuance (`P-04`; currently per-tenant) and engine-model-quota matrix across AI Workflow vs AgentForge (`P-05`, `P-06`, `P-07`, `PLAT-12`) (Cited: [C1], [C4], [C9], [C11]).
  - Missing: end-customer `tenantRef` binding in MCP `parameterHandler` (today injects reseller `custNo`, not end-customer scope) (Cited: [C9]; Local doc: common.md#P-03, redteam/001-synthesis-arch.md#ARCH-01).
  - Unproven / missing: AAD log enforcement is off by default (`P-37`), external SMB data-processing terms are unproven (`PLAT-12`), groundedness guardrail does not exist (`P-35`, [K19]), and Dev Studio Aggregate script Vault access is undocumented (`P-36`) (Cited: [C62], [K19]).
- **End-user-direct covered:** No (MCP `parameterHandler` binds reseller `custNo` rather than micro-SMB `tenantRef`; external end-customer data terms and AAD log enforcement are unproven/off by default).
- **Status verdict:** Change to Needs extension (vs mapped G1-07 Exists: core gateway/runtime/MCP pieces exist, but per-agent client issuance, `tenantRef` tool binding, AAD log enforcement, model/quota parity, and script secret binding require platform extensions and production proofs).
- **% present:** 60%
- **Extension:** M · 50–90h · builder both (AI/MCP Gateway + Dev Studio + Security 35–60h for per-agent client issuance, `tenantRef` `parameterHandler` contract, engine/model/quota matrix, AAD log enforcement, and script Vault binding; MyCTO pod 15–30h for policy-denial and tool-scoping proof harness).
- **Foundry delta:** Comparable gap: AIP model/BYOM data terms and quotas (PLAT-33), Chatbot function-tool confirmation bypass (PLAT-30), and per-customer Ontology markings/scope enforcement (P6v2 OPEN 16) require equivalent proofs.
- **Consistency:** HTML maps A5 only to Shared LLM (Exists) / 011 maps A5 to Router, Compute, Shared LLM, Advisor, Identity & SSO / CBA Reuse on LLM & Compute → flag: HTML links A5 solely to Shared LLM (`Exists`), masking open platform proofs across five components in 011 (P-03, P-04, P-05, P-06, P-36, P-37).
- **Confidence:** H

### A7 External AI ingress and notifications
- **Claimed:** shared capability "External AI ingress and notifications" · status unstated in A-table (mapped components G1-01, G1-04 = Needs extension) · owner Architecture + External Hosting/Identity + Notification Center
- **Required capability:**
  - Reference portal/BFF edge, end-customer session binding, signed-in step-up, safe view-only notification links, consent-gated/quarantined file ingress policy, external messaging approvals (sender domain/DMARC), and tenant-aware external channel integration (g1.md#3. 011 definitions).
  - Micro-SMB sign-up, external sessions, transcript/form uploads, and email to non-staff external users (HTML A-table End-user-direct).
- **Named CIS component(s):** `login-portal (GSSO)` + `Aggregate Service (External scope)` + `WbChat` + `Notification Center` + `exempt-login` + `file-service` + `AgentForge Teams Bot` → Fit: Partial (reseller EC/P1 primitives and Notification Center exist, but no approved external customer-facing P1 hosting standard, no GSSO end-customer account type, no external Teams publishing process, and no governed upload quarantine or external SMB email-trust standard exist).
- **Exists:**
  - `login-portal / GSSO` OAuth2/OIDC, `Aggregate Service` External scope, `WbChat` + `ext-common-component`, `file-service` (Cited: [C32], [C54], [C55], [C68], [C70], [K11]).
  - `Notification Center`, `mail-service`, `exempt-login`, verification-code proxy login, LEAP email override, and `AgentForge Teams Bot` (Cited: [C67], [C68], [C71]–[C74], [K20]).
- **Missing / unproven:**
  - Missing: approved standard for hosting an external customer-facing P1 app (`P-42`; LEAP was a non-P1 exception) and micro-SMB end-customer account type in GSSO (`P-30`, `PLAT-08`) (Cited: [C54], [C71]).
  - Unproven: Aggregate Service as a full session-binding, step-up, rate-limited BFF (`PLAT-08`, `P-36`) and routing `WbChat` through it (`D-30`).
  - Missing: external Teams AppSource/distribution process and Teams-to-CIS user mapping (`P-38`, `P-39`, [K21]), external SMB sender domain/DMARC and view-only gate-link standard (`P-40`, `D-33`), upload quarantine/malware scan (`ARCH-20`), and native mobile push (`P-41`).
- **End-user-direct covered:** No (every end-user-direct need listed in the HTML A-table—micro-SMB sign-up, external sessions, governed uploads, external SMB email trust, and cross-tenant Teams install—is missing or unproven).
- **Status verdict:** Confirmed Needs extension (primitives exist, but turning them into a reusable external end-customer ingress and notification standard requires cross-team platform extension and CIS Architecture sign-off).
- **% present:** 40%
- **Extension:** M · 80–120h · builder both (Architecture + External Hosting/Identity + Notification Center + Security 62–100h across Web portal/BFF 28–44h, Email/links 14–24h, and Channels edge controls 20–32h—plus 30–45h if Teams stays in MVP; MyCTO pod 18–20h for first-proof portal/email/BFF harness).
- **Foundry delta:** Worse on Foundry: OSDK external micro-SMB sign-up/licensing at 10k–100k users is unverified (PLAT-01) and Automate email requires provisioned Viewer recipients (PLAT-32).
- **Consistency:** HTML maps A7 to Web portal and BFF (Needs extension), omitting Teams and Email / 011 maps A7 to Web portal/BFF, Teams, Email, Onboarding, Channels allowance / CBA New (Web portal), Extend (Teams, Email) → flag: HTML omits A7 from G1-02 (Teams), G1-03 (Email, wrongly rated Exists), and G1-12 (Onboarding, wrongly rated Exists).
- **Confidence:** H

## Section 3: Summary table

| ID | Component | HTML status | Your status | Fit | % present | Size | Hours | Builder | EU-direct | Conf |
|---|---|---|---|---|---|---|---|---|---|---|
| G1-01 | Web portal | Needs extension | Needs extension | Partial | 50% | M | 40–70h | both (Arch/Hosting/GSSO + MyCTO pod) | No | H |
| G1-02 | Microsoft Teams app | Needs extension | Needs extension | Partial | 40% | M | 40–65h | both (AI Platform/GSSO + MyCTO pod) | No | H |
| G1-03 | Email / mobile push | Exists | Needs extension | Partial | 70% | S | 16–28h | both (Notification Center/Sec + MyCTO pod) | Partial | H |
| G1-04 | Channel gateway (BFF) | Needs extension | Needs extension | Partial | 40% | M | 40–64h | both (Arch/API Service/GSSO + MyCTO pod) | No | H |
| G1-05 | Ops / Specialist Console | Exists | Exists | Right | 90% | None | 0–8h | MyCIS / AMIS platform | N/A | H |
| G1-06 | Live meeting agent (Future) | External / deferred | External / deferred | Right | 0% | None | 0h | None | N/A | H |
| G1-07 | Shared LLM | Exists | Needs extension | Right | 70% | S | 12–24h | both (AI Gateway/Sec + MyCTO pod) | No | H |
| G1-08 | Compute | Exists | Needs extension | Right | 80% | S | 12–24h | both (Dev Studio/SRE + MyCTO pod) | N/A | H |
| G1-09 | MyCTO Agent (router) | Exists | Needs extension | Right | 80% | S | 12–24h | both (AI Platform/Arch + MyCTO pod) | Partial | H |
| G1-10 | Workflow Orchestrator | Needs extension | Needs extension | Partial | 40% | M | 82–120h | both (Arch/Workflow Platform + MyCTO pod) | Partial | H |
| G1-11 | Exception Resolution agent | Exists | Needs extension | Right | 60% | S | 18–28h | both (Arch/Workflow Platform + MyCTO pod) | N/A | H |
| G1-12 | Onboarding & Discovery agent | Exists | Needs extension | Partial | 50% | S | 16–30h | both (Arch/Identity/API Svc + MyCTO pod) | No | H |
| G1-13 | Advisor & Configure agent | Exists | Needs extension | Partial | 60% | S | 16–30h | both (Arch/Commerce/Pricing + MyCTO pod) | No | H |
| G1-14 | Transact | Exists | Needs extension | Partial | 50% | S | 10–20h | both (Arch/Commerce/Stellr + MyCTO pod) | No | H |
| G1-15 | Proactive Monitor | Exists | Needs extension | Partial | 50% | S | 16–30h | both (Arch/Platform/API Svc + MyCTO pod) | No | H |
| A2 | Durable AI workflow execution | (G1-10 Needs ext.) | New shared build | Partial | 30% | L | 130–190h | both (Arch/Workflow Platform + MyCTO pod) | Partial | H |
| A5 | AI runtime, model and tool control | (G1-07 Exists) | Needs extension | Partial | 60% | M | 50–90h | both (AI/MCP Gateway/Dev Studio/Sec + MyCTO) | No | H |
| A7 | External AI ingress and notifications | (G1-01/04 Needs ext.) | Needs extension | Partial | 40% | M | 80–120h | both (Arch/Hosting/GSSO/Notif/Sec + MyCTO) | No | H |

## Section 4: Cross-cutting findings

### 1. Wrong or misleading "shared capability" descriptions
- **G1-02 Microsoft Teams app ("Bot runtime and publishing"):** Implies a shared publishing capability exists to extend. In reality, [K21] confirms TD SYNNEX has **no** AppSource or Teams Admin Center external publishing process (Digital Bridge uses manual custom package upload, [C69]).
- **G1-03 Email / mobile push ("Notification service"):** Masks that Notification Center's `MOBILE` channel targets TD SYNNEX's internal/reseller Raptor app only ([C67], P-41), so native mobile push does not exist for micro-SMBs at all.
- **G1-11 Exception Resolution agent ("Exception classification, escalation, resume"):** Describes a finished shared capability when only raw primitives (`AI Workflow` + `Human Task`) exist; the deterministic retry-whitelist, manual-takeover, and gate-recheck-on-resume pattern must be built (011 allocates 18–28h Architecture A2/A8; ARCH-06).
- **G1-12 Onboarding & Discovery agent ("Agent skill runtime; M365 discovery reads"):** Conflates the existing Agent Builder Skill runtime with missing/incomplete M365 discovery reads (no CIS tenant-discovery build exists, Intune device routes are missing [P-23], and direct SMB onboarding/linking is unsolved [P-03, P-30, P-47]).
- **G1-13 Advisor & Configure agent ("Catalog and pricing reads; recommendation runtime"):** Hides that `price_mcp_server` is UAT-only ([C9]), CIS pricing returns reseller buy-price rather than end-user sell-price, and no vendor direct-resale-rights API or list exists ([K25], PLAT-29).
- **G1-14 Transact ("Deterministic workflow step; quote and order APIs"):** Hides that all underlying commerce APIs are reseller-scoped ([C44], P-21), `acpop-service` quote writes are unverified (`update_quote` failed UAT and `create_quote` is missing from MCP [C44, C45, PLAT-28]), and P7v2 vs CBA disagree on whether Transact prepares quotes or submits orders.
- **G1-15 Proactive Monitor ("Scheduled detection and rules"):** Only describes bare cron + Decision Rules, hiding that per-user M365 activity routes (P-26, PLAT-16), hiring-intent signals (P-10), and non-interactive scheduled `tenantRef` service identity (ARCH-01) do not exist.

### 2. Components missing from the table (or dropped vs CBA / 011)
- **Four Q2C pipeline agents (`Eligibility & Credit`, `Quote & Order Validation`, `Fulfilment Tracking`, `Billing & Settlement`) plus `N-04 remittance-match`:** Present as full components in CBA (112–192h total, excluding `N-04`) and 011 (including 36–58h of Architecture hours), but absent from the HTML `C` table because P1v2/P7v2 abstracted Q2C into the Commerce Backbone (G3-10). If any of those four capabilities remain inside MyCTO's build scope (e.g., pre-approval quote validation or invoice-vs-approval checks), their missing/unproven shared dependencies (`N-04` remittance matching [P-09], live eligibility [P-13], drop-ship tracking [P-45]) are invisible in the G1 HTML table.
- **Dedicated `N-01 mycto-case-service` and `N-02 mycto.*` event contracts:** Folded implicitly into G1-10 (Workflow Orchestrator) in the HTML, obscuring that CIS has **no** case-state/agent-orchestration API ([K7]) and that `N-01` is a net-new shared service build.
- **Governed upload / quarantine store (`file-service` + malware scan + consent gate):** Mentioned only as a bullet inside Web portal (`ARCH-20`), with no explicit shared-capability row or owner for external file ingress quarantine.
- **Offline evaluation harness & correlated-reply broker (`OPEN 24`):** Agent Builder only tests post-deploy in DEV/UAT ([C8], P-11), and conversational dispatch requires a correlated reply path (`OPEN 24`); neither appears as a shared capability row.

### 3. Double counting (and hour-attribution hazards)
- **G1-01 Web portal vs G1-04 Channel gateway (BFF):** HTML lists them as two separate `Needs extension` rows (both mapped to A7), whereas CBA and 011 bundle `N-11 mycto-channel-bff` inside Web portal (96–148h total; 28–44h Arch). Summing G1-01 and G1-04 shared estimates without deduplicating double-counts ~28–44h of A7 ingress work.
- **Journey agents (G1-12..G1-15) vs Integration/Governance components (G2-06, G2-08, G3-01, G3-10):** The HTML credits G1-12 with `"M365 discovery reads"`, G1-13 with `"Catalog and pricing reads"`, and G1-14 with `"quote and order APIs"`. Those are the exact same underlying capabilities assessed in G2-06 (M365 connector), G2-08 (Commerce adapter), and G3-10 (Commerce Backbone). Counting shared extension hours on both the journey agent and its underlying connector/backbone would double-count connector and commercial-rail work; this review scopes G1-12..G1-15 extension hours strictly to the agent/orchestration contract layer (matching 011's split).
- **A-items (A2, A5, A7) vs individual component rows:** A2 (130–190h), A5 (50–90h), and A7 (80–120h) aggregate shared platform work that overlaps directly with G1-01..G1-04, G1-07..G1-11, and G1-12..G1-15. They must be treated as programme-level roll-ups, not additive to the component rows.

### 4. Systematic over-statement of "Exists"
- **9 of 10 HTML `Exists` ratings in G1 are overstated** (9 of 15 components changed from `Exists` to `Needs extension`; only G1-05 Ops Console holds up as `Exists`).
- **Root cause 1 — Confusing runtime primitives with end-user-direct capabilities:** The HTML repeatedly marks a component `Exists` because an internal or reseller-facing runtime primitive exists (`Agent Builder Skill`, `Dev Studio Schedule`, `Notification Center`, `AI Gateway`, `Dev Studio Workflow`), even when the HTML's own `end-user-direct` column lists unsolved micro-SMB blockers (reseller-only `custNo` scoping, missing end-customer pricing/resale rights, missing per-user M365 activity routes, unverified quote writes, missing external SMB email trust/DMARC, unproven external data terms).
- **Root cause 2 — Ignoring open proofs required by the rubric:** Under the brief's definition, `Exists` requires <=16h of config-only work with no contract changes and no open proofs. Yet HTML marks G1-07 (Shared LLM), G1-08 (Compute), and G1-09 (Router) `Exists` despite unresolved platform proofs (P-04 per-agent client IDs, P-05 engine choice, P-06/P-07 model/quota parity, P-37 default-off AAD log enforcement, OPEN 24 correlated reply path)—the exact issue flagged in EST-13.
- **Root cause 3 — Omitting A-item tags on `Exists` rows:** The HTML only attaches A-item tags to 4 of 15 G1 rows (G1-01, G1-04, G1-07, G1-10), whereas 011 allocates Architecture A-item hours to **13** G1 components (including G1-02, G1-03, G1-08, G1-09, G1-11, G1-12, G1-13, G1-14, G1-15). Stripping A-item tags makes `Exists` look cleaner than 011 supports.

### 5. Items that hold up (7 confirmed strengths)
1. **G1-05 Ops / Specialist Console (`Exists`, Fit `Right`, 90%):** AMIS pages, configurable queue columns, Human Task inbox/APIs, MyCIS Entra SSO, SPY roles, and the Digital Bridge Connector Console precedent ([C13, C15, C46, C48, C49, C54]) genuinely provide the shared internal console framework.
2. **G1-06 Live meeting agent (`External / deferred`, Fit `Right`):** Consistently deferred across P1v2, P6v2, P7v2, 011, and CBA, cleanly replaced by consented async transcript upload for MVP (D-35).
3. **G1-01 Web portal & G1-04 Channel gateway (BFF) (`Needs extension`, A7):** Correctly flagged as `Needs extension` in HTML; the single-BFF architecture (`N-11`, D-30) keeping `tenantRef` server-side and blocking direct browser-to-AgentForge calls is sound.
4. **G1-10 Workflow Orchestrator (`Needs extension`, A2):** Correctly flagged as `Needs extension` in HTML; banning parked human-task workflows for multi-day waits (D-04, [C14]) and keeping the Orchestrator deterministic and sole-writer (D-08, D-14, D-17) are well-evidenced CIS design choices.
5. **Core CIS AI & notification building blocks are real:** `AI Gateway` + `Guardrails` ([C10, C12]), `Agent Builder` multi-tenant runtime ([C8]), `Notification Center` email + tracing ([C67, K20]), and `Dev Studio` BPM/Events/Schedule/Decision Rules ([C13, C16, C18, C58]) are documented, running CIS services—the gap is extending and proving them for external micro-SMB end customers, not inventing CIS from scratch.
6. **CIS beats Foundry on two key G1 external-channel dimensions:** CIS `Notification Center` avoids Foundry Automate's provisioned-Viewer-recipient cross-tenant risk (`PLAT-32`), and CIS `login-portal` / EC external hosting avoids Foundry OSDK's unverified 10k–100k external consumer-mode licensing blocker (`PLAT-01`)—provided GSSO end-customer identity (`P-30`) and P1 external app approval (`P-42`) are resolved.
7. **Deterministic money path (D-08) & portal-only approvals (D-32, D-33):** Keeping LLMs off order/subscription writes and restricting email/Teams links to view-only pointers into the signed-in portal is a solid security posture shared across P6v2 and P7v2.







