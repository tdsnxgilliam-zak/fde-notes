---
tags:
  - fde
  - mycto
  - foundry
source: https://claude.ai/artifact/R8FWu8MXwSBweYiPeMrG5A
artifact-type: slides
artifact-title: "MyCTO: CIS vs Foundry Build Comparison"
slides: 16
updated: 2026-12-03
---
> Overview of the Claude deck [MyCTO: CIS vs Foundry Build Comparison](https://claude.ai/artifact/R8FWu8MXwSBweYiPeMrG5A). It uses the numbers from [[001-mycto-cis-build-assessment]], [[002-mycto-cis-executive-summary]] and [[003-mycto-foundry-build-plan]]. Hub: [[000-mycto-index]].

# MyCTO: CIS vs Foundry Build Comparison

**Reconciled comparison.** CIS is **740–1,200 h for the audited core** and **1,410–2,270 h for the full six-region scope**, **34–36%** and **22–24%** below the original CIS baselines. The original Foundry concept’s **556–892 h** assumes a different scope. Retire the 70% savings claim and the red team’s preliminary 50–65% range as decision figures. Use a matched production slice to measure engineering effort and the time to deploy and revise it. [Reconciliation and estimate basis](https://chatgpt.com/space/page_f0d68c65a26c81918fdd90ff2cdf6f9f)

| Original deck assumptions | Native CIS | Foundry (CIS data synced in) |
|---|---|---|
| Build hours | 1,850–2,900 h (≈1.2–1.8 engineer-years) | 560–890 h |
| Time to MVP (3 engineers) | 21–32 weeks (derived: hours ÷ ~90 h/wk), plus approval waits | First journey in week 4; MVP in 6–10 weeks |
| Pieces | 39 components in 6 areas | 11 pieces |
| AI agents | 10 (router + 9 task agents) | 1 agent + logic functions |
| New services | 11 APIs / tool servers | 0 |
| Channels in MVP | Portal, **Teams app**, email, ops console | Portal, email, ops console (**Teams later**) |
| Confidence | Medium-to-low (Jira not checked) | Medium (assumes a Foundry-skilled team) |

## Original deck flow
1. **Where the hours go.** On CIS, 63% of hours are in AI core, integration and governance (the plumbing). On Foundry, 36% are in moving data in and writing it back.
2. **Five things CIS must build that Foundry already has:** job tracking, workflow and approvals, decision audit trail, keeping customers apart, ops screens. Together that is about 500–700 h.
3. **Dev experience on CIS:** agents can only be tested after deploy; $50/month test budget per agent; test data only; approval queues; Human Task pattern discouraged; Jira unreadable.
4. **Logs:** CIS has four separate logs (workflow, data change, agent, AI gateway) and no single view of a case. Foundry has one action log.
5. **Audit trail, worked example:** on CIS it is 9 steps and 130–190 h (NDP, Config Admin, 19-point checklist, weekly window). On Foundry it is 4 steps and 10–20 h. Caveats: Foundry's log is not hash-chained, and it is unclear whether NDP applies to Foundry configuration.
6. **Asks of other teams:** CIS needs per-agent keys, a Knowledge Service delete, higher test budgets and Microsoft routes. Foundry needs network access and API keys into CIS, the same Microsoft routes, and confirmation that the Palantir licence covers external users.
7. **Firsts:** CIS has 7 things never built before (customer-level separation, consent register, unified audit, micro-SMB portal, groundedness check, **Teams app in customer tenants**, payment matching). Foundry has 2 (scheduled CIS sync, external users).
8. **Writeback:** quotes, orders, seat changes and licences must go back to CIS. New records (findings, intent, consent, audit) go back only if a named CIS consumer asks.
9. **What the business keeps:** on CIS, shared plumbing. On Foundry, shared data (14 feeds plus core objects).
10. **Same on either platform:** five business answers: buying account (P-21), payment (P-43), resale rights (P-44), approval limits (P-33), consent and retention (P-31).

## Relevance to the 2026-12-04 follow-ups
- **Teams is already optional on Foundry.** The Foundry plan moves the Teams app to a later phase, and on CIS it is one of the seven "firsts". This is the starting point for [[001-sacrifice-teams-contingency-mvp]].
