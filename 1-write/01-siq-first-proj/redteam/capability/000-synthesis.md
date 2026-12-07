---
tags:
  - fde
  - mycto
  - redteam
updated: 2026-12-07
---
# Capability red team: overall synthesis

This review checks the "Shared capability" and "Capability status" columns, plus the A1-A9 table, in `repo\MyCTO Venture Components and Data Exposure.html`.

**How it was run.** Three models each reviewed three zone groups, for 9 runs: Claude Opus 5.5, GPT-6.2 Sol and Gemini 4 Neon, each across G1, G2 and G3. Opus then wrote one synthesis per group:
- [001-synthesis-g1.md](001-synthesis-g1.md): Channels + AI Core
- [002-synthesis-g2.md](002-synthesis-g2.md): Context Engine + Integration
- [003-synthesis-g3.md](003-synthesis-g3.md): Governance + External

The brief is [_brief.md](_brief.md). The per-model files are `<model>-g<N>.md`.

**Evidence caveat.** The Atlassian MCP and the CIS API KB MCP weren't connected, and Confluence required SSO, so the reviewers worked from local evidence packs (`_evidence/`, built by `_build_packs.py`). Those packs contain the CIS Build Assessment card text, with its [C##]/[K##] citations captured on 2026-11-30 and 2026-12-01, and the 011 dispositions. Every "exists" in this review is therefore secondhand. Before you rely on a status, re-verify it against Confluence or the KB.

## Headline
- **Exists is overstated. 19 of 40 component statuses change.** The HTML marks 19 components Exists. After the red team, only 2 remain Exists: the Ops / Specialist Console and the Manual fulfilment fallback.
  - In most rows the CIS *runtime* exists but the capability MyCTO needs doesn't.
  - The HTML's own end-user-direct column usually names the missing part.
  - Reviewers found no case where the HTML understated a status.
- **The end-user-direct model is the common gap.**
  - **Coverage:** no shared component fully covers the direct micro-SMB need. End-user-direct coverage is No for 17 components and Partial for 13.
  - **Root cause:** every rail is reseller-scoped. GSSO accounts, MCP `custNo` injection, Stellr `resellerNo`, the Partner API, CPO pricing and CIS store namespaces all key on the reseller.
  - **Not a sizing problem:** the micro-SMB account model (P-21, P-47, P-03, P-30) is a go/no-go decision, not an hours line, and no row owns it.
- **The named components are mostly the right families but partial fits.** Fit is Right on 8 components, Partial on 30, Unclear on 2 and Wrong on none. CIS has the right building blocks. What it lacks is the end-customer contract on top of them.
- **Shared-side hours are larger than 011 assumes for Governance and External.**
  - The consensus shared extension across the 40 rows is about 936-1,696h: G1 256-416h, G2 288-520h, G3 392-760h.
  - These are raw sums. They include the double counts listed below, and they are not additive with the A-items.
  - For G3 alone, the consensus is about 390-760h, against roughly 235-360h of Architecture time in 011.

## Consensus status counts (40 components)

| Status | HTML | Red team |
|---|---:|---:|
| Exists | 19 | 2 |
| Needs extension | 13 | 27 |
| New shared build | 3 | 4 |
| Venture-only (new) | - | 1 |
| External / deferred | 5 | 6 |

The A-items have no status in the HTML. The red-team statuses are:
- **New shared build:** A1 (3/3), A4 (2/3), A9 (2/3)
- **Needs extension:** A2, A3, A5, A6, A7, A8

## Status changes (19)

| ID | Component | HTML | Red team | Agree |
|---|---|---|---|---|
| G1-02 | Microsoft Teams app | Needs extension | External / deferred | 2/3 |
| G1-03 | Email / mobile push | Exists | Needs extension | 3/3 |
| G1-07 | Shared LLM | Exists | Needs extension | 3/3 |
| G1-08 | Compute | Exists | Needs extension | 2/3 (weakest) |
| G1-09 | MyCTO Agent (router) | Exists | Needs extension | 2/3 |
| G1-11 | Exception Resolution agent | Exists | Needs extension | 3/3 |
| G1-12 | Onboarding & Discovery agent | Exists | Needs extension | 3/3 |
| G1-13 | Advisor & Configure agent | Exists | Needs extension | 3/3 |
| G1-14 | Transact | Exists | Needs extension | 3/3 |
| G1-15 | Proactive Monitor | Exists | Needs extension | 3/3 |
| G2-02 | Tenant profile & tech inventory | Exists | Needs extension | 3/3 |
| G2-05 | Order & case status | Exists | Venture-only | 3/3 |
| G2-10 | Events & data ingestion | Exists | Needs extension | 2/3 |
| G3-04 | Secrets | Exists | Needs extension | 2/3 |
| G3-06 | Audit | Needs extension | New shared build | 2/3 |
| G3-07 | Observability | Exists | Needs extension | 3/3 |
| G3-09 | Payment & tax | Exists | Needs extension | 3/3 |
| G3-10 | Commerce Backbone (Q2C) | Exists | Needs extension | 3/3 |
| G3-11 | Stellr (Digital Bridge) | Exists | Needs extension | 3/3 |

Relabels with no status change, all 3/3:
- **G2-03 Long-context memory and G2-07 MCP server:** show 011's pilot deferral.
- **G3-12 Vendors and G3-13 Customer M365 tenant:** "External (MVP dependency)", not "deferred".

## Cross-cutting findings (all groups)
1. **Exists is given to the runtime, not to MyCTO's need (High, O/S/G in all groups).** Agent Builder, Dev Studio, Notification Center, AI Gateway, Vault, Stellr and Q2C all exist. In 17 of the 19 Exists rows, the shared side still needs an owner to change something, or a proof that the brief's 16h configure-only ceiling can't absorb.
2. **No row owns the micro-SMB account model (High, all groups).**
   - The house-reseller vs direct-account decision drives identity, tenant isolation, pricing, credit, payment, Stellr and GDAP.
   - Tenant isolation's status depends on it. If each SMB gets its own customer number, existing `custNo` scoping applies and isolation drops to Needs extension.
   - Add a row owned by Customer Master and Architecture.
3. **Rows are missing (High).**
   - **Q2C pipeline agents:** Eligibility & Credit, Quote & Order Validation, Fulfilment Tracking and Billing & Settlement. 011 costs them at 112-192h of MyCTO work plus 36-58h of Architecture work.
   - **Source pollers behind Events & data ingestion.** There is no CBA card and no 011 hours line.
   - **Security-incident response (P-34)** and **retention/erasure (P-16, P-32).**
   - **Upload ingress and scanning.**
   - **The shared evaluation harness (P-11).** A9 is mapped to no component.
   - **Graph routes owned by the API Service team.**
4. **Double counting (High).**
   - Tenant guard: in the Assembler, profile, regional security registers, R5 and A1.
   - Retry, idempotency and read-back: in N-07, N-08, Orchestrator, Exception, Transact, A2 and A6, up to 162-244h on one pattern.
   - GDAP template, two-tenant tests and offboarding: in three regions.
   - Payment & tax: a separate row and also inside commerce & billing.
   - Ingress: in Web portal, the Channels allowance and the BFF.
   - Treat the A-items as roll-ups.
5. **Shared-capability descriptions mislead (Medium).**
   - **No CIS component behind the label:** "Case and state service pattern" (Order & case status) and "Event ingestion and polling".
   - **Claims with no evidence:** Teams "publishing" [K21].
   - **"Mobile push":** it targets only the Raptor app.
   - **"Tool policy (A5)":** implies a customer binding that the gateway doesn't perform.
   - **Venture builds labelled shared (Consent registry, Audit):** each names a New MyCTO service, so it is a venture build unless Privacy or Audit/Log Services take ownership.
6. **Labels conflict across the HTML, 011 and the CBA (Medium).**
   - Only a minority of rows agree across all three.
   - 011's deferrals (Teams, long-context memory, MCP server) don't appear in the HTML.
   - Some CBA "Feasible: Yes" verdicts contradict P-items in the same document (Web portal, Advisor, Transact).
   - Some CBA cards break the architecture rules: the router creates cases, N-03 carries write tools, and Teams cards take approvals.
7. **"External / deferred" hides MVP work (High).**
   - Vendor direct-resale rights (P-44) block Maria's bundle.
   - Customer GDAP acceptance (P-24, P-47) blocks Sam.
   - The CBA carries 22-34h and 28-42h of in-scope work for these two rows.

## What holds up
- These statuses hold:
  - Ops Console on AMIS + Human Task, and the Manual fulfilment fallback: Exists.
  - The Live meeting agent and On-site work: correctly deferred.
  - Tenant isolation and the Consent registry: New shared build. No per-end-customer boundary [P-14] and no consent API [K17] exist.
- Identity was already rated Needs extension, and that holds. GSSO has no non-reseller account type [C54].
- These are the right engines once their proofs pass:
  - CIS Vault, AI Gateway Prompt Shield/Text Analyze, Notification Center mail, and Dev Studio Workflow/Events/Schedule/Decision Rules
  - Knowledge Service for a shared, non-tenant corpus (D-12)
- These design choices are supported by the evidence:
  - Approvals only in the signed-in portal, with view-only email links.
  - A deterministic money path with the Orchestrator as sole writer.
  - Writes kept out of MCP (D-18).
- Sam's MVP signal (purchased minus assigned seats from Stellr) needs no new Graph routes.

## Model calibration
- **Gemini 4 Neon:**
  - Rated confidence High on every item.
  - Misread P-22 (a read counted as a write; retests passed).
  - Treated per-user activity as an MVP need.
  - Counted remittance and activity routes in G3.
- **GPT-6.2 Sol:**
  - Found the CBA rule breaks that the other models missed.
  - Gave large sizes with no local hour basis.
  - Rated two items at 100% present while also listing them as unproven.
- **Claude Opus 5.5:**
  - The best-evidenced.
  - Kept Exists on Compute, router and Secrets.
  - Gave unsourced uplifts for commerce, A6 and Identity.
  - Omitted the C45 retests.
