---
tags:
  - fde
  - mycto
  - market
source: https://claude.ai/artifact/SWZEq9syHBDQ6bJXjopJ1h
artifact-type: doc
artifact-title: "SMB Communication Platforms — Market Landscape & Integration Priorities"
updated: 2026-12-04
---
> Overview of the Claude doc [SMB Communication Platforms — Market Landscape & Integration Priorities](https://claude.ai/artifact/SWZEq9syHBDQ6bJXjopJ1h). The deck version is [[008-smb-integration-priorities]]. Hub: [[000-mycto-index]].

# SMB Communication Platforms — Market Landscape & Integration Priorities

**Target market:** firms with 1–19 employees and no outside IT partner, US-weighted. No public dataset cuts at exactly that size, so the doc uses the nearest bands (1–10 and 11–50).

## Bottom line
- **No single platform holds a majority.**
- **Suite layer (email, calendar, files, sign-in) is close to a coin flip.** Google Workspace has 51% at 1–10 employees; Microsoft 365 has 58% at 11–50. A 1–19 market sits right on the crossover.
- **Chat layer: no dedicated app wins.** Teams and Google Chat come bundled with the suite. Slack is a paid choice made mostly by software firms and agencies. Micro firms still talk mostly by email, phone and text.
- **Industry predicts the stack better than headcount.**
  - Legal, accounting, construction, real estate and healthcare lean Microsoft.
  - Agencies and software firms lean Google plus Slack.

## Key evidence
| Signal | Number | Source |
|---|---|---|
| Small businesses with full-time IT staff | 25% | Analysys Mason 2022 |
| GoDaddy-resold Microsoft 365 email domains | 1.37M (4.54%) | DNSArchive, May 2026 |
| Slack's companies with 1–10 staff (vs Google Workspace's) | 27% vs 71% | TechnologyChecker |
| Ramp micro-SMB communication buyers: Slack / Teams / Zoom | 54% / 7% / 72% | Ramp |
| Lawyers using Teams / Teams' share of IM tools lawyers name | 51% / 58% | ABA 2022 |
| Accountants' internal comms: email / phone / Teams / Slack | 78 / 66 / 34 / 27% | Karbon 2020 |
| Real estate agents who prefer texting clients | 94% | NAR |
| Developers using Teams vs Slack (2024) | 53.1% vs 43.9% | Stack Overflow |

## Integration priority
| Tier | Integration | Matters most for |
|---|---|---|
| 1 | Google Workspace (sign-in, Gmail, Calendar, Drive) | Agencies, software, the smallest firms |
| 1 | Microsoft 365 (sign-in, Outlook, Calendar, OneDrive) | Legal, accounting, construction, real estate, healthcare |
| 2 | SMS / business texting | Trades, real estate |
| 2 | Slack | Software, agencies |
| 2 | Teams chat | Legal, accounting |
| 3 | Zoom, WhatsApp Business, Google Chat | Later / international |

The launch vertical decides which tier 2 integration comes first.

**Implication: onboarding must work with no admin in the room.** That means one-click sign-in, no admin-console steps, and support for GoDaddy-hosted M365 and plain @gmail.com accounts.

**Open question:** which chat tool micro healthcare practices use internally. No accredited source was found.

## Tension with the build plans (new, 2026-12-04)
The CIS and Foundry plans ([[003-mycto-foundry-build-plan]], [[004-mycto-data-requirements]]) are **Microsoft-only**: Stellr/Digital Bridge, GDAP, Graph and Intune. This doc says about half the target market is on Google. Google Workspace has no counterpart in the plans to CIS's Microsoft reseller and Stellr routes. That matters for:
- Sam's journey (seat activity)
- Onboarding (tenant link)
- Commerce (whether TD SYNNEX resells Google Workspace to these firms)

Research item: [[005-google-workspace-gap]].

## Synced back to the doc (2026-12-04)
The doc now has a section, **Follow-ups from the venture-owner review**, with the six TODOs from [[003-mycto-venture-owner-review-2026-12-04]] and the Google gap.
