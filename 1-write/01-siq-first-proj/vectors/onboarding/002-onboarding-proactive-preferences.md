---
tags:
  - fde
  - mycto
  - research
  - onboarding
created: 2026-12-04
status: started
priority: P2
---
# Let customers choose proactive focus areas at onboarding

From [[003-mycto-venture-owner-review-2026-12-04]]: *"Give options at onboarding for what areas they want proactive help on: security, AI, etc.?"* Vector: [[000-onboarding]] · Plan: [[000-mycto-research-plan]].

## Why it helps
- **Consent:** each area maps to a consent purpose, so the owner only grants the data access that area needs (purposes in [[006-mycto-platform-data-decisions]]).
- **Lighter onboarding:** the market has no admin in the room ([[007-smb-communication-platforms]]), so asking for less access up front helps.
- **Product signal:** which areas owners pick tells the venture what to build next.

## Draft option set and what each needs
| Area | Example proactive help | Data needed | Ready? |
|---|---|---|---|
| Cost and unused software | "8 of 20 seats idle" (Sam) | Subscriptions, licences, seat activity | Partly: activity route is Red |
| New hires and leavers | Bundle ready before day one (Maria) | Payroll/HRIS events, or owner input | No integration yet ([[004-hris-payroll-integrations-adp-gusto]]) |
| Security | MFA gaps, risky sign-ins, admin accounts | Graph security/sign-in data | Not in current plans |
| Devices | Ageing laptops, warranty, replacements | Intune / device inventory | Deferred past MVP |
| AI adoption | Which AI tools fit, Copilot licensing | Licences, maybe usage | Not in current plans |
| Renewals and budget | Renewal reminders, price changes | Subscriptions (renewal date) | Yes |

## Open questions
- How many options can a non-technical owner handle at sign-up? 3–5 at most.
- Can preferences change later from the portal or email?
- Use questionnaire Q11 ([[002-eu-questionnaire-meeting-data]]) to rank the areas before building any.
