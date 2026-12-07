---
tags:
  - fde
  - mycto
  - redteam
updated: 2026-12-06
---
# MyCTO red team: synthesis

Three models (Claude Opus 5.5, GPT-6.2 Sol, Gemini 4 Neon) each reviewed three domains independently and blind to each other and to earlier red teams. That is 9 runs and 383 findings. Nothing was fixed; this is a list of flaws and of what holds up.

**Scope:**
- **Architecture:** P1v2, P6v2 Foundry, P7v2 CIS and C data mapping (`repo/diagrams/`, rendered in [img/](img/)).
- **Estimates:** `mycto/001`, `002`, `003`, `005` and `011`, the root `MyCTO CIS Build Assessment.html`, and `A_mvp_on_foundry_spec.md`.

The rules every reviewer followed are in [_brief.md](_brief.md).

## Headline

1. **The arithmetic holds, the comparison doesn't.** Every document adds up, but "Foundry is ~70% less work for the same MVP" compares different scopes (all 3 models).
   - On a like-for-like basis the gap is roughly 50-65%. Low confidence; Gemini argues it is much smaller.
   - The "five services save 500-700 h" claim traces to only 324-476 h gross in 001.
2. **Both platforms share the same unproven foundation.**
   - The buying account is undecided, and every rail authenticates as a reseller.
   - End-customer tenant isolation is unproven on both platforms.
   - The external owner identity is unproven on both platforms.
3. **Foundry has its own go/no-go items.**
   - No allowed source shows an enrollment exists.
   - The agent-proxy path is unproven for feeds and writeback.
   - Portal access for external micro-SMB users is unproven, including licensing at 10k-100k customers.
   - The write-intent ordering in P6v2 can't work inside a single Action.
4. **The diagrams disagree with each other on safety-critical paths.**
   - The Stellr write path and read-back are drawn three different ways.
   - Idempotency is asserted in P1v2 but marked OPEN on the platform pages.
   - Agents can reach write-capable connectors.
   - C still maps access for four agents that no longer exist.
5. **The headline estimate figures are optimistic.**

   | Figure | Stated | Reviewer view |
   |---|---|---|
   | Foundry MVP | 556-892 h | 700-1,150 h |
   | Foundry timeline | 6-10 weeks | Fails its own capacity math; week 6 reaches Maria's approval, not delivery |
   | CIS pilot | 800-1,320 h | Not all-in: excludes the shared A1-A3 work |
   | 011 ownership split | 55/45 | Contradicts 011's own "pod-owned new" labels |

## Top 10 must-fix (cross-domain)

| # | Issue | Domain | Models | Why it ranks here |
|---|---|---|---|---|
| 1 | EST-01: the "~70% less, same MVP" comparison is not like-for-like (scope, testing, N-04, Teams, payment) | Estimates | 3 | Drives the platform decision |
| 2 | PLAT-23: buying account undecided; every rail authenticates as a reseller | Platform | 3 (checklists) | Blocks isolation and transactions on both platforms |
| 3 | ARCH-01 / PLAT-24 / PLAT-25: the end-customer binding is not shown travelling through agents, MCP and jobs; the CIS MCP card claims a binding the caller identity can't carry | Arch + Platform | 3 | Tenant-isolation (security) flaw |
| 4 | PLAT-04 / PLAT-35: Foundry enrollment and agent-proxy path unproven | Platform | 3 / 1 | If either fails, the Foundry option and its timeline are moot |
| 5 | PLAT-01: Foundry external users (sign-up, auth, licensing at 10k-100k) unproven | Platform | 3 | Main channel for both journeys on Foundry |
| 6 | ARCH-02 / ARCH-03 / PLAT-03 / PLAT-27: duplicate order or seat-change risk; Stellr false-success, inconsistent read-back, write-intent ordering | Arch + Platform | 3 | Money movement |
| 7 | ARCH-12 / ARCH-13: money gate; no exact-offer binding on the skeleton, quote creation drawn as an agent "read", approval races undefined | Arch | 3 | Agent could bypass the approval gate |
| 8 | EST-05 / PLAT-15: payment and remittance (N-04) unpriced and undisclosed; payment rail missing on P6v2 and only a chip on P7v2 | Estimates + Platform | 3 | Money movement with no owner or hours |
| 9 | EST-11 / EST-04: the 800-1,320 h pilot excludes the A1-A3 prerequisites; Foundry 6-10 weeks fails its own capacity math and has no lead times | Estimates | 3 | Plans will be read as all-in dates and costs |
| 10 | ARCH-07: C data map still grants access to four retired Q2C agents | Arch | 3 | Every page depends on C for access rules |

Next in line:
- ARCH-04: agents can reach write-capable connectors with no read-only point.
- ARCH-09: if Teams is dropped, Sam has no channel.
- PLAT-02: Foundry policies don't reach Functions, AIP Logic or OSDK outputs.
- PLAT-08: CIS has no owner account type.
- EST-02: the five-services saving is overstated.
- EST-19: "only 4 New" sits against 55% net-new by hours.

## Where the models disagree (summary)

- **Like-for-like Foundry saving:**
  - Gemini says 0-35%, but it compares the CIS pilot with the full Foundry MVP.
  - Opus says 55-65%.
  - Sol gives no number and says the claim is not supported.
  - Lean: 50-65%, low confidence.
- **Severity:**
  - Opus often rated as Medium issues that Sol and Gemini rated High.
  - Sol rated about 75% of its findings High.
  - The matrices show the highest severity given, and note splits.
- **Renewal rail in C:** Opus's reading (D-20, behind the Commerce adapter) is consistent with the decisions. Gemini's suggested fix would contradict D-20.
- **Disputed severities:** The estimates synthesizer would move three issues from High to Medium (double counting, Reuse labels, audit example). Each changes totals by well under 20%.

The details are in each domain file.

## Prior red teams

Earlier red teams are `diagrams/A|B|C_redteam.md`, `research/foundry/03`, and `mycto/009` and `010`.

| Domain | Still open, re-raised | Still open, not re-raised | Appears fixed | Partly fixed / unclear |
|---|---|---|---|---|
| Architecture (87) | 51 | 10 | 7 | 19 |
| Platform (81) | 49 | 20 | 5 | 7 |
| Estimates (28) | 21 | 2 | 2 | 3 |

**Open items no reviewer re-raised:**
- Fraud/KYC screening.
- An approval factor independent of the customer's tenant.
- The owner approval gate still built as a Human Task (P7v2 control 5).
- How much write access the Orchestrator holds.
- The estimates were never checked by the owning teams.

## Caveats

- **Off-limits snippets:** Two Opus runs saw one-line snippets of off-limits files in search results. They did not open them, and no finding relies on them.
- **PNG access:** Opus arch could view only 2 of the 4 PNGs.
- **Opus evidence:** Opus platform used `mycto/001` and `011` as evidence. These are not on the allowed list, and 011 may echo 009/010.
- **Gemini verdict labels:** Gemini labelled some model-knowledge findings Inconsistent or Cited rather than Unverified.
- **Synthesizer:** Claude Opus 5.5 wrote the synthesis and was told to stay neutral. Read the per-model files for each model's own view.

## Files

| File | Content |
|---|---|
| [001-synthesis-arch.md](001-synthesis-arch.md) | Architecture: 48 issues (24 High), consensus matrix, disagreements, prior cross-check |
| [002-synthesis-platform.md](002-synthesis-platform.md) | Platform fit: 44 issues (37 High), merged CIS / Foundry prerequisite checklists |
| [003-synthesis-estimates.md](003-synthesis-estimates.md) | Estimates: 50 issues (25 High), range comparison, reuse/extend/new disputes |
| opus-, sol-, gemini- `arch` / `platform` / `estimates` .md | Raw per-model findings (383 findings plus disputed-range rows) |
| [_brief.md](_brief.md) | Reviewer brief and rules |
