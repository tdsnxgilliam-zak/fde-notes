---
tags:
  - fde
  - mycto
  - redteam
group: G1
updated: 2026-12-07
---
# Capability red team synthesis: G1 Channels + AI Core

Inputs: `opus-g1.md` (O), `sol-g1.md` (S), `gemini-g1.md` (G), judged against `_brief.md`. Disagreements were checked against `_evidence/g1.md` and `_evidence/common.md`. All [C##]/[K##] citations were captured by an earlier run and have not been re-verified.

Column rules:
- **Consensus status** is the majority of the three models.
- **Agree** is the number of models that gave the consensus status.
- **% present** is the median of the three.
- **Shared hours** is the median low to the median high of each model's *shared-side* hours only. MyCTO pod hours that S and G split out are excluded. Values are rounded to the nearest 4h, with halves rounded up.
- **Size** is the majority vote.
- **Fit** and **EU-direct** are the majority.
- **Conf** is the synthesis confidence in the consensus status: H means 3/3 agreement on cited evidence, and M means a 2/3 split or a status that depends on a pending proof.

## 1. Consensus by component

| ID | Component | HTML status | Consensus status | Agree | Fit | % present | Size | Shared hours | Builder | EU-direct | Conf | What exists | What's missing | Dissent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G1-01 | Web portal | Needs extension | Needs extension (proof needed) | 3/3 | Partial | 50% | S | 24-44 | Architecture + External Hosting (EC/P1) + Identity/GSSO; WbChat owner; file-service/Security if uploads stay | Partial | H | login-portal/GSSO sign-in, WbChat and ext-common-component chat, exempt-login public pages (LEAP precedent), file-service storage. | No end-customer (non-reseller) account type (P-30). No approved external P1 app standard (P-42). No proof WbChat can run through the BFF. No upload quarantine or scanning. | G rates M and EU-direct No. S leaves upload and BFF work out of this row. |
| G1-02 | Microsoft Teams app | Needs extension | External / deferred | 2/3 | Partial | 30% | None | 0 (32-44 if reinstated) | Pilot: none. If reinstated: AgentForge/AI Platform + Identity/GSSO + Digital Bridge Teams team | No | H | AgentForge Teams Bot route, Notification Center TEAMS channel and button callbacks, Digital Bridge Teams app installed by custom package upload. | No process to publish into customer tenants. No Teams-user-to-customer mapping (P-38/P-39). No proof that AgentForge can host a separate multi-tenant MyCTO bot. | G: Needs extension, because HTML and P7v2 keep Teams in the MVP. The dispute is scope, not evidence. |
| G1-03 | Email / mobile push | Exists | Needs extension (proof needed) | 3/3 | Partial | 70% | S | 16-24 | Notification Center + Security; Architecture/API gateway owner for a shared safe-link service | Partial | H | Notification Center MAIL with topics, recipients and delivery trace. Exempt-login and verification-code links. LEAP capture-inbox test pattern. | No approved external sender domain or DMARC (P-40). Delivery to recipients without a custNo is unproven. No shared single-use view-only link service. No mobile push, because MOBILE targets the Raptor app. | - |
| G1-04 | Channel gateway (BFF) | Needs extension | Needs extension (proof needed) | 3/3 | Partial | 40% | M | 32-48 | Architecture + API Service (Aggregate Service) + Identity/GSSO (login-portal) | No | H | Aggregate Service with External access scope. login-portal sessions. CSRF/SPY filters. An identity-aware Aggregate rule as precedent. | No proof that scripts validate an end-customer session and derive tenantRef on the server (PLAT-08). Script secret binding unproven (P-36). No costed line in 011 or the CBA. | - |
| G1-05 | Ops / Specialist Console | Exists | Exists | 3/3 | Right | 90% | None | 0-8 | MyCTO pod (AMIS configuration); IAM ticket for SPY roles | N/A | H | AMIS pages and queue columns, Human Task inbox and APIs, staff SSO via GSSO/Entra with SPY roles, Digital Bridge console precedent. | Case-scoped staff access is enforced in MyCTO's layer, not in AMIS. Queue staffing and SLA (P-29) and the audit timeline (G3) sit outside this row. | S gives 100%. O gives 70%, because AMIS case-scoped access is unproven. |
| G1-06 | Live meeting agent (Future) | External / deferred | External / deferred | 3/3 | Unclear | 0% | None | 0 | None (MyCTO pod 2-4h documentation only) | N/A | H | Only a personal-space Teams media-bot prototype. | No CIS live-meeting service and no consent purpose for meeting capture. Correctly out of the MVP. | G rates Fit Right. O and S rate Unclear, because no component is named. |
| G1-07 | Shared LLM | Exists | Needs extension (proof needed) | 3/3 | Right | 70% | S | 8-20 | AI Gateway team + Security; Legal/AI Platform for data terms | Partial | H | AI Gateway for Azure and Google models, LLM key and budget process, Prompt Shield, and custom and cross-customer rules settable per client. | Per-agent client IDs (P-04). Engine, model and quota matrix (P-06/P-07). AAD log enforcement switched on (P-37). Data terms for end-customer data (PLAT-12). | G rates EU-direct No. |
| G1-08 | Compute | Exists | Needs extension (proof needed) | 2/3 | Right | 80% | S | 8-16 | Dev Studio/NDP + SRE | N/A | M | Dev Studio DP/DO, OneTool NDP binding to CIS Kubernetes, Agent Builder tenant request and engines, Grafana metrics. | Engine choice still open (P-05). No approved landing zone for the external edge, private egress, secret injection or rollback of in-flight cases. | O: Exists. 011 books only 4-8h, and the landing-zone gap belongs to the G1-01/G1-04/A2 rows. |
| G1-09 | MyCTO Agent (router) | Exists | Needs extension (proof needed) | 2/3 | Right | 70% | S | 8-16 | AI Platform (Agent Builder) + Workflow owners for the reply path | Partial | M | Multi-tenant Agent Builder with Skills, Routing Pattern JSON output, Flagship Redis memory, and a Teams bot on AgentForge as precedent. | No proof that an end-customer principal reaches the agent. No correlated reply path with wait limits (OPEN 24). Engine still open. The CBA card gives the router case creation. | O: Exists. The runtime is configuration only, and the identity and reply gaps belong to G1-04 and A2. |
| G1-10 | Workflow Orchestrator | Needs extension | Needs extension (proof needed) | 3/3 | Partial | 40% | M | 84-116 | Architecture + Workflow/Event Platform; Commerce owners for outcome semantics | N/A | H | Dev Studio Workflow, Human Task, events, schedules, AgentForge calls from scripts, MySQL outbox guide, and the Agent Bridge outbox in UAT. | No CIS case or operation store (K7). No durable operation records, unknown-outcome reconciliation, replay, or resume across deployments. Multi-day waits can't be parked as Human Tasks. | O rates L and says the row borders New shared build. G rates EU-direct Partial. |
| G1-11 | Exception Resolution agent | Exists | Needs extension | 3/3 | Partial | 60% | S | 20-28 | Architecture + Workflow/Event Platform (Ops supplies runbook input) | N/A | H | Routing and classifier patterns, the AI Troubleshooting and RCA agent precedents, and Human Task create and complete. | No shared resume-after-clearance or policy-safe retry pattern; this depends on A2. No gate-authority roster per exception type (P-33). | G rates Fit Right. |
| G1-12 | Onboarding & Discovery agent | Exists | Needs extension | 3/3 | Partial | 40% | S | 16-28 | Architecture + Identity/GSSO + Customer Master + Stellr (Digital Bridge) | No | H | Agent Builder Skills and MCP binding. Stellr user, licence, group and GDAP APIs in UAT. MicrosoftApiProxy Graph reads for users, groups and roles. | No direct end-customer create/link under a commercial account (P-21/P-47). Micro-SMB GDAP acceptance unproven (P-24). No Intune device route (P-23). No consent store. | - |
| G1-13 | Advisor & Configure agent | Exists | Needs extension | 3/3 | Partial | 50% | S | 16-32 | Pricing/Commerce + AI/MCP Gateway (price MCP to PROD) + Vendor management (allow-list) | No | H | Agent Builder Skills. mdm and dbg MCP servers in PROD, price MCP in UAT. Flagship product search. PartnerFirst quote precedent. | No end-customer sell price, because every price is reseller-scoped. Price MCP not in PROD. No resale-rights source (K25); the substitute allow-list has no owner. | O: M at 40-90h, adding an end-customer sell-price contract from Pricing/Commerce. |
| G1-14 | Transact | Exists | Needs extension | 3/3 | Partial | 40% | S | 12-16 | Architecture + Commerce (order/CPO) + Stellr | No | H | order-service create/validate, order-highway, acpop-service CPO with CREATE_PO lock, Stellr changeSeats, and the Flagship PENDING_APPROVAL precedent. | No commercial account or rail for direct orders (P-21). No application submit identity. Quote write via MCP unproven (P-28). No read-back semantics per operation (P-22). | S: M at 32-56h, with the adapter proof counted here. O and G count it in G2-08/G3-10. |
| G1-15 | Proactive Monitor | Exists | Needs extension (proof needed) | 3/3 | Partial | 60% | S | 12-20 | Architecture + Identity/GSSO (scheduled identity) + Stellr | Partial | H | Dev Studio schedules with alert mail, Decision Rules with thresholds, and Stellr acquired and assigned seat reads. | No scheduled service identity for cross-tenant reads. No per-user activity route (P-26) or hiring-intent feed (P-10); both are outside the MVP baseline. | G rates EU-direct No, treating per-user activity as an MVP need. P7v2 narrows the MVP. |

Component shared hours (consensus, G1-02 at 0) total **256-416h**. 011#6 books 220-344h of Architecture hours on the matching G1 rows, excluding Teams and including the 20-32h Channels allowance. Do not add Section 2 to these figures.

## 2. Consensus by A-item

A-item hours are roll-ups of the component shares above: A2 is roughly G1-10 + G1-11 + G1-14, A5 covers the shared parts of G1-07 and G1-09, and A7 is roughly G1-01 + G1-03 + G1-04. They are not additive to Section 1.

| ID | Component | HTML status | Consensus status | Agree | Fit | % present | Size | Shared hours | Builder | EU-direct | Conf | What exists | What's missing | Dissent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A2 | Durable AI workflow execution | n/a (no status in HTML) | Needs extension (proof needed) | 2/3 | Partial | 40% | L | 100-144 | Architecture + Workflow/Event Platform; Commerce owners for outcome semantics | N/A | M | Workflow engine, Human Task, events, schedules, the MySQL outbox and idempotent-consumer guide, and the Agent Bridge approval outbox in UAT. | No packaged case or operation ledger, no outcome reconciliation before retry, no replay or upgrade/resume, and no proof that a restarted renewal resumes once. | G: New shared build at 30%, because no ledger or reconciliation layer exists (K7). The consensus is better evidenced: 011 defines A2 as packaging an existing outbox pattern. |
| A5 | AI runtime, model and tool control | n/a (no status in HTML) | Needs extension (proof needed) | 3/3 | Partial | 50% | M | 40-80 | AI/MCP Gateway + Dev Studio + Security; Architecture for the policy matrix | No | H | AI Gateway budgets and guardrails, MCP parameterHandler injecting custNo from the token, Skills that bind tool subsets per node, and CIS Vault. | parameterHandler can't bind a principal with no custNo (tenantRef). Per-agent clients unproven (P-04). Script secret binding unproven (P-36). No single proven production policy set. | S rates EU-direct Partial. |
| A7 | External AI ingress and notifications | n/a (no status in HTML) | Needs extension (proof needed) | 3/3 | Partial | 40% | M | 64-100 | Architecture + External Hosting/Identity + API Service (Aggregate) + Notification Center/Security | Partial | H | login-portal/GSSO, EC hosting, WbChat, Aggregate External scope, Notification Center, exempt-login links, file-service, and the LEAP external-page precedent. | No end-customer account type (P-30) or external app standard (P-42). BFF session binding unproven. No sender domain/DMARC, upload scanning, or Teams distribution. | O: L at 80-160h, bordering New shared build, because the only precedent (LEAP) shipped as an exception. |

## 3. Status changes vs HTML

10 of 15 components change status. Nine move from Exists to Needs extension, and one moves from Needs extension to External / deferred. The A-items have no HTML status, so none count as changed. All three are Needs extension.

1. **G1-02 Microsoft Teams app:** Needs extension -> External / deferred (2/3, O+S). 011#5 defers Teams in the proposed pilot, and no customer-tenant publishing process exists [K21].
2. **G1-03 Email / mobile push:** Exists -> Needs extension (3/3). An external sender domain/DMARC and delivery to recipients without a custNo need Notification Center and Security action. 011 books 14-24h of Architecture work, above the 16h Exists ceiling.
3. **G1-07 Shared LLM:** Exists -> Needs extension (3/3). Per-agent clients (P-04), AAD log enforcement (P-37) and end-customer data terms (PLAT-12) need confirmation from the AI Gateway, Security and Legal owners.
4. **G1-08 Compute:** Exists -> Needs extension (2/3, S+G). This is the weakest change. The landing-zone proof (engine, egress, secrets, in-flight rollback) is pending, but the shared hours (8-16) fit Exists once that proof passes.
5. **G1-09 MyCTO Agent (router):** Exists -> Needs extension (2/3, S+G). End-customer principal propagation and the correlated reply path (OPEN 24) are unproven. Revert to Exists if the proof shows configuration only.
6. **G1-11 Exception Resolution agent:** Exists -> Needs extension (3/3). "Resume" depends on the missing A2 layer, and 011 books 18-28h of Architecture A2/A8 work.
7. **G1-12 Onboarding & Discovery agent:** Exists -> Needs extension (3/3). End-customer create/link, GDAP acceptance and device reads are missing. This triggers 011's own "Extend shared if identity or linking is missing" condition.
8. **G1-13 Advisor & Configure agent:** Exists -> Needs extension (3/3). End-user sell price, price MCP in PROD and resale rights all need owner action.
9. **G1-14 Transact:** Exists -> Needs extension (3/3). The quote and order APIs are reseller-scoped (P-21), quote write is unproven (P-28), and read-back semantics are undefined.
10. **G1-15 Proactive Monitor:** Exists -> Needs extension (3/3). Unattended cross-tenant reads need a scheduled service identity and provider-read contract, and 011 books 12-20h of Architecture work.

## 4. Cross-cutting findings

1. **"Exists" is systematically overstated (O/S/G, High).** Only 1 of the HTML's 10 "Exists" rows survives: the Ops Console. The HTML gives "Exists" whenever a CIS runtime exists (Agent Builder, Dev Studio Workflow, Notification Center, AI Gateway), even when the end-user-direct cell in the same row names a need nothing satisfies. Several rows also fail the brief's 16h test on 011's own figures: Email 14-24h, Exception 18-28h, Proactive 12-20h. S and G add that the CBA "Reuse" on Shared LLM and Compute hides open proofs (EST-13). No model found an understatement.

2. **End-user-direct is the common blocker and is not costed as a decision (O/S/G, High).** Every customer-facing path is keyed on a reseller identity:
   - GSSO accounts are tied to reseller customer accounts (P-30).
   - MCP parameterHandler injects custNo [C9].
   - Stellr and Ion inject resellerNo (P-21).
   - Pricing is reseller buy price.

   As a result, EU-direct is No for G1-02, G1-04, G1-12, G1-13, G1-14 and A5, and Partial for most other customer-facing rows. S frames the commercial account model and end-customer identity type as pilot go/no-go decisions, not hour estimates. All three agree that they must be settled before G1-12 to G1-14 can be sized with confidence.

3. **Four Q2C pipeline agents are missing from the HTML (O/S/G, High).** Eligibility & Credit, Quote & Order Validation, Fulfilment Tracking and Billing & Settlement have CBA cards. They are costed in 011#5 as New MyCTO at 112-192h, and 011#6 adds 36-58h of Architecture work for Eligibility and Billing. The HTML folds them into the Commerce Backbone (G3-10), which it rates "Exists". Either TD SYNNEX Q2C owns them, which makes the 011 hours wrong, or MyCTO builds them, which leaves the HTML four rows short. Their dependencies are also hidden: N-04 remittance matching (P-09), live eligibility (P-13) and drop-ship tracking.

4. **Other shared needs have no row (O/G, Medium).**
   - Governed upload ingress, with consent first, quarantine and scanning (ARCH-20). No CIS scanning service is named.
   - The offline evaluation harness (16-24h in the CBA, required by 011's A5 proof).
   - A scheduled/service identity for Proactive Monitor and the Orchestrator (ARCH-01).
   - N-01/N-02, the case service and event contracts, which sit implicitly inside G1-10.
   - A correlated-reply broker for OPEN 24.

5. **The Channel gateway (BFF) is listed but never costed (O/S/G, Medium).** 011 folds N-11 into Web portal "edge handlers". The CBA names N-11 as "built in Channels" but gives it no work item. Summing G1-01 and G1-04 risks counting 28-44h of ingress work twice (G), while leaving it in neither risks counting it zero times (O). Assign the shared edge pattern once, to A7.

6. **Idempotency, retry and read-back are double counted (O/S, G partial; High).** 011#6 charges the same pattern to four rows:

   | Row | Architecture hours |
   |---|---|
   | Orchestrator (A2/A3) | 82-116h |
   | Exception (A2/A8) | 18-28h |
   | Transact (A2/A3/A6) | 10-14h |
   | Commerce adapter (A2/A3/A6) | 52-86h |

   That puts up to 162-244h on one capability, even though 011#5 Transact says "count them once". All three treat A-item totals as roll-ups that are not additive to component rows.

7. **Edge, session and gate tokens are counted in several buckets (O, S partial; Medium).**
   - External ingress appears in 011 Web portal (28-44h), the Channels allowance (20-32h) and the CBA Channels security table (20-32h).
   - Offer-bound gate tokens are built in the Orchestrator, the Email link, the Teams cards and the Transact gate check, and again in G3 Policy & approvals.

   Each should be one shared primitive (A7 and A3), costed once.

8. **Journey agents re-claim connector capabilities (G, O/S by scoping; Medium).** G1-12 "M365 discovery reads", G1-13 "catalog and pricing reads" and G1-14 "quote and order APIs" are the same capabilities assessed in G2-06, G2-08 and G3-10. S's G1-14 estimate (32-56h of adapter proof) shows how this happens. Keep G1 journey-agent hours to the agent and orchestration contract layer.

9. **Labels conflict with 011 and the CBA (O/S/G, Medium).**
   - 011 calls most rows "New MyCTO" because it describes the venture build; the HTML describes the shared layer. The readings are compatible, but neither document says so.
   - The HTML rates Email "Exists", while the CBA says Extend (Feasible: Partial) and 011 books 14-24h.
   - The HTML and P7v2 keep Teams in the MVP; 011 defers it.
   - CBA feasibility verdicts contradict P-problems raised elsewhere in the same document: Web portal "Feasible: Yes. All parts exist" vs P-30 and P-42; Advisor "Feasible: Yes" vs its own pricing and resale-rights problem; Transact "Feasible: Yes" vs P-21.
   - The router runtime differs: the CBA uses an AI Workflow Agent Node, while the HTML and P7v2 use an Agent Builder agent + Skills.
   - Whether N-01 is shared (011 A2) or venture (CBA case service) is undecided.

10. **CBA cards break architecture rules (S; verified in the pack; High if the CBA is used as a build spec).** The checks are in `_evidence/g1.md`:
    - The router card "Uses N-01 (create case)", which breaks the Orchestrator sole-writer rule.
    - N-03, defined as read-only (D-18), carries write tools: `order.submit` and `subscription.changeRenewal` on Transact, and `consent.record` on Onboarding.
    - The Teams card posts approval decisions from adaptive cards, but the HTML says "Approvals (portal only)".
    - The Proactive card's rule "no sign-in N days" assumes per-user activity data. P7v2 and 011 limit the MVP to unassigned seats (P-26).

11. **Shared-capability descriptions mislead (O/S/G, Medium).**
    - Teams "publishing" has no evidence [K21].
    - "Mobile push" has no MyCTO target: MOBILE is the Raptor app, and the D-34 substitute (Teams mobile) is deferred, so the pilot is email only.
    - The A2 title "agent orchestration and routing" and the G1-10 phrase "sole writer" describe MyCTO rules, not a durable-execution capability.
    - The Onboarding text leaves out end-customer create/link.
    - Exception "resume" is not a shared primitive.

12. **Scope drift across artifacts (O/S/G, Medium).**
    - Teams is in the HTML and P7v2 but deferred in 011.
    - Transcript upload is in the HTML and CBA, but 011 makes uploads a separate extension.
    - The HTML Proactive end-user-direct cell names "per-user activity of SMB staff", which is outside the MVP baseline.
    - Transact "prepares quote and order for approval" in P7v2 but "releases the approved order" in the CBA (ARCH-12).

13. **A-item tags are missing in the HTML (G, O per row; Low).** The HTML tags 4 of 15 G1 rows with an A-item, while 011#6 puts Architecture A-item hours on 12 G1 rows. Rows without tags look cleaner than 011 supports. A5 is linked only to Shared LLM, which hides the binding problem in A5.

## 5. What holds up

- **Ops / Specialist Console on AMIS + Human Task is Exists** (3/3). It is the right staff tooling and needs configuration only [C48][C49][C13][C54].
- **The Live meeting agent is correctly deferred** across the HTML, 011, the CBA and P7v2. Consented async transcript upload covers Maria's intake (D-35).
- **The Web portal, BFF and Orchestrator were already "Needs extension" in the HTML,** and all three models confirm those labels.
- **Banning parked Human Tasks for multi-day waits (D-04, [C14])** is well founded. It is why the Orchestrator can't be Exists.
- **Approvals only in the signed-in portal, with view-only email links (D-32/D-33),** are backed by evidence: exempt-login [C73], verification-code login [C74] and the LEAP precedent [C71].
- **The deterministic money path (D-08)** is sound and consistent across P6v2 and P7v2: no LLM in submit, and the Orchestrator is the only writer.
- **The core CIS building blocks are real and the right ones.** AI Gateway with Guardrails, the Agent Builder runtime, Notification Center mail with trace, Dev Studio Workflow/Events/Schedule/Decision Rules, and Dev Studio/NDP deployment are all documented. The gap is extending them to direct end customers, not inventing them.
- **The Proactive MVP baseline "purchased minus assigned via Stellr" (P7v2)** is feasible with existing reads [C44]. Narrowing the MVP to it was correct.
- **CIS beats Foundry on external channels** (G, O). Notification Center avoids Automate's provisioned-Viewer exposure (PLAT-32), and CIS hosting avoids OSDK's unverified consumer mode (PLAT-01). This holds once P-30 and P-42 are resolved.

## 6. Model-quality notes

- **G, A2 vs G1-10:** G rates A2 "New shared build" (30%) but rates G1-10, the component that carries A2, "Needs extension". This is internally inconsistent. 011#3 defines A2 as packaging an existing outbox pattern, and that pattern is documented (CIS Event Driven Guide).
- **G, G1-15:** G treats assigned-but-idle per-user activity and hiring signals as MVP requirements. 011#5 ("reasonable for unassigned seats; person-level inactivity requires separate, proved data") and P7v2 exclude them, yet G's EU-direct "No" partly rests on them.
- **G, A-item tag count:** "011 allocates Architecture A-item hours to 13 G1 components" overcounts. 011#6 has 12 G1 rows with Architecture hours, because the BFF has no row of its own and is folded into Web portal / N-11.
- **G, confidence and fit:** G rates confidence H on all 18 rows, including rows that depend on unproven assumptions (engine choice, PLAT-08). It also rates G1-06 Fit "Right" although no component is named.
- **S, G1-05:** S puts 100% present, even though case-scoped staff access in AMIS has no supporting document. AMIS restriction to an assigned case is graded None by O, and G marks it Unproven.
- **S, G1-14:** 44-76h (32-56h shared) includes adapter write and read-back proof that S itself allocates to A6/G2-08. This risks counting the same work twice in the G2 synthesis.
- **S, verified unique claims:** S's claims are correct per `_evidence/g1.md`: router "Uses N-01 (create case)", N-03 write tools (`order.submit`, `subscription.changeRenewal`), `consent.record` in N-03, and Teams card decisions. S was the only model to raise all four.
- **O, P-22:** O cites "5 Stellr tools had zero happy-path success" without adding that all of them passed on later retests with different test data (common#P-22). This overstates how unreliable Stellr writes are.
- **O, G1-14:** "the P-21 blocker that the CBA itself raises" is loose. The CBA Transact card lists only "Payment method open" and marks Feasible: Yes. P-21 appears in the CBA problem list, not on that card.
- **O, cross-group claim:** O says HTML G2 "Order & case status" is rated "Case and state service pattern · Exists". This could not be verified from the G1 pack, so it is passed to the G2 synthesis.
