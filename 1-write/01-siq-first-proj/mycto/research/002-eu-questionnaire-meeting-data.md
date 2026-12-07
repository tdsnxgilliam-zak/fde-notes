---
tags:
  - fde
  - mycto
  - research
  - end-users
created: 2026-12-04
updated: 2026-12-07
status: draft v2
priority: P0
owner: Dara (feasibility and distribution)
sources:
  - "[[SMB Long-Tail Discovery - Interview Target List.xlsx]]"
---
# End-user questionnaire: meetings and data sharing

From [[003-mycto-venture-owner-review-2026-12-04]]: *"Are EUs willing to send their meetings? What data are they willing to send?"* Also on the agenda: ask Dara whether a questionnaire for end users is feasible. Plan: [[000-mycto-research-plan]].

> **v2 (2026-12-07):** checked against the wave 1 discovery interviews in [[SMB Long-Tail Discovery - Interview Target List.xlsx]]. **None of the five owner interviews asked about meetings, recording or data sharing**, so the core question is still open. The interviews do change some answer options, add three questions and move part of the ask from a survey to the wave 2 interview guide. See [[#Gaps in the interview data]].

## Why it matters
- Maria's journey (Slice 2) depends on consented meeting transcripts ([[006-mycto-platform-data-decisions]]).
- If owners won't share them, Slice 2 needs another trigger ([[001-sacrifice-teams-contingency-mvp]]).
- The answers also feed Legal's consent purposes: tenant access, transcripts, proactive monitoring, contact.

## What the wave 1 interviews tell us (2026-12-07)
Five owner interviews have notes, plus one vendor call (V-01, Microsoft channel). The notes are interviewer summaries, not transcripts.

| ID | Firm | People | Email / suite | Payroll and finance | IT today | Location (recording consent) |
|---|---|---|---|---|---|---|
| O-02 | Law firm, 2 years old | 5 (4 attorneys + paralegal) | Microsoft 365, Teams; Adobe, DocuSign, Clio | Not asked | DIY ("every lawyer for themselves") | Not recorded |
| O-03 | Commercial real-estate developer | 2 owners, 0 staff; contractors and hourly back office | Not asked; cloud storage + on-prem server + VoIP | Not asked | Ad-hoc calls; used a $600–700/month IT firm before downsizing | Not recorded |
| O-04 | PE/VC firm | 9 | **Google Workspace**, Slack, Zoom | **Gusto**, QuickBooks | MSP, per user per month + onboarding/offboarding fees | San Francisco, CA (**all-party**) |
| O-05 | Change-management consultancy | 3 W2 + **30–50 1099 contractors** | Microsoft, SharePoint | **Gusto** (W2), **bill.com** (1099s) | Unclear ("winging it") | Houston, TX (one-party) |
| O-06 | Tax CPA firm | 10 | Not asked; on-prem storage | Not asked | Local independent IT person, $2,000/month | Newport Beach, CA (**all-party**) |

**Signals relevant to this note (indirect only):**
- **AI and data caution is the strongest theme.** Four of five raise it unprompted:
  - O-02: "very concerned with security and data"; wants closed-loop, secure AI in SharePoint.
  - O-04: wants guidance on AI security and AI oversight.
  - O-05: wants to police AI use and keep it secure; many staff work on client-only systems.
  - O-06: "very cautious given IRS regulations"; would rather their IT person used the AI.

  This suggests a raw transcript ask will be hard, especially in regulated firms.
- **Regulators come up unprompted:** SEC and FINRA (O-06), IRS (O-06), compliance and regulatory tools as the one reason to switch provider (O-04). Legal privilege is implied for O-02. Client calls in these firms may be off-limits whatever the owner wants.
- **Two of the five firms are in California**, an all-party consent state. This supports the v1 takeaway that internal meetings are the realistic first ask.
- **Where meetings happen:** O-02 dials into Teams from the conference room and says clients do the same. O-04 uses Zoom. **Nobody was asked whether they record.**
- **A human in the loop matters:**
  - O-05: open to AI advice but "comforted knowing they could call someone".
  - O-06: wants the same named person, ideally on site.
  - O-04: relationship "doesn't matter", one visit a year.

  "I approve each use" and "a named human reviews" are likely stronger comfort factors than a retention period.

## Gaps in the interview data
### Questionnaire topics vs interview coverage
| Questionnaire topic | Covered in interviews? | Gap |
|---|---|---|
| Q1 Firm size | 5/5, but headcount is ambiguous | Headcount doesn't capture contractors (O-03, O-05). Need W2 and 1099 counts separately. |
| Q2 Industry | 5/5 | Four of five are professional services or regulated. See the sample gaps below. |
| Q3 Email and calendar | 3/5 (O-02, O-04, O-05) | O-03 and O-06 unknown. |
| Q4 Who handles IT | 5/5 | Covered well. The answer options need updating (see Q4 below). |
| Q5 Payroll | 2/5 (O-04, O-05: both Gusto) | Not asked of O-02, O-03, O-06. No ADP seen. |
| Q6 Where hiring and buying decisions are discussed | **0/5** | **Not asked.** This is the core input for Slice 2. |
| Q7 Recording or transcription today | **0/5** | **Not asked.** Tools in use (Teams, Zoom) are known for only two firms. |
| Q8 Which meetings could an assistant hear | **0/5** | **Not asked.** |
| Q9 Data an assistant could see | **0/5 directly** | Only general AI and data caution. No item-level answers (seats, sign-ins, payroll, calendar, email). |
| Q10 What makes sharing comfortable | **0/5 directly** | Indirect: a human to call, closed loop, regulator rules. Never tested. |
| Q11 Where to be warned proactively | Partial, 4/5 | Security and phishing (O-04, O-06), compliance (O-04, O-06), AI governance (O-02, O-04, O-05). O-03 wants proactive management in general. Licence cost is only hinted at (O-05: licences are most of the spend; business vs personal licence confusion). |
| *Not in v1:* hiring frequency and how IT finds out | **0/5** | **Not asked.** Only O-04 mentions onboarding and offboarding (a paid MSP service). There is no data on hires per year or on how many days IT hears before day one. |
| *Not in v1:* contractor onboarding | 1/5 (O-05, by implication) | How do 1099s get accounts and devices, and on whose tenant? |
| *Not in v1:* willingness to pay | Partial (current spend: O-03, O-04, O-06) | Nobody was asked what they would pay for MyCTO. Wave 2 W2-03 is meant to cover this. |

### Sample gaps
- **O-01 (growth entrepreneur, no IT provider) has not been interviewed.** That is the primary target persona. Everyone interviewed already has a provider, is DIY by choice, or has no staff.
- **Skewed to regulated professional services:** legal, PE/VC, consulting and CPA make up four of five. There are no trades, retail, healthcare or hospitality firms. Their consent posture is likely very different.
- **No firm with 11–19 people**, the top of the band. Sizes are 0, 3 (+ contractors), 5, 9 and 10.
- **Google is under-sampled:** one firm (O-04). That is not enough to test [[005-google-workspace-gap]].
- **Warm introductions only** (family, friend, TD SYNNEX relationship). Expect friendlier answers than a cold sample would give.
- **Resellers (R-01–R-03), V-02–V-04 and the partner forum are not started**, so we have no channel view on whether partners already capture meeting data.

### Data quality
- The tracker understates progress. The Coverage sheet shows 0 completed. The Roster marks O-02, O-03 and O-06 as "Not started" although notes exist, and V-01 is "Not started" in the Roster but "Completed pt 1" in the Target List.
- Interview dates appear only for O-04 (30 Sep), O-05 (2 Oct), O-06 (6 Oct) and V-01 (29 Sep). Wave 2 was planned for the week of 21 Sep and has not started.
- The notes are summaries with few verbatim quotes. If wave 2 asks about recording, it should capture exact wording.

## What changes in other research notes
| Note | Change suggested by the interviews |
|---|---|
| [[001-sacrifice-teams-contingency-mvp]] | Teams appears in only one of five firms (O-02), and only for dial-in. O-04 is Zoom + Slack + Google. This supports the transcript-free contingency path. **New risk to the payroll trigger:** in O-05 most of the workforce is 1099 contractors paid through bill.com, so a Gusto `employee.created` event would miss them. Keep "owner tells MyCTO" as the floor. |
| [[004-hris-payroll-integrations-adp-gusto]] | Early evidence for **Gusto first**: 2 of 2 known payrolls are Gusto, none is ADP. Add **contractor payment tools (bill.com) and Gusto's contractor records** to the research questions. Add Clio (legal) and QuickBooks as adjacent systems. |
| [[003-electric-ai]] | The real competitor at this size is the **local independent or MSP**: $2,000/month for 10 people (O-06), $600–700/month before (O-03), per-user fees + onboarding fees (O-04). O-04 pays the MSP separately for onboarding and offboarding, which is the service Electric automates. The reason given for switching is **compliance and regulatory tooling**, not price. |
| [[005-google-workspace-gap]] | One concrete case: O-04 is a 9-person Google firm with Gusto and an MSP, squarely in the target band. Too small a sample to size the gap, but it confirms the gap is real. |
| [[000-mycto-research-plan]] | Update "Resources not yet mined": the interview workbook is now mined. **New theme not in any workstream:** AI governance (secure, closed-loop AI, policing staff AI use) is the most common unprompted need. It may be a stronger proactive hook than hiring, so consider adding it to [[002-onboarding-proactive-preferences]] or making it a new workstream. |
| [[002-conversation-maturity-and-capture]] | Recording behaviour is unknown for all five firms. The hypothesis is still untested. |

## What exists already (desk research, 2026-12-04)
- No survey was found that asks **small-business owners** about sharing their own recordings. That is the gap this questionnaire fills. **The wave 1 interviews did not fill it either.**
- Workers in general: about 1 in 3 US workers have had an AI notetaker in a meeting, and only about a third say they were asked first ([Stacker / KEYT, Jul 2026](https://keyt.com/stacker-business-economy/2026/07/16/ai-notetakers-have-sat-in-on-1-in-3-us-workers-meetings-but-only-a-third-say-they-were-asked-first/)).
- Fellow.ai, 2025, professionals ([source](https://fellow.ai/blog/ai-notetaker-statistics/)):
  - 50% of non-users cite privacy and security as the main reason.
  - 84% of users change what they say when a notetaker is present.
- Legal: federal and state wiretap laws require consent, and some states require consent from **all** parties ([Littler](https://www.littler.com/news-analysis/asap/ai-transcription-and-note-taking-technologies-seven-points-employers-consider)).
- **Takeaway:** even willing owners face all-party consent when clients are on the call. Internal meetings are an easier first ask than client calls. The interviews reinforce this: two of five firms are in California and four of five are regulated.

## Draft questionnaire v2 (about 6 minutes, for owners of 1–19 person firms)
Changes from v1 are marked *(changed)* or *(new)*.

**About you**
1. How many people work in your business? (1 / 2–5 / 6–10 / 11–19) *(changed)* Also: roughly how many contractors (1099) work with you at a time? (0 / 1–5 / 6–20 / 20+)
2. Industry? (match the verticals in [[007-smb-communication-platforms]]) *(changed)* Is your firm regulated by a body with record-keeping rules (e.g. SEC/FINRA, IRS, state bar, HIPAA)? (yes / no / not sure)
3. Email and calendar: Google, Microsoft, other, don't know
4. Who handles IT today? *(changed)* (me / each person handles their own / a staff member part-time / friend or family / an independent local IT person / an IT company on a monthly contract / an IT company called when needed / a parent company or broker provides it / nobody)
5. Payroll: Gusto, ADP, QuickBooks, Paychex, Justworks, other, none. *(changed)* How do you pay contractors? (same payroll / bill.com / other AP tool / bank transfer / not applicable)

**People changes** *(new section)*

6. *(new)* In the last 12 months, how many people joined or left, including contractors? (0 / 1–2 / 3–5 / 6+)
7. *(new)* When someone joins, how does whoever handles IT find out, and how many days before their first day? (I tell them directly / payroll or HR system / they find out on day one / nobody sets it up)

**Conversations**

8. When you decide to hire, buy equipment or change software, where does that conversation happen? (in-person / phone / video call / text / email / chat app)
9. Do you record or transcribe any of your meetings today? With what tool? *(changed)* Add: (Teams / Zoom / Google Meet / an AI notetaker / we don't / our clients or regulator don't allow it)
10. Which of these meetings, if any, would you let a trusted IT assistant listen to or read notes from? *(changed)* (internal team only / with contractors / with my accountant or advisers / with clients / none)

**Data**

11. Which would you let an IT assistant see to give advice? (licence and seat counts / who signs in and when / devices / new hires from payroll / calendar / email content / meeting notes)
12. What would make you comfortable sharing? *(changed)* (data deleted after X days / never used to train AI / data stays inside my own Microsoft or Google account / I approve each use / a named person reviews before anything is acted on / it meets my industry's rules / clear price saving shown)

**AI at work** *(new section, the strongest theme in the interviews)*

13. *(new)* Which AI tools do people in your business use today, and are they company or personal accounts? (ChatGPT / Copilot / Gemini / Claude / industry tool, e.g. Harvey, Juno / none / don't know)
14. *(new)* How concerned are you about staff putting client or company data into AI tools? (1–5)

**Proactive help** (feeds [[002-onboarding-proactive-preferences]])

15. Where would you want an assistant to warn you before you ask? *(changed)* (security and phishing / AI use and data policy / compliance rules for my industry / cost and unused software / business vs personal licences / new hires and leavers / backups / renewals)

## Next actions
- [ ] **Add Q6–Q10 and Q12 to the wave 2 interview guide** (W2-01 to W2-03, 4 owners, not yet started) so we get qualitative answers before any survey goes out. Capture exact wording on recording.
- [ ] Re-contact the 5 wave 1 owners with a 5-minute follow-up covering Q5–Q12. Ask Dara (O-04, O-06) and Jon (O-05) whether that is acceptable.
- [ ] Ask Dara: is a wider questionnaire feasible, which channel (existing customers, partner list), and how many responses?
- [ ] Recruit **O-01 (no IT provider)** and at least one non-regulated vertical and one 11–19 firm before treating any answer as representative.
- [ ] Have Legal/Privacy review Q10–Q14 wording before it goes out, including how to phrase questions for all-party consent states (CA).
- [ ] Decide the sample: one launch vertical or all.
- [ ] Ask the tracker owner to update the Coverage and Roster sheets (completed counts and statuses are stale).
