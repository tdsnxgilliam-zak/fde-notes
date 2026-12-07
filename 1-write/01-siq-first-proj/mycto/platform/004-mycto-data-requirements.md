---
tags:
  - fde
  - mycto
  - data-reqs
source: https://claude.ai/artifact/YFyxssASvBBot8u2HtSwnh
updated: 2026-12-02
---
# MyCTO: Data Requirements for CIS or Foundry

2026-12-02 · Zak

Both platforms need the same data: 14 feeds read from other systems, plus 3 records MyCTO creates itself. Nine feeds already have a CIS service behind them. The gaps are two business tables nobody owns yet, two Microsoft signals with no route, and one bigger problem: micro-SMBs are not in CIS today, so each customer's data starts only when onboarding links their account and Microsoft tenant.

## The data MyCTO needs

Slice 1 is Sam's unused seats; Slice 2 is Maria's new hires to delivery; Slice 3 is billing. The Digital Bridge tool names are the existing CIS calls that return each feed.

| Data | CIS source (Digital Bridge tool) | Used for | Today | Slice |
|---|---|---|---|---|
| Customer account and credit | customer-service, credit-cc | Who the customer is; credit eligibility | Exists | 1 |
| End-customer record | ecx-eu-service (`search_customers`, `create_customer`) | Creating the micro-SMB in CIS at onboarding | Exists; buying-account model undecided | 1 |
| Tenant link and GDAP roles | Stellr (`get_cloud_customer_profile`, `list_cloud_microsoft_gdap_relationships`) | Whether MyCTO may act in the tenant | Exists | 1 |
| M365 users and assigned licences | Stellr (`list_cloud_microsoft_users`) | Tenant inventory; onboarding | Exists | 1 |
| Subscriptions: seats, price, renewal date | stellr-reseller-api (`get_cloud_subscriptions`) | Seat reductions and renewals | Exists | 1 |
| Seat usage: active vs assigned | Partner Center Insights via MicrosoftApiProxy, or a new Graph sign-in route | Spotting unused seats | Partial: proxy route exists, integration (CLOUD-28062) not built | 1 |
| Approvers and approval limits | Business table | Who approves what, above which amount | No table or owner | 1 |
| Consent records | New: consent register (CIS) or Consent object (Foundry) | Checking consent before any data is used | New | 1 |
| Case history and memory | New: case service and Knowledge Service (CIS) or Ontology (Foundry) | Context across conversations; audit | New; Knowledge Service has no delete | 1 |
| Product catalog, price, availability | ecx-part-service, PriceAvailability (`product_search`, `get_product_price`) | Building bundles | Exists | 2 |
| Bundle templates and vendor allow-list | Business table | What MyCTO may offer | No table or owner | 2 |
| Quotes | acpop, ecx-cart-service (`get_quote_detail`, `get_quote_summary`) | Quote status and totals | Exists | 2 |
| Orders and order lines | order-service, GetPOStatus (`get_order_status`) | Fulfilment status | Exists | 2 |
| Shipments and tracking | tracking-service, GetPOStatus | Delivered or not | Exists | 2 |
| Consented meeting transcripts | Customer portal upload | Spotting hiring intent | New; consent terms undecided | 2 |
| Invoices and payments | invoice-service, payment-service (`get_invoices`, `search_invoices`) | Checking invoices; matching payments | Exists | 3 |
| Devices (Intune) | New Graph route | Device inventory | No route | Later |

Every Digital Bridge tool takes the reseller number from the caller's token. So which account a micro-SMB buys under (decision 1 in the [[002-mycto-cis-executive-summary|executive summary]]) sets the key for every feed above.

## Where the data comes from

```mermaid
flowchart LR
    subgraph Sources
        TEN[Microsoft tenant - Stellr<br/>Users, licences, subscriptions]
        CIS[CIS services<br/>Customer, orders, invoices]
        INS[Partner Center Insights<br/>Seat activity; not integrated]:::gap
        TAB[Business tables<br/>Approvers, bundles; no owner]:::gap
        POR[Customer portal<br/>Consent and transcripts; new]:::gap
        GR[Microsoft Graph<br/>Devices, sign-ins; no route]:::gap
    end
    NATIVE["Native CIS: read in place<br/>Agents call Digital Bridge tools and CIS APIs live<br/>Each agent gets one customer's slice of data<br/>Nothing leaves CIS; customer separation built by hand"]
    FOUNDRY["Foundry: copy in, then read<br/>A Data Connection agent runs scheduled syncs<br/>14 feeds land as datasets; the Ontology reads them<br/>Access policies keep each customer's rows apart"]
    Sources --> NATIVE
    Sources --> FOUNDRY
    FOUNDRY -->|"Orders and seat changes written back, then read back"| CIS

    classDef gap stroke-dasharray: 5 4
```

Solid boxes exist today. Dashed boxes are new, not yet integrated, or have no owner. Only two sources are ready today: the Microsoft tenant through Stellr, and the CIS services. The other four need an integration, an owner or a new build on either platform.

## CIS vs Foundry: same data, different path

CIS reads the data where it lives; Foundry copies it in first. That makes Foundry's data work its biggest single cost (200–320 hours), but it also gives Foundry one place to keep customers apart and audit every change.

| | Native CIS | Foundry |
|---|---|---|
| How MyCTO gets data | Calls Digital Bridge tools and CIS APIs live, when a journey needs them | Syncs the 14 feeds into datasets (daily, nightly or every 15 minutes); the Ontology reads those |
| Freshness | Live | As of the last sync; every write is read back from CIS |
| Data build effort | Connectors, context assembler and tenant profile store, inside the 1,848–2,902 hours | Ingestion 140–220 h plus writeback 60–100 h |
| Access to arrange | A separate identity per agent on the AI and tool gateways (today keys are issued per team) | A Data Connection agent inside the TD SYNNEX network and an API key per CIS service |
| Keeping customers apart | Built by hand: CIS separates data by company, not by end customer | Access policies on the customer key; markings stay on the source data |
| Data leaving CIS | None | Copies of customer, tenant, user and order data sit in Foundry; needs Legal and Security sign-off |
| Deleting on request | Knowledge Service needs a delete call | Deletes must reach synced datasets and their history: open question for Palantir |
| Bulk alternative | Not needed | Hive ODS: the Big Data team already lands CIS tables there through CDC requests (for example the customer master, CDC #5604), which could replace some daily API syncs |

Name clash to watch: the Big Data team runs its own "Ontology Foundry" (bigdata-onto-foundry) over Vertica. It is not Palantir Foundry, but the Big Data team has already drafted a credit ontology of customers, sales orders, invoices and payments, so it is worth a conversation before building a second ontology.

## What counts as enough data

MyCTO trains no model, so it needs no history to learn from. Enough data means three things: each customer's records are linked, each journey has its inputs, and there is realistic data to test with. A new micro-SMB starts with none of it.

**Per customer, before MyCTO can act**

1. A CIS end-customer record under the agreed buying account.
2. An accepted GDAP relationship with their Microsoft tenant. Without it, MyCTO sees no users, licences or subscriptions.
3. Consent recorded at sign-up, covering what MyCTO may read and keep.

**Per journey**

| Journey | Minimum data | Ready today? |
|---|---|---|
| Sam: unused seats | Subscriptions and assigned licences; seat activity | Partly. Seats bought but never assigned can be found now. Assigned-but-idle seats need activity data |
| Maria: new hires | A consented transcript or typed request; catalog and price; bundle allow-list; credit check; quote write | Partly. CIS services exist; the bundle table and consent terms do not |
| Billing and settlement | Invoices, payments, the agreed payment method | No. Payment method is undecided |
| Exceptions and approvals | Approvers and limits | No. Table and owner missing |

Partner Center Insights reports activity per tenant and per workload each month (active users vs paid users). That supports "8 of 20 Teams seats are idle" but cannot name the 8 people. Naming them needs the new Graph sign-in route.

**For building and testing**

- Two test Microsoft tenants linked to TD SYNNEX through GDAP in UAT. The Digital Bridge test guide already runs against one UAT test customer with a tenant.
- Masked copies of the customer master in Dev. The data desensitisation tool already copies US MDM from UAT to Dev (about 24 million rows in its Customer schema).
- A CDC sandbox on UAT (NDP-9073) if Foundry takes bulk data from Hive.
- A set of scripted conversations per journey with expected outcomes, for AI test runs: [__] per journey, size to agree.
- On CIS, the knowledge-search step reads test data only; its route to production data is unconfirmed.

## Gaps and how to close them

Nine of the twelve gaps apply whichever platform is chosen. The first two can stall Slice 1.

| Gap | Blocks | How to close it | Owner | Platform |
|---|---|---|---|---|
| Buying account undecided | The key for every feed; the end-customer record | Choose a house reseller account or a direct customer account | Venture team | Both |
| No route for seat activity | Idle-seat signal for Sam | Finish the Partner Center Insights integration (CLOUD-28062, estimated 80–120 h, scored Red); MicrosoftApiProxy already exposes Insights dataset routes. Or build a Graph sign-in route. Until then, start from unassigned seats | Stellr (CloudSolv) team; CIS API team | Both |
| Approvers and limits table | Every approval and exception | Finance and Sales set the limits; name a system of record and an owner who keeps it current | Finance, Sales management | Both |
| Bundle templates and vendor allow-list | What MyCTO may offer | Confirm direct resale rights; name an owner for the table | Vendor management | Both |
| Consent terms and retention | Transcripts, memory, audit records | Legal sets the terms; build the consent register (CIS) or Consent object (Foundry) | Legal / Privacy | Both |
| No route for devices | Device inventory | New Intune route through Graph; deferred past MVP | CIS API team | Both |
| Stellr writes can report false success | Trust in seat and licence data after a change | Read back every write | Digital Bridge team | Both |
| No source for micro-SMB prospects | Finding customers to onboard | Not found in Confluence. Insights only covers tenants already under TD SYNNEX partners, not uncaptured ones | Venture team | Both |
| In-flight Jira work unknown | Estimates may be high | Jira API access failed again; check CLOUD-28062 and the Microsoft route tickets by hand | MyCTO pod | Both |
| Data access from Foundry | All 14 feeds | A network place for the Data Connection agent, an API key per CIS service, and sign-off for data leaving CIS | CIS API Service team, Security, Legal | Foundry |
| No delete in Knowledge Service | Personal data in memory going live | Add a delete call | Knowledge Service team | CIS |
| Keys issued per team, not per agent | Least-privilege data access | AI and tool gateways issue a key per agent | AI platform team | CIS |

## Sources

Confluence pages read on 2 December 2026. Jira could not be searched (API authentication failed).

- [MCP Tools List and Spy Resource Config](https://confluence.synnex.com/pages/viewpage.action?pageId=785811727): the 53 Digital Bridge tools and the CIS service behind each
- [Microsoft ASPX Growth Opportunities analysis](https://confluence.synnex.com/pages/viewpage.action?pageId=761900836): Partner Center Insights data, CLOUD-28062 and its estimate
- [021 API Client: microsoftapiproxy-test-2](https://confluence.synnex.com/pages/viewpage.action?pageId=743042424): MicrosoftApiProxy Graph and Insights routes
- [Digital Bridge MCP Tools Test Guide](https://confluence.synnex.com/pages/viewpage.action?pageId=776417187)
- [Knowledge Services: APIs](https://confluence.synnex.com/pages/viewpage.action?pageId=572504162)
- [Data Desensitization: simulate business scenarios](https://confluence.synnex.com/pages/viewpage.action?pageId=516722390)
- [NDP-9073 CDC Sandbox and UAT metadata request](https://confluence.synnex.com/pages/viewpage.action?pageId=813497548)
- [CDC Request #5604: HIS customer tables to Hive ODS](https://confluence.synnex.com/pages/viewpage.action?pageId=812803746)
- [AI Token Usage and Budget Request01 (bigdata-onto-foundry)](https://confluence.synnex.com/pages/viewpage.action?pageId=782655570) and [Credit Business Ontology](https://confluence.synnex.com/pages/viewpage.action?pageId=704610321)

Earlier MyCTO work: [[002-mycto-cis-executive-summary|MyCTO in CIS: Executive Summary]], [[003-mycto-foundry-build-plan|MyCTO on Foundry: Build Plan]], [MyCTO: CIS vs Foundry Build Comparison](https://claude.ai/artifact/R8FWu8MXwSBweYiPeMrG5A) (deck) and [[001-mycto-cis-build-assessment|MyCTO CIS Build Assessment]].
