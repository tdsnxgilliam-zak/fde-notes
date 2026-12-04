---
tags:
  - fde
  - mycto
  - research
  - integrations
created: 2026-12-04
status: open
priority: P1
---
# Google Workspace gap in the build plans

Found while syncing [[007-smb-communication-platforms]] against [[003-mycto-foundry-build-plan]] and [[004-mycto-data-requirements]]. It was not raised in the meeting. Plan: [[000-mycto-research-plan]].

## The gap
- The market research says build Google Workspace **and** Microsoft 365 together as tier 1. Google leads at 1–10 employees (51%), our core band.
- Every data feed and writeback in the build plans is Microsoft-specific: Stellr/Digital Bridge, GDAP, Graph sign-ins, Partner Center Insights and Intune.
- So **a Google-only firm gets no tenant inventory, no seat changes and no idle-seat findings** under the current plans.

## Questions
- [ ] Does TD SYNNEX resell Google Workspace (e.g. through StreamOne / a Google Cloud partner program)? If so, is there a CIS/Stellr-like API for subscriptions and seats?
- [ ] Without resale: can MyCTO read a Workspace tenant through the Admin SDK (users, licences, login activity) with owner OAuth consent, and no admin-console setup?
- [ ] Does MyCTO's value hold for Google-only firms if TD SYNNEX can't sell them the suite? They can still be sold devices and other software.
- [ ] Did the owners decide on tier 1 (slide 10 of [[008-smb-integration-priorities]])? If Microsoft-only, record that the 1–10 Google segment is out of scope.
