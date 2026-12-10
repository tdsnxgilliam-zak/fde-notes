---
tags:
  - fde
  - mycto
  - research
  - decisions
created: 2026-12-10
status: awaiting decisions
owner: Zak
---
# MyCTO research synthesis and decisions

Plan: [[000-mycto-research-plan]]. Synthesises five deep-research passes run on 2026-12-10, one per note:
[[001-sacrifice-teams-contingency-mvp]] · [[002-eu-questionnaire-meeting-data]] · [[003-electric-ai]] · [[004-hris-payroll-integrations-adp-gusto]] · [[005-google-workspace-gap]].

**How to use this note.** Section 4 lists every decision with options, a recommendation and what would change it. Each one ends with a **Your call** line: fill it in. Section 3 ranks the open questions that research could not close. Section 5 lists the corrections each note needs, so they can be applied once decisions are made.

Confidence tags: **H** primary or vendor source confirmed · **M** single source or vendor claim · **L** inference or estimate.

---

## 1. Bottom line
> **Yes, MyCTO can reach time-to-value without Teams and without transcripts.** The trigger becomes "the owner tells MyCTO", with a Gusto payroll event as the first automated trigger. But the research moves the *value claim*, not just the trigger: detecting idle seats and creating accounts on hire are already free elsewhere. What only TD SYNNEX can do is **buy, resize, time and finance** the licences and devices.

1. **The contingency MVP is the 011 pilot.** The scoped pilot (800–1,320 h) in [[011-mycto-cis-build-validation-and-ownership]] already excludes Teams, per-user activity, Intune, Google/HRIS and live capture. "Sacrificing" them saves nothing beyond the pilot. Present one number to the owners, not two.
2. **Sam's saving only happens at renewal.** Under Microsoft NCE, seats can be cut only within 7 days of being added, or at renewal. Sam becomes a **renewal guard**: know the dates, set the renewal quantity in time, fix term mismatches. Idle-account detection is not unique: MSPs get it free in Microsoft 365 Lighthouse, and Electric sells it for $10 per user.
3. **Unassigned seats only cover what TD SYNNEX sells.** Stellr sees only TD SYNNEX-sold subscriptions, and there is no tool to move web-direct customers to CSP. *Where owners buy M365 today* is a new blocking question (S-17).
4. **Transcripts should leave the critical path.** There is no SMB evidence that owners will share meetings. Vendor liability is live: in the Otter.ai case, the wiretap claims survived a motion to dismiss in Aug 2026. Teams transcripts via Graph need a tenant admin policy. Keep them as a later, optional opt-in.
5. **Gusto is a workable first payroll trigger. ADP is a months-long partnership.** Gusto has full hire, termination and contractor events, a 30-day pollable Events API that fits CIS today, and approval in weeks. **Gusto itself already creates M365 and Google accounts for new hires**, so MyCTO's job is the licence, the device and the bundle, not the account.
6. **Google is more reachable than the notes say.** TD SYNNEX already resells Workspace through Stellr, and Stellr documents Google user and licence endpoints (Digital Bridge doesn't wrap them yet). Google's idle signal names users with no premium licence, so it is *easier* than Microsoft's. The "51% Google" figure is weaker than presented: it is a global domain count that is roughly even with Microsoft.
7. **Electric is a turnaround, not a juggernaut.** It cut more than 60% of staff and sold the division with nearly all its revenue (Aug 2026). It buys devices through CDW, and TD SYNNEX supplies CDW. Learn from it, and explore supplying it. Don't build a strategy around beating it.

---

## 2. What the research found, by workstream

### A · Contingency MVP ([[001-sacrifice-teams-contingency-mvp]])
- **The contingency MVP ≈ the 011 pilot on the Microsoft side.** The only differences are non-Microsoft cuts (hardware quote execution, card processing, personal memory, dispatch). S-3 is mostly answered. **H**
- **NCE seat cuts (S-10, answered):**
  - A decrease is allowed only within 7 days (168 h) of licences being added, whether at purchase, renewal or a mid-term add. After that, not until the renewal window. ([MS Learn, updated 2026-11-25](https://learn.microsoft.com/en-us/partner-center/customers/new-commerce-cancellation-policy)) **H**
  - Monthly-term subscriptions can be cut monthly, but cost about 20% more than annual. Annual billed monthly carries a 5% premium, with a further rise reported from 2026-10-01. Check against the TD SYNNEX price file. **M**
  - Removing a licence assignment does not stop the charge.
- **Minimum GDAP roles (S-7, answered on paper):**
  - Directory Readers, License Administrator and User Administrator cover reading licences, assigning them and creating users.
  - No Global Admin is needed. ([least-privilege table](https://learn.microsoft.com/en-us/partner-center/customers/gdap-least-privileged-roles-by-task)) **H**
- **GDAP acceptance (S-5):**
  - **Tenants that TD SYNNEX creates in Partner Center get Default GDAP and the reseller relationship with no customer approval.**
  - Existing tenants need *two* acceptances: the reseller relationship (plus the Microsoft Customer Agreement) and GDAP.
  - A GDAP relationship that includes Global Admin can't auto-extend. Pending requests expire after 90 days.
  - No public drop-off data exists. **H** on mechanics, **L** on drop-off.
- **M5 (naming idle users):**
  - The "Graph sign-in route" in [[004-mycto-data-requirements]] and [[006-mycto-platform-data-decisions]] needs Entra ID P1. Business Basic and Standard don't include it, so **it fails for most micro tenants**.
  - The workable route is the usage report. It needs the Reports Reader role, and a tenant admin must turn off name concealment, which has been on by default since 2021. That is a consent step the notes don't list. **H**
- **M6 (aggregate activity):**
  - The Partner Center `analytics/commercial/usage/license` endpoint returns active vs qualified licences per customer using *partner* credentials.
  - **It needs no GDAP role**, but it is monthly, has no names, and only covers TD SYNNEX-sold subscriptions. It is not part of `CLOUD-28062`. **H**
- **What owners and MSPs already get free (S-16):**
  - Owners see available vs assigned licences in the admin centre.
  - MSPs get Lighthouse "Inactive users" (no sign-in for more than 6 months, bulk block).
  - What owners can't do: cut CSP seats themselves, or know the 7-day and renewal timing. **M**
- **Size of the waste (S-8):** there is no public SMB figure. The most cited number is CoreView 2020: 56% inactive or underused, 14% saving, from an enterprise sample. One spare Business Standard seat is roughly $150 a year. **L**
- **Moving customers:** there is no transfer tool from web direct or GoDaddy to CSP. Owners who bought elsewhere must buy new subscriptions and let the old ones lapse at renewal. **M**

### B · Questionnaire: meetings and data ([[002-eu-questionnaire-meeting-data]])
- **There is still no survey of 1–19-person owners on sharing their own meetings.**
  - Owner AI trust is falling: Bluevine (942 owners, Apr 2026) found data privacy is the top barrier at 33%, up from 23%.
  - Stated privacy views predict behaviour poorly, so a behavioural test is needed. **M**
- **Note-taking is now bundled in suites small firms already buy:** Copilot Business ($21 per user, Dec 2025), Gemini "Take notes for me", Zoom AI Companion. The real question is "is it switched on, and who switched it on?"
- **Legal landscape:**
  - **All-party consent states:** CA, FL, IL, MD, MA, MT, NH, PA, WA (strict); CT and OR (hybrid).
  - ***In re Otter.ai* (N.D. Cal., 13 Aug 2026):**
    - ECPA, CIPA §631/§632 and BIPA claims survived.
    - A vendor that uses data for *its own purposes*, such as training, can be a third-party eavesdropper.
    - The court did not decide whether host consent covers all-party states.
    - Fireflies (BIPA voiceprints) and Granola suits are pending.
    - Plaintiffs are targeting **vendors**. **H**
  - **Regulated firms:**
    - Law: NYC Bar Op. 2025-6 says get client consent before AI recording. Client calls are effectively out.
    - Advisers: Rule 204-2 means recording *creates* a retention obligation.
    - CPAs: IRC §7216 plus the FTC Safeguards Rule (a written security plan and vendor oversight).
    - Healthcare: HIPAA requires a BAA, which notetaker vendors offer on Enterprise plans only. **H/M**
- **Teams transcripts via Graph** need a tenant admin to create an application access policy. Users reported breakage after a tenant change on 31 Jul 2026. That conflicts with "no admin in the room". **M**
- **Survey method benchmarks:**
  - Response: opted-in B2B lists about 49%, cold email 3–5%.
  - Length: drop-off rises past 7–8 minutes.
  - Precision: n=100 gives about ±10 points.
  - Interviews: about 12 per homogeneous group reach saturation.
- **The v2 questionnaire runs 8–10 minutes, not 6.** It lacks the two most decision-critical items: **meeting frequency** and **last-hire lead time**.

### C · Payroll / HRIS ([[004-hris-payroll-integrations-adp-gusto]])
- **Market share at 1–19 staff:** no clean data exists. The best proxy is Finch's SMB data: QuickBooks about 20%, ADP RUN 12–14%, Paychex about 9%, Gusto about 8% (2026 estimate), then a long tail. Gusto skews toward startups and professional services, which fits wave 1 (2 of 2 known payrolls). **L–M**
- **Gusto (current API version `v2026-12-01`):**
  - 15 employee events: created, onboarded, terminated, termination_effective, rehired, …
  - 14 contractor events.
  - Webhooks carry IDs only and retry 16 times over 3 days.
  - Only one app per organization can hold a webhook subscription.
  - **`GET /v1/events` returns the last 30 days without any webhook**, so polling works. **H**
  - **Scopes are assigned by Gusto at review.** `employees:read` still returns DOB, phone and personal email. Pay data sits behind the separate `compensations:read` scope. **H**
  - **Partner path:**
    - Steps: pre-approval → security review (SOC 2 Type 2 or ISO 27001 plus a pen test, or a long questionnaire) → QA/demo → production keys.
    - About 2–6 weeks. No published fee.
    - Customers can't self-connect by API, so MyCTO must be a partner app.
    - Gusto requires a 2-field employee match plus a review step in the UX. **H/M**
  - **Gusto already provisions and removes M365 and Google Workspace accounts** for its customers. **M–H**
- **ADP RUN:** the note is wrong that RUN lacks events.
  - It supports `worker.hire`, `worker.terminate` and `worker.rehire`.
  - But hire fires **only through the New Hire Wizard**, and notifications are **pulled from a queue**: poll every 5 minutes or more, messages expire after 5 days.
  - Access is via ADP Marketplace: application, "strategic fit" test, security and legal review. Likely 3–6+ months. **M** on events, **L** on timeline.
- **QuickBooks Payroll:** the API is restricted to approved developers, there is no sandbox, and the higher partner tiers cost $300–4,500 a month. **M**
- **Unified APIs** (Finch, Merge, Apideck):
  - **They do not remove Gusto's security review.**
  - Data freshness is about 24 h; Apideck's Gusto events are polled ("virtual").
  - ADP RUN and QuickBooks go through credentials or an admin user, not an official API.
  - Finch is about $65 per connection per month. **H/M**
- **CIS fit:**
  - The Connector Bridge pattern plus Dev Studio cron covers **polling**.
  - **No inbound webhook receiver exists for third-party SaaS.** Polling fits today; webhooks need a new inbound edge. **M**
- **Timing:** there is **no data** on how many days before day one a hire appears in payroll. Federal reporting allows up to 20 days *after* hire, so some firms may enter hires late. Measure this in the pilot. **L**
- **Contractors:**
  - Gusto contractor events cover W2 firms that pay 1099s in Gusto.
  - bill.com `vendor.created` covers every supplier, so it would need a 1099 filter.
  - Deel has `contract.created`.

### D · Electric AI ([[003-electric-ai]])
- **"Electric 2.0" relaunched on 2026-08-25.**
  - It cut more than 60% of staff and sold the managed-services division that held "nearly all of our revenue".
  - Reach is flat: 1,000+ companies and 55k users, against 47k users in 2022.
  - Reviews are mixed (Capterra 3.6). **H**
- **Price:**
  - Free: hardware store, assets, HR visibility.
  - $10 per user per month: SaaS provisioning, licence utilisation, shadow IT.
  - $25 per user per month: MDM via JumpCloud, automation, patching.
  - **A 10-person firm pays $0–250 a month, against $600–2,000 a month for the MSPs we interviewed.** **H**
- **HR integrations:**
  - Native: ADP RUN and Workforce Now, Paychex, TriNet, Justworks, isolved, Paycor, UKG.
  - **Gusto runs through Merge**, polling every 1–2 h. Electric is not a Gusto partner.
  - ADP ("ADP IT Management" Starter) and TriNet bundle it **free**. **H**
- **The trigger is not autonomous.** An HR event creates a task, and an admin submits the form. If no licence is free, the step fails and becomes a manual task. **M/H**
- **Devices:**
  - Electric is an Apple Authorized Reseller with its own hardware store. It names **CDW** as its procurement partner.
  - CDW's 10-K says Ingram and TD SYNNEX are more than 25% of its purchases. So TD SYNNEX is plausibly upstream of Electric already. **H** on CDW, **L** on the link to Electric.
- **Google and M365:** both are supported. Google automation has been in place since Nov 2024.
- **What no competitor can claim**, across Electric, Rippling, Gusto, JumpCloud, Lighthouse, Pax8 and local MSPs:
  - **Execute the licence change** (CSP via Stellr). Electric only reports.
  - **Source of supply** for the laptop + licence + setup as one order.
  - **Financing** through TD SYNNEX Capital.
  - **A human hand-off** through the reseller and MSP network.

### G · Google Workspace ([[005-google-workspace-gap]])
- **TD SYNNEX resells Google Workspace through StreamOne Stellr and Ion.** It won Google Cloud's 2026 distribution award.
  - **Stellr's Partner API documents Google user and licence management**: list, create and suspend users, and "Google transferable products". See [[opus-platform]] OPUS-P-49 and [[002-synthesis-platform]] PLAT-18.
  - **None of the 53 Digital Bridge tools wraps Google.** **H** on resale, **M** on endpoints.
- **Reseller mechanics:**
  - A Workspace customer can have **only one reseller**. Self-serve customers must transfer using a token, and the access comes with the billing.
  - That is unlike Microsoft GDAP, where read access doesn't require the partner to be the seller.
  - Annual plans: seat cuts only at renewal. Flexible plans (the default for online sign-ups) bill per account each month. **H**
- **Read-only without resale:**
  - An admin consents through OAuth to the Directory, License Manager and Reports APIs. Domain-wide delegation isn't needed.
  - These are *sensitive* scopes, not restricted: about 2 weeks of verification, and unverified apps are capped at 100 users.
  - **Gmail, Drive or Calendar content scopes would add a CASA security assessment** (annual, about $0.5–4.5k, weeks). The tier-1 wording in [[007-smb-communication-platforms]] would trigger it. **M**
- **The idle signal is easier than Microsoft's:**
  - Per-user `last_login_time` **names users**, with no premium licence needed. **H**
  - But on Flexible plans "unassigned seats" mostly don't exist. The saving is deleting idle or departed accounts, or downgrading the edition.
- **The 51% figure:**
  - It is Google's share of Google-plus-Microsoft MX-detected domains, **across all countries**.
  - It misses GoDaddy-hosted M365 (1.37M domains).
  - Re-derived, it is about 52/48.
  - Better wording: *"roughly even at 1–10 employees; Microsoft ahead from 11 up."* **M**
- **The red-team note's "Google GDAP" doesn't exist.** The equivalents are reseller delegated admin or OAuth admin consent.

---

## 3. Priority questions (across all workstreams)
Ranked by how much each changes the MVP. **Research** = what research could answer. **Owner** = who must answer the rest.

| # | ID | Question | Blocking | Research | Owner |
|---|---|---|---|---|---|
| 1 | S-4 / P-21 | Which account does MyCTO transact under? Same question for Google: can TD SYNNEX sell Workspace direct, or only through indirect resellers (G-3)? | **Yes** | No | Venture team, Stellr owners, Google alliance team |
| 2 | Q1 (003) | Does selling direct to 1–19-person firms conflict with TD SYNNEX's own MSP and reseller customers, who are the real competitor? | **Yes** | No | Jonathan, Dara, channel leadership |
| 3 | S-17 *(new)* | Where do target owners buy M365 today: TD SYNNEX, another CSP, GoDaddy or web direct? | **Yes** | Partly: no transfer tool, moves happen at renewal | Questionnaire + Stellr data |
| 4 | S-8 | Median unassigned seats and term mismatches per micro tenant, in $ | **Yes** | Partly: no SMB public data | Stellr / CloudSolv data pull |
| 5 | S-16 / Q2 | The one claim the admin centre, Lighthouse and Electric can't make | **Yes** | **Mostly**: buy, resize, time, finance (see D-3) | Jonathan, Dara |
| 6 | S-18 *(new)* | Does Stellr support renewal-quantity instructions and term changes, not just `changeSeats`? | **Yes** for Sam | No | Stellr team, UAT |
| 7 | S-2 / G-1 | Is tier 1 Microsoft-only or Microsoft + Google? | **Yes** | Partly: 51% weakened | Jonathan, Dara |
| 8 | S-11 / H-5 | Is a reactive Maria acceptable for the MVP, and is payroll in the MVP or phase 2? | **Yes** | No | Jonathan, Dara |
| 9 | PQ1 / PQ2 | Do 1–19-person firms hold recurring online meetings? For the last hire: where was it decided, and how many days before day one did IT and payroll know? | **Yes** for Slice 2 design | No | Wave 2 interviews |
| 10 | H-2 | Can CIS expose an inbound webhook endpoint, or must Connector Bridge poll? | **Yes** for design | Partly: polling fits | Anthony / TRDC |
| 11 | H-3 | Can TD SYNNEX hand Gusto a SOC 2 Type 2 or ISO 27001 report and a pen test covering MyCTO? | **Yes** for Gusto | Partly: requirements known | TD SYNNEX Security / GRC |
| 12 | H-4 / PQ4 / PQ5 | May MyCTO hold employee PII (CCPA)? Is MyCTO an "extension of the user" or a third party under CIPA/ECPA? Which verticals are excluded from capture? | **Yes** if transcripts or payroll | Partly | Legal / Privacy |
| 13 | S-5 | Will owners complete reseller + GDAP acceptance, or can pilots use new TD SYNNEX-created tenants? | **Yes** | Partly: mechanics known | Two pilot owners |
| 14 | G-2 | Which Stellr Google endpoints are live in the US, and can Digital Bridge wrap them? | Yes, for the Google resale route | Partly | Stellr / Digital Bridge owners |
| 15 | S-9 | Can MicrosoftApiProxy reach the Partner Center license-usage endpoint under the house account? | No | Partly: API confirmed | Stellr / CloudSolv, UAT |
| 16 | Q3 | Is TD SYNNEX already supplying Electric (via CDW or directly)? | No | Partly | TD SYNNEX vendor sales |
| 17 | Q5 | Can TD SYNNEX Capital finance micro-SMB end customers at 1–19-seat order sizes? | No, but it decides the wedge | No | TD SYNNEX Financial Services |
| 18 | H-7 | Days between the payroll record and day one | No | **No data** | Pilot measurement |
| 19 | S-20 *(new)* | Include Reports Reader in the GDAP template now? Adding it later likely means a fresh approval (unconfirmed) | No | Partly | Stellr, Security |
| 20 | Q10 | Willingness to pay: $10–25 per user, or a share of MSP spend? | Yes, for the business case | No | Questionnaire |

**Now answered:** S-10 (NCE rules), S-7 (minimum roles, on paper), "Does Electric support Gusto?" (yes, via Merge), "Does Electric resell hardware?" (yes), "Does TD SYNNEX resell Google?" (yes, via Stellr), "Does ADP RUN have hire events?" (yes, Wizard-only).

---

## 4. Decisions
Decide first: **D-1, D-2, D-3, D-9 and D-17.** The rest follow from them or can wait a week.

### Frame and scope

**D-1. What is the contingency MVP?**
- Options: (a) Rule "not in CIS today". (b) Rule "not proven in UAT". (c) **Declare it to be the 011 pilot** (800–1,320 h), with Microsoft scope M1–M4, plus `subscribedSkus` and M6 as optional extras.
- **Recommendation: (c).** 011 already sizes and excludes the same items, so the owners get one number. It also settles S-1 and S-3. Drop the "7%" framing: it mixes the original and reconciled baselines (about 5.7% against the original), and the pilot already excludes these hours.
- Would change it: Jonathan wants a middle tier that keeps hardware quotes or card payments.
- **Your call:**

**D-2. Is tier 1 Microsoft-only, or Microsoft + Google?**
- Options: (a) Microsoft-only, Google explicitly out. (b) **Microsoft MVP, with Google read-only "Sam lite" as a committed first follow-on.** (c) Both suites at parity.
- **Recommendation: (b).** The MVP is already blocked on P-21, GDAP and Stellr reliability. A second identity stack plus Google verification doubles the onboarding risk. The 51% figure is weaker than presented, and Microsoft leads above 10 staff and in the regulated verticals. The Google idle signal is cheap and names users, so the follow-on is quick. Effort: about 120–200 h plus 2–4 weeks for verification.
- Would change it: the launch vertical is agencies or software, or the questionnaire shows more than 50% Google among targets.
- **Your call:**

**D-3. What is MyCTO's wedge?**
- Options: (a) Maria: HR-triggered onboarding. (b) Sam: licence savings that MyCTO executes. (c) **The "new-hire kit"**: laptop + licence + setup as one priced, financeable order, with the hire as the sales moment. (d) AI governance and compliance, the strongest unprompted theme in wave 1.
- **Recommendation: (b) + (c), pitched as "the IT assistant that can actually buy, resize and finance".** Test (d) as the proactive hook in wave 2. Account creation on hire is commoditised: Gusto does it, and Electric gives it away through ADP and TriNet. Idle detection is free in Lighthouse. Only (b) and (c) rest on TD SYNNEX assets: CSP seats, distribution and Capital.
- Would change it: owners say they won't buy hardware or licences through an assistant (fall back to d), or Capital can't finance at micro scale (weakens c).
- **Your call:**

**D-4. Channel**
- Options: (a) **Direct, through Stellr / Digital Bridge.** (b) Payroll marketplaces: Gusto first, ADP later. (c) MyCTO as a tool for TD SYNNEX's MSP partners.
- **Recommendation: (a) for the MVP, (b) Gusto next, (c) kept as the human escalation route.** Don't fight Electric inside ADP or TriNet, where it is bundled free.
- Would change it: question 2 (channel conflict) comes back "direct conflicts with partners". Then (c) becomes primary, which changes the whole product.
- **Your call:**

### Sam (Slice 1)

**D-5. Sam's value claim**
- Options: (a) Unassigned seats only. (b) **A "renewal guard"**: anniversary calendar, seats to drop at renewal (unassigned + leavers), monthly vs annual fit, and TD SYNNEX setting the renewal quantity in time. (c) Wait for M5.
- **Recommendation: (b).** NCE means renewal is where the money is. Owners can see unassigned counts, but can't act on CSP seats themselves and don't know the timing.
- Would change it: the S-8 data pull shows almost no spare seats and no term mismatches. Then move Slice 1's hook (see D-3 d).
- **Your call:**

**D-6. M6, aggregate activity ("8 of 20 seats unused last month")**
- Options: (a) Drop. (b) **Keep as a read-only stretch item** for TD SYNNEX-sold tenants. (c) Hold until `CLOUD-28062`.
- **Recommendation: (b).** It needs no customer consent beyond the reseller relationship, and it gives a concrete number for an owner conversation.
- Would change it: MicrosoftApiProxy can't reach the endpoint, or the data lags by more than a month.
- **Your call:**

**D-7. GDAP role template**
- Options: (a) **Minimum**: Directory Readers, License Admin, User Admin. (b) Minimum + Reports Reader now. (c) Microsoft's Default GDAP set.
- **Recommendation: (a), adding Reports Reader only if the consent wording explains it. Never Global Admin.** Least privilege suits AI-cautious owners. A template with Global Admin can't auto-extend.
- Would change it: UAT shows roles can be added to a live relationship without a new approval (then plain a).
- **Your call:**

**D-8. Which customers the pilot takes**
- Options: (a) Any Microsoft tenant. (b) **Only tenants where TD SYNNEX is or becomes the CSP**: new tenants it creates (no approval step), or moves timed to renewal. (c) Read any tenant; act only on TD SYNNEX-sold subscriptions.
- **Recommendation: (b) for the pilot, (c) afterwards.** It removes the acceptance and other-channel dependencies, and seat changes become executable.
- Would change it: S-17 shows most targets bought direct and won't switch.
- **Your call:**

### Maria (Slice 2)

**D-9. Transcripts: keep, drop or demote?**
- Options: (a) Keep them as Slice 2's trigger. (b) Drop them entirely. (c) **Demote to an optional later opt-in**: read suite-native recaps already in the customer's M365 or Google account, internal meetings only, no MyCTO bot, no training or own-purpose use, no voiceprints, excluded for regulated client work.
- **Recommendation: (c).** There is no SMB evidence of willingness, vendor liability is live (Otter, Fireflies, Granola), Graph needs an admin policy, the micro firms may not hold many meetings, and 4 of 5 wave 1 firms are regulated. (c) keeps the upside off the critical path, and removes the Sprint 3 transcript dependency in [[006-mycto-platform-data-decisions]].
- Would change it: wave 2 shows most 6–19-person firms already run Copilot or Gemini recaps and accept the trade-off, **and** Legal clears the "extension of the user" position.
- **Your call:**

**D-10. Maria's trigger for the MVP**
- Options: (a) The owner tells MyCTO. (b) (a) + a payroll event in the MVP. (c) **(a) + a new-user poll of the directory (existing Stellr user list), with "phase 1.5" payroll**: submit Gusto pre-approval now and prototype against the Gusto demo.
- **Recommendation: (c).** Gusto approval and security review are the long pole but cost almost no build hours (about 8–16 h now). This keeps 001's floor intact and makes "proactive Maria" demonstrable once H-2, H-3 and H-4 clear.
- Would change it: S-11 says a reactive MVP can't sell, or the pilot firms are on Gusto and Legal clears H-4 early. Then pull payroll into the MVP.
- **Your call:**

**D-11. First payroll provider**
- Options: (a) **Gusto.** (b) QuickBooks Payroll (largest share). (c) ADP RUN. (d) None for now.
- **Recommendation: (a).** It has the best public API (full events plus a pollable Events API), approval in weeks, and it matches wave 1. QuickBooks is restricted with no sandbox. ADP is a months-long Marketplace partnership with Wizard-only hire events. Effort: 60–100 h build (not the 40–80 h in 001) plus 4–8 weeks of calendar time.
- Would change it: the pilot firms or launch vertical are on QuickBooks or ADP, or Gusto stalls the review.
- **Your call:**

**D-12. Native or unified payroll API**
- Options: (a) Native Gusto only. (b) A unified API (Finch or Merge) for everything. (c) **Native Gusto now, behind an adapter that can take Finch or Merge later for the long tail.**
- ⚠️ **The researchers disagreed.** The Electric researcher recommended (b), because Electric did it in 2–3 sprints through Merge. The payroll researcher recommended (c).
- **Recommendation: (c).** A unified API doesn't avoid Gusto's security review. It adds about 24 h of latency, adds an employee-PII sub-processor that procurement must approve, and reaches ADP RUN and QuickBooks only through credentials or an admin user. Add Finch (about $65 per connection per month, about 30–50 h) once more than about 3 providers matter. Electric itself runs this hybrid: native ADP, Merge for Gusto.
- Would change it: procurement approves Finch quickly *and* the pilots use several payrolls, or CIS can't hold per-company OAuth tokens.
- **Your call:**

**D-13. Contractors (1099s)**
- Options: (a) Exclude. (b) **Gusto contractor events only, as "ask the owner" prompts.** (c) Add bill.com `vendor.created` and Deel contracts.
- **Recommendation: (b).** It is nearly free on the same connector. Contractors often need no seat (O-05), so ask the owner rather than provision. bill.com vendors include every supplier.
- Would change it: firms like O-05 become a target segment *and* give contractors tenant accounts. Then add bill.com in phase 2 (about 30–50 h).
- **Your call:**

**D-14. Leavers → Sam**
- **Recommendation:** on `employee.terminated`, open an offboarding case. On `termination_effective`, propose licence removal, gated by the owner, and bank the seat for the renewal reduction or the next hire (an avoided purchase). Pitch it as security offboarding plus renewal savings, not an instant saving, because NCE blocks mid-term cuts.
- **Your call:**

### Google

**D-15. Google route**
- Options: (a) Read-only through OAuth and the Admin SDK (120–200 h). (b) **Read + owner-authorised writes through OAuth**: create user, assign licence, suspend or delete idle accounts. No resale (+40–80 h). (c) Resale through Stellr's Google rail (160–300 h if the endpoints exist, plus months of commercial work). (d) Direct Cloud Channel API (300–500 h).
- **Recommendation: (b), with (c) investigated in parallel through G-2 and G-3. Not (d).** (b) delivers Sam and Maria for Google firms without moving their billing, which is the biggest adoption barrier. On Flexible plans, deleting an idle account *is* the saving. Keep to Admin SDK scopes: no Gmail or Drive content, so no CASA assessment.
- Would change it: Stellr confirms live US Google seat APIs and the house account can resell direct. Then (c) becomes the default.
- **Your call:**

**D-16. What Google-only firms get at launch (if D-2 = a or b)**
- Options: (a) Nothing; a waitlist. (b) **A "non-tenant" MyCTO**: owner-typed hire requests, device and Chromebook bundles, owner-entered seat counts (about 16–40 h). (c) An unverified read-only beta for 5–10 design partners, under the 100-user cap.
- **Recommendation: (b) + (c).** Slice 2's catalogue, quote and order path isn't tenant-specific. Gusto already creates their accounts. Chrome Enterprise Upgrade is a sell-through angle.
- **Your call:**

### Competition

**D-17. Electric: partner, compete or learn?**
- Options: (a) Compete head-on on HR-triggered IT. (b) Supply partnership: TD SYNNEX supplies Electric's hardware store and licences. (c) **Learn and differentiate.** (d) White-label Electric inside MyCTO.
- **Recommendation: (c), with (b) explored through TD SYNNEX vendor sales, not the MyCTO team.** HR-triggered account creation is commoditised. Electric is shrinking and depends on CDW. White-labelling a turnaround is risky.
- Would change it: Electric starts reselling M365 licences (move toward compete), or shows real scale at 1–19 seats through ADP or Paychex (move toward b or d).
- **Your call:**

### Research method and Legal

**D-18. Interviews or survey first?**
- Options: (a) Field the survey now. (b) **Interviews first**: a 10-minute module in wave 2 (W2-01 to W2-03) plus re-contacting the 5 wave 1 owners, then a 4-minute survey. (c) Interviews plus a behavioural consent-screen test in the pilot, with no survey.
- **Recommendation: (b), adding (c)'s behavioural test once a pilot exists.** The unknowns are about behaviour, the survey wording isn't ready, and stated privacy views predict behaviour poorly.
- Would change it: Dara can reach 300+ owners quickly from a credible sender. Then run the core survey in parallel.
- **Your call:**

**D-19. Sample**
- **Recommendation:** quotas of regulated vs non-regulated firms × 1–5 vs 6–19 staff, plus O-01-type firms with no IT provider and about 5 Google firms. Run at least 6 interviews per cell. If a survey runs, target n≈100 with at least 40 per vertical cell, and use both Dara's lists and a paid panel with a guaranteed $10–25 incentive. Narrow the sample once the launch vertical is picked.
- **Your call:**

**D-20. Questionnaire content**
- **Recommendation: a trimmed 8-item core (about 4 minutes) plus the additions the other workstreams asked for:**
  1. Screener: role (makes or approves IT decisions) + W-2 headcount (20+ ends the survey) + contractor count.
  2. Email suite. Include free Gmail or Outlook.com, M365 via GoDaddy, and mixed setups. **Who sold you M365, and is it monthly or annual?** (S-17) **Google: Flexible or Annual?** (G-4)
  3. Industry + a sensitive-data list (privilege, HIPAA, SEC/FINRA, IRS 7216, PCI).
  4. Internal online meetings per week, and the tool (PQ1).
  5. Last 30 days: what recorded or summarised meetings, and who turned it on.
  6. **The last hire:** where it was decided; days from decision to start; when IT learned; whether it was in payroll before day one; **payroll provider and who runs it** (owner, staff or accountant) (PQ2, H-1, H-7).
  7. A trade-off grid (yes / only if I approve each time / no): answer a 1-minute prompt; connect payroll; read existing AI summaries of internal meetings; let a service join meetings; read email; **see *named* usage** (the concealment switch).
  8. Hard stops + "what would have to be true".
  - **Optional add-ons:** who holds Global Admin or super admin; would you approve a supplier's admin request or move billing; does your payroll or PEO offer IT tools; buy laptops and licences through an assistant, and monthly financing?; price anchor $10–25 per user vs current IT spend; AI tools in use; proactive areas (top 3).
  - Apply the wording fixes in section 5 to any items kept from v2.
- **Your call:**

**D-21. Engage Legal now, and on what**
- Options: (a) Legal reviews the full questionnaire. (b) **Legal reviews the product consent design now; the survey gets a light check.** (c) Wait for the research results.
- **Recommendation: (b), starting this week.** Legal lead time exceeds the research timeline. One brief covers:
  - Whether host consent is enough in all-party states.
  - A no-training and no-own-purpose commitment.
  - No voiceprints (BIPA).
  - Employee PII from payroll (CCPA, minimum fields, not requesting `compensations:read`).
  - IRC §7216 and FTC Safeguards vendor terms for CPAs, the HIPAA BAA position, and the Rule 204-2 retention burden for advisers.
- If D-9 = (b) (drop transcripts entirely), the scope shrinks to payroll and tenant data.
- **Your call:**

---

## 5. Corrections to apply to the notes
Apply these once the decisions above are made.

**[[001-sacrifice-teams-contingency-mvp]]**
- S-10 is answered: 7 days after any add or renewal, then at renewal only. Remove "(verify)". Add **S-18** (renewal-quantity support in Stellr), **S-17** (where owners buy M365), **S-19** (keep `subscribedSkus`?) and **S-20** (Reports Reader in the template).
- "Gated reduction" is mostly a renewal-quantity instruction, not `changeSeats`.
- "Unassigned seats from Stellr" covers only TD SYNNEX-sold subscriptions unless the `subscribedSkus` route is kept.
- Replace the 7% figure. The pilot already excludes these hours; if a figure is kept, it is about 5.7% against the original baseline.
- M1: TD SYNNEX-created tenants need no approval. Existing tenants need two acceptances.
- M6 has no GDAP dependency and is not part of `CLOUD-28062`.
- The payroll trigger row: ADP RUN has Wizard-only events, pulled from a queue. Gusto can be polled. Raise the estimate to 60–100 h plus 4–8 weeks.
- S-2: "51% of 1–10 staff firms" → "roughly even on domain counts".

**[[002-eu-questionnaire-meeting-data]]**
- Downgrade the KEYT/Stacker figure (a law firm's Pollfish poll of workers, not owners) and the Fellow figures (vendor survey, no sample size) to **L**.
- Fix the reasoning: California's all-party rule covers internal meetings too. Internal meetings are easier because the owner sets the workplace policy and there is no privilege or regulator issue.
- O-06: SEC/FINRA belongs to the owner's *other* business. The CPA firm falls under IRC §7216 and the FTC Safeguards Rule.
- "Teams in only 1 of 5" → Teams use is confirmed at O-02; Microsoft at O-02 and O-05.
- Add the Otter ruling, the Fireflies and Granola suits, NYC Bar 2025-6 and 2026-2, and the bundled suite notetakers.
- Length: 8–10 minutes, not 6.
- **Wording fixes:**

  | Q | Fix |
  |---|---|
  | Q1 | Add a 0 option and a screener |
  | Q2, Q5, Q6, Q7, Q8, Q9, Q10, Q13 | Split each double-barrelled item |
  | Q10 | Replace "trusted IT assistant" (leading) with "an outside IT service" |
  | Q11 | Use a grid with "only if I approve each time" and "none" |
  | Q12 | Ask for the top 2 and add "nothing would" |
  | Q14 | Label the scale anchors |
  | Q15 | Ask for the top 3 |
  | All | Randomise option order |

**[[003-electric-ai]]**
- Gusto is confirmed, via Merge.
- Electric **does** resell hardware (Apple reseller, its own store, CDW).
- "Validates the payroll trigger" → an HR event creates a task, and an admin confirms.
- Add Paychex, Paycor, UKG and isolved. Add that ADP and TriNet bundle it free.
- Add company health: the relaunch, the layoffs, the divestiture.
- The 83%, "4x faster" and "60 seconds" claims are unverified.
- Electric pulls home address and personal phone.

**[[004-hris-payroll-integrations-adp-gusto]]**
- "`worker.hire` not RUN" is wrong: RUN has Wizard-only events, pulled from a queue.
- Pin to Gusto `v2026-12-01`: 15 employee and 14 contractor events.
- Cite Gusto's docs, not Prismatic, for the retries.
- Partner terms: Gusto assigns the scopes; the security review applies even through a unified API; the reconciliation UX is required.
- The minimum we *receive* is more than the minimum we *store*.
- Unified-API trade-offs: about 24 h latency, credential-based ADP and QuickBooks, and Gusto's approval still needed.
- Add Gusto's own M365 and Google provisioning.

**[[005-google-workspace-gap]]**
- "No route" is overstated: TD SYNNEX resells Workspace, and Stellr has Google endpoints that Digital Bridge doesn't wrap.
- Add the one-reseller-per-customer rule and the transfer token.
- The Flexible plan changes Sam's logic.
- Qualify the 51% figure.
- Owner OAuth consent works only if the owner is a Workspace admin; it is impossible for plain @gmail.com.
- Gmail and Drive scopes trigger CASA.

**Other notes**
- [[006-mycto-platform-data-decisions]] still says "5 tools falsely reported success". That conflicts with P-22.
- [[004-mycto-data-requirements]] and [[006-mycto-platform-data-decisions]] name the M5 "Graph sign-in route", which needs Entra P1.
- [[009-mycto-cis-architecture-red-team]] lists "Google GDAP", which doesn't exist.
- [[007-smb-communication-platforms]] and [[008-smb-integration-priorities]] (slide 4): qualify the 51% figure. The tier-1 "Gmail, Calendar, Drive" scopes imply CASA.

---

## 6. Asks by person (once decisions are made)
| Who | Ask | Feeds |
|---|---|---|
| **Jonathan** | D-1, D-2, D-3, D-4, S-11 in one session. Bring section 1 and the D-3 comparison | Scope, wedge, channel |
| **Dara** | Wave 2 interview module (D-18, D-20), survey reach, re-contact wave 1 | PQ1, PQ2, S-17, H-1 |
| **Stellr / CloudSolv** | S-8 data pull. S-18 renewal-quantity support. S-9 license-usage endpoint. G-2 Google endpoints | Sam, Google |
| **Venture team / Stellr** | P-21 house account (Microsoft and Google) | Everything |
| **Channel leadership** | Q1: direct vs partner conflict | D-4 |
| **Anthony / TRDC** | H-2: inbound webhooks vs polling. Per-company OAuth token storage | D-11, D-12 |
| **Security / GRC** | H-3: SOC 2 / ISO 27001 + pen test for Gusto. G-7: Google OAuth app ownership | D-11, D-15 |
| **Legal / Privacy** | The D-21 brief | D-9, D-11 |
| **TD SYNNEX vendor sales** | Q3: are we upstream of Electric? | D-17 |
| **TD SYNNEX Capital** | Q5: can it finance 1–19-seat end customers? | D-3 |
| **UAT** | S-7 role template; can roles be added without re-approval; can owners change CSP seats themselves? | D-7 |

---

## Sources
External sources are cited inline. The research reports from 2026-12-10 drew on these internal notes: [[001-mycto-cis-build-assessment]], [[009-mycto-cis-architecture-red-team]], [[010-mycto-cis-deep-red-team]], [[011-mycto-cis-build-validation-and-ownership]], [[004-mycto-data-requirements]], [[006-mycto-platform-data-decisions]], [[007-smb-communication-platforms]], [[008-smb-integration-priorities]], [[opus-platform]], [[002-synthesis-platform]], the wave 1 interview workbook ([[SMB Long-Tail Discovery - Interview Target List.xlsx]]) and [[003-mycto-venture-owner-review-2026-12-04]].
