---
tags:
  - fde
  - mycto
  - redteam
updated: 2026-12-06
---
# Red-team brief: MyCTO architecture, platform fit and estimates

All reviewers get this brief. Each reviewer works alone and can't see the other reviewers' output.

## Your job
Find flaws. Do **not** fix, edit or rewrite any artifact. Your only output is your findings file. Also say what holds up: a claim that is **Accurate** is a useful finding too.

Context: MyCTO is an AI "virtual CTO" for micro-SMB customers of TD SYNNEX. It is designed to run either on **CIS**, TD SYNNEX's internal platform (AgentForge, AI Gateway, Workflow, Stellr, Digital Bridge MCP, etc.), or on **Palantir Foundry** (Ontology, AIP, Automate, OSDK, Workshop). The MVP covers two journeys: **Sam** (unassigned M365 seats, then renewal right-sizing) and **Maria** (new hire, then a hardware plus cloud bundle).

Root: `C:\Users\T145269D\dev\digital_it` (below, "repo"). fde-notes root: `repo\fde-notes\1-write\01-siq-first-proj` (below, "proj").

## Evidence rules
- **Allowed evidence:** `repo\research\` (foundry\00-02, cis\00), `repo\sources\`, `repo\notes\`, `repo\fde-notes\0-read\` (incl. `tech\api-mcp\`), `proj\mycto\research\`, plus the context docs listed below.
- **Off limits:** do NOT open `repo\diagrams\*_redteam.md`, `repo\research\foundry\03_redteam_research.md`, `proj\mycto\009-*`, `proj\mycto\010-*`, or anything in `proj\redteam\` except this brief. These are earlier red teams, and reading them would bias your review.
- **Your own platform knowledge** (Foundry, Microsoft Graph/GDAP, Partner Center, etc.) is allowed, but such findings must use verdict **Unverified** and say "model knowledge".
- **Claims cited only to internal Confluence/Jira links** (confluence.synnex.com, jira.synnex.com) can't be checked from here. Use verdict **Cited, not locally verifiable** and judge only whether the claim is plausible and consistent with the other documents. Never mark them Accurate.
- No web browsing.

## Verdicts and severity
- **Verdicts:** `Accurate` | `Inaccurate` | `Unverified` | `Cited, not locally verifiable` | `Missing` (something that should be there and isn't) | `Inconsistent` (two artifacts disagree).
- **High:** would change the platform choice, the go/no-go decision, the pilot scope, or an estimate by more than 20%. Also any security, tenant-isolation or money-movement flaw.
- **Medium:** a real error or gap that must be fixed before review with Architecture or venture owners.
- **Low:** clarity, labelling, minor arithmetic, or cosmetic issues.

## Findings table (mandatory format)
| ID | Artifact + location | Claim (quote or paraphrase) | Verdict | Sev | Evidence (path#section or "model knowledge") | What needs fixing (describe; do not fix) |

Use IDs `<MODEL>-<RUN>-NN`, e.g. `OPUS-A-01`, `SOL-P-04`, `GEM-E-03` (RUN = A arch, P platform, E estimates).

**Run E extra:** for every hour range you dispute, add a row to a second table:
| ID | Artifact + line item | Stated range | Your range | Why (missing work, double count, wrong size class, wrong reuse class) |

---

## Diagram targets (used by Run A and Run P)

**Targets** (read each spec.md in full; use the SVG source for exact labels and arrows; view the PNG if you can see images):
| Diagram | Spec | SVG | PNG |
|---|---|---|---|
| P1v2 MVP architecture (platform-neutral) | repo\diagrams\P1v2_mvp_architecture_spec.md | repo\diagrams\P1v2_mvp_architecture.svg | proj\redteam\img\P1v2_mvp_architecture.png |
| P6v2 MVP on Foundry | repo\diagrams\P6v2_foundry_architecture_spec.md | repo\diagrams\P6v2_foundry_architecture.svg | proj\redteam\img\P6v2_foundry_architecture.png |
| P7v2 MVP on CIS | repo\diagrams\P7v2_cis_architecture_spec.md | repo\diagrams\P7v2_cis_architecture.svg | proj\redteam\img\P7v2_cis_architecture.png |
| C data mapping | repo\diagrams\C_data_mapping_spec.md | repo\diagrams\C_data_mapping.svg | proj\redteam\img\C_data_mapping.png |

**Context (read-only, both runs):** proj\mycto\004-mycto-data-requirements.md, proj\mycto\006-mycto-platform-data-decisions.md, proj\meetings\003-mycto-venture-owner-review-2026-12-04.md, repo\notes\05_MVP_Scope_and_Architecture.md.

---

## Run A (file `arch`): architecture correctness and consistency

**Lenses (cover all of them):**
1. **Architecture correctness:** flows and arrow directions, trust boundaries, identity propagation (user, owner, operator, service and scheduled jobs), write-back path and gating, idempotency and reconciliation, human approval gates, missing components, and where agents could cause side effects.
2. **Consistency:** each SVG against its spec, P6v2 and P7v2 against the P1v2 skeleton, and C against all three.

Don't assess platform capabilities in depth; that is Run P.

**End with:** a "What holds up" list of 5-10 items.

---

## Run P (file `platform`): what CIS and Foundry each need

Use the P6v2 (Foundry) and P7v2 (CIS) diagrams and specs, with P1v2 and C as context. Also read proj\mycto\003-mycto-foundry-build-plan.md, repo\research\foundry\00-02, repo\research\cis\00, repo\fde-notes\0-read\tech\api-mcp\ and proj\mycto\research\.

**Lenses (cover all of them):**
1. **CIS:** what CIS must provide or prove. Cover prerequisites, licences and entitlements, gaps, and capabilities the diagram assumes but doesn't prove (AgentForge, AI Gateway, Workflow, Stellr, Digital Bridge MCP, Partner API, identity and customer access).
2. **Foundry:** the same questions for Palantir Foundry (Ontology Actions and write-back, AIP Logic and agents, Automate, OSDK and external users, markings and row-level security, webhooks, hosting and licensing, connectors back to TD SYNNEX systems).
3. **Shared external dependencies:** Microsoft Graph/GDAP/Partner Center, Intune, HRIS, Google Workspace, payments, and whether each platform can actually reach them.

**End with:**
- A "CIS needs" and a "Foundry needs" checklist (prerequisite | proven / unproven | evidence | blocks which journey step).
- A "What holds up" list.

---

## Run E (file `estimates`): estimates, reuse/extend/new, cross-document consistency

**Targets:**
- proj\mycto\001-mycto-cis-build-assessment.md (and `repo\MyCTO CIS Build Assessment.html`, the full card-level source; use it for per-card hours and classifications)
- proj\mycto\002-mycto-cis-executive-summary.md
- proj\mycto\003-mycto-foundry-build-plan.md
- proj\mycto\005-mycto-cis-vs-foundry-comparison.md
- proj\mycto\011-mycto-cis-build-validation-and-ownership.md (new pilot estimate of 688-1,112h plus 112-208h, and a 55/45 ownership split)
- repo\diagrams\A_mvp_on_foundry_spec.md (Foundry plan hours, 556-892h)

**Lenses (cover all of them):**
1. **Arithmetic:** recompute the region and total roll-ups from the card/line ranges. Flag mismatches and component counts.
2. **Size classes:** do the hours match each component's stated scope? Look for double counting across regions and for missing work (integration testing, UAT, security fixes, PM, platform lead times, ops staffing, run cost).
3. **Reuse / Extend / New (and 011's Configure / Extend shared / New MyCTO / Conditional / Defer):** is each label justified by the evidence? Flag any "Reuse" that is really a build, or a "New" that an existing capability already covers.
4. **CIS vs Foundry comparison fairness:** are the scope, assumptions and exclusions the same on both sides? Are the "five foundational services save ~500-700h" claim and the 21-32 week / 6-10 week timelines defensible?
5. **Cross-document consistency:** check 001, 002, 003, 005, 011, the HTML and the A spec against each other (numbers, counts, decisions, statuses).

**Context (read-only):** proj\mycto\004-mycto-data-requirements.md, proj\mycto\006-mycto-platform-data-decisions.md, proj\meetings\003-mycto-venture-owner-review-2026-12-04.md, repo\research\foundry\00_source_Foundry_Build_Plan.md.

**End with:**
- A "What holds up" list.
- A roll-up table: Artifact | Stated total | Your low-high | Confidence (H/M/L) | One-line reason.

---

## Output and working rules
- **Write exactly one file:** `proj\redteam\<model>-<run>.md`, where model is `opus` | `sol` | `gemini` and run is `arch` | `platform` | `estimates`. If a stub of your file already exists, overwrite it. Start it with YAML front matter (tags fde, mycto, redteam; `model:`; `run:`; `updated: 2026-12-06`), then `# <Model> red team: <run>`.
- Plain markdown and tables, no emojis. Cite paths as `path#heading`.
- Don't edit any other file. Don't run git.
- Aim for 25-60 findings. Quality over count, and every finding needs evidence.
- **Save as you go:** write the file early and append to it as you work, so a crash keeps partial work.
- **Final message to the orchestrator (mandatory):** the file path, the finding counts by verdict and severity, and your top 5 findings in one line each.
