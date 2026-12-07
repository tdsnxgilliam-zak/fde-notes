---
tags:
  - fde
  - mycto
  - redteam
updated: 2026-12-07
---
# Red-team brief: capability status validation

All reviewers get this brief. Each reviewer works alone and can't see the other reviewers' output.

## Your job
The report `repo\MyCTO Venture Components and Data Exposure.html` gives every MyCTO component a **shared capability** (what the generic TD SYNNEX capability underneath can do) and a **capability status**:
- `Exists`
- `Needs extension`
- `New shared build`
- `External / deferred`

The same report has a table of shared capabilities A1-A9.

Saying a capability "exists" is not enough. For every component and A-item in your group, answer five questions:
1. **Is it the right thing?** Is the named CIS component really the capability MyCTO needs, or only something with a similar name?
2. **Which parts exist and which don't?** Each part needs evidence.
3. **How much extension is needed?** Give the size, hours and who builds it.
4. **Is the status label right?**
5. **Does the shared capability cover the end-user-direct need?** MyCTO sells directly to micro-SMB end customers, while CIS is built around resellers.

Find flaws. Do **not** edit any artifact. Your only output is your findings file. Confirming a claim is also a finding.

Context: MyCTO is an AI "virtual CTO" for micro-SMB customers of TD SYNNEX. **CIS** (TD SYNNEX's internal platform) is the primary platform. **Palantir Foundry** is the secondary platform: note only where it differs.

The MVP has two journeys:
- **Sam:** unassigned M365 seats, then renewal right-sizing.
- **Maria:** a new hire, then a hardware plus cloud bundle.

Paths:
- "repo" = `C:\Users\T145269D\dev\digital_it`
- "proj" = `repo\fde-notes\1-write\01-siq-first-proj`
- "cap" = `proj\redteam\capability`

## Evidence
**Start with your evidence pack:** `cap\_evidence\g<N>.md`, plus `cap\_evidence\common.md` for the decisions (D-xx) and problems (P-xx). The pack contains:
- the exact claims you're reviewing
- 011's dispositions, A-item definitions, platform gaps and hour allocations
- the CIS Build Assessment card text (existing coverage, feasibility, work items, citations [C##]/[K##])

**Also allowed:**
- `repo\MyCTO CIS Build Assessment.html` (full source list at the end of each region)
- `proj\mycto\` 001-011
- `repo\research\`: `cis\00` (Partner API and MCP extract) and `foundry\00-03`
- `repo\sources\` and `repo\notes\`
- `repo\diagrams\P1v2_*`, `P6v2_*`, `P7v2_*` and `C_*_spec.md`. These say what each component must do.
- **Context only:** the 2026-12-06 red team in `proj\redteam\*.md` (not this folder) and `repo\MyCTO Red Team Report.html`. Its PLAT-/ARCH-/EST- IDs are the refs in the HTML. You may cite them, but form your own view.

**Constraints:**
- No web browsing.
- The Atlassian MCP and the CIS API KB MCP are not connected, and Confluence needs SSO. You therefore **cannot re-open Confluence or KB pages**. Treat a [C##]/[K##] claim as "captured by an earlier run, not re-verified".

**Evidence grade.** Give one for every "exists" or "missing" statement:
- `Cited`: a [C##]/[K##] or Confluence or Jira citation captured in local docs, not re-verified.
- `Local doc`: a repo document states it without a primary citation.
- `Model knowledge`: your own platform knowledge (Foundry, Graph/GDAP, Partner Center and so on). Say so.
- `None`: asserted with no support anywhere. This is a finding in itself.

## Definitions
**Status** (judge the shared capability only, not the MyCTO venture layer):
- `Exists`: the shared capability covers MyCTO's need with access and configuration only. Shared-side work is about 16h or less, and no service owner changes their contract.
- `Needs extension`: the capability exists, but a service owner must add or change a contract, route, claim, API or behaviour. Unproven-but-plausible coverage that needs a proof also counts here; say "proof needed".
- `New shared build`: nothing adequate exists. Build it once as a product-independent capability.
- `Venture-only`: there is no real shared capability underneath, and the HTML's "shared capability" is a generic label for what is actually a MyCTO build. You may propose this status.
- `External / deferred`: outside TD SYNNEX's build scope, or not in the MVP.

**Fit:**
- `Right`: the named component is the capability needed.
- `Partial`: it covers some of the need, and another component or a build is needed for the rest.
- `Wrong`: a similar name but a different purpose or audience, such as staff-only or reseller-only.
- `Unclear`: the evidence is too thin to tell.

**% present:** the share of the *required shared capability* (including its end-user-direct part) that exists and is usable for MyCTO today. Round to 10%.

**Extension size** (shared-side extension or build only, excluding the MyCTO venture layer):

| Size | Hours |
|---|---|
| `None` | 0h, configure only |
| `S` | 40h or less |
| `M` | 41-120h |
| `L` | 121-300h |
| `XL` | more than 300h |

Give an hours range. Say who builds it: `MyCTO pod`, a named platform or service owner (e.g. "Identity/GSSO", "Notification Center", "Stellr"), or `both`, with the split.

**Consistency check.** Compare four labels for each component and flag every disagreement:
- the HTML status
- 011's disposition (Configure / Extend shared / New MyCTO / Conditional / Defer)
- the CIS Build Assessment build type (Reuse / Extend / New / Gap)
- the A-item mapping

## Groups and component IDs (use these IDs exactly)
**G1: Channels + AI Core** (pack `g1.md`)
- G1-01 Web portal
- G1-02 Microsoft Teams app
- G1-03 Email / mobile push
- G1-04 Channel gateway (BFF)
- G1-05 Ops / Specialist Console
- G1-06 Live meeting agent (Future)
- G1-07 Shared LLM
- G1-08 Compute
- G1-09 MyCTO Agent (router)
- G1-10 Workflow Orchestrator
- G1-11 Exception Resolution agent
- G1-12 Onboarding & Discovery agent
- G1-13 Advisor & Configure agent
- G1-14 Transact
- G1-15 Proactive Monitor
- A-items: A2, A5, A7

**G2: Context Engine + Integration** (pack `g2.md`)
- G2-01 Context Assembler
- G2-02 Tenant profile & tech inventory
- G2-03 Long-context memory
- G2-04 Retrieval index
- G2-05 Order & case status
- G2-06 M365 connector
- G2-07 MyCTO MCP server
- G2-08 Commerce adapter
- G2-09 Manual fulfilment fallback
- G2-10 Events & data ingestion
- G2-11 Future connectors
- A-items: A4, A6

**G3: Governance + External** (pack `g3.md`)
- G3-01 Identity & SSO
- G3-02 Consent registry
- G3-03 Tenant isolation
- G3-04 Secrets
- G3-05 Policy & approvals
- G3-06 Audit
- G3-07 Observability
- G3-08 AI guardrails
- G3-09 Payment & tax (in Commerce Backbone)
- G3-10 TD SYNNEX Commerce Backbone (Q2C)
- G3-11 Stellr (Digital Bridge)
- G3-12 Vendors & distribution
- G3-13 Customer M365 tenant
- G3-14 On-site & partners
- A-items: A1, A3, A8, A9

## Output file (mandatory format)
**Write exactly one file:** `cap\<model>-g<N>.md` (model = `opus` | `sol` | `gemini`).
- Start it with YAML front matter: tags fde, mycto, redteam; `model:`; `group:`; `updated: 2026-12-07`.
- Then the heading `# <Model> capability red team: G<N>`.

**Section 1: Component assessments.** One block per component, in ID order:

```
### G1-10 Workflow Orchestrator
- **Claimed:** shared capability "<quote>" · status <HTML status> · A-item <if any>
- **Required capability:** 2-5 bullets on what MyCTO needs from the shared layer for Sam/Maria, incl. end-user-direct needs (cite P1v2/P7v2/C spec)
- **Named CIS component(s):** <as in HTML "Runs on"> → Fit: Right | Partial | Wrong | Unclear (one-line reason)
- **Exists:** bullets, each "<part> (<grade>: <path#section or [C##]>)"
- **Missing / unproven:** bullets, each marked Missing or Unproven, with evidence
- **End-user-direct covered:** Yes | Partial | No | N/A (reason)
- **Status verdict:** Confirmed <status> | Change to <status> (reason)
- **% present:** NN%
- **Extension:** <size> · <low-high>h · builder <owner(s)> (what the hours buy)
- **Foundry delta:** one line, or "same"
- **Consistency:** HTML <x> / 011 <y> / CBA <z> → consistent | flag: <what disagrees>
- **Confidence:** H | M | L
```

**Section 2: A-item assessments.** Use the same block format for your group's A-items. "Required capability" is 011's definition.

**Section 3: Summary table:**

| ID | Component | HTML status | Your status | Fit | % present | Size | Hours | Builder | EU-direct | Conf |
|---|---|---|---|---|---|---|---|---|---|---|

**Section 4: Cross-cutting findings.** Cover these:
- wrong or misleading "shared capability" descriptions
- components that are missing from the table
- double counting
- systematic over- or under-statement of "Exists"
- 5-10 items that hold up

## Working rules
- Plain markdown, no emojis. Cite paths as `path#heading`.
- Don't edit any other file, don't run git, and don't use the terminal.
- **Save as you go:**
  - Write the file with the front matter and the Section 1 heading first.
  - Append every 3-4 components.
  - A crash must leave partial work on disk.
- Keep context small:
  - Read your pack in chunks of about 150 lines.
  - Open other files only for specific checks.
  - Don't do broad greps across the repo.
- **Final message to the orchestrator (mandatory):**
  - the file path
  - component and A-item counts by your status, and how many you changed vs the HTML
  - counts by Fit
  - your top 5 findings, one line each
