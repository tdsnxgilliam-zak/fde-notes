---
tags:
  - fde
  - mycto
  - platform
  - capabilities
updated: 2026-12-08
---
# Which capabilities to prioritize for the architecture review

This note ranks the capabilities in [[000-synthesis]] for the deeper review with the architecture team. The ranking uses the evidence from the reconciliation ([MyCTO Architecture Reconciliation](https://claude.ai/artifact/Vs2YzXemkpnLwnyknyMBKF)) and from the Jira and Bitbucket checks on 2026-12-08. Candidates beyond the list are in [[001-beyond-the-seven]].

**One change to the synthesis:** #2 (trusted customer data) and #5 (audit trail and running it in production) are merged into one capability, **Trusted data and decision evidence**. The seven become six. The merged capability is widened to cover reasoning and decision traces from AI models, as one platform that every product shares, not a log that each venture builds for itself. See [[#Trusted data and decision evidence (merged #2 and #5)]].

## Bottom line
**Prioritize #1, #3 and #7, then bring the merged #2+#5 as the fourth item.**
- Fold the write-safety pieces of #4 into #3.
- Fold the ownership questions from [[001-beyond-the-seven]] into #7.
- Bring the merged capability as a shared-platform ask: one decision-trace contract and store for every AI product. It's cheap to agree now and expensive to retrofit after each product has built its own.
- #6 and the rest of #4 are the second wave.

The first three are where Jira and the code still leave real gaps, where the architecture team disagrees with us, and where other teams' release schedules decide our speed. The fourth is the one capability where nobody owns the shared version yet. That's exactly the use-case-specific trap: each product ends up building its own logs.

## How the capabilities stack up against the evidence

| #   | Capability                         | What Jira and the code show                                                                                                                                                                                                                                                                                                                                                                                                                                                | Disputed with architecture?                                                                                                  | Velocity risk                                                                                      | Priority                                                             |
| --- | ---------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| 1   | Identity, access, consent          | The reseller is the only boundary everywhere outside `stellr-lwum-ui`. The Reseller API authenticates the reseller, and MCP aggregates scope by a reseller number taken from the request. The LWUM refresh and consent scripts also take customer IDs from the request. The consent grant includes `Directory.ReadWrite.All` and `Application.ReadWrite.All`. `stellr-lwum-ui` has 18 open security findings.                                                              | **Most**: their audit says "solved in code"                                                                                  | High: four owners for `euNo` propagation                                                           | **1st**                                                              |
| 3   | Multi-step work with approvals     | The building blocks exist: the Pause node, the B113 replay guard, PO-number lookup. SERVICEAPI-5708 can be switched off and Teams bypasses it. The production quote card is internal.                                                                                                                                                                                                                                                                                      | Yes: they treat 5708 as the gate                                                                                             | Medium: the pod can build this if the room agrees the binding approval lives in the pod's workflow | **2nd**                                                              |
| 6   | Release and testing                | Approved deployments wait for NDP release windows. Agents can only be tested after deploy (SERVICEAPI-5726/5727 are 12 weeks late). There is no pod release lane.                                                                                                                                                                                                                                                                                                          | Neither document covers it                                                                                                   | **Highest**: this is the delivery lane                                                             | **3rd**                                                              |
| 2   | Trusted data and decision evidence | **Data:** the inventory exists and the seat API is live (both code-checked). The source is a batch data-warehouse pipeline, and deletion works for a whole index but isn't proven for every copy. **Evidence:** four separate logs (workflow, Data_Change, AgentForge, AI Gateway), and DBRIDGE-582 joins only two. The Agent Bridge runtime emits its own `subAiLog` per flow. AgentForge thread retention isn't documented. TestAs sessions can read prompt logs (P-37). | Yes, on evidence: their audit plans N-10 as a "lightweight MyCTO case-timeline linker", which is use-case specific by design | Medium: owners split across log-service, AI Gateway, AgentForge, Security and Privacy              | **4th**: bring the shared trace contract                             |
| 5   | AI agent runtime                   | NDP-9153, NDP-7776 and NDP-8790 are Verified. Gaps: structured output is overdue, AgentForge thread retention, preflight coverage of injected context, and one client per tenant.                                                                                                                                                                                                                                                                                          | No: they're largely right                                                                                                    | Medium                                                                                             | Wave 2: P6.3 under #1, P6.7 under #7. P6.8 hands its traces to #2+5. |
| 4   | Connecting to systems              | The connections exist. SubmitPO returns HTTP 200 on errors, and nothing has idempotency keys. DBRIDGE-613 has only been estimated.                                                                                                                                                                                                                                                                                                                                         | Little                                                                                                                       | Medium                                                                                             | Fold P4.4 into #3; P4.5 can wait (polling works)                     |

## What to take into the review

1. **#1, centered on P1.2, P1.3, P1.5 and P1.7.**
   - P1.7 (proof of authority in the customer's environment) was only 1/3 in the synthesis, but the consent-scope finding makes it a top-tier piece, so promote it.
   - Use the two-customers-under-one-parent proof test.
   - Open questions: does `euNo` become a platform-wide claim, and can MyCTO use a narrower Graph grant?
2. **#3, centered on P3.3, P3.4 and P3.5, plus P4.4.**
   - The question to settle is whether the binding approval sits in the workflow, outside the agent.
   - The code now supports a concrete design: deterministic PO numbers, operation polling, checking the response body rather than the HTTP status, and Pause plus a resume event.
   - That turns this into an agreement on approach rather than an open-ended discussion.
3. **#7, centered on P7.1, P7.2 and P7.5, plus B6 and gap D2 from [[001-beyond-the-seven]].**
   - Add owner, lead time and "can the pod provision it itself?" to every row.
   - This is where speed is decided.
4. **#2+5, centered on DT.1, DT.3, DT.4 and DT.5 (below), plus P2.3 and P2.7.**
   - Ask for one decision-trace contract and store that any AI product writes to, owned by a platform team rather than by MyCTO.
   - Questions for the room:
     - Who owns it?
     - Does it extend log-service, AI Gateway logging, or neither?
     - Can AgentForge threads and gateway logs be reached for retention and erasure?
     - Will TestAs and support access to prompts be closed?

### Second wave
- **#6:**
  - P6.3 (tool permissions and autonomy) goes with #1 agent identity.
  - P6.7 (evaluation harness) goes with #7, because of the test-after-deploy limit.
  - P6.8 (AgentOps monitoring) captures each run and passes the record to #2+5, which stores and governs it.
- **#4:** P4.5 (incoming events) waits until DBRIDGE-613 has a date. Polling covers the first journey.

---

## Trusted data and decision evidence (merged #2 and #5)

**In plain English:** one governed record of what is true about each customer and of every decision made about them. That covers decisions by people, jobs and AI models. Each fact and each decision says where it came from, when, who or what made it, what it was based on, and what it led to. Copies can be found, explained and deleted.

**Why merge:** the synthesis already treats these as the same concern from two sides.
- P2.2 (where each fact came from) and P5.1 (who did what and why) are both provenance.
- Deletion (P2.7) has to reach the audit and trace stores.
- An AI recommendation is a derived fact *and* a decision.
- Splitting them produces exactly what CIS has today: separate stores with no single answer to "why is this true, and why did we act on it?".

**Why decision traces must be a shared platform:**
- **Every AI product needs them.** Each one has to explain a recommendation to a customer, an auditor or its own team, and evaluate whether its models are improving.
- **Each team is building its own today:**
  - The Agent Bridge runtime returns a flow-specific `subAiLog`.
  - The Flagship agent and `sales-ai-service` keep their own history.
  - The architecture audit plans a MyCTO-only N-10 linker.
  - Each one is a separate format, access model and retention gap.
- **Governance only works once.** Who can read prompts, how long traces live and how erasure reaches them have to be decided once and enforced centrally. Doing it per product means a separate privacy review for every product.
- **Evaluation needs it.** Replaying past decisions against a new model or prompt version (P6.7) only works if traces share one shape.
- **Prior notes agree.** [[010-mycto-cis-deep-red-team]] RT-24 already classes the audit service as "should share", led by log-service.

**What "reasoning trace" means here:** record the **decision evidence**:
- what the model was asked and the exact context it was given;
- which model, prompt and tool versions ran;
- every tool call and result;
- the structured output;
- the model's stated rationale as claims with sources and labelled assumptions.

Don't make the raw internal reasoning tokens the system of record. They may not be available, may not reflect how the answer was actually produced, and can carry sensitive data. The evidence above is what can be checked, explained and replayed.

**Product layer on top (not counted):** the entity types and profile fields, which decisions a product records, its explanation wording, report content and pilot scorecard thresholds.

### Pieces

Pieces from #2 and #5 keep their synthesis IDs. New decision-trace pieces are DT.

| ID | Piece | What it means | How to prove it (pass/fail) | Evidence today |
|---|---|---|---|---|
| P2.1 | Records with stable IDs, linked across systems | As in [[000-synthesis]] | As in [[000-synthesis]] | Inventory tables exist (NDO-34476, code-checked) |
| P2.2 | Where each fact came from, and fact vs guess | As in [[000-synthesis]] | As in [[000-synthesis]] | No provenance field in the inventory feed |
| P2.3 | Freshness, and "unknown" is not zero | As in [[000-synthesis]] | As in [[000-synthesis]] | Batch pipeline from Graph through HDFS and Azkaban (code-checked). "Refresh now" queues a batch run. |
| P2.4–P2.6, P2.8 | History, reference tables, per-customer query, backup | As in [[000-synthesis]] | As in [[000-synthesis]] | Not tested in this review |
| P2.7 | Retention and deletion everywhere copies live | Now also covers traces and model-side copies | Delete person P. **Pass:** gone or redacted in the stores, the indexes, the trace store, agent threads and gateway logs, with a completion record listing each | Knowledge-service deletes a whole index. AgentForge thread retention isn't documented. |
| P5.1 | Tamper-proof record of every important action | As in [[000-synthesis]] | As in [[000-synthesis]] | Four separate logs |
| P5.2–P5.7 | Customer history, access reviews, tracing, alerts, process numbers, cost | As in [[000-synthesis]] | As in [[000-synthesis]] | AI Gateway budgets (NDP-8790) and detection dashboard (NDP-7776) Verified |
| DT.1 | **One decision record per model run** | Each run records the request, references to the exact context it got (with hashes, not copies), model/prompt/tool versions, tool calls and results, structured output, and the stated rationale as claims with sources and assumptions. | Run one recommendation. **Pass:** one ID returns every field. The context hash matches the data the run received, and every claim names a source or is labelled an assumption. | Gateway and AgentForge logs exist separately. Structured output (SERVICEAPI-5726/5727) is overdue. |
| DT.2 | **Decisions linked to what they caused** | A decision record links forward to the approval, workflow step and external change it led to. It also links to any human override and its reason. | From an order, follow the links back. **Pass:** you reach the recommendation, its context and the approver. A rejected recommendation shows the override reason. | No cross-log link today |
| DT.3 | **One contract for every product** | Every AI product writes the same schema with the same correlation and customer IDs to one service, with no product-specific log format. Products can add fields but not change the core. | Two unrelated products (one outside MyCTO) record decisions. **Pass:** one query by customer returns both in the same shape, and neither product built its own store. | Agent Bridge `subAiLog`, Flagship and `sales-ai-service` each have their own. N-10 is planned as MyCTO-only. |
| DT.4 | **Who can read traces** | Traces are scoped per customer. Sensitive fields are masked. Prompts and context are readable only by named roles, and every read is logged. Impersonation and test sessions can't read them. | A support user, a TestAs session and a user from another customer try to open A's trace. **Pass:** only the named role succeeds, the others are refused, and every attempt is logged. | P-37: log access enforcement is off by default, and TestAs can see prompt logs |
| DT.5 | **Retention and erasure reach traces** | Retention rules for each trace type. Erasure redacts personal content in traces, agent threads and gateway logs, and keeps integrity hashes. | Erase customer user P. **Pass:** P's content is gone from every trace store within the window, the hashes still verify, and a completion record lists each store. | AgentForge threads have no documented delete. RT-21: hashes alone are not erasure. |
| DT.6 | **Replay and explain** | From a decision record, rebuild what the model saw and why, produce a plain-language explanation, and re-run the same inputs on a new version for evaluation. | Pick a decision from last month. **Pass:** the explanation matches the original record. Re-running on prompt v2 produces a comparable result scored by the evaluation harness (P6.7). | No replay path today. Proof test 8 in [[012-mycto-cis-db-feas]] asks for it. |
| DT.7 | **Tamper evidence** | Decision records are append-only and carry an integrity check that detects edits or gaps. | An admin edits a past record. **Pass:** the edit is refused or detected, and the attempt is itself recorded. | Not documented for any of the four logs |

**Ownership caveat:** the merged capability spans a data-platform owner (records, lineage, deletion) and an SRE/observability owner (alerts, incidents; P5.5 and P5.6). If one owning team is required, P5.5 and P5.6 can move to #7 as "run" concerns. Decision traces stay here.

**Boundary with #6:** #6 *captures* each run inside the agent runtime (P6.8). This capability *stores, links, governs and replays* it for every product. A product can swap runtimes without losing its decision history.

---

## Notes on the review logic

- **The 3/3 agreement on the top five is a real signal.** The models disagreed only on the order of #2–#4. Gemini ranked workflow #2 and data #4, which matches what the reconciliation found on CIS.
- **The synthesis put data above workflow; for this review, workflow comes first.** "Even a read-only first result needs correct data" is true, but on CIS that data already exists and is code-checked. The binding constraint is exactly-once approvals. Merging with #5 shifts the merged capability's value toward evidence and governance, where the shared-platform gap is.
- **Opus was the strongest.** It had clear placement rules (consent in #1, deletion in #2), explicit ranking logic, and treated partner access as disputed.
- **Sol drew the tightest boundaries but went thinnest.** It has 27 subcomponents against Opus's 36, flags its own heavy reliance on inference, and has no backup/restore or operation catalogue.
- **Gemini merged too much.** It put notifications inside integration, secrets inside identity, and backup and data masking inside data. Its proof tests read more like a feature list.
- **None of the models made decision traces a platform concern.** All three folded AI traces into general audit (OP-C5.1, SO-C5.3, GE-C5.1) or into the AI-runtime near miss. The DT pieces here are new, not blind-reviewed and graded Inferred. Put them through the same three-model review before they're scored.
- **#6 and #7 weren't part of the blind run.** The synthesizer added #6 afterwards, and the models only named #7 without breaking it down. Sharpen #7's proof tests before the room labels them; P7.5 and P7.6 are graded "Inferred".
- **Keep B1 (shared business model with governed actions) off the slides.** It's the strongest unreviewed candidate, but it reads like Foundry's feature list, which the neutrality gap D4 in [[001-beyond-the-seven]] warns against. Use it instead as the end-to-end test (gap D1): one licence change across all six capabilities, with one customer key, one correlation ID and one decision timeline.

## Follow-ups
- Update [[000-synthesis]] to six capabilities, or record the merge there as a review-time decision.
- Run the DT pieces through the blind three-model review.

## Sources
- [[000-synthesis]], [[001-beyond-the-seven]], [[opus]], [[sol]], [[gemini]]
- [MyCTO Architecture Reconciliation](https://claude.ai/artifact/Vs2YzXemkpnLwnyknyMBKF), §04 (Jira) and §05 (code)
- Code checked on 2026-12-08: `SNXAPI/stellr-reseller-api`, `SNXAPI/cis-partner-api`, and ISD Dev Studio configs (`vendor_process_microsoft_pull_user_license`, `microsoft_loadcustomerusersandlicenses`, `vendor_process_microsoft_grant_app_consent`, `agent-bridge-runtime-agent`, `decision-node-basescript.rule.pause`, `pf_mcp_tool_get_top_skus`). The PONE Java services weren't readable.
- [[010-mycto-cis-deep-red-team]] (RT-21, RT-24), [[012-mycto-cis-db-feas]] (audit replay proof test, AgentForge thread retention, P-37), [[004-mycto-cis-arch]] (original meeting prep)
