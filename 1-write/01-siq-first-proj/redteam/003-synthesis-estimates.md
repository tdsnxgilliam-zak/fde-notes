## Estimates and reuse/extend/new

Inputs: opus-estimates.md (OPUS-E-01..46), sol-estimates.md (SOL-E-01..42), gemini-estimates.md (GEM-E-01..39); 127 findings in all. Prefixes below: O = OPUS-E, S = SOL-E, G = GEM-E. Verdict and severity terms follow redteam\_brief.md. Spot-checks were made by grep against 001, 002, 003, 004, 005, 011 and the A spec. Paths are relative to proj\mycto\ unless noted.

### Consensus matrix

Sorted by number of models (3, 2, 1), then by highest severity. Each non-Accurate finding ID appears in exactly one row.

| Issue ID | Issue (one line) | Raised by (finding IDs) | Models | Severity (highest; disagreement) | Verdict | Artifact(s) | What needs fixing |
|---|---|---|---|---|---|---|---|
| EST-01 | 005 headline "same MVP, ~70% less" compares different scopes (Teams, payment, MCP, testing, reports, agent count) | O19, S01, G27 | 3 | High (all agree) | Inconsistent / Inaccurate | 005, 003 | Normalise scope and acceptance criteria before quoting a percentage. Keep the historical ratio apart from any platform-choice figure. |
| EST-02 | "Five foundational services worth ~500-700 h" is gross, not net, and does not trace to 001 cards | O18, S10, G28 | 3 | High (Opus Medium) | Inaccurate / Unverified | 003, 005, 006 | List the 001 cards behind the figure and show the net saving after Foundry's own Automate, Workshop and Security hours. |
| EST-03 | Audit worked example (CIS 130-190 h vs Foundry 10-20 h) does not reconcile with 001, and the Foundry log is success-only | O17, S11, G13, G37 | 3 | High (Opus Medium; G37 Low) | Inconsistent / Inaccurate | 005, 001 | Derive the CIS figure from 001 (register gives 88-126 h). Price Foundry parity work (failures, correlation, retention). |
| EST-04 | Foundry "6-10 weeks" ignores sprint capacity, lead times and Sprint 1 blockers; week 6 is only Maria-to-approval | O20, S05, S33, G29 | 3 | High (Opus Medium) | Inaccurate / Inconsistent / Missing | 003, 005 | Apply the same lead-time accounting as CIS. Separate demo, delivery and production-release dates. Use a capacity floor of at least 4 sprints. |
| EST-05 | N-04 remittance matching (money movement) is excluded from 001 hours, undisclosed in 002 and 005, and unpriced in 003 Sprint 5 | O10, S29, S41, G11, G36 | 3 | High (G36 Medium) | Missing / Inconsistent | 001, 002, 003, 005 | Price N-04 or exclude it with a named owner on both platforms. Resolve D-09 against the money-change gate rule. |
| EST-06 | Payment execution priced only on CIS (24-40 h, itself thin); Foundry has 0 h | O40, S30, G12 | 3 | High (Opus Medium) | Missing / Inconsistent / Inaccurate | 001, 003 | Pick invoice-only or full payment (auth, capture, expiry, refund, reconciliation) and price the same scope on both platforms. |
| EST-07 | No run cost, licensing, ops staffing or manual-queue SLA in the comparison | O14, S32, G30 | 3 | High (Opus, Sol Medium) | Missing | 001, 003, 005 | Add a run-cost and staffing scenario for both platforms (licences, tokens, Ops queue, on-call). |
| EST-08 | Graph/activity/device routes at 24-40 h vs CLOUD-28062 80-120 h; Foundry prices 0 h for the same dependency | O16, S36, S42, G10 | 3 | High (Gemini; Opus, Sol Medium) | Inconsistent / Inaccurate / Cited | 001, 003, 004, 011 | Split route delivery (CIS API/Stellr owners) from adapter wiring. Use one figure on both sides of 005. |
| EST-09 | Foundry Security and governance (40-60 h) omits identity binding, consent lifecycle, erasure and app-layer isolation | O43, S12, G17 | 3 | High (Opus Medium) | Missing / Inaccurate | 003 | Add identity/membership, consent revocation, erasure across copied data and app-layer scoping lines. (G17 also disputes Orchestration 24-40 h.) |
| EST-10 | 011's 55/45 Architecture/MyCTO split conflicts with its own "Pod-owned new" dispositions and is not reproducible | O08, O09, S16, G25 | 3 | High (Opus; others Medium) | Inconsistent / Inaccurate / Missing | 011 | Re-allocate the pod-owned N-xx rows, or change the dispositions. Report the split as a range. Name an accepting owner for each A1-A9 charge. |
| EST-11 | 011 pilot (800-1,320 h) prices no shared platform implementation (A1-A3) and no fail branch | O34, S18, G20 | 3 | High (all agree) | Missing | 011 | Add an estimate (or a TBD with owner and date) for A1-A3 shared changes and a branch for failed proofs. Label 800-1,320 h as "pod plus validation only". |
| EST-12 | "No hours are double counted" is false: CI checks, GDAP lifecycle, Stellr seat change, account creation, gate links and dispatch form are each priced in 2+ places | O31, S20, S21, S22, S23, G09 | 3 | High (Sol, Gemini; Opus Low) | Inaccurate / Inconsistent / Missing | 001, HTML | Assign each shared mechanism to one card and restate the claim. Magnitude is disputed: about 40-80 h (Opus) vs 130-210 h (Gemini). |
| EST-13 | Reuse labels on Compute, Azure OpenAI, Retrieval and Key Vault hide open proofs (P-04, P-05, P-15, P-36) | O26, O27, S24, S25, G22, G23, G24 | 3 | High (Sol on Key Vault; others Medium) | Inaccurate / Inconsistent | 001, HTML | Relabel as Conditional / Configure with the open proof named. Re-size Compute. |
| EST-14 | Estimates ignore 2026-12-04 scope drift: transcripts doubted, Teams questioned, Google tier 1, HRIS trigger | O37, S38, G35 | 3 | High (Gemini Medium) | Missing / Inconsistent | 001, 003, 011, meeting 003 | Price Google and HRIS options and a no-transcript Maria start on both platforms, or record that tier 1 is not approved. |
| EST-15 | Component counts disagree: 39 vs 40 cards; 4 vs 5 New (N-03) | O39, S08, G03 | 3 | Medium (Opus Low) | Inconsistent | 001, HTML, 002, 005, 011 | Use one count and state whether N-03 is a component. The hours do not change. |
| EST-16 | A spec carries 556-892 h but lists work outside the plan (FN-10 8-16 h, retrieval 16-32 h, FN-08 memory), and Testing has no anchor card | O23, S02, S04, G34 | 3 | Medium (Opus Low) | Inconsistent / Missing | A spec, 003 | Fold the required FN items into 003 or mark them out of the MVP in both documents. Show Testing 40-60 h on the diagram. |
| EST-17 | 003 says "three business tables"; its table has two plus a transcript upload. Feed counts differ across 003, 004 and 006 | O22, S03, G33 | 3 | Medium (Opus, Sol Low) | Inaccurate / Inconsistent | 003, 004, 006 | Publish one canonical data inventory and correct the count. |
| EST-18 | The 90 h/week and hours-per-engineer-year assumptions are unattributed, and the week figures are rounded | O38, S07, G04 | 3 | Low (all agree) | Inconsistent / Inaccurate | 002, 005, 011 | State the assumption once (3 engineers x 30 h) in 005, and mark rounded figures as such. |
| EST-19 | "Only 4 New / 28 Extend" and "most of it extends" contradict 011 (55% net-new by hours); Extend cards contain new services | O06, O07, O28, G21 | 2 | High (O06, O28 Medium) | Inaccurate / Inconsistent | 001, 002, 005, 011 | Report build type by hours. Relabel or split Orchestrator, Assembler, Tenant isolation and Q2C. |
| EST-20 | Integrated test/UAT/release is missing in the CIS full scope; Foundry's 40-60 h covers synthetic E2E only | O12, S34 | 2 | High (both) | Missing | 001, 003, 005 | Add equivalent acceptance (UAT, fix/retest, rollback rehearsal) on both sides. |
| EST-21 | PM, UX, contingency and non-engineering overhead are absent on both platforms | O13, G14 | 2 | High (both) | Missing | 001, 003, 011 | State the exclusion or add an overhead layer applied equally. |
| EST-22 | Foundry customer portal (60-100 h) assumes consumer-mode external sign-up that is unverified | S14, G16 | 2 | High (both) | Unverified / Inaccurate | 003, A spec | Make portal sizing conditional on entitlement and onboarding proof. Add FN-10 and reports parity. |
| EST-23 | Foundry writeback (60-100 h) lacks idempotency, timeout-after-commit recovery and per-rail reconciliation | S13, G18 | 2 | High (Gemini Medium) | Missing / Inaccurate | 003, A spec | Price per-operation recovery and read-back (FN-06, FN-11), or keep the affected writes out of scope. (G18 also disputes Testing 40-60 h.) |
| EST-24 | 002 and 005 still headline the full scope; 011's pilot numbers are not reconciled, and 011's pilot packages imply the full scope is under-sized | O33, G32 | 2 | High (both) | Inconsistent | 002, 005, 011 | Show full-MVP and pilot figures side by side for both platforms. |
| EST-25 | "Five business decisions, not technology" omits technical go/no-go gates (owner identity, safe-write proof, platform unknowns) | O42, S09 | 2 | High (Opus Medium) | Inconsistent | 002 | List the technical prerequisites alongside the five decisions. |
| EST-26 | Size classes have no hour rubric and overlap; 12 of 13 AI Core cards (largest region) are not itemised | G07, G08, S27 | 2 | High (G08; others Medium/Low) | Inconsistent / Inaccurate | 001, HTML | Publish a non-overlapping rubric and itemise the AI Core cards. |
| EST-27 | Foundry data ingestion (140-220 h, 14 feeds) is a placeholder: no per-feed hours, and new routes are not separated | S19, G15 | 2 | Medium (both) | Inconsistent / Inaccurate | 003 | Split deliverable feeds, contract-pending feeds and externally owned routes, with hours per feed. |
| EST-28 | Idle-seat/activity signal sequencing: 003 Slice 1 lists a route that does not exist; 002 conflates unassigned and idle seats | S37, G38 | 2 | Medium (Gemini Low) | Inconsistent | 002, 003, 004 | Move activity to a gated later slice and state Sam's reduced acceptance criterion. |
| EST-29 | "11 APIs / tool servers vs 0" counts contracts and unpriced items on one side only | S31, G05 | 2 | Medium (both) | Inconsistent | 001, 005 | Count deployed services and interfaces the same way on both platforms. |
| EST-30 | Agent and credential counts (10 agents, 11 client pairs, deterministic steps) disagree | O25, S28 | 2 | Medium (Opus Low) | Inconsistent | 001, 005, 011 | Enumerate the principals once and derive identity hours from them. |
| EST-31 | Foundry plan assumes a Foundry-skilled team and unverified enrollment capabilities; no ramp | O21, G31 | 2 | Medium (both) | Unverified | 003, 005 | State the team composition and add ramp or vendor support. Verify enrollment features. |
| EST-32 | Reuse precedents (NDP-8311 outbox and others) are cited only to Confluence; no contingency if reuse fails | O46, G26 | 2 | Medium (both) | Cited, not locally verifiable | 011 | Keep them Conditional and show the hours if reuse fails (for example +40-80 h). |
| EST-33 | Foundry Slice 1 already needs approvers, limits and consent, yet 003 says they block only a later slice | S06 | 1 | High | Inconsistent | 003, A spec | Separate minimum live-pilot approval and consent evidence from later policies. |
| EST-34 | Foundry Slice 1 has no end-customer record creation, mapping or GDAP-linking path | S15 | 1 | High | Inconsistent | 003, 004, 006 | Show how onboarding is funded or provided before the first live case. |
| EST-35 | Transact card still prices stale N-03 write tools after D-17/D-18 made N-03 read-only | S40 | 1 | High | Inconsistent | 001, HTML | Retire the stale write assumptions and attribute N-08 invocation once. |
| EST-36 | N-11 channel BFF (external security boundary) has no line item | O11 | 1 | Medium | Missing | 001 | Add a BFF line (24-40 h proposed). |
| EST-37 | Pen-test allowance (12-20 h) covers support, not remediation | O15 | 1 | Medium | Inaccurate | 001 | Size remediation separately (40-80 h proposed). |
| EST-38 | 005 rates Foundry confidence (Medium) above CIS despite coarser evidence | O24 | 1 | Medium | Inconsistent | 005 | Rate Foundry no higher than CIS, or justify the rating. |
| EST-39 | Workflow Orchestrator (116-168 h) is under-sized for N-01 plus ~16 sub-flows | O29 | 1 | Medium | Inaccurate | 001 | Re-size (160-240 h proposed). |
| EST-40 | Web portal (96-148 h) lacks UX, P-42 approval and hardening | O30 | 1 | Medium | Inaccurate | 001 | Re-size (150-240 h proposed). |
| EST-41 | 011 validation allowance (112-208 h) is too small for ~14 owning teams' live proofs | O35 | 1 | Medium | Inaccurate | 011 | Size per team (200-400 h proposed) or narrow the proofs. |
| EST-42 | 011 pilot lacks pen test, PM, UX, pilot support, Privacy sign-off and a calendar duration | O36 | 1 | Medium | Missing | 011 | Add these lines and a duration. |
| EST-43 | 002 calls sign-in, secrets, guardrails and approval rules "all existing" | O41 | 1 | Medium | Inaccurate | 002 | State which parts exist and which (owner identity, groundedness check, roster) do not. |
| EST-44 | 011 net-new / extend / reuse percentages cannot be reconstructed (weights not published) | S17 | 1 | Medium | Missing | 011 | Publish the row weights, or mark the percentages illustrative. |
| EST-45 | Teams card (L, 68-104 h) straddles classes; external distribution is unproved | S26 | 1 | Medium | Inconsistent | 001, HTML | Split new app work from bot-runtime reuse. Mark it deferred in the pilot. |
| EST-46 | Overlap among 011 pilot packages (adapter, workflow, acceptance) is not split by task | S35 | 1 | Medium | Missing | 011 | Allocate conformance and E2E reruns explicitly. |
| EST-47 | Need for a standalone audit service (vs reusing Agent Bridge evidence) is asserted, not tested | S39 | 1 | Medium | Cited, not locally verifiable | 005, 001, 011 | Test evidence reuse before pricing all persistence in N-10. |
| EST-48 | Foundry customer emails (12-20 h) assume Automate can email external non-users | G19 | 1 | Medium | Inaccurate | 003 | Price the Notification Center path for all external email (24-48 h proposed). |
| EST-49 | Policy & approvals card: work items sit above the gate table and the "Work items" bullet is empty | O44 | 1 | Low | Inaccurate | 001 | Move the items under the heading. |
| EST-50 | Consolidated security register omits Channels (R4) and External (R6) security hours | G06 | 1 | Low | Inconsistent | 001, HTML | Add R4 and R6 rows, or retitle the register. |

#### Agreed as accurate

| Topic | Finding IDs | Models | Note |
|---|---|---|---|
| 001/HTML region and card roll-ups sum to 1,848-2,902 h (1,594-2,504 cards + 254-398 allowances) | O01, G01, G39 | 3 (Sol in prose: "What holds up") | All three recomputed the totals independently. |
| 39 components = 4 Reuse + 28 Extend + 4 New + 3 Gap; 11 N-xx entries | O02 | 2 (Sol prose) | Arithmetic only; what the labels mean is disputed in EST-15 and EST-19. |
| 002 and 005 percentages, 1.2-1.8 engineer-years, week conversions | O03 | 2 (Sol prose) | Arithmetic only. |
| 003 eleven pieces = 556-892 h; A spec anchors 516-832 + Testing 40-60 | O04, G02 (part) | 3 (Sol prose) | Arithmetic only. |
| 011 allocation (1,022-1,600 / 826-1,302; 55.2%), pilot 688-1,112, validation 112-208 | O05, G02 (part) | 3 (Sol prose) | Arithmetic only; the allocation logic is disputed in EST-10. |
| 011's critique of 001 (AI Core not itemised, size bands straddle) is correct | O32 | 1 | Supports EST-26. |
| Five business decisions (P-21, P-43, P-44, P-33, P-31) are stated consistently across 001, 002, 003 and 005 | O45 | 2 (Gemini prose) | Consistency only; EST-25 says they are not the only blockers. |

Sol filed no Accurate-verdict rows; its "What holds up" prose matches the rows above.

### Estimate range comparison

| Artifact/total | Stated | Opus range | Sol range | Gemini range | Spread comment |
|---|---|---|---|---|---|
| CIS full scope (001/HTML/002) | 1,848-2,902 h | 2,300-3,700 h (L) | 1,848-2,902 h booked; revised range "unpriced" (H on arithmetic) | 1,900-3,200 h engineering only (L) | Opus and Gemini both move it up. Gemini nets ~130-210 h of double counts against the additions. Sol declines to re-estimate. |
| Foundry MVP (003/A spec) | 556-892 h | 720-1,150 h (L) | 556-892 h booked; 564-908 h with FN-10 (M) | 850-1,400 h (L) | The widest relative spread. Gemini re-prices nearly every Foundry line; Opus adds payment, identity and overhead. |
| 005 savings % | ~70% less | ~55-65% less (same scope) | Not substantiated; no range | ~0-35% (like-for-like pilot) | The main disagreement; see Disagreements. |
| 011 pilot (incl. validation) | 800-1,320 h (688-1,112 + 112-208) | 1,020-1,780 h (820-1,380 + 200-400), still excludes A1-A3 | 800-1,320 h on pass; fail branch unpriced | 960-1,640 h incl. shared fixes | All three say it is not all-in. They differ on what to add (Opus: validation and overhead; Gemini: shared fixes). |
| 011 ownership split | 55% Arch / 45% MyCTO | ~40-48% / 52-60% | Arithmetic holds; split unproven | Recompute on a deduplicated baseline (no number) | Only Opus quantifies the change. |
| CIS weeks | 21-32 + approval waits | 26-41 + waits | 20.5-32.2 capacity weeks (21-33 whole weeks); live dates not establishable | Like-for-like pilot 12-24+ calendar weeks (both platforms) | Gemini changes scope (pilot), so its figure is not comparable. |
| Foundry weeks | 6-10 | 8-12 build + lead time | 6.2-9.9 capacity weeks only; live dates not establishable | Critical-path schedule needed; 12-24+ for the pilot | All reject 6 weeks as an MVP date. |

**Most-disputed line items (disputed by 2+ models)**

| Line item | Stated | Opus | Sol | Gemini | Note |
|---|---|---|---|---|---|
| 005 audit worked example (CIS / Foundry) | 130-190 / 10-20 h | CIS 88-126 h (finding text) | CIS 56-80 h card or 88-126 h with emitters; Foundry parity not estimable | CIS 98-142 h; Foundry 30-50 h | Spot-check: 001#Consolidated security register "Audit trail" row = R1 16-24 + R2 8-12 + R3 8-10 + R5 56-80 = 88-126 h. |
| Five foundational services | ~500-700 h | 364-540 h gross; ~280-560 h net | 324-476 h gross; net not estimable | 200-350 h net, before the 200-320 h Foundry sync/writeback cost | Spot-check: Orchestrator + Q2C + Policy + Audit + Isolation + Ops = 324-476 h. Opus adds manual fallback (40-64 h). |
| 001 Graph routes (devices, SKU usage, activity) | 24-40 h | 80-140 h | No like-for-like range | 100-180 h (CIS API/Stellr workstream) | 004 calls CLOUD-28062 (Insights, 80-120 h) and a Graph sign-in route alternatives for the idle-seat signal. |
| 003 seat-activity route | 0 h | 80-120 h (CIS API team) | Not estimable | (in the Graph row) | The same external dependency is priced on one side only. |
| N-04 remittance matching | 0 h (excluded) | 40-80 h | AR effort unpriced | 80-140 h | All agree it must be priced or excluded on both sides. |
| CIS payment adapter | 24-40 h | 40-72 h | 24-40 h conditional on a hosted rail | 80-140 h | Gemini adds partial capture, PCI evidence and reconciliation. |
| Foundry payment | 0 h | 40-72 h | Not estimable | 80-140 h | Same asymmetry as above. |
| Foundry Security and governance | 40-60 h | 70-120 h | 40-60 h base + unpriced lifecycle | 80-130 h | All three see it as under-sized. |
| Foundry Customer portal | 60-100 h | (identity added under Security) | 60-100 h conditional on identity proof | 110-180 h | Rests on consumer-mode uncertainty. |
| Foundry Writeback | 60-100 h | none | 60-100 h base + unpriced recovery | 90-150 h | |
| Foundry Testing and release | 40-60 h | none (adds CIS side 120-200 h) | 40-60 h base; live validation unpriced | 80-130 h | |
| Foundry Data ingestion | 140-220 h | none | No defensible pilot range | 180-280 h | |
| CIS programme test/UAT | 0 h | 120-200 h | (Foundry side only) | in the overhead layer, unquantified | |
| Compute | 4-8 h | 16-32 h | none | 8-24 h | |
| Key Vault | 12-20 h | none | 8-12 h + 4-8 h conditional | 12-40 h | |
| 001 double counts | "none" | -40 to -80 h | Net unresolved (several lines) | -130 to -210 h | Spot-check: the CI-check overlap is confirmed (001 Consent card "replaces the separate R1-R3 checks" while R1 6-10 and R2 2-4 stay counted). |
| 011 validation + shared work | 112-208 h (0 h shared) | 200-400 h validation | Fail branch unpriced | 272-528 h (112-208 + 160-320 shared fixes) | |
| 011 pilot subtotal | 688-1,112 h | 820-1,380 h | 800-1,320 h combined, conditional | 960-1,640 h combined | |
| Foundry time to MVP | 6-10 wk | 8-12 wk + lead time | 6.2-9.9 capacity wk | Critical path required | Spot-check: 003#Delivery says 180 h/sprint; 556 h needs more than 3 sprints. |
| A spec / 003 total | 556-892 h | Add FN items (no range) | 564-908 h with FN-10 | Fold FN items in (within 850-1,400 h) | |

### Reuse/Extend/New label issues

| Component | Stated label | Opus | Sol | Gemini | 011 label | Lean |
|---|---|---|---|---|---|---|
| Compute | Reuse, XS, High | Conditional; re-size 16-32 h | none | Configure/Conditional, Low-Med confidence | Separate runtime work noted | Conditional until P-05 is decided |
| Azure OpenAI | Reuse | Conditional (P-04) | Overlapping credential hours (S28) | none | Configure once routing is shown | Conditional |
| Retrieval index | Reuse, S | Conditional (P-15) | Spans two classes; split config from corpus | Conditional + New MyCTO | Conditional | Conditional + New corpus/evals |
| Azure Key Vault | Reuse, Med-High | Conditional (P-36) | Conditional / shared extension (High) | Configure + Conditional | Conditional | Conditional; lower the confidence |
| Workflow Orchestrator, Context Assembler, Tenant isolation, Q2C record | Extend | New on CIS runtime | none | New services inside Extend | New MyCTO | New (or split hours) |
| Teams app | Extend, L | none | Straddles classes; distribution unproved | Remove from the baseline | Deferred in pilot | Split; deferred |
| N-03 MCP server | New (not counted in the 4) | Count issue | Fifth New; already priced | Fifth New | Counted (5 of 40) | Count it; no hours change |
| On-site & partners | XS, 6-10 h | Overlaps dispatch form | XS/S | Overlaps dispatch form | none | XS/S; deduplicate |

### Disagreements

| Topic | Positions | Lean after spot-check |
|---|---|---|
| Like-for-like CIS vs Foundry gap | Gemini ~0-35%; Opus ~55-65%; Sol not estimable | Gemini's 0-35% compares the 011 CIS pilot with the full Foundry MVP, which is not like-for-like. On each reviewer's own full-scope ranges the gap is ~56% (Gemini midpoints) to ~69% (Opus midpoints). Lean: roughly 50-65% less, low confidence. 70% is overstated, but the direction holds. |
| Audit example figure | Opus/Sol 88-126 h vs Gemini 98-142 h | Opus/Sol. 001's register row sums to exactly 88-126 h. |
| Five services gross | Opus 364-540 h vs Sol 324-476 h | Sol. The five named in 005 map to 324-476 h. Net of Foundry's 88-140 h equivalents, that is ~190-390 h. |
| Five services severity | Opus Medium vs Sol/Gemini High | High. It is a main argument for the platform choice in the 003/005 headline. |
| Double counting magnitude/severity | Opus 40-80 h Low; Gemini 130-210 h High; Sol High, unquantified | The claim is false (confirmed). The magnitude is likely under 5% of the total, below the 20% High threshold. Lean: Medium. |
| Graph route sizing | Opus/Gemini use the 80-120 h CLOUD-28062 figure; Sol says it is not like-for-like | Both are partly right. 004 lists Insights and the Graph route as alternatives, so 80-120 h is a reference, not a quote. 24-40 h for three routes is still likely low. Lean: Medium, owned by the CIS API/Stellr teams. |
| Foundry weeks | Opus 8-12; Sol 6.2-9.9 capacity; Gemini critical path | Opus. 003 states 180 h/sprint, so 556 h needs 4 sprints (8 weeks) minimum, and week 6 is only Maria-to-approval (Sol E-05 is correct). |
| Foundry line re-pricing magnitude | Gemini roughly doubles Security, Orchestration, Portal, Testing; Opus adds less | Direction agreed by all three. Gemini's magnitudes rest on research\foundry\01-02 caveats plus judgement. Lean: Foundry is 700-1,150 h, closer to Opus. |
| 011 ownership split | Opus ~40-48% Architecture; Sol/Gemini "unproven" | Inconsistency confirmed (011#Disposition marks N-01, N-05/06, N-07/08, N-09, N-11 "Pod-owned new"). Lean: report a range, not 55%. |
| Reuse label severity (Key Vault) | Sol High vs others Medium | Medium. The hours are small (<1% of the total); it is a label and confidence issue. |
| Audit example severity | G37 Low; others Medium/High | Medium-High. It is a deck argument, not a total, but it is used to support the platform choice. |

### Prior red-team cross-check

Prior sources: 009#Estimate and document corrections; 010#F (E-1..E-6), RT-07, RT-09, RT-12, RT-17, RT-23, RT-24; repo\diagrams\A_redteam.md; repo\diagrams\B_redteam.md (estimate-relevant rows only).

| Prior finding | Status | Matching EST-NN |
|---|---|---|
| 009: 39 components exclude N-03 (40 cards) | Still open: re-raised | EST-15 |
| 009 / 010 E-2: N-04 build excluded with no separate allocation | Still open: re-raised | EST-05 |
| B_redteam #2: diagram B roll-up silent on the N-04 exclusion | Appears fixed (in diagram B); still open in 002/005 | EST-05 |
| 009: payment work breakdown (tokenise, auth, capture, refund, reconcile) | Still open: re-raised | EST-06 |
| 009: person-level activity and device route costs | Still open: re-raised | EST-08 |
| 009: consent/delete and security verification costs | Still open: re-raised (Foundry side; CIS side only via pen test) | EST-09, EST-37 |
| 009 / 010 E-6: Google/HRIS, transcripts, Teams scope drift | Still open: re-raised | EST-14 |
| 009: separate team effort from approval/access lead time | Still open: re-raised | EST-04, EST-18 |
| 009: rebase the rubric where cards cross size boundaries | Still open: re-raised | EST-26 |
| 009: stale agent-side write references in R1 (N-03 writes) | Still open: re-raised (Sol only) | EST-35 |
| 009: demote PROD retrieval, memory and payment to Conditional | Still open: re-raised for retrieval/payment; memory not re-raised | EST-13, EST-06 |
| 009: resolve scope/sampling before reusing the CIS vs Foundry comparison | Still open: re-raised | EST-01 |
| 010 E-1: "Only 4 new" counts boxes; 11 new services | Still open: re-raised | EST-19, EST-29 |
| 010 E-2: pen-test fixes beyond 12-20 h | Still open: re-raised (Opus only) | EST-37 |
| 010 E-2: E2E integration/UAT, PM | Still open: re-raised | EST-20, EST-21 |
| 010 E-2 / RT-23: Ops and AR staffing, run cost, volumes | Still open: re-raised | EST-07 |
| 010 E-2 / RT-17: Teams store/app registration unestimated | Still open: re-raised only weakly | EST-45 |
| 010 E-2 / RT-07: fraud/KYC screening unestimated | Still open: not re-raised | none |
| 010 E-2: legal and privacy work | Still open: not re-raised (only implied in G14) | EST-21 (weak) |
| 010 E-3: ranges assume perfect correlation, no contingency | Still open: re-raised only for contingency | EST-21 |
| 010 E-4: ~25 teams; 1.2-1.8 engineer-years implies no coordination time | Still open: re-raised in part | EST-18, EST-41 |
| 010 E-5: estimates made by a document-reading agent, not validated by owning teams | Still open: not re-raised | none |
| 010 E-6: bring two numbers (reduced pilot and drawn MVP) | Partly fixed (011 adds the CIS pilot); not propagated to 002/005 or the Foundry side | EST-24 |
| 010 RT-24: shared foundations scoped as MyCTO work; split the hours | Appears fixed (011 split exists), but the split is contested | EST-10 |
| 010 RT-09: N-04 may be descopable if card on file is the rail | Still open: re-raised as "price or remove" | EST-05 |
| 010 RT-12: Maria after cuts; memory and transcript pipeline estimated but not needed | Unclear (011 pilot drops them; the full scope still carries them) | EST-24, EST-14 |
| A_redteam #10: FN-13 8-16 h double counted with Customer emails | Appears fixed (A spec FN-13 now "no separate estimate") | none |
| A_redteam intro: three extra "est." ranges outside the 556-892 h plan | Still open: re-raised | EST-16 |

**New EST issues (not in prior red teams):** EST-02, EST-03, EST-04 (Foundry side), EST-09, EST-10, EST-11, EST-12, EST-17, EST-22, EST-23, EST-25, EST-27, EST-28, EST-30, EST-31, EST-32, EST-33, EST-34, EST-36, EST-38, EST-39, EST-40, EST-41, EST-42, EST-43, EST-44, EST-46, EST-47, EST-48, EST-49, EST-50. EST-13 is new except for the retrieval part.

### Top must-fix candidates

1. EST-01: The 70% "same MVP" headline drives the platform decision, and all three models found the scopes differ.
2. EST-05: Money movement (N-04) is excluded from hours without disclosure on both sides. Security/money flaw, 3 models.
3. EST-11: The 800-1,320 h pilot will be read as all-in, but it excludes the shared A1-A3 work needed before any gated write goes live.
4. EST-04: Foundry 6-10 weeks fails its own capacity math (556 h > 3 sprints) and carries no lead times, while CIS gets "plus approval waits".
5. EST-02: The 500-700 h "five services" saving is gross and does not trace to 001 (324-476 h gross, ~190-390 h net).
6. EST-19: The venture-owner message ("only 4 New, most extends") is contradicted by 011's 55% net-new by hours.
7. EST-09 (with EST-22, EST-23): Foundry security, identity and writeback are under-sized, which is the main reason the Foundry total may rise 30-60%.
8. EST-24: 002 and 005 must carry the 011 pilot alongside the full scope, with Foundry sized for the same pilot, or decision-makers will compare unlike scopes.

### Reviewer notes

- Neutrality: this synthesis is written by a model in the same family as Opus. The leans above rest on grep spot-checks of 001, 003, 004, 005, 011 and the A spec, not on which model said what. Where Opus was wrong or overstated (five-services gross 364-540 h; double-count severity Low) the lean goes against it.
- Leak note: the Opus runs reported seeing one-line snippets of off-limits files (prior red teams) via search results. Several Opus findings closely track 010 E-2 (N-04, pen-test fixes, PM, run cost) and 009 (N-03 count). These are also independently derivable from 001, so the bias risk is low, but Opus's overlap with the priors should not be read as independent confirmation.
- Style differences: Sol declines to give ranges where evidence is thin ("not estimable"), so it shows less spread in the range tables. Gemini gives the largest re-pricings, often from research\foundry caveats without an Unverified verdict (G16, G17, G19). Gemini's 0-35% gap mixes pilot and full scopes. Gemini's 98-142 h audit figure is not reproducible from 001.
- Sol filed no Accurate-verdict rows. Its accurate items appear only in "What holds up" prose, which makes the Accurate table look lopsided.
- Coverage gaps (no reviewer raised): fraud/KYC screening cost (010 RT-07); owner-team validation of agent-made estimates (010 E-5); min/max correlation and critical-path risk (010 E-3); memory demotion to Conditional; legal/privacy effort; Teams app registration (only weakly). No reviewer sized a Foundry pilot matching the 011 CIS pilot, which is the comparison 011 itself asks for.
- Severity calibration: under the brief's >20% rule, several "High" items (double counting, Reuse labels, audit example) move totals by well under 20%. They are leaned Medium above.
