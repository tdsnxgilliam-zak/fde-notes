---
tags:
  - fde
---
# Lucid → CIS build assessment: agent instructions

> **For the agent reading this:** this file is your whole brief. Read all of it before you call any tool. Do **one shaded region per run**, update the two outputs (the artifact and the Lucid page), record progress in the **Run log** at the bottom, then **stop and wait** for the user to name the next region.

## 1. Goal
---
Work out how feasible each component of the **aspirational Lucid chart** is to build in the **current CIS development ecosystem** (built with **Dev Studio**), and how much work it would take. For every component, determine:

- Whether it's **feasible** in CIS today (Yes / Partial / No + why)
- **New vs. existing**: does a CIS build, API, MCP or NDP already cover it? Mention NDPs related to the build but do not assume they can be reused, they are only precedent.
- **New APIs/MCPs** that must be built, with a rough contract (purpose, inputs, outputs, caller)
- **Required work** as concrete build items
- **Effort** as a T-shirt size plus an hour range (rubric in §6)
- **Dependencies** on other components or regions
- **Problems / risks / open questions**

The chart is the build diagram for the first FDE project: capturing MicroSMB through the **MyCTO agent**, a proactive agent that connects uncaptured small businesses to distribution. Read `../001-lucid-chart.md` for the chart summary, workflow steps and human gates.

## 2. Inputs & sources
---

| Input                                       | Location                                                                                                                                                                       |
| ------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Aspirational chart (page 1, "Architecture") | https://lucid.app/lucidchart/042d477d-7b02-4a31-b08b-3d137e2e63ee/edit                                                                                                         |
| Target page for the CIS chart               | Same doc, **page 2 "1.1 - MVP in CIS"** (currently empty)                                                                                                                      |
| Chart summary                               | `../001-lucid-chart.md`                                                                                                                                                        |
| Business context                            | `../../problem-definition/004-business-case-brief.md`, `../../intake/006-post-reyna-intake-planning.md`                                                                        |
| Ecosystem inventory (MCPs/APIs/etc.)        | `../../../../0-read/tech/api-mcp/TD Synnex Partner API and MCP Capabilities.pdf` (read it with the Read tool, `pages` param, max 20 pages per call; it may be redundant/noisy) |

**Source priority (strict):**
1. **Atlassian MCP** (Confluence + Jira) is the primary source for anything about the current CIS ecosystem, Dev Studio capabilities and existing builds. Search it first for every component.
2. **CIS API KB MCP** (`gateway-cis-api-kb`) plus the PDF above are secondary. Use them **only to verify a gap** that Atlassian didn't resolve, i.e. to confirm whether something exists before you call it "new".
3. Other MCPs or docs only when 1 and 2 have nothing.

If the PDF can't be read, carry on with sources 1 and 2 and note that in the run's "Problems" section. Don't stop.

**Cite every ecosystem claim** (Confluence page title + link, Jira key, or KB API name). If nothing can be found, say "not found in Atlassian/KB" explicitly. Don't guess.

## 3. Ground rules
---
- **Ignore Azure.** The chart references Azure OpenAI, AI Search, Key Vault, Entra, Monitor, PostgreSQL and similar. Treat each one as a *capability need* and map it to the CIS / Dev Studio equivalent. If there's no equivalent, that's a gap (a new build). Record the mapping (Azure term → CIS equivalent or "gap").
- **Agent isolation is a primary security requirement.** Each agent, journey agent, tool and data store must be scoped as narrowly as possible:
  - Per-tenant data isolation, so no agent can read another customer's context
  - Each agent gets only the tools/APIs its journey needs (least privilege, explicit allow-lists)
  - Agents don't call each other directly; they communicate only through the orchestrator
  - Context is passed in scoped slices from the Context Assembler, never as raw store access
  - Separate credentials/identities per agent; no shared service account
  - Every step that spends money or changes something keeps a human gate (owner approval, credit, margin; see `../001-lucid-chart.md`)
- **Traceability / observability is mandatory** for every major component: what gets logged, trace/correlation IDs across agent → orchestrator → API, where logs and traces go in CIS, what metrics and alerts exist, and how the audit trail lets a human replay a decision.
- Stay inside the region you're working on. If you spot a cross-region dependency, record it and leave it for that region's run.

## 4. Region order
---
Shaded regions, one per run:

| #   | Region                                                                                                           | Status |
| --- | ---------------------------------------------------------------------------------------------------------------- | ------ |
| 1   | AI Core (MyCTO router, Workflow Orchestrator, 9 journey agents, LLM)                                             | ☑      |
| 2   | Context Engine (tenant profile & inventory, long-context memory, retrieval index, Q2C record, Context Assembler) | ☑      |
| 3   | Integration                                                                                                      | ☑      |
| 4   | Channels                                                                                                         | ☑      |
| 5   | Governance (this run also consolidates the security items from every earlier region)                             | ☑      |
| 6   | External (contracts/adapters to external systems only, not the external systems themselves)                      | ☑      |

Run 1 = **AI Core**. Run 2 = **Context Engine**. After that, the user names the next region. Tick the box when a region is done.

## 5. Per-run procedure
---
1. **Read the chart.** Use the Lucid MCP to read page 1 and list every shape in the region you're working on, including the connectors that enter and leave it. Save that shape list as the region's scope.
2. **Research each component** in source-priority order (§2). Find what exists, what's partial and what's missing.
3. **Analyze each component** using the template in §7.
4. **Write the region's security section** and its **observability section**, both required.
5. **Update the artifact** (§8): add this region's section and update the roll-up and decision log.
6. **Update the Lucid page** (§9).
7. **Update the Run log** at the bottom of this file and tick the region in §4.
8. **Stop.** Give the user a 5-line summary (component count, new vs. existing, total hours, top 3 risks, the artifact link) and ask which region is next.

## 6. Estimation rubric
---

| Size | Hours | Meaning |
|---|---|---|
| XS | ≤ 8h | Configuration only / reuse an existing build |
| S | 8–24h | Small Dev Studio build or extend an existing API |
| M | 24–80h | New component or new API with a clear pattern in CIS |
| L | 80–200h | New component with no CIS precedent, or one with multiple integrations |
| XL | 200h+ | Must be split. Break it into smaller items before you estimate. |

Give every estimate a **confidence** (High/Med/Low) and the **assumptions** behind it. Roll the hours up per region (min–max) and across all completed regions.

## 7. Component template (repeat for each component)
---
- **Name / chart label**
- **What it does** (1–2 lines, from the chart)
- **Azure term → CIS equivalent** (or "gap")
- **Existing CIS coverage**: what exists, with citations
- **Feasibility**: Yes / Partial / No, plus the reason
- **Build type**: Reuse / Extend / New
- **New APIs/MCPs**: name, purpose, inputs → outputs, caller, auth model
- **Work items**: a bulleted list of build tasks
- **Isolation design**: tenant scope, tool allow-list, identity
- **Observability hooks**: logs, trace IDs, metrics, audit events
- **Effort**: size · hours · confidence · assumptions
- **Dependencies**
- **Problems / open questions**

Every region section ends with **Security (what must be built)** and **Traceability / Observability** subsections.

## 8. Output A: the single running artifact
---
- There is **one** Claude artifact (HTML) for the whole assessment. Do **not** create one per region. Each run adds to it.
- Durable source file: `./artifact/lucid-in-cis.html` (in this folder). Edit this file and publish from it.
- **First run:** create the file, publish it, then write the artifact URL into the Run log.
- **Later runs:** read the URL from the Run log, read the live artifact (`Artifact` action `read`), merge your new region into `./artifact/lucid-in-cis.html`, then publish to the **same URL**. Never create a second artifact.
- Structure:
  1. **Header**: purpose, sources, last updated, regions completed (x/6)
  2. **Executive roll-up**: a table with one row per region (component count, new/extend/reuse counts, new APIs, hours min–max, feasibility). Add totals.
  3. **Decision log**: every non-obvious decision (Azure → CIS mappings, isolation choices, scope cuts), each with its rationale and date
  4. **Problems & open questions**: across all regions, each with an owner if known
  5. **One section per region**: the component cards from §7, the region's security section, its observability section, and its citations
  6. **Cross-region dependencies**: a table
- Keep it scannable: collapsible region sections, plus a component table at the top of each region.

## 9. Output B: Lucid page "1.1 - MVP in CIS"
---
> **SUSPENDED 2026-12-01:** the Lucid free plan ran out of components, so the user had all 69 items on page 2 deleted (it is empty again). **Skip this section** in later runs: don't draw on Lucid, and do the artifact only. Tell the user the page is empty if it comes up. The artifact and run log are the record of the CIS build for regions 1–2.

- Draw on **page 2 of the existing doc**. Don't edit page 1 and don't create a new document.
- Mirror the shaded-region layout of page 1, but show the **CIS build**: label each component with its CIS equivalent and its effort size.
- Color-code: **Reuse** (green), **Extend** (amber), **New** (red), **Gap / not feasible** (grey dashed).
- Add the new APIs/MCPs as their own shapes, with connectors to their callers.
- Show the isolation boundaries (agent ↔ orchestrator ↔ context slices) and the observability/audit path explicitly.
- Each run adds or updates **only its region's** shapes. Leave the other regions as they are.
- If the Lucid MCP can't edit page 2 of the existing doc (check `lucid_run_script` / the script catalog first), **stop and tell the user**. Don't fall back to a new doc unless the user agrees.

## 10. Definition of done (per run)
---
- [ ] Every shape in the region is covered by a component card
- [ ] Every "exists" claim has a citation; every "new" claim was gap-checked against the KB / res doc
- [ ] The region has its security and observability sections
- [ ] Artifact republished to the same URL; roll-up and decision log updated
- [ ] Lucid page 2 updated for this region only
- [ ] Run log updated; region ticked in §4
- [ ] Stopped and asked the user for the next region

## Run log
---
**Artifact URL:** https://claude.ai/artifact/RhQ6K6G8oA5gfJqqLdAC5q
**Lucid doc:** https://lucid.app/lucidchart/042d477d-7b02-4a31-b08b-3d137e2e63ee/edit (page "1.1 - MVP in CIS", page id `WpqRmGTs~xm3`)

| Date | Region | Components | Hours (min–max) | Notes |
|---|---|---|---|---|
| 2026-11-30 | 1 · AI Core | 13 (2 Reuse · 11 Extend · 0 New) + 4 new APIs/MCPs | 504–808 (432–696 components + 72–112 security/observability/eval) | Jira MCP auth failed (P-01), so no Jira citations; `res/` was empty (P-02). Page 2: title, legend (x 80) and AI Core region scaled 1.35× (x 1260–3555, y 260–1610); place later regions relative to it (D-10). AI Core container id `NLuRhB.NhhQE`. |
| 2026-12-01 | 2 · Context Engine | 5 (1 Reuse · 3 Extend · 1 New) + 2 new APIs (N-05 assembler, N-06 tenant profile) + N-01 `q2c` extension | 260–406 (216–336 components + 44–70 security/observability) | Jira still failing (P-01); `res/` still empty (P-02). Decisions D-11–D-16, problems P-14–P-20. Page 2: Context Engine container `5qIRgm2L4PlQ` at x 1258–3556, y 1869–2614 (below AI Core); nested isolation container `3rIRp2jG__y3`. Running total (2 regions): 764–1,214h. Artifact republished to same URL (version 3). |
| 2026-12-01 | 3 · Integration | 4 (0 Reuse · 3 Extend · 0 New · 1 Gap/deferred) + 2 new APIs (N-07 m365-connector, N-08 commerce-adapter) + N-02 event ext; N-03 built here (read-only) | 332–532 (252–404 components + 40–64 N-03 build + 40–64 security/observability) | Jira still failing (P-01); `res/` still empty (P-02); PDF read via `pdftotext` and cited as [X1]. Lucid skipped (§9 suspended). Decisions D-17–D-22, problems P-21–P-29; P-17 given a proposed cadence. Key sources: Digital Bridge 53-tool list (C44), zero-success list (C45), MicrosoftApiProxy (C39), acpop-service `create/flow` (K13). Running total (3 regions): 1,096–1,746h. Artifact republished to same URL (version 4). |
| 2026-12-01 | 5 · Governance | 8 (1 Reuse · 5 Extend · 2 New) + 2 new APIs (N-09 consent registry, N-10 audit) + N-06 ext `myctoTenantMember`; Mandatory human gates assessed under Policy & approvals | 328–498 (284–432 components + 32–48 security programme + 12–18 observability) | Run 4. Jira still failing (P-01). Lucid skipped (§9 suspended). Decisions D-23–D-29, problems P-30–P-37; P-12/P-14 updated. Consolidated security register added (`#r5-reg`). Key sources: CIS Vault (C56), GSSO (C54), login-portal NDP-7993 (C55), AI Gateway guardrails NDP-6759 (C62), Decision Rule skill (C58), log-service Data_Change (C59/K16); gaps K17 consent, K19 groundedness. Running total (4 regions): 1,424–2,244h. Artifact republished to same URL (version 5). |
| 2026-12-01 | 4 · Channels | 5 (0 Reuse · 3 Extend · 1 New · 1 Gap/deferred) + 1 new API (N-11 channel-bff) | 286–440 (254–390 components + 32–50 security/observability) | Run 5, done together with External at the user's request. Decisions D-30–D-36, problems P-38–P-42. Key sources: Notification Center (C67/K20), AgentForge integrations incl. Teams Bot and WbChat (C68), LEAP agentic renewals exempt-login offer page (C71/C72). Live meeting agent deferred. Lucid skipped (§9 suspended). |
| 2026-12-01 | 6 · External | 4 (0 Reuse · 3 Extend · 0 New · 1 Gap/manual) + N-08 ext (tax, payment) | 138–218 (116–182 contracts + 22–36 security/observability) | Run 5. Contracts/adapters only; adapter plumbing stays in R3. Decisions D-37–D-41, problems P-43–P-47. Key sources: Stellr GDAP roles (C76/C77), credit-cc + FirstData (K24), tax-service (K23/C79), customer-service (K22); gaps K25 vendor resale rights, on-site dispatch. Jira still failing (P-01). All 6 regions done. Running total: 1,848–2,902h. Artifact republished to same URL (version 6). |
