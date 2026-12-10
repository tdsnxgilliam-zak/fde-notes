---
tags:
  - fde
  - mycto
  - research
  - plan
created: 2026-12-04
status: active
---
# MyCTO research plan

Canvas view: [[000-mycto-research-plan.canvas]]

Source: TODOs captured in [[003-mycto-venture-owner-review-2026-12-04]] (Jonathan and Dara). Context: [[000-mycto-index]].

## The question behind the TODOs
> Can MyCTO reach time-to-value **without Teams and without meeting transcripts**, and if so, what replaces them as the data source and the trigger?

Today's design leans on Microsoft in three places:
1. Microsoft 365 tenant data through Stellr and GDAP.
2. Teams as a channel and as the source of activity data.
3. Consented meeting transcripts as the signal for Maria's new hires.

The owners questioned 2 and 3. The SMB market doc ([[007-smb-communication-platforms]]) adds a fourth question: **about half the target market is on Google, and the plans have no route for Google.**

## Workstreams
| # | Workstream | Note | Priority | Status | First output |
|---|---|---|---|---|---|
| A | Contingency MVP without Teams | [[001-sacrifice-teams-contingency-mvp]] | **P0** | Started: dependency map drafted | One-page scope: what stays and what goes |
| B | End-user questionnaire: meetings and data sharing | [[002-eu-questionnaire-meeting-data]] | P0 | Started: draft questions | Questionnaire Dara can review |
| C | Payroll/HRIS integrations (ADP, Gusto, …) | [[004-hris-payroll-integrations-adp-gusto]] | P1 | Started: API facts gathered | Can a payroll event replace the transcript trigger? |
| D | Electric AI competitive scan | [[003-electric-ai]] | P1 | Started: first facts | Positioning: partner, compete or learn |
| E | Conversation maturity and capture | [[002-conversation-maturity-and-capture]] | P1 | Started: hypotheses | Which firms, at which size, record anything |
| F | Proactive preferences at onboarding | [[002-onboarding-proactive-preferences]] | P2 | Started: draft options | Onboarding step and data each option needs |
| G | Google Workspace gap | [[005-google-workspace-gap]] | P1 | Opened today | Does TD SYNNEX have a Google route? |

**2026-12-10:** Deep research on A, B, C, D and G is synthesised in [[006-research-synthesis-and-decisions]], with decisions awaiting Zak.

## Sequence
1. **This week:** A and B together. A gives the scope the owners asked for. B gets questions to Dara while the questionnaire idea is fresh.
2. **Next:** C and G. Both decide whether non-Microsoft firms can be served and whether Slice 2 needs transcripts at all.
3. **Then:** D, E and F, which shape positioning and onboarding.

## Dependencies on decisions already open
- The buying account (P-21) still blocks Slice 1 on any path. See [[006-mycto-platform-data-decisions]].
- Consent terms (Legal) decide workstreams B and E: there is no transcript use without them.
- Decisions on slide 10 of [[008-smb-integration-priorities]] (approve tier 1, pick the launch vertical) are not recorded yet. The vertical changes the answers to A, C and E.

## People to engage
| Who | For |
|---|---|
| Dara | Questionnaire feasibility and distribution (B); remove the confidential flag on her resources |
| Jonathan | Contingency MVP scope sign-off (A) |
| Anthony / TRDC | CIS/Foundry ETA review; whether payroll/HRIS fits the CIS integration pattern (C) |
| Stellr / Digital Bridge owners | Google Workspace resale routes, if any (G) |
| Legal / Privacy | Recording and transcript consent (B, E) |

## Resources not yet mined
The `0-read/micro-smb` folder (SMB personas, MyCTO slides, MVP technical architecture) has not been checked against these questions. **The architecture docx and the MyCTO slides are encrypted (sensitivity label), and the personas pptx is an older binary format.** Removing Dara's confidential flag would unblock this, which is one more reason for that ask.
