---
tags:
  - fde
  - mycto
  - redteam
updated: 2026-12-08
---
# Brief: top 5 platform capabilities (blind, platform-neutral)

All reviewers get this brief. Each reviewer works alone and can't see the other reviewers' output.

## Your job
MyCTO is an AI "virtual CTO" venture: it sells and runs IT (M365 seats, hardware, renewals, onboarding) for many micro-SMB customers. Its MVP has two journeys:
- **Sam:** unassigned M365 seats, then renewal right-sizing.
- **Maria:** a new hire, then a hardware plus cloud bundle.

From the venture requirements, find the **top 5 platform capabilities** that MyCTO needs **and that are use-case agnostic**. Break each one into **4–8 subcomponents** with a proof test. Someone will later check, subcomponent by subcomponent, whether a given platform can deliver it. Your list is the yardstick for that check, so define the *need*, not a solution.

## Rules
1. **Inclusion test.** A capability qualifies only if the answer is yes to: *"Would any multi-customer digital product, AI or not, need this?"* Identity, data, workflow, integration, observability, release and so on all qualify. AI-only capabilities qualify only if **every** AI product would need them. Do not make the list just AI features.
2. **Platform, not venture.** Exclude venture logic: journeys, screens, business rules, templates, pricing policy, persona copy, the portal/ops-console product itself. Each capability may have a venture layer on top. Name it, but don't count it.
3. **Platform-neutral.** Do not name a platform, vendor product or internal system in definitions or proof tests (no CIS, Foundry, Azure, Salesforce, etc.). You may quote evidence that names them. Do **not** judge whether any platform can do it; that is out of scope.
4. **Ranking.** Rank by: (a) it **gates the first live customer journey** (nothing goes live without it), AND (b) **breadth of reuse** by future products. Tie-break: the larger requirement surface in the evidence.
5. **Granularity.** A capability is a coherent platform area an owning team could run (for example "identity and access", not "SSO" and not "security"). Subcomponents are the separately testable pieces of it. Don't split one concern across two top-5 capabilities; merge instead.

## Evidence (read ONLY this)
- `C:\Users\T145269D\dev\digital_it\fde-notes\1-write\01-siq-first-proj\redteam\platform-top5\_evidence\pack.md`. It holds about 210k characters and is a concatenation of requirement sources; each file starts with `<!-- ===== FILE: path ===== -->`. Read it in large chunks (about 400–600 lines per read).
- **Do not open, search or grep any other file in the repo.** Other folders contain prior analyses that would anchor you; this run is deliberately blind. Don't search the workspace.
- No web browsing, no terminal.
- Evidence grade for every claim: `Pack` (cite the FILE name and a short quote or paraphrase) or `Inferred` (your own reasoning from general platform knowledge; say why).

## Output
Write to your own file only: `...\redteam\platform-top5\<model>.md` (path is given in your task). **Create it early** with the header and skeleton, then append capability by capability. Don't hold everything until the end.

Use exactly this structure:

```markdown
# <Model>: top 5 platform capabilities

## Summary
| Rank | ID | Capability | One-line definition | Gates first journey because | Reuse examples (>=1 non-AI) |
|---|---|---|---|---|---|

## <ID e.g. OP-C1>: <Capability name>
**Definition:** one or two sentences, platform-neutral.
**Why it's platform, not venture:** the inclusion test answered, with 2–3 other products that would need it (at least one non-AI).
**Why it ranks here:** gating + reuse, with evidence.
**Venture layer on top (not counted):** what MyCTO configures or builds on it.

| Sub-ID | Subcomponent | Neutral definition | Proof test (observable pass/fail) | Journeys that depend on it | Evidence |
|---|---|---|---|---|---|
| OP-C1.1 | ... | ... | ... | Sam / Maria / Onboard / Configure / Transact / Proactive / Q2C | Pack: <FILE> "..." |

(repeat for C2..C5)

## Near misses (ranks 6–10)
| Rank | Capability | Why it's below the top 5 | Would you merge it into a top-5 item? |
|---|---|---|---|

## Looked like capabilities but are venture logic
- item: why

## Assumptions and evidence gaps
- ...
```

Proof tests must be concrete and platform-neutral: a setup, an action, and an observable pass/fail (for example "two customers under one parent account; customer A's scheduled job requests customer B's record; the request is denied and logged without B's content").

## Final message (mandatory)
When the file is complete, reply with: the file path, your 5 capabilities (rank, name, one line each), your near misses (names only), and anything you could not do. Always reply, even if you ran out of budget; then say what's unfinished.
