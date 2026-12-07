## Platform fit

Synthesis of Run P: opus-platform (52 findings), sol-platform (47), gemini-platform (39) = 138 finding IDs. 117 non-Accurate IDs cluster into 44 PLAT issues; 21 Accurate IDs sit in 15 "agreed as accurate" rows. Models: O = Opus, S = Sol, G = Gemini.

### Consensus matrix

Sorted by models (3, 2, 1), then severity (High, Medium, Low). Severity = highest given; disagreement noted.

| Issue ID | Platform | Issue (one line) | Raised by (finding IDs) | Models | Severity (highest; disagreement) | Verdict | What needs proving/fixing |
|---|---|---|---|---|---|---|---|
| PLAT-01 | Foundry | External micro-SMB owners can't be shown to sign up for or use a Foundry-hosted OSDK portal (consumer mode, self-signup, licensing at 10k-100k, federation); 003 states consumer mode as fact | OPUS-P-22, OPUS-P-23, SOL-P-14, GEM-P-13 | 3 | High (all agree) | Unverified (all) | Palantir contract/enrollment confirmation for external users; demo of no-touch signup or invitation, role mapping, customer binding and offboarding with real external identities; hosting is static only |
| PLAT-02 | Foundry | Object policies and markings don't carry through Functions, Logic, OSDK outputs or writebacks; marking-per-customer scale unverified; 003 still says "restricted views" | OPUS-P-30, OPUS-P-45, SOL-P-15, GEM-P-15 | 3 | High (OPUS-P-45 wording Low) | Unverified (O); Missing (S); Inaccurate (G, O-45) | Name the pattern (policy + marking + fail-closed code checks) at every output boundary; two-tenant negative tests on all paths; Palantir scale proof; fix 003 wording to object security policies |
| PLAT-03 | Foundry | "Write-intent committed before webhook" can't happen inside one Action: the writeback webhook runs before Ontology edits | OPUS-P-24, SOL-P-19, GEM-P-16 | 3 | High (all agree) | Unverified (O, S); Inaccurate (G) | Show two steps (commit intent Action, then execute/webhook Action); test ambiguous completion with authoritative read-back before any retry |
| PLAT-04 | Foundry | Every feed and writeback depends on an agent-proxy egress path that needs a Rubix enrollment, has "sunset" wording, and needs one REST source and API key per CIS domain | OPUS-P-32, SOL-P-11, GEM-P-14 | 3 | High (all agree) | Unverified (O, S); Inaccurate (G, plan wording) | Palantir confirmation of Rubix and current proxy path; Foundry-worker sources (not agent-worker); CIS API team keys; prove read, webhook write and read-back per endpoint; fix 003 "agent" wording |
| PLAT-05 | Foundry | Copying CIS customer PII and transcripts into Foundry has no Legal/Security sign-off item, and per-customer erasure across dataset history, derived data, Ontology edits, action log and sessions is unproven | OPUS-P-31, SOL-P-22, GEM-P-20 | 3 | High (all agree) | Missing (O, S); Unverified (G) | Add blocking open item (sign-off + hosting region); widen OPEN 5 to the full inventory incl. uploaded media; Palantir-backed erasure workflow before any PII feed |
| PLAT-06 | Foundry | Approval-to-execution identity split: Automate runs as its owner (service owner is not the default), staged proposals are creator-only for 24h, concurrency not shown | OPUS-P-44, SOL-P-16, GEM-P-19 | 3 | High (O, G Medium) | Unverified (O, S); Missing (G) | Least-privilege service owner across customers; separate human submission bound to the immutable approval; changed/expired/concurrent offer tests |
| PLAT-07 | Foundry | Dispatch path unproven or inconsistent: Function -> published AIP Logic is undocumented, and the dispatcher inset says "Functions + Automate" though Automate can't serve a chat turn | OPUS-P-26, OPUS-P-27, SOL-P-17, GEM-P-23 | 3 | High (O, G Medium) | Inconsistent (O-26); Unverified (O-27, S, G) | Prototype Chatbot -> Function -> Logic in the enrollment (read-only return, latency, permissions) or adopt documented fallback (Logic as chatbot tool); make chat dispatch Function-only |
| PLAT-08 | CIS | External SMB identity is unsolved: no end-customer owner account type in GSSO/login-portal, external P1 ingress only by exception (LEAP), Aggregate Service as session-binding BFF unproven | OPUS-P-02, OPUS-P-03, OPUS-P-04, SOL-P-27, GEM-P-03 | 3 | High (OPUS-P-03/04 Medium) | Missing (O-02); Cited (O-03/04); Unverified (S, G) | Add OPEN for owner account type; CIS Architecture approval of external ingress as a gate; prove BFF session binding, MFA, revocation on production-like domains |
| PLAT-09 | CIS | Per-agent AI Gateway / MCP client IDs are issued per team/tenant today; no fallback control drawn | OPUS-P-18, SOL-P-29, GEM-P-02 | 3 | High (O Medium) | Cited, not locally verifiable (all) | AI Platform commitment or documented compensating control; prove caller-to-customer binding survives scheduled calls. See disagreement with prior 010 RT-14 on ranking |
| PLAT-10 | CIS | Dev Studio Workflow -> AgentForge dispatch with correlated replies, bounded waits and engine choice is unproven for a chat turn | OPUS-P-05, SOL-P-25, GEM-P-01 | 3 | High (O Medium) | Cited (O); Unverified (S, G) | Engine choice per agent (P-05) on all journey agents; demo bounded wait, timeout, duplicate and late reply in PROD-like tenant |
| PLAT-11 | CIS | Teams is drawn as MVP on P7v2 though 011 and the Dec 4 review defer it; external bot distribution/binding unproven; no Teams-free operator path for Sam | OPUS-P-11, SOL-P-09, SOL-P-28, GEM-P-35 | 3 | High (O, G Medium) | Inconsistent (O); Missing (S-09); Unverified (S-28, G) | Align P7v2 with pilot scope; if deferred, define operator portal path without spend authority; if kept, prove multi-tenant distribution, admin install, identity mapping |
| PLAT-12 | CIS | AI Gateway model, quota, data-term and Prompt Shield availability for external SMB data unproven; models differ by engine; claims validator is a build | OPUS-P-06, SOL-P-26, GEM-P-11 | 3 | High (O Low, G Medium) | Cited (O); Unverified (S, G) | Engine-model-identity matrix with quotas, region, retention, billing owner; refusal/grounding test on the real runtime |
| PLAT-13 | CIS | Knowledge Service has no delete API and only a UAT route; memory and retrieval can't hold tenant PII | OPUS-P-09, SOL-P-32, GEM-P-05 | 3 | High (O Medium) | Cited, not locally verifiable (all) | Label retrieval "shared, non-tenant only"; delete API ETA; proven PROD route; keep PII out until isolation and deletion proven |
| PLAT-14 | CIS | Workflow-as-sole-writer needs unproven platform behaviour: multi-day owner waits, offer-bound resume, Human Task resume, Vault binding in scripts, external email via Notification Center (sender/anti-phishing) | OPUS-P-19, SOL-P-31, GEM-P-06, GEM-P-12 | 3 | High (S; G Medium; O Low) | Missing (O); Unverified (S, G) | Platform team confirmation; tests of persisted resume, least-privilege secret binding and rotation, external mail delivery, sender domain/DMARC |
| PLAT-15 | Shared | Payment rail, PCI scope, remittance matching and tax are undecided; P6v2 has no payment component or OPEN; P7v2 hides it in a chip | OPUS-P-20, OPUS-P-43, SOL-P-07, GEM-P-33 | 3 | High (all agree) | Cited (O-20); Missing (O-43, S, G) | Decide rail (e.g. CIS hosted credit-cc capture) and owner; show which component calls it on both platforms; split "payment rail" from "buying account"; separate order-only from billing acceptance |
| PLAT-16 | Shared | Sam's assigned-but-idle signal has no proven route: Insights (CLOUD-28062) is aggregate and unbuilt, Graph signInActivity needs Entra P1, reports may be concealed; docs disagree on MicrosoftApiProxy; plan calls full journey live | OPUS-P-13, OPUS-P-47, SOL-P-04, SOL-P-35, SOL-P-42, GEM-P-29 | 3 | High (O-13, S-35, S-42 Medium) | Inconsistent (O-13, S-04); Unverified (O-47, S-42); Cited (S-35, G) | Make "purchased minus assigned" the baseline acceptance; resolve route fact once with one ticket; licence/concealment prerequisites on onboarding |
| PLAT-17 | Shared | GDAP acceptance by a customer Global Admin, least-privilege role template, expiry (max 2 years) and re-consent are not drawn | OPUS-P-48, SOL-P-34, GEM-P-28 | 3 | High (O Medium) | Unverified (O, G); Missing (S) | Map Entra roles to Stellr roleAccessLevels; design acceptance and renewal UX; expiry monitoring in Proactive Monitor; two-tenant UAT test |
| PLAT-18 | Shared | Google Workspace is "Future" on both diagrams, yet Google leads the 1-10 seat band and Stellr documents Google user/licence management | OPUS-P-49, SOL-P-37, GEM-P-31 | 3 | High (O Medium) | Inaccurate (O); Missing (S); Inconsistent (G) | Scope decision on Google-only SMBs; assess Stellr Google rail with owners; note activity/usage signals still absent |
| PLAT-19 | Shared | Maria's trigger: transcripts are doubted by venture owners, no HRIS route on either platform, ADP RUN Applicant Onboard is inbound not a hire event, Foundry has no proven inbound webhook | OPUS-P-50, SOL-P-08, SOL-P-38, GEM-P-32 | 3 | High (O, S-38 Medium) | Missing (O, G); Unverified (S-08); Inaccurate (S-38) | Make typed intake the testable pilot path; add trigger source + platform route as OPEN; evaluate Gusto / unified HRIS separately |
| PLAT-20 | Shared | P7v2 says "Graph / Entra / Intune via Stellr" and P1v2 has Intune in MVP, but Stellr has no device endpoints and C defers devices; Intune needs licences many micro-SMBs lack | OPUS-P-12, OPUS-P-52, SOL-P-06, GEM-P-30 | 3 | Medium (O-52 Low) | Inaccurate (O-12); Unverified (O-52); Inconsistent (S, G) | Relabel connector (Stellr: users/licences/GDAP; Graph proxy later for devices); remove Intune from MVP labels or specify route; note licence prerequisite |
| PLAT-21 | Shared | Sources are polling-only (no Stellr/Partner webhooks): 14-day GetPOList window, 1-month billing summary, 2-hour tokens; "Stellr webhook" label wrong; CIS "live" freshness overstated; Partner API use needs a reseller credential | OPUS-P-15, OPUS-P-16, OPUS-P-38, SOL-P-10, GEM-P-08 | 3 | Medium (O-16, O-38 Low) | Unverified (O-15/16); Inaccurate (O-38); Inconsistent (S); Missing (G) | Freshness and source authority per feed; windowing, token refresh and rate-limit handling; relabel route 20; state which account the Partner API uses |
| PLAT-22 | Foundry | 15-minute external transform cadence, minimum schedule and compute cost are unverified | OPUS-P-34, SOL-P-24, GEM-P-22 | 3 | Medium (O Low) | Unverified (all) | Measure source-to-OSv2 freshness under throttling and missed runs; cost; keep direct verification for consequential writes |
| PLAT-23 | Shared | Buying account undecided; every rail authenticates as a reseller; account -> end customer -> tenant mapping unproven (CSP indirect standing for Microsoft) | OPUS-P-51, SOL-P-01 | 2 (all 3 checklists) | High (agree) | Cited (O); Missing (S) | First item on both Open lists; decide account model; prove mapping both ways incl. two SMBs under one reseller and wrong-account rejection |
| PLAT-24 | CIS | MCP server "customer bound from caller identity" is false: caller identity is a per-agent client carrying the reseller; customerNo is a parameter; Digital Bridge also exposes write tools | OPUS-P-01, GEM-P-07 | 2 | High (G Medium) | Inaccurate (O); Inconsistent (G) | Derive per-call end-customer from session tenantRef server-side; tag OPEN; custom read-only wrapper, agents never call Digital Bridge directly |
| PLAT-25 | CIS | tenantGuard (new, unproven) is the only tenant isolation control and carries no OPEN; CIS isolates by company/reseller, not end customer | OPUS-P-08, GEM-P-04 | 2 | High (agree) | Missing (O); Cited (G) | Add OPEN with 011 acceptance test (two end customers, one reseller); threat model; prove no bypass |
| PLAT-26 | Shared | Renewal / seat-reduction write has conflicting owners: two P7v2 adapters, a different owner in P6v2, and K1 vs K2 within C | OPUS-P-14, SOL-P-05 | 2 | High (O Medium) | Inconsistent (both) | One adapter per Stellr operation across all three diagrams; specify operation, account, effective-date read-back |
| PLAT-27 | Shared | Downstream dedupe is unproven: Stellr reportedly false-succeeds (UAT), no documented idempotency key, order submit has no dedupe guarantee | SOL-P-36, SOL-P-41, GEM-P-27 | 2 (O concurs via OPUS-P-25) | High (agree) | Cited (S-36, G); Unverified (S-41) | Per-operation completion and independent read; quarantine ambiguous results; go-live gate on idempotency (check acpop CREATE_PO lock) |
| PLAT-28 | Shared | Quote creation has no shown write path: Partner/MCP docs list quote reads only; acpop contract unverified; P6v2 has no pre-approval Create Quote Action | SOL-P-20, SOL-P-30, GEM-P-09 | 2 | High (agree) | Missing (S-20); Unverified (S-30); Cited (G) | Name the acpop quote-write contract, auth and bundle support; draw the pre-approval quote Action/route on P6v2 |
| PLAT-29 | Shared | Catalog presence is not resale permission: no owner for approved bundle / vendor allow-list; P6v2 omits resale rights (and payment) from Open items | SOL-P-03, GEM-P-34 | 2 | High (G Medium) | Missing (both) | Assign owner; test filtering under the chosen account; add to P6v2 Open items |
| PLAT-30 | Foundry | Chatbot tool confirmation is not owner-bound approval and doesn't cover function tools; proposal-only not enforced | OPUS-P-28, SOL-P-18 | 2 | High (O Medium) | Unverified (O); Inconsistent (S) | State Chatbot has no action tools; spend Actions require an Approval object; authorization test on control 8 |
| PLAT-31 | Foundry | 003 says "every action audited", but the action log records successes only (P6v2 control 6 is already correct) | SOL-P-40, GEM-P-17 | 2 (O-36 Accurate on P6v2) | High (S; G Medium) | Inaccurate (S); Inconsistent (G) | Align 003 with P6v2; scope custom attempt/failure records linking actor, automation identity, external result |
| PLAT-32 | Foundry | Automate email needs provisioned recipients with Viewer on the automation (cross-tenant exposure risk); P6v2 dropped 003's CIS Notification Center route, so sign-up invitations have no channel | SOL-P-21, GEM-P-18 | 2 (O-37 notes it) | High (S Medium) | Unverified (S); Inconsistent (G) | Reconcile P6v2 and 003; validate external email without exposing shared automation history; inbox as acceptance fallback |
| PLAT-33 | Foundry | AIP model / BYOM enablement, region, data terms, quotas for external SMB data unproven | SOL-P-23, GEM-P-24 | 2 (O-40 Accurate as OPEN) | High (G Medium) | Unverified (both) | Approved provider/deployment, region, DPA, entitlement and cost/quota test on the actual enrollment |
| PLAT-34 | Foundry | Transforms posting Foundry data to CIS/Stellr are export-controlled per marking, which conflicts with per-customer markings | OPUS-P-33, GEM-P-21 | 2 | Medium (agree) | Missing (both) | Add to OPEN 11 or new item; document marking/export allowlist design |
| PLAT-35 | Foundry | No allowed source shows TD SYNNEX has a Foundry enrollment/contract with AIP, Automate, OSDK and hosting; 6-10 week timeline assumes it | OPUS-P-21 | 1 (S, G checklists imply) | High | Missing | State whether enrollment exists, hosting (Rubix), procurement lead time |
| PLAT-36 | Shared | NCE annual seats may only reduce at renewal, so Sam's saving lands at renewal, not on approval | OPUS-P-46 | 1 | High | Unverified (model knowledge) | Confirm subscription terms in UAT; reword journey (unassign now, reduce at renewal) |
| PLAT-37 | Shared | No authoritative owner roster or approval-limit policy on either platform | SOL-P-02 | 1 | High | Missing | Assign owner; prove revoked/over-limit approvers can't authorize |
| PLAT-38 | Foundry | Six Slice 1 feeds don't include ECX create/search/link or consent, so they can't get Sam live | SOL-P-12 | 1 | High | Inaccurate | Add ECX integration and consent path to first-journey acceptance |
| PLAT-39 | Foundry | 003 sequences consent terms, approval limits and security review as later-slice items | SOL-P-13 | 1 | High | Inconsistent | Make them prerequisites to the first real customer; separate transcript terms from tenant consent |
| PLAT-40 | Shared | Manual fallback queue (AMIS / Workshop) has no staffing, scoped operator access or downstream proof | SOL-P-33 | 1 | High | Missing | Fulfilment owner and SLA; no close on operator assertion without authoritative confirmation |
| PLAT-41 | Shared | One approved hardware + cloud offer spans two external commits with no atomicity or partial-fulfilment design | SOL-P-39 | 1 | High | Missing | Specify partial-fulfilment handling and reconciliation across rails |
| PLAT-42 | Shared | StreamOne Ion (tenant link/provision) omitted without a scope statement | GEM-P-10 | 1 | Low | Missing | Confirm Stellr covers US micro-SMB provisioning; mark Ion out of scope |
| PLAT-43 | Foundry | 003 Ontology list omits Payment while P6v2 and C include it | GEM-P-25 | 1 | Low | Inconsistent | Align lists; separate backing dataset per object type |
| PLAT-44 | Foundry | Hive ODS bulk alternative is JDBC batch only (no Hive CDC); can't replace 15-min feeds | GEM-P-26 | 1 | Low | Unverified | Clarify scope of Hive ODS in 004 |

#### Agreed as accurate

| Row | Claim that holds | Finding IDs | Models | Note / related PLAT |
|---|---|---|---|---|
| A-01 | Automate is at-least-once; P6v2 says so | OPUS-P-25, SOL-P-44 | 2 | Opus rates it High as a money risk; fix lives in PLAT-27 / PLAT-03 |
| A-02 | Workshop queues, Chatbot Studio confirmation and AIP Evals are documented | OPUS-P-41, SOL-P-45, GEM-P-37 | 3 | Staff access still unproven (PLAT-40) |
| A-03 | REST source can't sync on schedule; external transforms + Pipeline Builder is the documented route | SOL-P-43, GEM-P-36 | 2 | Subject to PLAT-04, PLAT-22 |
| A-04 | Stellr and Partner API document users, licences, subscriptions, GDAP, PO status, invoices | SOL-P-46, SOL-P-47, GEM-P-38 | 2 | Gem calls it "Proven"; Sol "documented only" (see checklists) |
| A-05 | Read-back after Stellr writes is grounded (async operation status) | OPUS-P-39 | 1 | "Accepted" is not "done" (PLAT-27) |
| A-06 | One writeback webhook per Action; CIS success with Foundry failure needs read-back (003 wording) | GEM-P-39 | 1 | P6v2 ordering is the problem (PLAT-03) |
| A-07 | P6v2 adds attempt/mismatch records because the action log is success-only | OPUS-P-36 | 1 | 003 still overclaims (PLAT-31) |
| A-08 | P6v2 email only to provisioned users, no approval by email | OPUS-P-37 | 1 | Conflicts with 003 (PLAT-32) |
| A-09 | P6v2 Approve Offer -> immutable Approval -> Execute matches research | OPUS-P-29 | 1 | Needs owner identity binding (PLAT-06, PLAT-37) |
| A-10 | Erasure flagged as OPEN 5 | OPUS-P-35 | 1 | Scope too narrow (PLAT-05) |
| A-11 | AIP models / BYOM correctly OPEN | OPUS-P-40 | 1 | PLAT-33 |
| A-12 | Teams later via Copilot Studio + Ontology MCP is documented | OPUS-P-42 | 1 | |
| A-13 | P7v2 treats groundedness as a build (claims validator) | OPUS-P-07 | 1 | PLAT-12 |
| A-14 | Redis live memory; long-term memory blocked | OPUS-P-10 | 1 | Transcript store unnamed (PLAT-13) |
| A-15 | CIS Vault with OPEN 21 for script binding | OPUS-P-17 | 1 | PLAT-14 |

Count check: 117 IDs in PLAT rows + 21 IDs in accurate rows = 138.

### Merged prerequisite checklists

#### CIS needs

| Prerequisite | Proven / Unproven | Blocks which journey step | Raised by models |
|---|---|---|---|
| Buying (reseller) account model; CSP standing for Microsoft seats | Unproven (all agree) | Every feed; sign-up; Sam seat change; Maria quote and order | O, S, G |
| External owner/operator identity in GSSO / login-portal; external P1 ingress; Aggregate BFF session binding | Unproven (all agree) | Sign-up, chat, owner approval (both journeys) | O, S, G |
| Per-call end-customer binding on MCP / Digital Bridge; read-only wrapper | Unproven | Every agent read | O, G (S via per-agent row) |
| tenantGuard shared check plus cross-tenant suite | Unproven | Go-live for any real customer | O, S, G |
| Per-agent AI Gateway / MCP client IDs, or approved fallback | Unproven (issued per team/tenant today) | Least-privilege access, all steps | O, S, G |
| AgentForge runtime/engine choice; Workflow dispatch with correlated reply and timeouts | Unproven (O: partly, script helpers cited) | Chat answers from journey agents | O, S, G |
| AI Gateway model grants, quotas, data terms, Prompt Shield; claims validator build | Unproven (O: cited) | All LLM steps | O, S, G |
| Workflow / Schedule / Decision Rules / Human Task: multi-day waits, offer-bound resume | Unproven | Gated execution; exception clearance | S, G |
| Vault secret binding from Aggregate scripts and workflows | Unproven | Adapters, Assembler | O, S, G |
| Notification Center external email; sender domain / anti-phishing | Unproven | Approval notification | O, G |
| Knowledge Service PROD route and delete / purge API | Unproven | Retrieval; long-term memory, transcripts | O, S, G |
| Stellr directory, licence, subscription operations; Partner API order / invoice reads | Documented capability (G: Proven; S: documented only; O: mechanism proven) | None by itself; runtime access gated by account | O, S, G |
| Stellr write reliability; downstream idempotency / order dedupe | Unproven | Sam seat change; Maria order and licences | O, S, G |
| GDAP acceptance, least-privilege role template, expiry / renewal | Unproven | Onboarding; all M365 reads and writes | O, S, G |
| Seat-activity route (MicrosoftApiProxy vs none; Insights CLOUD-28062; Entra P1) | Unproven; O flags docs disagree on route existence | Sam idle (assigned) seats | O, S, G |
| acpop quote-create contract and account entitlement | Unproven | Maria priced quote | S, G |
| Mixed-rail exact-offer execution and partial-fulfilment handling | Unproven | Maria purchase and delivery | S |
| Teams distribution and identity, or Teams-free operator path | Unproven | Teams channel; Sam receiving a nudge | O, S, G |
| Payment rail (credit-cc / FirstData hosted capture), remittance, tax | Unproven | Maria payment; billing | O, S, G |
| Vendor resale rights / bundle allow-list; approver roster and limits | Unproven | Maria offer; owner approval | O, S, G |
| Owned manual queue (AMIS) with staffing and scoped access | Unproven | Supervised fallback | S |
| Viable hiring input (typed, transcript, HRIS); Google-only scope | Unproven | Maria intake; Google tenants | O, S, G |

#### Foundry needs

| Prerequisite | Proven / Unproven | Blocks which journey step | Raised by models |
|---|---|---|---|
| A Foundry enrollment with AIP, Automate, OSDK and hosting enabled | Unproven | Everything | O (S: "licensed enrollment"; G implied) |
| Rubix enrollment, agent-proxy egress, network host, CIS API keys, one REST source per domain | Unproven (all agree) | All feeds; every writeback | O, S, G |
| Legal / Security sign-off to copy CIS PII; per-customer erasure across all stores | Unproven | All feeds; memory; transcripts | O, S, G |
| Export-control markings for transforms posting to CIS | Unproven | Read-back, writeback | O, G |
| External users: consumer mode, self-signup, licensing at scale, federation, offboarding | Unproven (all agree) | Sign-up, portal chat, approval | O, S, G |
| Owner identity bound to customer (trusted registry) for submission criteria | Unproven | Owner approval (both journeys) | O, S, G |
| Multi-tenant isolation at output boundaries, at scale | Unproven | Every protected read | O, S, G |
| Two-step write-intent then webhook; downstream dedupe under at-least-once | Unproven (O: design gap) | Order submit; seat change | O, S, G |
| Least-privilege Automate service owner; separate human submission | Unproven | Background work; approved execution | O, S, G |
| Function -> published AIP Logic dispatch | Unproven | Intent routing | O, S, G |
| Chatbot tools limited to proposal-only | Unproven | All advice steps | O, S |
| AIP models / BYOM, region, quotas, data terms | Unproven | All LLM steps | O, S, G |
| 15-minute schedule feasibility and cost | Unproven | Quote / order / shipment status | O, S, G |
| Email to people not yet provisioned; Viewer exposure on shared automation | Unproven | Sign-up invitation; approval reminder | O, S, G |
| Pre-approval Create Quote Action to CIS | Unproven / missing from diagram | Maria priced quote | S (G via acpop row) |
| ECX create/link and consent in Slice 1 | Unproven | Sam onboarding | S |
| Payment rail via CIS hosted capture | Missing from design | Maria payment; Slice 3 | O, S, G |
| Inbound HRIS webhook receiver | Unproven | Maria trigger if transcripts are dropped | O, G |
| Scheduled transforms, Automate, Workshop, Chatbot Studio, Evals primitives | Documented capability (G: Proven; S: documented only) | None by itself | S, G (O via Accurate findings) |
| Shared Microsoft rails: Stellr via CIS, GDAP, renewal rights, activity route, Intune later | Unproven | Sam signal and renewal; Maria licences | O, S, G |

### Disagreements

| Issue | Conflict | Lean (evidence) |
|---|---|---|
| PLAT-03 write-intent ordering | G Inaccurate vs O, S Unverified | Inaccurate as drawn. research\foundry\01 #5 table: webhook "Runs: Before object changes"; P6v2 spec Integration row says "committed before webhook" with no separate Action. High. |
| PLAT-04 agent proxy | G Inaccurate vs O, S Unverified | Unverified, wording imprecise. 01 lines 38-41: agent-worker unsupported for external transforms, but the supported Foundry-worker + agent-proxy route still uses an agent; 003 line 36 just says "agent". High as a blocker. |
| PLAT-02 restricted views | O-45 Low vs G-15 High (same 003 text) | Both right: wording fix is Low (01 line 242); non-propagation to Functions/OSDK is High. |
| PLAT-18 Google | O Inaccurate Med; S Missing High; G Inconsistent High | cis\00 line 503 and LWUM Google endpoints confirm Stellr user/licence management; "Future only" is overstated, but no activity signal exists. High given scope impact. |
| PLAT-20 Intune | O Inaccurate vs S, G Inconsistent | Inaccurate for the P7v2 label: no Intune/device endpoint in cis\00. Medium. |
| PLAT-24 MCP caller identity | O Inaccurate High vs G Inconsistent Medium | High: the brief rates tenant-isolation flaws High; P7v2 line 93 claims caller binding that the per-agent client can't carry. |
| PLAT-31 action log | S Inaccurate High; G Inconsistent Medium; O Accurate (P6v2) | Medium: 003 overclaims but P6v2 control 6 is already correct. |
| PLAT-11 Teams | S High vs O, G Medium | High: if Teams is deferred (011, Dec 4), Sam needs a non-spend portal path, which changes pilot scope. |
| PLAT-12 AI Gateway | O Low, G Medium, S High | Medium: cited platform capability, proof is a quota/terms matrix, not a redesign. |
| PLAT-13, PLAT-16, PLAT-07, PLAT-06 | Medium vs High splits | High: each touches PII, Sam's core value, or the approval/dispatch spine. |
| Checklists: Stellr / Partner / Foundry primitives | G "Proven" vs S "documented capability only" | S: endpoint documentation is not runtime access under a MyCTO account. |
| PLAT-27 Stellr "false success" | All cite 006 "5 tools falsely reported success" | Prior 009 (Integration region control) says the source records 12/53 tools with no useful happy path and asks to replace the blanket claim with a per-operation matrix; reviewers didn't adopt that. |
| PLAT-09 per-agent IDs | All rate Medium-High as a blocker | Prior 010 RT-14 argues it should be a tidy-up, not a launch blocker, because the orchestrator holds every write credential. Lean: keep Medium-High for reads, add orchestrator credential split as the bigger risk. |
| PLAT-35 Foundry enrollment | O only, High | Agree High: research\foundry\02 scope note and 01 open question 1 say nothing is verified for the TD SYNNEX enrollment. |

### Prior red-team cross-check

| Prior finding | Status | Matching PLAT-NN |
|---|---|---|
| 03_redteam_research#1 exact-offer lifecycle / Automate owner | Appears fixed (P6v2 chain; proof re-raised) | PLAT-06 |
| 03_redteam_research#2 tenant identity / isolation | Still open: re-raised | PLAT-02, PLAT-23 |
| 03_redteam_research#3 durable intent / dedupe | Still open: re-raised | PLAT-03, PLAT-27 |
| 03_redteam_research#4 external signup / hosting | Still open: re-raised | PLAT-01 |
| 03_redteam_research#5 proxy route, 15 min, Hive | Still open: re-raised | PLAT-04, PLAT-22, PLAT-44 |
| 03_redteam_research#6 ECX link, payment record, approvers, usage signal | Still open: re-raised | PLAT-38, PLAT-43, PLAT-37, PLAT-16 |
| 03_redteam_research#7 consent, erasure, upload storage | Still open: re-raised | PLAT-05 |
| 03_redteam_research#8 memory / retrieval homes | Appears fixed (P6v2: Ontology memory, Ontology retrieval, embeddings OPEN 6) | - |
| 03_redteam_research#9 "every action audited" | Still open: re-raised (003 only) | PLAT-31 |
| 03_redteam_research#10 email recipients / Notification Center | Still open: re-raised | PLAT-32 |
| A_redteam#1 exact-offer chain, pre-approval quote | Still open: re-raised (quote Action missing on P6v2) | PLAT-28 |
| A_redteam#2 intent first, reconciler | Still open: re-raised | PLAT-03 |
| A_redteam#3 registry, scope checks | Still open: re-raised | PLAT-02 |
| A_redteam#4 upload storage path | Still open: re-raised | PLAT-05 |
| A_redteam#5 ECX create/link, approvers Slice 1 | Still open: re-raised | PLAT-38, PLAT-37 |
| A_redteam#6 proxy direction, 15 min, Gap chips | Still open: re-raised | PLAT-04, PLAT-22 |
| A_redteam#7 shipment/settlement arrow direction | Unclear (Run A scope) | - |
| A_redteam#8 provisioned sign-in, email Viewer | Still open: re-raised | PLAT-01, PLAT-32 |
| A_redteam#9 connector crosswalk | Unclear (Run A scope) | - |
| A_redteam#10 FN-13 double count, Reuse chips | Unclear (Run E scope) | - |
| B_redteam#1 email approve/decline | Appears fixed (P7v2 view-only links) | - |
| B_redteam#2 N-04 remittance writer | Still open: re-raised | PLAT-15 |
| B_redteam#3 Ops/portal reads via orchestrator | Unclear (Run A scope) | - |
| B_redteam#4 memory PROD blocked label | Appears fixed (OPUS-P-10) | - |
| B_redteam#5 per-agent ID as target | Appears fixed (OPEN 12); fallback re-raised | PLAT-09 |
| B_redteam#6 connector 20 verify & write back | Unclear (Run A scope) | - |
| B_redteam#7 Graph / Intune labels | Still open: re-raised | PLAT-20 |
| B_redteam#8 manual fallback reconcile | Still open: re-raised | PLAT-40 |
| B_redteam#9 Transact no LLM | Unclear (Run A scope) | - |
| B_redteam#10 partner dispatch label | Unclear (Run A scope) | - |
| 009#What needs to be solid: P0 launch account and identity | Still open: re-raised | PLAT-23, PLAT-08 |
| 009#What needs to be solid: P0 execution and approval contract | Still open: re-raised | PLAT-14, PLAT-41 |
| 009#What needs to be solid: P0 customer boundary and personal data | Still open: re-raised | PLAT-25, PLAT-13 |
| 009#What needs to be solid: P0 pilot scope | Still open: re-raised | PLAT-11, PLAT-16, PLAT-18, PLAT-19 |
| 009#What needs to be solid: P0 commercial execution | Still open: re-raised | PLAT-15, PLAT-29 |
| 009#What needs to be solid: P1 operating and release model | Still open: not re-raised | - |
| 009#1 AI Core: Compute (wait on AgentForge, UAT deployment) | Still open: re-raised | PLAT-10 |
| 009#1 AI Core: Shared LLM matrix | Still open: re-raised | PLAT-12 |
| 009#1 AI Core: Quote & Order Validation draft effects | Still open: re-raised | PLAT-28 |
| 009#1 AI Core: Billing / N-04 (NDP-7491 AR automation) | Still open: not re-raised | - |
| 009#2 Context Engine: Context Assembler caller authorization | Still open: not re-raised | - |
| 009#2 Context Engine: memory purge, retrieval UAT-only | Still open: re-raised | PLAT-13 |
| 009#3 Integration: D-19 overstates Graph proxy | Still open: re-raised | PLAT-16 |
| 009#3 Integration: commerce adapter recovery after timeout | Still open: re-raised | PLAT-27 |
| 009#3 Integration: per-operation zero-success matrix | Still open: re-raised (framing not adopted) | PLAT-27 |
| 009#3 Integration: future connectors Google / HRIS | Still open: re-raised | PLAT-18, PLAT-19 |
| 009#3 Integration: N-03 MCP and reseller token | Still open: re-raised | PLAT-24 |
| 009#4 Channels: Teams cross-tenant distribution | Still open: re-raised | PLAT-11 |
| 009#4 Channels: web portal / LEAP non-P1 exception | Still open: re-raised | PLAT-08 |
| 009#4 Channels: email link handling | Still open: re-raised (sender only) | PLAT-14 |
| 009#5 Governance: Secrets / Vault | Still open: re-raised | PLAT-14 |
| 009#5 Governance: audit integrity (hash-chain anchor) | Still open: not re-raised | - |
| 009#5 Governance: monitor / US on-call | Still open: not re-raised | - |
| 009#5 Governance: AI guardrail coverage | Still open: re-raised (partial) | PLAT-12 |
| 009#6 External: customer M365 tenant permission matrix | Still open: re-raised | PLAT-17 |
| 009#6 External: commerce and billing (credit-cc) | Still open: re-raised | PLAT-15 |
| 009#6 External: vendors and distribution | Still open: re-raised | PLAT-29 |
| 009#6 External: on-site and partners | Still open: not re-raised | - |
| 010#RT-01 custNo not a customer boundary | Still open: re-raised | PLAT-24, PLAT-25, PLAT-23 |
| 010#RT-02 N-05 three callers | Still open: not re-raised | - |
| 010#RT-03 one approval, many operations | Still open: re-raised | PLAT-41 |
| 010#RT-04 owner gate as parked Human Task | Still open: re-raised | PLAT-14 |
| 010#RT-05 approver impersonation via GDAP reset | Still open: not re-raised | - |
| 010#RT-06 background work identity | Still open: re-raised (partial) | PLAT-09, PLAT-24 |
| 010#RT-07 fraud / KYC / denied-party | Still open: not re-raised | - |
| 010#RT-08 credit gate on every first order | Still open: not re-raised | - |
| 010#RT-09 exact-match remittance misapplication | Still open: not re-raised | - |
| 010#RT-10 money amounts diverge | Still open: not re-raised | - |
| 010#RT-11 Sam signal, sign-off, savings date | Still open: re-raised | PLAT-36, PLAT-16 |
| 010#RT-12 Maria reduced journey | Still open: re-raised | PLAT-19 |
| 010#RT-13 persistent prompt injection | Still open: not re-raised | - |
| 010#RT-14 orchestrator privilege; re-rank P-04 | Still open: not re-raised (conflicts with PLAT-09 ranking) | - |
| 010#RT-15 LLM on retry decision | Still open: not re-raised | - |
| 010#RT-16 LLM processor review | Still open: re-raised (partial) | PLAT-12, PLAT-33 |
| 010#RT-17 Teams Entra app registration | Still open: re-raised | PLAT-11 |
| 010#RT-18 link scanners consume tokens | Still open: not re-raised | - |
| 010#RT-19 transcript multi-party consent | Still open: not re-raised | - |
| 010#RT-20 revocation lag | Still open: not re-raised | - |
| 010#RT-21 hashes are not erasure | Still open: not re-raised | - |
| 010#RT-22 channel / CSP programme constraints | Still open: re-raised | PLAT-23 |
| 010#RT-23 volumes and cost to serve | Still open: not re-raised | - |

Status totals (81 prior items): Still open: re-raised 49 · Still open: not re-raised 20 · Appears fixed 5 · Unclear 7. "Not re-raised" is not "fixed": these are mostly architecture, fraud or money-path items outside the platform lens; this synthesis did not re-check them against P6v2/P7v2.

New PLAT issues (no prior counterpart): PLAT-07 (Function -> AIP Logic dispatch, Automate in chat dispatch), PLAT-21 (polling windows, token expiry, "Stellr webhook" label), PLAT-26 (renewal rail owner conflict across P6v2/P7v2/C), PLAT-30 (chatbot function tools bypass confirmation; 03#1 only said "all tool paths"), PLAT-33 (AIP model enablement and data terms), PLAT-34 (export control vs per-customer markings), PLAT-35 (no evidence a Foundry enrollment exists), PLAT-42 (Ion omitted).

### Top must-fix candidates

1. PLAT-23 Buying account: every rail on both platforms authenticates as a reseller; nothing downstream can be isolated or transacted until it is decided (all three checklists list it first).
2. PLAT-04 Foundry proxy path (with PLAT-35 enrollment existence): blocks every feed and writeback; if no Rubix enrollment exists, the Foundry option and its 6-10 week timeline are moot.
3. PLAT-01 Foundry external users: the main channel for both journeys on Foundry; licensing at 10k-100k external users is a go/no-go, not a licence check.
4. PLAT-08 CIS external identity: no owner account type, external ingress only by exception; blocks sign-up and approval on CIS.
5. PLAT-25 with PLAT-24 CIS tenant isolation: the largest CIS security risk has no OPEN tag, and the MCP card claims a binding the caller identity can't provide.
6. PLAT-02 Foundry tenant isolation: policies don't reach Functions, Logic or OSDK outputs; isolation rests on unproven code checks at unknown marking scale.
7. PLAT-03 with PLAT-27 write safety: the P6v2 intent ordering can't work in one Action, and no rail has proven dedupe under at-least-once retries (money movement).
8. PLAT-15 Payment rail: money movement with no component on P6v2 and only a chip on P7v2; longest lead time per 006.

Next in line: PLAT-16 / PLAT-36 (Sam's value may be unprovable at launch and land only at renewal), PLAT-05 (PII copy sign-off), PLAT-06 (approval-to-execution identity).

### Reviewer notes

- Bias / leak: the Opus platform run saw one truncated line of 03_redteam_research.md via search and did not open it. Its findings overlap with 03 on themes (approval chain, intent, isolation, signup) but so do Sol's and Gemini's, and those themes are visible in the allowed research\foundry\01-02 sources. No sign of material leakage.
- Evidence scope: Opus leaned heavily on proj\mycto\001 and 011, which are not on the brief's allowed-evidence list (not off-limits either). 011 is a later validation that may echo 009/010 conclusions, so Opus's CIS findings may be indirectly shaped by prior red teams. Sol and Gemini stayed closer to 003/004/006, C, the specs and research.
- Verdict discipline: Gemini labels some model-knowledge findings Inconsistent or Cited (GEM-P-29, GEM-P-30, GEM-P-35) where the brief requires Unverified. Opus marks some Accurate items as High with a fix (OPUS-P-25). Gemini's file has no verdict/severity count header.
- Visual review: Sol checked SVG labels but did not view PNGs (treated proj\redteam\img as off-limits; the brief allowed them). Opus and Gemini don't state whether they viewed PNGs.
- Checklist calibration: Gemini marks endpoint and Foundry primitives "Proven"; Sol marks them "documented capability only". The merged tables use Sol's stricter wording.
- Coverage gaps across all three: fraud/KYC for direct buyers, approver impersonation through GDAP roles, persistent prompt injection, audit integrity, US on-call/SRE, volumes and cost to serve (Foundry and AIP licence/compute cost not quantified by anyone), consent revocation lag, and transcript multi-party consent. These are mostly Run A or programme items, but several (fraud, cost, on-call) affect platform choice.
- C data mapping got light coverage: Sol used it most (renewal rail, crosswalk, freshness); Opus and Gemini touched it only for seat activity, Intune and Payment.
