## Architecture

Sources: opus-arch.md (49 findings, 7 Accurate), sol-arch.md (33 findings, 0 Accurate in table), gemini-arch.md (36 findings, 1 Accurate). 118 finding IDs in total: 110 clustered into 48 issues below, 8 in "Agreed as accurate". Spot-checks done against the spec/SVG sources are marked "(spot-checked)".

### Consensus matrix

Sorted by models (3, 2, 1), then severity. Severity = highest given; "(split)" means the models disagreed.

| Issue ID | Issue (one line) | Raised by | Models | Severity | Verdict | Artifact(s) | What needs fixing |
|---|---|---|---|---|---|---|---|
| ARCH-01 | Identity propagation is unmodelled: no service/scheduled identity, and no trusted end-customer binding carried from BFF/session through Orchestrator to agents, MCP and background jobs | OPUS-A-20, OPUS-A-21, SOL-A-16, SOL-A-17, SOL-A-18, GEM-A-06 | 3 | High (split: Opus Medium, Sol/Gem High) | Missing | P1v2, P6v2, P7v2 | Add service/scheduled identity to control 1; show how a server-issued customer binding (e.g. case-scoped token) travels to MCP/connectors; define how scheduled jobs get an authorised tenant set and exclude revoked consent/GDAP; show approver identity carried to execute step. |
| ARCH-02 | Idempotency and unknown outcomes inconsistent: P1v2 asserts "submits once (idempotent)" as fact, P7v2 drops write-intent/correlation, none defines timeout with inconclusive read-back | OPUS-A-05, OPUS-A-24, SOL-A-20, GEM-A-11 | 3 | High (split: Opus-24 Medium) | Inconsistent / Missing | P1v2, P6v2, P7v2 | Mark downstream dedupe OPEN on P1v2; add write-intent/correlation and at-least-once rule to P7v2 Orchestrator/adapter; define "outcome unknown" state, stable operation ID per external leg, and who may retry. |
| ARCH-03 | Seat/licence/renewal write rail placed three ways (C K1, C K2, P6 M365 connector, P7 Commerce adapter) and Stellr read-back hop not drawn | OPUS-A-04, OPUS-A-27, OPUS-A-30, SOL-A-04, SOL-A-24, GEM-A-33 | 3 | High (split: Opus-27/30 and Gem Medium) | Inconsistent / Missing | C, P6v2, P7v2 | Settle one owner for Stellr subscription writes (D-20 says behind the Commerce adapter facade), draw that line with independent read-back, and separate seat-quantity change (commerce) from licence assignment (GDAP tenant admin). Fix C spec row K2 vs notes (spot-checked: spec line 26 vs line 118 contradict). |
| ARCH-04 | Agents hold direct lines to write-capable connectors / MCP; no read-only enforcement point; contradicts C "agents never touch the bus"; P6 "synced Ontology read" ends at a connector | OPUS-A-02, OPUS-A-26, SOL-A-02, GEM-A-03, GEM-A-15 | 3 | High (split: Opus-26 Low, Gem-15 Medium) | Missing / Inconsistent | P1v2, P6v2, P7v2, C | Show a read-only interface (credential or MCP proxy) with customer-scope enforcement for every agent read; end P6 synced reads at the Context Engine; list approved alternate readers in C; keep deterministic Transact off the LLM-oriented MCP path. |
| ARCH-05 | Manual fallback: provisioning failures have no route (only Commerce adapter feeds it), no return/reconcile path to Orchestrator, and task creator ambiguous | OPUS-A-08, OPUS-A-09, SOL-A-09, GEM-A-08, GEM-A-09 | 3 | High (split: Opus Medium/Low, Gem-08 Medium) | Missing / Inconsistent | P1v2, P6v2, P7v2 | Draw M365-connector failure route (or via Orchestrator), draw Ops disposition back to Orchestrator with read-back before resume, align P7 card ("Orchestrator creates task") with route 22, badge fallback with 5/6. |
| ARCH-06 | Exception Resolution agent retries state changes (an effectful agent), carries no 5/6/8 badges or LLM line, and Ops clearance is not separated from owner/credit authority | OPUS-A-06, SOL-A-28, GEM-A-16 | 3 | High (split: Opus/Gem Medium) | Inconsistent / Missing | P1v2, P6v2, P7v2 | State that the agent recommends and the Orchestrator re-executes using deterministic failure class; badge it; define staff principal, case-scoped grant and which gates are rechecked on resume. |
| ARCH-07 | C still models the retired nine-agent design (Eligibility, Quote Validation, Fulfilment, Billing & Settlement) incl. a settlement proposal, so its access matrix grants data to non-existent components | OPUS-A-03, SOL-A-23, GEM-A-31 | 3 | High | Inconsistent | C vs P1v2/P6v2/P7v2 | Rebase C's consumers and matrix on 4 journey agents + MyCTO Agent + Exception agent + Ops Console; rename Q2C record to match Order & case status; make any settlement role informational. |
| ARCH-08 | Onboarding writes (end-customer create/link, GDAP request, consent record) not drawn on any architecture page; Orchestrator->Commerce label covers only order submit | OPUS-A-10, SOL-A-15, GEM-A-20 | 3 | High (split: Opus/Gem Medium) | Missing | P1v2, P6v2, P7v2 | Add onboarding writes to the gated write path with actor, create vs link, GDAP/consent checkpoints and fail-closed transition; broaden the write label. |
| ARCH-09 | Teams MVP status differs (P1v2/P7v2 MVP and Operator's only channel; P6v2 later + Operator->portal); if Teams is dropped (Dec 4) Sam has no channel on P1/P7 | OPUS-A-17, OPUS-A-18, SOL-A-11, GEM-A-29 | 3 | High (split: Opus-17 Medium) | Inconsistent / Missing | P1v2, P6v2, P7v2 | Align channel scope across variants; add Operator->Web portal on P1v2/P7v2 so the contingency MVP is drawable. |
| ARCH-10 | P1v2 Teams card says "chat & approvals" and Email says "approval link", but the only decision route is portal->Orchestrator | OPUS-A-34, SOL-A-12, GEM-A-04 | 3 | High (split: Opus Low, Sol/Gem High) | Inconsistent | P1v2 (and P6v2 card per Gem) | State "approvals in portal only; links view-only" as P6/P7 do, or add an authenticated Teams->Orchestrator decision path bound to the same owner and offer. |
| ARCH-11 | P1v2 skeleton shows direct Graph to tenant and Entra/Intune signals in MVP; every other artifact routes via Stellr and defers Intune | OPUS-A-15, OPUS-A-16, SOL-A-10, GEM-A-28 | 3 | High (split: Opus Medium) | Inconsistent | P1v2 vs P6v2, P7v2, C | Add Stellr to P1v2; mark direct Graph/Intune later/OPEN; set Proactive Monitor MVP signal to bought-minus-assigned. |
| ARCH-12 | Quote creation (a Backbone write that can become an order, D-20) drawn as an agent "read" on P1v2/P6v2; no pre-approval fresh quote step; P7 MCP route label "catalog & quotes" vs read-only card; P6 route 22 direction unlabelled | OPUS-A-01, SOL-A-14, SOL-A-31, SOL-A-32 | 2 | High | Inconsistent | P1v2, P6v2, P7v2 | Split catalog/price read from quote create; route quote create via Orchestrator before approval; label request/result directions; relabel P7 route 14 "existing quotes". |
| ARCH-13 | Approval-to-execute binding: P1v2 lacks exact-offer/revalidate/no-email rules; no page defines approve/decline/retry/revision races or single consumption | SOL-A-13, GEM-A-19 | 2 | High | Missing | P1v2 (primarily), P6v2, P7v2 | Put immutable exact-offer approval and revalidation in the skeleton; define atomic decision-to-execute, single consumption, invalidation on scope/price change. |
| ARCH-14 | Context Assembler is a writer on P1v2/P6v2 ("read / write") but read-only on P7v2 and C | OPUS-A-12, SOL-A-01 | 2 | High (split: Opus Medium) | Inconsistent | P1v2, P6v2 vs P7v2, C | Choose the writer of record for MyCTO-created data in the skeleton and propagate; separate retrieval, authorised mutation and ingestion. |
| ARCH-15 | Events & ingestion writes Order & case status directly while the Orchestrator also writes case state; no reconciler or conflict rule | OPUS-A-25, SOL-A-03 | 2 | High (split: Opus Medium) | Missing / Inconsistent | P1v2, P6v2 (P7 routes via sole writer) | Separate commerce projection from workflow state; name the reconciler and conflict rule; ensure a feed cannot advance a case. |
| ARCH-16 | Store write/refresh paths missing: on P7v2 nothing writes Tenant profile, memory or retrieval index; on P1/P6 ingestion feeds only Order & case status, not tenant inventory | OPUS-A-11, GEM-A-01, GEM-A-02 | 2 | High (split: Opus Medium) | Missing / Inaccurate | P7v2, P1v2, P6v2 | Draw writer and refresh feed for each store (profile/inventory sync, memory write, index ingestion). |
| ARCH-17 | C has no entities for approval decisions, write-intent/correlation records or audit, which the write path depends on | OPUS-A-31, SOL-A-05, SOL-A-25 | 2 | High (split: Opus Medium) | Missing | C | Add approval record (actor, offer version, expiry, correlation), write-intent/attempt/verification records, exception record, Orchestrator W. |
| ARCH-18 | C card text says Transact "submits approved order or renewal" and Fulfilment "provisioning trigger", contradicting C's own matrix and all pages | OPUS-A-29, GEM-A-32 | 2 | High (split: Opus Medium) | Inconsistent / Inaccurate | C | Reword to "prepares / proposes". |
| ARCH-19 | Control badges and trust boundaries incomplete: tenant isolation (3) missing on M365 connector and other multi-tenant components, consent (2) missing on intake points, no internet-facing or MyCTO/Backbone trust boundary | OPUS-A-22, OPUS-A-23, GEM-A-05, GEM-A-17 | 2 | High (split: Opus Medium, Gem-17 Medium) | Missing / Inconsistent | P1v2, P6v2, P7v2 | Badge per-customer credential holders and intake points; draw trust boundaries separate from hosting boundaries. |
| ARCH-20 | Customer inputs (transcript upload, chat, consent, operator evidence) land directly in entities/agents; no governed upload store, quarantine or pre-persistence check | SOL-A-08, GEM-A-13 | 2 | High (split: Gem Medium) | Missing | C, P1v2, P6v2, P7v2 | Add consent-gated upload/media store and validation/staging before data becomes tenant context. |
| ARCH-21 | Events invoke Proactive Monitor directly on P1v2/P6v2, bypassing the Orchestrator dispatcher (P7v2 routes to Orchestrator) | OPUS-A-07, SOL-A-06 | 2 | Medium | Inconsistent | P1v2, P6v2 vs P7v2 | Route signals to the Orchestrator or state the exception; say who owns the resulting case and notification. |
| ARCH-22 | Variants diverge from the skeleton (renumbered routes, Assembler->agents vs via Orchestrator, LLM arrow source) yet claim "same connections"; no crosswalk | OPUS-A-13, OPUS-A-37, GEM-A-30 | 2 | Medium | Inconsistent / Inaccurate | P1v2, P6v2, P7v2, C | Add a route crosswalk (skeleton -> variant, changed/added/removed); standardise context delivery path. |
| ARCH-23 | MyCTO Agent has no drawn context path though P1 route 11 says "(MyCTO + agents)" and P6 claims scoped Ontology retrieval | OPUS-A-14, GEM-A-22 | 2 | Medium | Missing / Inconsistent | P1v2, P6v2, P7v2 | Draw it or state context arrives via the Orchestrator reply and fix the label. |
| ARCH-24 | Consent, approval records, approvers/limits and bundle allow-list have no store or OPEN item on P1v2/P7v2 (P6 partial) | OPUS-A-39, OPUS-A-42, GEM-A-14 | 2 | Medium (split: Opus-42 Low) | Missing | P1v2, P6v2, P7v2 | Name the system of record for each; add OPEN for approver/limit data on P1v2. |
| ARCH-25 | Customer-facing async delivery missing: no outbound proactive nudge path to Sam, no customer-initiated escalation, delayed status not tied to a case | SOL-A-29, GEM-A-12 | 2 | Medium | Missing | P1v2, P6v2, P7v2 | Draw nudge delivery to Operator channel and case-correlated status; separate customer help requests from automated exceptions. |
| ARCH-26 | P6v2 compute/dispatch hosting unclear: dispatcher "Functions + Automate" vs route "Function to AIP Logic"; Compute card unconnected | SOL-A-07, GEM-A-23 | 2 | Medium (split: Gem Low) | Inconsistent | P6v2 | State the execution boundary between conversational dispatch and scheduled work; connect or restyle Compute. |
| ARCH-27 | P1v2 at-least-once note sits mid-table in the spec (breaks the Exception agent row) and is absent from the SVG | OPUS-A-38, GEM-A-24 | 2 | Medium (split: Opus Low) | Inaccurate / Inconsistent | P1v2 spec + SVG | Move the note onto the Orchestrator card and render it (spot-checked: spec line 72). |
| ARCH-28 | P7v2 route 12 labelled "read only / no writes" but drawn with green read/write style and arrowheads into each store | SOL-A-33, GEM-A-27 | 2 | Low | Inconsistent | P7v2 spec + SVG | Point arrowheads store->Assembler or clarify legend. |
| ARCH-29 | Inbound status/signal feeds lack ingress authentication, customer-key binding, replay and ordering rules | SOL-A-19 | 1 | High | Missing | P1v2, P6v2, P7v2 | Define source auth, customer correlation and duplicate/stale-event handling before applying to context or cases. |
| ARCH-30 | Maria's hardware + cloud bundle shown as one order arrow; no parent-to-leg correlation or partial-commit outcome | SOL-A-21 | 1 | High | Missing | P1v2, P6v2, P7v2, C | Define per-leg correlation, partial-commit outcome and remediation owner. |
| ARCH-31 | C combines shared catalog facts and account-specific prices in one entity and access row | SOL-A-26 | 1 | High | Missing | C | Separate security treatment and keys for shared vs buying-account prices. |
| ARCH-32 | C blanket Tenant marker requires verified link/GDAP/consent, but the inputs that establish them are Tenant-marked (bootstrap deadlock) | SOL-A-27 | 1 | High | Inconsistent | C | Define a restricted bootstrap state distinct from the protected tenant slice. |
| ARCH-33 | Maria's trigger is only consented transcript upload; no "owner states hire" floor or HRIS/payroll future source | OPUS-A-19 | 1 | Medium | Missing | P1v2, P6v2, P7v2, C | Add typed-request floor and HRIS/payroll as Future source/OPEN. |
| ARCH-34 | C gives Ops Console blanket read on every entity (incl. PII, payments) vs case-scoped on all pages | OPUS-A-28 | 1 | Medium | Inconsistent | C | Make OC column case-scoped. |
| ARCH-35 | No page shows what consent revocation does to scheduled checks, in-flight workflows, credentials and stored transcripts | OPUS-A-41 | 1 | Medium | Missing | P1v2, P6v2, P7v2, C | Add Orchestrator-owned revocation path or OPEN item. |
| ARCH-36 | Proactive flow does not capture or enforce customer-selected areas of help | SOL-A-22 | 1 | Medium | Missing | all four | Store onboarding preferences and check before monitoring/nudging. |
| ARCH-37 | P1v2 route 2 label: spec "sign-up, consent, chat, approvals"; SVG "chat, approvals" | SOL-A-30 | 1 | Medium | Inconsistent | P1v2 | Align SVG with spec. |
| ARCH-38 | Request/response routes drawn single-headed (Orchestrator->Commerce, connector->Stellr/tenant, user->channel, portal->Orchestrator) against legend "double arrow = request / response" | GEM-A-07, GEM-A-10, GEM-A-21 | 1 | Medium (Gem-21 Low) | Inaccurate | P1v2, P6v2, P7v2 | Apply the legend consistently or redefine single arrow as "initiator". |
| ARCH-39 | P7v2 Long-context memory on Redis only, with Knowledge Service indexing note on the wrong card | GEM-A-18 | 1 | Medium | Inaccurate (should be Unverified: model knowledge) | P7v2 | State durable backing/retention or that durable memory is out of pilot; move indexing note to Retrieval index. |
| ARCH-40 | C mismatches: Ops Console inside AI Core agent box, K4 wired to S3, K3 reading S4 into orders, Proactive Monitor "hiring intent" | GEM-A-34 | 1 | Medium | Inconsistent | C | Align with P1v2/P6v2/P7v2 (spot-checked: C spec line 28 K4 source = S3). |
| ARCH-41 | C legend implies freshness is Foundry-only; P7 also polls and caches | OPUS-A-32 | 1 | Low | Inconsistent | C | Reword legend. |
| ARCH-42 | C readiness: Seat gap "Exists" and End-customer "Exists" vs 006 (derived rule; Extend) | OPUS-A-33 | 1 | Low | Inconsistent | C | Mark Partial to match 006. |
| ARCH-43 | P6v2 has no reply-correlation/timeout rule for slow dispatch from chat | OPUS-A-35 | 1 | Low | Missing | P6v2 | Add rule or reference OPEN 17. |
| ARCH-44 | P7v2 Ops Console claims audit-timeline read with no drawn path | OPUS-A-36 | 1 | Low | Missing | P7v2 | Draw or move claim to strip note. |
| ARCH-45 | Partner Center Insights (CLOUD-28062) not built; monthly aggregate | OPUS-A-40 | 1 | Low | Cited, not locally verifiable | C | Plausible; confirm in Jira. |
| ARCH-46 | P1v2 legend "cyan = external / actor" but cyan used on internal cards | GEM-A-25 | 1 | Low | Inaccurate | P1v2 SVG | Restrict cyan or fix legend (not spot-checked). |
| ARCH-47 | P1v2 spec card titled "Azure OpenAI" vs SVG "Shared LLM" | GEM-A-26 | 1 | Low | Inconsistent | P1v2 spec | Rename row (spot-checked: spec line 65). |
| ARCH-48 | Partner network border red dashed on P1/P7, grey on P6 | GEM-A-35 | 1 | Low | Inconsistent | P1v2, P6v2, P7v2 SVG | Standardise. |

**Agreed as accurate**

| Finding ID | Claim held to be accurate | Contradicted by another reviewer? |
|---|---|---|
| OPUS-A-43 | P6v2 commits write-intent + correlation before webhook and does independent read-back | Partly: SOL-A-24 says the outer Stellr verification hop is not drawn (see Disagreements) |
| OPUS-A-44 | P6v2 immutable exact-offer approval, revalidate on execute | Partly: SOL-A-13 says races/single consumption undefined |
| OPUS-A-45 | P6v2 Automate effects are at-least-once | No |
| OPUS-A-46 | Q2C abstracted to one Backbone card behind one adapter on P1/P6/P7 | No (C is the exception, ARCH-07) |
| OPUS-A-47 | C crosswalk 14 feeds -> 22 entities reconciles | No |
| OPUS-A-48 | P7v2 and C agree: Orchestrator sole writer, Assembler read-only | Partly: SOL-A-33/GEM-A-27 on arrowheads (ARCH-28) |
| OPUS-A-49 | Single approve/decline entry from signed-in owner via portal | Partly: SOL-A-12/GEM-A-04 on Teams "approvals" label (ARCH-10) |
| GEM-A-36 | Agents propose, Orchestrator executes; Q2C abstracted behind Commerce adapter | No |

Sol had no Accurate rows; its "What holds up" prose agrees with OPUS-A-43, -44, -46, -49 and GEM-A-36, and adds that P6/P7/C agree on bought-minus-assigned as the launch signal.

### Disagreements

- **ARCH-10 Teams approvals (Opus Low vs Sol/Gem High).** Spot-check: P1v2 route table has no Teams->Orchestrator decision route; only route 29 from the portal; Teams card text says approvals. Lean: Medium. It is a labelling contradiction, not a drawn bypass, but it sits on the money gate, so fix before review.
- **ARCH-28 P7 route 12 arrowheads (Sol: arrowhead only at Assembler, no marker-end; Gem: arrowheads into each store).** Spot-check: P7v2 SVG lines 734 and 738-741: the bus has marker-start at the Assembler and each drop to a store has marker-end. Lean: Gemini is correct on the SVG fact; severity Low either way.
- **ARCH-03 renewal rail direction (Opus: D-20 puts seat/renewal changes behind the Commerce adapter; Gem: move renewal to K1 to match C notes).** Spot-check: 001 D-20 "two rails behind one facade (N-08) ... Stellr subscriptions"; C spec line 26 (K2 renewal) contradicts line 118 (K1, citing D-20). Lean: Opus. C's note misreads D-20; moving to K1 as Gem proposes would contradict D-20.
- **ARCH-04 P6 "synced Ontology read" arrows (Gem High vs Opus Low).** Lean: Medium. It is an endpoint/label contradiction. It becomes High only if a live pass-through read is intended, because that would bypass the Assembler's fail-closed scope check.
- **ARCH-06 Exception agent (Sol High vs Opus/Gem Medium).** Lean: High. An LLM labelling an unknown-outcome submit as retryable can duplicate an order (010 RT-15 makes the same point), so this is money movement.
- **ARCH-02 / OPUS-A-24 vs GEM-A-11 (Medium vs High) on P1v2 "idempotent" assertion.** Lean: High, since duplicate orders are money movement and both platform pages mark dedupe OPEN.
- **ARCH-11 (Opus Medium vs Sol/Gem High).** Lean: High for the missing Stellr path in the skeleton, because it changes the integration topology. The Intune-in-MVP part alone is Medium.
- **ARCH-09 OPUS-A-17 Medium vs others High.** Lean: High. The Teams decision is an open pilot-scope item (Dec 4 review).
- **OPUS-A-43 Accurate vs SOL-A-24 Missing (P6 Stellr read-back).** Lean: both hold. The text commitment is accurate. The drawing lacks the hop, and prior A_redteam #2 resolution explicitly chose "no extra Stellr read-back connector drawn".
- **OPUS-A-44 Accurate vs SOL-A-13 Missing (approval binding).** Lean: both hold. P6 states revalidation; race and single-consumption rules are absent on all pages.
- **GEM-A-18 verdict.** The Redis durability critique is model knowledge, so the verdict should be Unverified, not Inaccurate. Prior B_redteam #4 deliberately split Redis live memory from the blocked long-term write path. Lean: Medium, Unverified.
- **GEM-A-07/-10/-21 arrowheads (Inaccurate, Medium).** Spot-check: all three specs' legends say "double arrow = request / response". Lean: Low. Many single-headed lines are plausibly "initiator" arrows; this is a legend-convention issue, not an architecture error.
- **OPUS-A-33 vs prior C_redteam #5.** C_redteam recommended badge "Exists; buying-account decision open" for End-customer; Opus now says Partial per 006. Lean: Opus. 006 is the later decision document and classes it Extend.

### Prior red-team cross-check

| Prior finding | Status | Matching ARCH-NN |
|---|---|---|
| A_redteam#1 exact-offer chain, pre-approval quote, revalidation/race | Still open: re-raised now (quote step and race; revalidation appears fixed in P6) | ARCH-12, ARCH-13 |
| A_redteam#2 intent + independent reconciler; Stellr read-back connector | Still open: re-raised now | ARCH-03, ARCH-02 |
| A_redteam#3 identity-to-registry, scope checks on all paths | Still open: re-raised now | ARCH-01, ARCH-04 |
| A_redteam#4 transcript upload to restricted storage | Still open: re-raised now | ARCH-20 |
| A_redteam#5 onboarding ECX create/link; approver limits in Slice 1 | Still open: re-raised now | ARCH-08, ARCH-24 |
| A_redteam#6 proxy/compute direction, 15-min cadence | Unclear (Run P scope) | - |
| A_redteam#7 Assembler read/write arrows; writes via named Actions | Still open: re-raised now (P6v2 again shows Assembler read/write) | ARCH-14 |
| A_redteam#8 portal sign-up wording; email recipients | Unclear | - |
| A_redteam#9 Azure-to-Foundry connector crosswalk | Unclear (a skeleton-to-variant crosswalk is now raised instead) | ARCH-22 (related) |
| A_redteam#10 FN-13 estimate / External chip | Unclear (Run E scope) | - |
| B_redteam#1 email approve/decline | Appears fixed on P7v2; still open on P1v2 (re-raised) | ARCH-10 |
| B_redteam#2 Billing proposes vs applies (N-04) | Still open: re-raised now (C Billing & Settlement role) | ARCH-07 |
| B_redteam#3 Ops/portal reads via Orchestrator | Still open: re-raised now (C Ops blanket read) | ARCH-34 |
| B_redteam#4 memory PROD personal-data ingest blocked | Appears fixed (P7 card notes block) | ARCH-39 (different angle) |
| B_redteam#5 per-agent client ID OPEN | Appears fixed (P7 OPEN 12); successor issue raised | ARCH-01 |
| B_redteam#6 verify & write back step | Appears fixed for orders; seat path re-raised | ARCH-03 |
| B_redteam#7 Graph/Intune labels, P-23 split | Still open: re-raised now (on P1v2) | ARCH-11 |
| B_redteam#8 fallback failures -> Orchestrator; manualCompleted route | Still open: re-raised now | ARCH-05 |
| B_redteam#9 Transact (no LLM) on MCP/LLM arrows | Still open: re-raised now (P7 Transact via MCP) | ARCH-04 |
| B_redteam#10 partner network out of MVP | Appears fixed (colour only re-raised) | ARCH-48 |
| C_redteam#1 Orchestrator write path; direct customer inputs; Assembler->agents | Still open: re-raised now (inputs part); Assembler->Orchestrator appears fixed in C | ARCH-20 |
| C_redteam#2 matrix R/P/W per agent | Still open: re-raised now | ARCH-07 |
| C_redteam#3 shared vs account pricing; PII marks | Still open: re-raised now | ARCH-31 |
| C_redteam#4 seat usage branches; Intune Later | Appears fixed | - |
| C_redteam#5 ECX badge; renewal via Stellr rail | Still open: re-raised now (renewal); badge disputed | ARCH-03, ARCH-42 |
| C_redteam#6 cadence legend live vs sync | Still open: re-raised now (inverse angle) | ARCH-41 |
| C_redteam#7 retrieval corpus test-only | Still open: not re-raised but artifact unchanged (not spot-checked) | - |
| C_redteam#8 proposed cadences on created cards | Unclear | - |
| C_redteam#9 gaps callout (Jira, payment, retrieval) | Unclear (C now lists 13 gaps) | - |
| C_redteam#10 source-to-entity crosswalk | Appears fixed (OPUS-A-47) | - |
| 03_redteam_research#1 submission criteria not approval lifecycle | Appears fixed in P6v2; race part re-raised | ARCH-13 |
| 03_redteam_research#2 reseller token not end-customer scope | Still open: re-raised now | ARCH-01 |
| 03_redteam_research#3 read-back only on Action success; at-least-once | Appears fixed in P6 text; ambiguous outcome re-raised | ARCH-02 |
| 03_redteam_research#4 external signup/hosting | Unclear (Run P scope) | - |
| 03_redteam_research#5 connector compute/schedule | Unclear (Run P scope) | - |
| 03_redteam_research#6 ECX create/link omitted; approval limits later | Still open: re-raised now | ARCH-08, ARCH-24 |
| 03_redteam_research#7 consent beyond Action criteria; upload storage | Still open: re-raised now | ARCH-20, ARCH-19, ARCH-35 |
| 03_redteam_research#8 retrieval/memory homes | Unclear | ARCH-39 (partial) |
| 03_redteam_research#9 success-only Action log; failed-attempt homes | Still open: re-raised now | ARCH-17 |
| 03_redteam_research#10 Automate email recipients | Unclear | - |
| 009#AI Core Workflow Orchestrator (concurrency, idempotent consumers) | Still open: re-raised now | ARCH-02 |
| 009#Onboarding & Discovery (sequence and recovery) | Still open: re-raised now | ARCH-08 |
| 009#Transact (bind to approved action version) | Still open: re-raised now | ARCH-13 |
| 009#Quote & Order Validation (pre-approval quote create) | Still open: re-raised now | ARCH-12 |
| 009#Exception Resolution (operational authority) | Still open: re-raised now | ARCH-06 |
| 009#AI Core region control (service/scheduled token) | Still open: re-raised now | ARCH-01 |
| 009#Context Assembler / N-05 caller authorisation | Still open: re-raised now | ARCH-04 |
| 009#Long-context memory erasure | Still open: not re-raised but artifact unchanged | - |
| 009#Commerce adapter / N-08 durable operation record | Still open: re-raised now | ARCH-02 |
| 009#Supervised manual fulfilment (evidence before complete) | Still open: re-raised now | ARCH-05 |
| 009#N-03 read-only MCP cannot bypass assembler | Still open: re-raised now | ARCH-04 |
| 009#Integration region control (per-operation Stellr evidence) | Still open: re-raised now (partial) | ARCH-03 |
| 009#Microsoft Teams app (pilot dependency) | Still open: re-raised now | ARCH-09 |
| 009#Web portal uploads (quarantine, consent before use) | Still open: re-raised now | ARCH-20 |
| 009#Email / mobile push (delivery is not approval) | Appears fixed on P6/P7; re-raised on P1v2 | ARCH-10 |
| 009#Live meeting agent (typed alternate input) | Still open: re-raised now | ARCH-33 |
| 009#Ops / Specialist Console (case rights) | Still open: re-raised now | ARCH-34, ARCH-06 |
| 009#Consent N-09 (revoke mid-workflow) | Still open: re-raised now | ARCH-35, ARCH-01 |
| 009#Tenant isolation (same-reseller customers) | Still open: re-raised now | ARCH-01 |
| 009#Policy, approvals (concurrent approve/decline) | Still open: re-raised now | ARCH-13 |
| 009#Audit / N-10 integrity | Still open: not re-raised but artifact unchanged | - |
| 009#AI guardrails (transcripts, tool results, memory) | Still open: not re-raised but artifact unchanged | - |
| 009#Customer M365 tenant (permission matrix per action) | Still open: re-raised now (partial) | ARCH-03 |
| 009#Minimum cases: Maria hardware/cloud lineage | Still open: re-raised now | ARCH-30 |
| 010#RT-01 custNo not a customer boundary; N-03 record tools | Still open: re-raised now | ARCH-01, ARCH-04 |
| 010#RT-02 N-05 has three callers | Still open: re-raised now | ARCH-04 |
| 010#RT-03 one approval, many operations | Still open: re-raised now (partial; P7 strip still "offer-bound gate tokens") | ARCH-13, ARCH-30 |
| 010#RT-04 owner gate as Human Task | Still open: not re-raised but artifact unchanged (P7 strip 5 "Decision Rules + Human Task", spot-checked) | - |
| 010#RT-05 approver impersonation via GDAP reset / emailed code | Still open: not re-raised but artifact unchanged | - |
| 010#RT-06 scheduled/background identity | Still open: re-raised now | ARCH-01 |
| 010#RT-07 fraud/KYC/denied-party screening | Still open: not re-raised but artifact unchanged | - |
| 010#RT-12 Maria reduced journey; trigger | Still open: re-raised now (partial) | ARCH-33 |
| 010#RT-13 ungated writes; provenance tagging | Still open: not re-raised but artifact unchanged | - |
| 010#RT-14 Orchestrator holds every write credential | Still open: not re-raised but artifact unchanged | - |
| 010#RT-15 LLM on the retry decision | Still open: re-raised now | ARCH-06 |
| 010#RT-17 Teams bot / Entra app registration | Still open: re-raised now (scope side) | ARCH-09 |
| 010#RT-19 transcript consent from all participants | Still open: not re-raised but artifact unchanged | - |
| 010#RT-20 revocation lag | Still open: re-raised now | ARCH-35, ARCH-01 |
| 010#RT-08, RT-09, RT-10, RT-11, RT-16, RT-18, RT-21, RT-22, RT-23 | Unclear (Run P/E or business scope, not assessed in arch run) | - |

Status totals (87 prior findings; the grouped 010 row counts as 9): Still open, re-raised now: 51. Still open, not re-raised but artifact unchanged: 10. Appears fixed: 7. Unclear: 19. Rows marked "appears fixed on one page, re-raised on another" are counted as re-raised.

**New ARCH issues (not in any prior red team):** ARCH-09 (cross-variant Teams inconsistency; prior work raised Teams as a scope decision, not a variant mismatch), ARCH-11 (P1v2 skeleton vs Stellr), ARCH-14 for P1v2 skeleton (prior was on A only), ARCH-15, ARCH-16, ARCH-18, ARCH-19 (badges and trust boundaries), ARCH-21, ARCH-22, ARCH-23, ARCH-25, ARCH-26, ARCH-27, ARCH-28, ARCH-29, ARCH-32, ARCH-36, ARCH-37, ARCH-38, ARCH-40, ARCH-42 (contradicts prior advice), ARCH-43, ARCH-44, ARCH-45, ARCH-46, ARCH-47, ARCH-48. Partly new: ARCH-10 (P1v2 only; fixed elsewhere), ARCH-17 (C side), ARCH-31 (pricing part of C#3).

### Top must-fix candidates

1. ARCH-01: 3/3 models. Tenant isolation rests on a customer binding that no page shows travelling through agents, MCP and scheduled jobs (prior 03#2, 010 RT-01/RT-06 still open).
2. ARCH-02: 3/3. Duplicate order or seat change risk; the skeleton asserts exactly-once while both platform pages mark it OPEN.
3. ARCH-03: 3/3. The known Stellr false-success risk is on a write path that is drawn three different ways, with no consistent read-back.
4. ARCH-04: 3/3. Agents can reach write-capable, credential-holding connectors with no read-only enforcement point.
5. ARCH-13 with ARCH-12: the money gate. The skeleton lacks exact-offer binding, quote creation is drawn as an agent "read", and races are undefined (prior A#1, 009, 010 RT-03).
6. ARCH-05 with ARCH-06: failure handling. Provisioning failures have no route, there is no reconcile-before-resume path, and an LLM agent sits on retries.
7. ARCH-07: C, the data map all pages depend on, still grants access to four agents that no longer exist (prior B#2 and C#2 still open).
8. ARCH-09: if Teams is dropped (open Dec 4 decision), Sam has no channel on the skeleton or the CIS page, which blocks the contingency pilot.

### Reviewer notes

- **Leak/bias:** Opus disclosed that two workspace-wide greps returned one-line snippets from off-limits files (C_redteam.md, 03_redteam_research.md). It says no finding relies on them. OPUS-A-30 and the renewal-rail point do coincide with C_redteam#5, but Opus cites 001#D-20 independently, and my spot-check confirms D-20 supports it. Sol and Gemini made no disclosure.
- **Image coverage:** Opus viewed only the P7v2 and C PNGs; it judged P1v2 and P6v2 from spec plus SVG greps. Gemini relied heavily on SVG line references, and its colour/arrowhead findings (ARCH-38, -46, -48) are SVG-attribute claims I only partly spot-checked (legend text confirmed). Sol cited SVG labels but made one SVG factual error (ARCH-28 marker-end).
- **Verdict discipline:** Gemini marked several model-knowledge or convention claims as Inaccurate (GEM-A-07, -10, -18, -21), where the brief requires Unverified for model knowledge. Opus used Unverified correctly once (OPUS-A-27). Sol put no Accurate rows in its table, and its "What holds up" is prose only.
- **Style:** Sol finds cross-cutting, design-level gaps (races, ingress auth, partial bundle legs, bootstrap deadlock), and most of its single-model High items are new. Opus is the most evidence-anchored on spec-vs-spec consistency. Gemini adds most of the cosmetic/SVG items and broad badge-coverage claims.
- **Coverage gaps (all three):** none re-raised 010 RT-04 (owner gate as Human Task, still on P7 strip 5), RT-05 (approval factor independent of the customer tenant), RT-07 (fraud/KYC), RT-13 (provenance of model-written context), RT-14 (Orchestrator credential blast radius), RT-19 (multi-party transcript consent), or 009 audit integrity and guardrail coverage. Payment/settlement architecture was barely examined. That is partly by design (Run P/E), but the C settlement role touches it.
- **Severity calibration:** Opus rated most issues Medium where Sol and Gemini rated High. Every 3-model cluster ended High because at least one reviewer rated it High. The "(split)" notes show where that rests on one reviewer.
