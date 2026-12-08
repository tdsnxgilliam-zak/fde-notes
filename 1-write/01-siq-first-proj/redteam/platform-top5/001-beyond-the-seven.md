---
tags:
  - fde
  - platform
  - capabilities
updated: 2026-12-08
---
# Beyond the seven: candidate platform capabilities and evaluation gaps

The seven core capabilities are in [[000-synthesis]]. This file holds what **isn't** on that list. These candidates came from a second pass that compared the seven against our research on CIS and Palantir Foundry. That pass was looking for anything one platform provides that the other lacks, and anything the evaluation itself overlooks.

**Status:** these items haven't been through the blind three-model review that produced capabilities #1–#5. Treat them as proposals until they have.

## Summary
| # | Candidate | In one sentence | Why it matters | Type |
|---|---|---|---|---|
| B1 | **Shared business model with governed actions** | Define the business's objects once and make every change go through a declared, permissioned, logged action, whoever or whatever makes it. | It ties identity, data, approvals, audit and AI together. Without it, every new channel or agent is a new way around the controls. | New capability |
| B2 | **Data pipelines, lineage and quality** | Clean and combine incoming data, track where every derived value came from, and stop bad data before it lands. | Deletion can't be proven without knowing every copy, and bad upstream data silently corrupts recommendations. | New capability |
| B3 | **Protection that follows the data** | Labels such as "personal" or "financial" stay attached to data as it's copied, derived, exported or given to AI. | Separating *customers* isn't enough; *types* of data need protection too, especially in AI context. | New capability |
| B4 | **Customer-facing front door** | Public web and mobile hosting, sessions, sign-up, and protection against abuse and bots. | Unproven on both platforms; without it no external customer can sign in or approve. | Smaller addition |
| B5 | **Case view and operations workspace** | One timeline per case across every log, plus staff inboxes and screens built on the shared model. | Staff need a *business* view of a case, not a technical trace. | Smaller addition |
| B6 | **Builder self-service and testing before deploy** | A team can provision what it needs and test changes against realistic data before deploying, without waiting on other teams. | It decides whether a small team can move fast or waits on tickets and release windows. | Smaller addition |

There are also three assumptions we never wrote down (section C) and six gaps in *how* we're evaluating (section D). The evaluation gaps matter more than any single capability.

---

## A. New capability candidates

### B1. Shared business model with governed actions
**In plain English:** the business's real-world things (customer, subscription, licence, quote, order, approval, case) and the links between them are defined once, in one shared model. Every change to them is a named **action**, such as "Change licence count" or "Approve offer". Each action carries its own permission check, its own validation and its own log entry. A person in the portal, staff in the console, an AI agent and a scheduled job all call the *same* action, and there is no other way to write.

**Why it matters:** the seven capabilities test the pieces separately: records (P2.1), approvals (P3.3), operation contracts (P4.4) and audit (P5.1). They never ask whether those pieces are *the same thing*. If they're separate systems, each new channel, agent or job is a new path that can skip an approval or miss the log. In the platform research, this is where the two platforms differ most (section E).

**What it achieves:**
- **One way to change anything.** The same rules apply whether a person, a job or an AI agent makes the change.
- **AI agents can only do what a person could.** Their tools are the same governed actions, with no special back door.
- **One place to look.** A single log of every change, linked to the objects it touched.
- **New channels are cheap.** A new screen or a new agent reuses existing actions instead of re-implementing the checks.

| ID | Piece | What it means | How to prove it (pass/fail) |
|---|---|---|---|
| B1.1 | **Objects and links defined once** | Business objects and their relationships are defined in one shared model that every application, job and agent uses. | Add a field to "Subscription". **Pass:** the portal, the staff console, the agent's tools and a report all see it without separate changes, and nothing breaks. |
| B1.2 | **Actions are the only way to write** | Every change goes through a declared action. Direct writes to the underlying storage are blocked for applications, jobs and agents. | Try to change a licence count by writing straight to storage from a job. **Pass:** refused, and the same change through the action succeeds. |
| B1.3 | **Each action carries its own permission and validation** | An action states who may run it and what must be true first (for example, "approver only", "within limit", "consent present"). The checks run on every call. | Call "Approve offer" as an operator, then as the approver with an expired offer, then as the approver with a valid offer. **Pass:** only the last succeeds, and each refusal gives a clear reason. |
| B1.4 | **Same action, every caller** | People, staff, jobs and AI agents all call the same actions, through screens, the API or agent tools. | Run "Change licence count" from the portal, the console, an agent and a job. **Pass:** all four go through the same check and produce the same kind of log entry. |
| B1.5 | **Action log that includes failures** | Every attempt is recorded, successful or not, linked to the objects it touched, with the caller, the version of the action and the reason for any failure. | Run one successful and one refused action. **Pass:** both appear in the log, and the refused one shows the reason. |
| B1.6 | **Agent tools generated from the model** | AI agents get their tools (read queries and actions) from the shared model, with the same permissions as everyone else. | Give an agent read access to "Subscription" and the "Propose change" action only. **Pass:** it can read and propose but can't call "Approve offer" or see unrelated objects. |
| B1.7 | **Model changes are versioned and safe** | Changes to objects and actions are versioned, reviewed and can be rolled back without losing data or links. | Rename a field and roll back. **Pass:** no data or links are lost, and dependent screens and agents keep working. |

### B2. Data pipelines, lineage and data quality
**In plain English:** a layer that takes raw data from outside systems and cleans, joins and reshapes it, then tracks every step. **Lineage** answers "which sources fed this table, this object and this AI answer?". **Quality checks** catch bad data before it lands: a format change, unexpected blanks, a sudden drop in volume or a stale feed.

**Why it matters:** the seven cover the source of each value (P2.2) and the health of each connection (P4.6), but not what happens *between* datasets. Deleting data everywhere (P2.7) can't be proven unless you know every place it was copied or derived. Bad upstream data otherwise flows straight into recommendations.

**What it achieves:**
- Every derived number and every AI answer can be traced back to its sources.
- Deletion and retention can be proven, because every copy is known.
- Bad data is stopped at the door instead of discovered by a customer.

| ID | Piece | What it means | How to prove it (pass/fail) |
|---|---|---|---|
| B2.1 | **Managed transformation pipelines** | Clean, join and reshape incoming data on a schedule or incrementally, with builds that can be rerun and backfilled. | Change a join rule and rerun for the last 30 days. **Pass:** the output is rebuilt correctly and the previous version stays available. |
| B2.2 | **End-to-end lineage** | For any table, object or AI answer, show which sources and steps produced it, down to the column. | Pick one AI recommendation. **Pass:** you can trace it to the exact source records and pipeline versions used. |
| B2.3 | **Quality checks that block bad data** | Rules on schema, blanks, ranges, volume and freshness. A failing check stops the data from reaching consumers. | Send a feed with a missing required column, and one with 50% fewer rows than normal. **Pass:** both are blocked, the last good data stays live, and an alert fires. |
| B2.4 | **Lineage-driven deletion and retention** | A delete or retention rule is applied to every derived copy that lineage finds. | Delete person P from a source. **Pass:** every derived dataset and object containing P is updated, and a report lists each one. |
| B2.5 | **Pipeline health view** | One view of build status, freshness and failed checks across all pipelines. | Break one pipeline. **Pass:** it shows as failed, with its downstream consumers marked at risk. |
| B2.6 | **Safe pipeline changes** | Pipeline changes can be tried on a branch with real-shaped data before going live. | Change a pipeline on a branch. **Pass:** production output is untouched until the change is merged. |

### B3. Protection that follows the data
**In plain English:** data is labelled by type, such as "personal", "financial", "transcript" or "restricted". The labels stay attached as data is copied, derived, exported or given to an AI agent. Access is checked against the label, not only against the customer.

**Why it matters:** P1.2 separates *customers* from each other. It doesn't protect *types* of data within a customer. That matters most for transcripts and personal data going into AI context. **Caveat from the platform research:** on both platforms, row-level filters do **not** carry over into function outputs, AI tool calls, API responses or exports. Labels can propagate through derived datasets, but the AI context step still has to enforce scope in code.

**What it achieves:**
- Personal and sensitive data stays protected wherever it travels.
- AI agents only ever see data types they're cleared for.
- Exports and reports can't quietly leak restricted data.

| ID | Piece | What it means | How to prove it (pass/fail) |
|---|---|---|---|
| B3.1 | **Data classification labels** | Every dataset, field or object can carry one or more labels, set by owners. | Label "employee email" as personal. **Pass:** the label is visible on the field and recorded with who set it. |
| B3.2 | **Labels propagate to derived data** | Anything built from labelled data inherits the label automatically. | Join a personal field into a new table. **Pass:** the new table carries the personal label without manual action. |
| B3.3 | **Enforcement at every exit** | Labels are checked on API responses, exports, downloads and AI context, not just on reads. | A user without personal-data clearance exports a report and an agent requests a transcript. **Pass:** both are refused or redacted. |
| B3.4 | **Purpose and justification for sensitive access** | Access to the most sensitive labels requires a stated purpose, which is recorded. | Open a restricted record. **Pass:** a purpose is required and logged before the data is shown. |
| B3.5 | **Audit of sensitive access** | A report of who accessed which labelled data and why. | Review last week's access to personal data. **Pass:** every access is listed with user, purpose and time. |

---

## B. Smaller additions

| ID | Candidate | What it means | How to prove it (pass/fail) |
|---|---|---|---|
| B4 | **Customer-facing front door** | Public web and mobile hosting, customer sign-up and sign-in, session handling, rate limits, and bot and abuse protection, all usable by people who are *not* staff. | A member of the public signs up, signs in on mobile and approves a request; a scripted bot hammers the sign-up page. **Pass:** the person completes the flow without a staff account, and the bot is throttled and blocked. |
| B5 | **Case view and operations workspace** | One business timeline per case that joins workflow steps, data changes, agent runs, approvals and outside calls. Staff inboxes and screens are built on the shared model (B1). | Open one case that included an agent recommendation, an approval, a failed outside call and a manual fix. **Pass:** all of it appears on one timeline in order, and staff can take the next permitted action from that screen. |
| B6 | **Builder self-service and testing before deploy** | A team can create what it needs (storage, workflows, agents, connectors, test budgets) without another team's ticket. It can test changes on a branch with realistic data before deploying. Changes reach production without waiting for a shared release window. | Time a new connector and a new agent from request to running in test, then from code change to production. **Pass:** both are within the agreed lead time, with no hand-off to another team, and the agent was tested before deployment. |

---

## C. Baseline we assumed but never listed
These are usually provided centrally, so they should be stated as assumptions rather than tested:
- **Somewhere to run the team's own code:** functions, services or containers, with scaling.
- **Network access from the platform to outside systems:** including any agent or proxy needed to reach systems inside the company network.
- **Security operations:** threat detection, vulnerability management and penetration testing.

---

## D. Gaps in how we're evaluating
1. **The tests score pieces, not how they fit together.** A platform could pass every piece and still be several disconnected systems. Add one **end-to-end test**: one licence change that crosses all seven capabilities, with one customer key, one correlation ID and one case timeline.
2. **Ownership and lead time aren't scored.** Feasibility often depends on how many teams own the pieces, their release windows and missing dates, rather than on a technical yes or no. Add three columns to every piece:
   - Can the team provision it itself?
   - Which team or teams own it?
   - What is the lead time or release window?
3. **Scale.** Every test uses two customers; the long-term target is tens of thousands. Add a test for the setup work and admin effort needed per new customer.
4. **Neutrality.** If the yardstick reads like one platform's feature list, the other platform's team will discount it. Justify every item by a product need, and state openly what **neither** platform proves today (section E).
5. **The likely outcome is a hybrid.** If one platform stays the system of record and another runs the product, consistency *between* them becomes its own capability: writing back and reconciling, identity shared across both, and two audit trails joined into one. It needs its own test scenario.
6. **Licensing and run cost** gate the decision without being capabilities. They include external-user licensing, per-agent test budgets and model token costs. Record them as gates next to the list.

---

## E. What the platform research showed (internal)
The capability definitions above are platform-neutral. This section records what prompted them, from our platform research and red-team notes. Treat these as documented capabilities, not proof that they're enabled or configured.

| Area | Foundry | CIS | Neither proven |
|---|---|---|---|
| **B1 Shared model and actions** | One shared model of objects and links. Actions carry permission and validation checks, and there is one action log. Caveat: the log records **only successful** actions, and edits made outside actions aren't logged. | Four separate logs (workflow, data change, agent, AI gateway) and no single view of a case. Job tracking, workflow, audit, customer separation and ops screens have to be built. | |
| **B2 Pipelines and lineage** | Pipeline builder, data health checks and workflow lineage are documented. | Data is read live from source services, so lineage and quality across feeds would be built by the team. | Deletion that reaches every derived copy and its history. |
| **B3 Protection that follows data** | Mandatory labels propagate through derived datasets. Row-level filters do **not** carry into function outputs, AI tool calls, API responses or exports. | Data is separated by company, not by end customer, so finer separation is built by hand. | Enforcing scope inside AI context without app-level code. |
| **B4 Front door** | Hosted sites need a platform login; external self-sign-up and licensing for external users are unverified. | No account type for customers outside the reseller model. | Identity for external customers. |
| **B5 Case view** | Low-code staff inboxes and screens on the shared model. | Ops screens and a single case view have to be built. | |
| **B6 Builder speed** | Built-in AI evaluations and branch-based changes are documented. | Agents can only be tested after deployment, test budgets are capped per agent, and changes go through review queues and weekly release windows. | |
| **Scale** | Whether per-customer labels or organisations work at tens of thousands of customers is unverified. | Customer separation below the parent account is a new build. | Customer separation at scale. |

**Bottom line:** Foundry is stronger on B1, B2, B5 and B6 because those come built in. Neither platform proves external customer identity, separation at scale or deletion across every copy. A fair evaluation says that out loud.

**Sources:** `research/foundry/01_data_ontology_writeback_security.md`, `research/foundry/02_aip_automate_apps_governance.md` and `research/foundry/03_redteam_research.md` in the `digital_it` workspace, and the CIS vs Foundry comparison ([[005-mycto-cis-vs-foundry-comparison]]).

## Next steps
1. Put B1–B3 through the same blind three-model review as the core seven before treating them as settled.
2. Add the end-to-end test and the ownership and lead-time columns (section D) to the scoring sheet.
3. Decide whether B1 becomes capability #8, or stays the "glue" test that runs across the seven.
