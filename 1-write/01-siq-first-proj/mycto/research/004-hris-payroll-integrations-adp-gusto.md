---
tags:
  - fde
  - mycto
  - research
  - integrations
created: 2026-12-04
status: started
priority: P1
---
# Payroll and HRIS integrations: ADP, Gusto and others

From [[003-mycto-venture-owner-review-2026-12-04]]: *"Think a lot about ADP, Gusto, etc. integrations: NOT THOUGHT OF YET."* Plan: [[000-mycto-research-plan]].

## Why this category matters
None of the MyCTO artifacts ([[000-mycto-index]]) has a payroll/HRIS integration. Their external integrations are TD SYNNEX commerce, the M365 tenant and Microsoft activity data. Payroll could:
1. **Trigger Maria's journey** from a real new-hire record instead of a meeting transcript ([[001-sacrifice-teams-contingency-mvp]]).
2. **Trigger offboarding:** a termination event leads to removing seats, which also feeds Sam's journey with seats freed by leavers.
3. Give **headcount and department** to size bundles and spot over-licensing.

[[003-electric-ai]] already works this way.

## API facts gathered (2026-12-04, verify before design)
**Gusto** ([docs](https://docs.gusto.com/app-integrations/docs/employee-events))
- App-integration webhooks include `employee.created`, `employee.updated`, `employee.onboarded`, `employee.marked_for_self_onboarding`, `employee.self_onboarding_completed`, plus termination and rehire events.
- Event names differ by API version. The current Embedded docs show fewer; check the latest version.
- Subscriptions are set up through the Developer Portal or the API. An Events API lets you backfill events.
- A third-party connector reports retries up to 16 times over 3 days ([Prismatic](https://prismatic.io/docs/components/gusto/)).
- Gusto has an app-integrations partner program (separate from Embedded Payroll). Partner terms: **to check.**

**ADP, RUN Powered by ADP** (ADP's small-business product, the relevant one for 1–19)
- **Worker Management API for RUN:** get and update workers, plus change notifications ([guide](https://marketplace-cdn.adp.com/dev-portal/pdf/protected/Worker_Management_API_Guide_for_RUN_Powered_by_ADP_chapter_1)).
- **Applicant Onboard API (v1/v2) for RUN:** pushes a new hire *into* RUN, the opposite direction to what MyCTO needs.
- `worker.hire` event API exists for Workforce Now, Vantage and Enterprise HR, but not RUN, and is being deprecated in Workforce Now.
- Access is through **ADP Marketplace** partner listing and review ([integration standards](https://marketplace-cdn.adp.com/dev-portal/pdf/protected/ADP_Marketplace_Integration_Standards)). Expect a commercial and security review lead time.

**Unified APIs:** Apideck, Merge, Finch and similar normalize many payrolls behind one API. The trade-off is fewer events (for example, Apideck's Gusto model only has created, updated and terminated).

## Research questions
- [ ] **Market share among 1–19 person firms:** Gusto, ADP RUN, QuickBooks Payroll, Paychex Flex, Square Payroll, Justworks, OnPay. Which covers most of the launch vertical?
- [ ] Is a single unified HRIS API (Finch / Merge) enough for MVP, versus native Gusto + ADP?
- [ ] Partner requirements and timelines: Gusto app partner, ADP Marketplace.
- [ ] Consent: payroll holds sensitive data (pay, SSN). The **minimum fields** we need are name, work email, title, department, start and end dates, and status. This needs Legal.
- [ ] CIS fit: does CIS have any HR/payroll connector pattern? Ask Anthony / TRDC.
- [ ] Time to value: how many days earlier does payroll know about a hire than M365 does?
