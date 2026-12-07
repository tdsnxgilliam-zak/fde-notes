---
tags:
  - fde
  - mycto
  - redteam
group: G3
updated: 2026-12-07
---
# Capability red team synthesis: G3 Governance + External

Sources: opus-g3.md (O), sol-g3.md (S), gemini-g3.md (G). Definitions per _brief.md.

## 1. Consensus by component

Method notes:
- **Shared hours** use only the shared-side part of each estimate. Sol's figures are already shared-only. For Opus I applied its stated owner split, and for Gemini I used its stated platform-owner hours. I took the median low and median high, then rounded to the nearest 4h (ties round up).
- **Fit, EU-direct and Conf** are majority values, with Conf as the median.
- **Agree** refers to Consensus status.
- Ranges are not additive across rows: G3-09 overlaps G3-10, and the A-items roll up their component rows (see Section 4).

| ID | Component | HTML status | Consensus status | Agree | Fit | % present | Size | Shared hours | Builder | EU-direct | Conf | What exists | What's missing | Dissent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| G3-01 | Identity & SSO | Needs extension | Needs extension (proof needed) | 3/3 | Partial | 50% | M | 48-96h | Identity/GSSO (login-portal) + Customer Master + AI/MCP Gateway; Architecture for contract; pod for onboarding binding | No | M | login-portal OAuth2/OIDC with refresh rotation and revocation; GSSO external accounts for reseller users; staff SSO via Entra and SPY roles; JWT tenant/user extraction in MCP. | Non-reseller micro-SMB account type, tenantRef/role claim, Teams-to-portal mapping (P-39), per-agent client IDs (P-04); MCP external-user OAuth still in coding. | Opus: L 100-220h total; may become New shared build if GSSO cannot host non-reseller accounts. |
| G3-02 | Consent registry | New shared build | New shared build | 3/3 | Partial | 10% | M | 36-52h | Privacy/Legal + CIS Architecture (+ Knowledge Service purge hook); pod as first implementer of N-09 | No | M | Generic CRUD/Aggregate building blocks with change audit; Stellr GDAP create/list/terminate (tenant access only); SPY, Skills and AI Gateway access controls. | Any CIS consent registry or API (K17), purpose taxonomy and lawful basis (P-31), revocation propagation, Knowledge Service delete for erasure (P-16); no named shared owner. | Opus: as designed (mycto-consent-registry) it is Venture-only; Sol sizes L 125-210h. |
| G3-03 | Tenant isolation | New shared build | New shared build | 3/3 | Partial | 20% | M | 40-68h | CIS Architecture + MCP/AI Gateway + affected data-service owners; pod for resource bindings and two-tenant tests | No | H | MCP custNo injection from token, AI Gateway customer-data-access rule, owner-isolated gateway logs, company/region store namespaces. | Any per-end-customer boundary under one house account (P-14), tenantGuard contract, queryForm exposure check (P-20), cross-tenant conformance suite; depends on tenantRef claim. | Opus: drops to Needs extension if P-21 gives each SMB its own customer number; Sol sizes L. |
| G3-04 | Secrets | Exists | Needs extension (proof needed) | 2/3 | Right | 80% | S | 8-16h | API Service team (apiservice / Vault); pod for vault request, inventory, rotation drill | N/A | H | CIS Vault with owner-isolated vault details, expiry reminders, Java/Python SDK and inbound API; AI Gateway and outbound-ai-proxy already read it. | Proven secret binding for Dev Studio Aggregate scripts N-05/N-07/N-08 (P-36); UAT rotation drill; KB documentation (K18). | Opus: Exists; a small Java host avoids the Aggregate gap, so extension is contingency only. |
| G3-05 | Policy & approvals | Needs extension | Needs extension (proof needed) | 3/3 | Partial | 40% | M | 36-72h | CIS Architecture + Agent Bridge/Workflow + Security; pod for gate catalogue and decision tables | No | M | Decision Rules with tiers and SPY approver lookup, Human Task, deployment approval; Agent Bridge NDP-8311 durable quote outcomes, versioning and outbox (UAT). | Owner approval bound to the exact offer, single use and reauthorization at commit; NDP-8311 reuse proof; roster and thresholds (P-33); security-incident gate (P-34). | Sol: EU-direct Partial, 50% present; Gemini prices shared side at 011's 22-34h. |
| G3-06 | Audit | Needs extension | New shared build | 2/3 | Partial | 30% | M | 52-92h | Audit/Log Services + Security/Privacy + SRE, with Architecture; pod builds N-10 schema, emitters, timeline | N/A | M | log-service traces, Data_Change snapshots, CRUD audit log, Agent Builder activity logs, AI Gateway prompt/guardrail logs, GSSO audit events. | Ordered tamper-evident case evidence store, correlation contract, retention vs erasure (P-32), redaction standard, privileged-modification controls; gateway log AAD enforcement off by default (P-37). | Opus: Needs extension; N-10 store is Venture-only. 011 says New MyCTO plus Extend shared. |
| G3-07 | Observability | Exists | Needs extension | 3/3 | Partial | 70% | S | 24-40h | SRE/Security + TD SYNNEX Services (incident route); AI Gateway team (P-37); Architecture (correlation, redaction) | N/A | H | log-service traces, Grafana/VictoriaMetrics, Alert Center SDK/REST/mail/MCP, Ops Center and Dev Studio alert mail. | Security-incident route (only a DACH SOC found, P-34), platform redaction and trace-propagation standard, AAD log enforcement for MyCTO clients (P-37), named on-call handoff. | Sol sizes M 48-88h; Opus rates Fit Right. |
| G3-08 | AI guardrails | Needs extension | Needs extension (proof needed) | 3/3 | Partial | 50% | M | 40-92h | AI Gateway team + AI Quality/Security; pod builds claims/price validator and scenarios | Partial | M | AI Gateway Prompt Shield and Text Analyze preflight with DISABLED/AUDIT/ENFORCE per bot, client or model; custom rules and detection events. | Groundedness guardrail (K19, P-35), shared eval/red-team harness (P-11), coverage proof across engine paths and tool outputs; claims/price validator is MyCTO work. | Gemini: 40% present, shared side only 24-36h. |
| G3-09 | Payment & tax (in Commerce Backbone) | Exists | Needs extension | 3/3 | Partial | 50% | M | 32-68h | Finance/AR + credit-cc/FirstData payments owner + Tax and Invoice owners; pod for N-08 payment/tax calls | Partial | M | FirstData tokenisation, credit-cc stored-card billing and refunds, US end-customer card precedent (C83), sales-order tax on Avalara, invoice-service, PCI obligations listed. | Merchant of record, payment method and PCI owner (P-43); auth-at-approval and capture-at-ship; hosted capture for an external portal; tax before an order exists. | - |
| G3-10 | TD SYNNEX Commerce Backbone (Q2C) | Exists | Needs extension (proof needed) | 3/3 | Partial | 60% | M | 36-76h | Customer Master + Credit + Commerce/Q2C (Ion, CPO) + Finance/AR; pod for account mapping | Partial | M | customer-service create with credit; Digital Bridge end-customer create under a reseller; acpop CPO with idempotent lock; order, tracking and invoice services. | Micro-SMB account model decision (P-21), credit and eligibility for small direct accounts (P-13), end-customer order separation (C50), status/settlement event feeds. | Sol sizes L 130-240h incl. cross-rail settlement; Opus rates Fit Right. |
| G3-11 | Stellr (Digital Bridge) | Exists | Needs extension (proof needed) | 3/3 | Partial | 60% | M | 28-56h | Stellr/Digital Bridge owners + commerce account owner; pod for read-back verification | Partial | M | Subscriptions create/changeSeats/renew with async status; GDAP create/list/terminate and roles; end-customer create under a reseller; user and licence management. | House-reseller or direct account (P-21, P-47); proven write reliability and read-back (P-22); seat-assignment event feed. Activity/Intune routes belong to G2. | Gemini: S 12-24h shared, EU-direct No, 70% present. |
| G3-12 | Vendors & distribution | External / deferred | External / deferred (MVP dependency) | 3/3 | Partial | 50% | S | 12-32h | Vendor Management (direct-sale SKU list, resale rights) + Distribution Ops (drop-ship evidence); pod builds allow-list rule | No | M | TD SYNNEX order and tracking services, Stellr for Microsoft licences, Decision Rules usable for a catalog allow-list. | Vendor direct-resale rights list or API (K25, P-44), drop-ship delivery evidence (P-45), US zero-touch enrolment (P-27). "Deferred" hides Maria-blocking MVP work. | Gemini: Fit Right; shared side only 011's 6-10h. |
| G3-13 | Customer M365 tenant | External / deferred | External / deferred (MVP dependency) | 3/3 | Right | 70% (O n/a) | None | 0h | Customer (tenant owner); TD SYNNEX-side work sits in G3-11 and G2 M365 connector | Partial | H | Customer-owned tenant; Stellr GDAP role list and assignment; Partner Center acceptance via customer Global Admin; Graph throttling guidance. | Least-privilege GDAP role template, CSP/house account (P-47), owner may lack Global Admin (P-24), GDAP expiry/re-consent, offboarding proof. | Sol prices 16-32h Stellr/Cloud Ops + Security for pilot GDAP acceptance and offboarding proof. |
| G3-14 | On-site & partners | External / deferred | External / deferred | 3/3 | Unclear | 0% | None | 0h | TD SYNNEX Services later; none for MVP | No | M | DACH Professional Services and an external Services Hub only; Human Task/AMIS queues can carry a manual dispatch. | US on-site catalogue, dispatch API, partner contracts, insurance and SLAs (P-46). CBA still lists an on-site gate: state "manual, by exception". | Gemini: Fit Right (manual hand-off is the only MVP option). |

## 2. Consensus by A-item

A-item hours are rollups and should not be added to the component rows. A1 includes G3-01 and G3-03, A3 includes G3-05, and A8 includes G3-06 and G3-07.

| ID | Component | HTML status | Consensus status | Agree | Fit | % present | Size | Shared hours | Builder | EU-direct | Conf | What exists | What's missing | Dissent |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A1 | Tenant, actor and workload authorization | n/a (no status in HTML) | New shared build | 3/3 | Partial | 30% | L | 120-224h | CIS Architecture + Identity/GSSO + Gateway + Customer Master; pod for membership rules and bindings | No | H | GSSO/login-portal OAuth, JWT-derived MCP identity (NDP-7270), token-audience work (NDP-8148), custNo injection, AI Gateway RBAC and owner-isolated logs. | End-customer account type and tenantRef claim, common resource binding and enforcement, workload/per-agent identity (P-04), revocation semantics, two-customers-one-reseller proof. | Opus rates Fit Right (owners and primitives are correct). |
| A3 | Bound approvals and safe action execution | n/a (no status in HTML) | Needs extension (proof needed) | 3/3 | Partial | 40% | M | 44-84h | CIS Architecture + Agent Bridge/Workflow + Security; payments and Stellr owners for effect boundary; pod for gates | No | M | Decision Rules with SPY lookup, Human Task, NDP-8311 quote outcomes/versioning/outbox (UAT), acpop CREATE_PO idempotency lock. | Proven NDP-8311 reuse for direct owners, single use and drift denial at commit, concurrent-decision handling, roster/thresholds (P-33), remittance exception decision (P-08). | Sol: L 125-210h; must also cover payment and Stellr effect boundaries. |
| A8 | Evidence, observability and incident response | n/a (no status in HTML) | Needs extension | 2/3 | Partial | 40% | M | 80-120h | CIS Architecture + SRE/Security + Audit/Log Services; pod for emitters and SLIs | N/A | M | Traces, change capture, agent and gateway logs, Grafana metrics, Alert Center routing transport. | Correlation contract, governed evidence store, redaction and retention vs erasure (P-32), security-incident route (P-34), replay/restore for in-flight cases. | Gemini: New shared build because the evidence store is net-new. |
| A9 | Release and AI evaluation baseline | n/a (no status in HTML) | New shared build | 2/3 | Partial | 30% | L | 92-164h | Dev Studio/Release Engineering + AI Quality/Security + Architecture; pod for fixtures and scenarios | No | M | Dev Studio DP/DO with deployment approvals, NDP production deployment statements, Agent Builder DEV/UAT test after deploy. | Shared AI eval and conformance suite (P-11), external-app release path (P-42), stateful rollback/restore drill, external test identities, UAT LLM budget headroom (P-07). | Sol: Needs extension; prove existing pipeline, then add conformance and recovery gates. |

## 3. Status changes vs HTML

Six of 14 components change, and none moves to Exists. The four A-items have no HTML status to compare against.

- **G3-04 Secrets: Exists -> Needs extension (2/3; Opus keeps Exists).** No one has shown that Aggregate scripts N-05/N-07/N-08 can read the Vault (P-36). 011 itself books 4-8h of contingent runtime binding and allows "Extend shared" for it.
- **G3-06 Audit: Needs extension -> New shared build (2/3; Opus keeps Needs extension).** Platform logs are inputs only. No governed, ordered, tamper-evident evidence store exists, and the CBA rates N-10 as New.
- **G3-07 Observability: Exists -> Needs extension (3/3).** This needs a security-incident route (P-34), a redaction and propagation standard, and AAD log enforcement (P-37). 011 puts 18-30h of shared work on it, above the 16h Exists ceiling, and the CBA says Extend.
- **G3-09 Payment & tax: Exists -> Needs extension (3/3).** Merchant of record and PCI ownership are open (P-43). Auth/capture split and pre-order tax are unproven. The CBA says Extend, and 011 says "Conditional reuse / Extend shared".
- **G3-10 Commerce Backbone (Q2C): Exists -> Needs extension (3/3).** There is no micro-SMB account model (P-21) and no credit/eligibility for small direct accounts (P-13). Separating end-customer orders is unproven (C50).
- **G3-11 Stellr: Exists -> Needs extension (3/3).** Stellr is reseller-scoped ({resellerNo}), so it needs a house-reseller set-up (P-47). Write reliability (P-22) needs proof with read-back.

Not changed, but relabel recommended (3/3): G3-12 and G3-13 should read "External (MVP dependency)" rather than "deferred". Both sit on the Maria and Sam critical paths.

## 4. Cross-cutting findings

1. **"Exists" is overstated in every row (O/S/G; High).** The HTML marks five G3 rows Exists, and none keeps that status by majority. Only Opus defends Secrets. The common cause is that each service exists for TD SYNNEX's reseller business, and the label was given to the service rather than to the end-customer-direct use. The HTML's own EU-direct column documents the gaps (P-21, P-43, P-47). For Secrets and Observability, the label hides concrete platform gaps (P-36, P-34, P-37).
2. **The micro-SMB account model is the root dependency, and no row owns it (O/S/G; High).** The house-reseller vs direct-account decision (P-21, P-03, P-30) drives identity, tenant isolation, credit, payment and Stellr. It is buried inside "Commerce Backbone". Tenant isolation's status depends on it too: Opus notes that a per-SMB customer number would let existing custNo scoping apply downstream. It needs its own row and an owner: Customer Master plus Architecture.
3. **End-user-direct coverage is weak across the group (O/S/G; High).** No shared component fully covers the direct need. EU-direct is No for Identity, Consent, Isolation, Policy, Vendors, On-site, A1, A3 and A9. It is Partial for guardrails, payment, Q2C, Stellr and the customer tenant. Sol's framing holds: direct sign-in is not direct authorization, and a reseller-held end-customer record is not a direct sales model.
4. **Components are missing from the table (O/S/G; High).**
   - Security-incident response (P-34; only a DACH SOC was found) (O/S/G).
   - Retention and erasure: Knowledge Service has no delete (P-16), and consent revocation and audit redaction depend on it (O/S).
   - Security programme items: threat model, pen test, recertification and release sign-off, 32-48h in the CBA (O/G).
   - The shared half of remittance matching N-04 (O/G).
   - Teams-to-portal identity mapping (P-39) (O).
   - Supported external ingress (P-42) (S/G).
5. **A9 is orphaned (O/S/G; Medium).** The HTML defines A9, but no component row maps to it. I verified this in the HTML: A9 appears only in data-exposure mitigations. G3-08 claims "evaluation", yet CIS has no shared eval harness (P-11). 011 prices A9 only through the 32-48h Governance regional allowance and part of the guardrails row.
6. **Double counting (O/S/G; High).**
   - Payment & tax is a separate row, but the CBA and 011 price it inside one commerce & billing line (60-96h).
   - The GDAP role template, two-tenant tests and offboarding appear in Customer M365 tenant, Integration N-07 and Consent N-09. 011 says "Charge each once".
   - The tenantRef claim appears in G3-01, G3-03 and A1.
   - A8 is fed by both Audit and Observability.
   - A-items should be treated as rollups, not added to the component rows.
7. **Shared-side hours are understated by 011 and the CBA (O/S/G; High).** 011 prices Identity at 28-44h of Architecture work, assuming the principal already exists (P-30). Consensus shared hours for the 14 rows are about 390-860h, against 011's Architecture allocation of about 235-360h for the same rows. Consensus A1 alone (120-224h) exceeds 011's Identity plus Isolation Architecture hours (52-80h) and the CBA's 62-96h for both cards.
8. **Labels conflict with 011 and the CBA (O/S/G; Medium).**
   - Tenant isolation: HTML New shared build / 011 Conditional shared / CBA Extend.
   - Audit: HTML Needs extension / CBA New / 011 New MyCTO plus Extend shared.
   - Observability: HTML Exists / CBA Extend.
   - Payment and Q2C: HTML Exists / CBA Extend / 011 Conditional reuse.
   - Vendors: HTML External / CBA Extend / 011 New MyCTO.
   - Secrets: HTML Exists and CBA Reuse both drop 011's conditional Extend.
   - A8 carries two statuses (Needs extension and Exists).
   - The CBA writes "L · 60-96h" for commerce, which is M on the brief's scale.
9. **Shared vs venture labelling is ambiguous (O/S/G; Medium).** Consent registry and Audit both name a "New MyCTO" service in "Runs on" while claiming a shared A4/A8 capability. 011 calls both New MyCTO. Unless Privacy/Architecture own the purpose model and Audit/Log Services own the evidence contract, these are venture builds labelled as shared.
10. **"External / deferred" hides MVP work (O/S/G; High).** For Vendors and the customer tenant, the system ownership is external, but the CBA carries 22-34h and 28-42h of in-scope MVP work. Vendor direct-resale rights (P-44) block Maria's bundle, and GDAP acceptance (P-24, P-47) blocks Sam.
11. **Approval must be enforced at the effect boundary (S, with O/G; Medium).** Rule routing, the decision record and the commit-time authorization check are three separate things. A3 must also cover payment capture and Stellr writes. Stellr writes need read-back because tools can return success without making the change (P-22). Opus adds downstream dedupe on Stellr writes (PLAT-27).
12. **Prompt-log access is open by default (O/S/G; Medium).** AI Gateway AAD log enforcement is off by default, so TestAs sessions can view prompts (P-37). It must be enabled for MyCTO clients before production. This is a configuration item with an owner, not an Exists.

## 5. What holds up

- CIS Vault is the right secret store, with owner isolation, expiry reminders and SDKs [C56][C57]. Fit is Right (3/3). Only the Aggregate binding is open.
- CIS has no consent registry or consent API [K17], so a new purpose/revocation capability is correctly required.
- CIS has no per-end-customer isolation (P-14), so New shared build for Tenant isolation holds (3/3). It is better supported than the CBA's Extend.
- Identity is correctly marked Needs extension: GSSO has no non-reseller micro-SMB account type [C54].
- Decision Rules and Human Task are real staff-side routing controls [C58][C13]. Agent Bridge NDP-8311 is the closest precedent for durable approval outcomes.
- AI Gateway Prompt Shield and Text Analyze are a real, reusable input-safety layer [C62]. No groundedness guardrail exists [K19], so the claims validator is correctly a build.
- Card tokenisation for a US end customer has precedent [C83], so hosted capture that keeps MyCTO out of card-data scope is plausible.
- Stellr is reseller-scoped, but end customers can be created under a reseller [C44][C78], so a house-reseller model is feasible.
- No vendor resale-rights API exists [K25], so the allow-list rule (D-40) is a sound stopgap.
- On-site work has no dispatch API [C82], so External / deferred with manual dispatch by exception is correct (3/3).

## 6. Model-quality notes

- **Gemini G3-11 (P-22).** It calls the UAT result "5 critical write-tool UAT failures". The P-22 list includes get_cloud_billing_summary, which is a read, and all five passed on later retests with different data. Sol describes this correctly as not evidence of a persistent outage.
- **Gemini G3-06.** It says 011 assigns 38-54h "for a shared A8 ... store". 011 says "shared audit transport, retention and integrity", frames Audit as New MyCTO plus Extend shared, and reuses "if approved, a platform evidence store". Gemini's New shared build rationale overstates 011.
- **Gemini G3-09 and G3-11.** It includes shared hours for remittance matching N-04 and for per-user activity/Intune routes (P-26, P-23). The pack assigns these to Billing & Settlement (AI Core) and to Pod + API Service team (M365 connector), so they are double-counted against G1/G2.
- **Gemini overall.** It gives Confidence H on all 18 items, although every [C##]/[K##] is captured and not re-verified, and its hours are the lowest of the three. That is poorly calibrated.
- **Gemini G3-14.** It rates Fit Right for "TD SYNNEX Services" while finding no US catalogue or dispatch path. The evidence supports Unclear, as Opus and Sol rated it.
- **Sol, sizes.** It sizes G3-02, G3-03, G3-06, G3-10 and all four A-items as L, citing no local hour figure. Its ranges, for example A8 185-295h and G3-10 130-240h, include rollout and conformance across other owners. They are judgment-based upper bounds, not evidence-backed.
- **Opus G3-13.** It reports % present as "n/a" and Fit as Unclear, which departs from the brief's format. Sol and Gemini both score the TD SYNNEX-side access path (60-80%).
- **Opus and Gemini, commerce size.** Both repeat the CBA's "L 60-96h" without noting that 60-96h is M on the brief's scale.
