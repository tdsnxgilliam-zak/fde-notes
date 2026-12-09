## A. ENVIRONMENT & ACCESS

**[INSPECTED] Read-only discovery only:** I inspected metadata, permissions, selected definitions, source code, aggregate object counts, and documentation. I did **not** create a branch, create or modify resources, execute actions, run builds, invoke an LLM, run evaluations, or submit proposals.

**[INSPECTED] Coverage limitation:** This is **not an exhaustive inventory or a verified demo runbook**. The main ontology search returned **91 object types and 109 action types**. I loaded **9 object-type definitions, 2 action-type definitions, link definitions around Customer and Product SKU, and 2 Workshop modules**. Uninspected details are explicitly **UNVERIFIED**, not absent.

**[INSPECTED] Instruction interpretation:** Your initial “do not … propose anything” conflicts with later requests for recommendations and three proposed datasets. I have preserved the discovery-only restriction: **no new dataset schemas, application designs, names, or build proposals are supplied**. Documented procedures below are reference information, not performed changes.

**Evidence labels**

- **INSPECTED:** Directly returned by an environment tool, or explicitly stated in the cited documentation. Documentation evidence does **not** establish availability in this enrollment.
- **INFERRED:** A conclusion drawn from inspected evidence; not execution-tested.
- **UNVERIFIED:** Not established in this discovery.
- **[INSPECTED] Privacy:** Personal names, email addresses, personal path segments, and production record values are omitted or redacted. Aggregate counts are rounded.

### Identity and resource locations

| Item | Evidence |
|---|---|
| Organization | **[INSPECTED]** TD SYNNEX. |
| Stack | **[INSPECTED]** The inspected Workshop definition contains the host `tdsynnex.palantirfoundry.com`. **UNVERIFIED:** enrollment RID, cloud region, administrative stack configuration. |
| Your identity | **[INSPECTED]** The session user matches the user lookup and belongs to the TD SYNNEX organization. Personal name, login, and user ID are redacted here. |
| Main namespace | **[INSPECTED]** `/TD SYNNEX-5ac7fd` — :resource[ri.compass.main.folder.4cfe0ce2-aba6-4e4e-b9b0-90e7b8521c03] |
| Sandbox namespace | **[INSPECTED]** `/Sandbox-1cc302` — :resource[ri.compass.main.folder.f23d82c4-0ca2-486f-a64e-e8f72026a901] |
| Main ontology permissions | **[INSPECTED]** Effective **Ontology Viewer + Ontology Editor** on :resource[ri.ontology.main.ontology.0313c7a3-e1e6-484e-a519-d4d5fd3ac9bb]. |
| Pricing project permissions | **[INSPECTED]** Effective **Viewer**, not Editor, on :resource[ri.compass.main.folder.fc57afc2-7a8e-4062-9ff3-1b2d89fb27fe]. Ontology-level Editor access must not be confused with project resource-editing access. |
| Sandbox AIP Evolve installation | **[INSPECTED]** Effective **Marketplace Installation Viewer**, not an inspected writable sandbox, on :resource[ri.compass.main.folder.a77de560-c8b3-402f-ad39-223f1e985630]. |

**[INSPECTED] Existing locations with Owner access—not recommendations or certified sandboxes:**

| Existing path | Effective access and limitation |
|---|---|
| `/TD SYNNEX-5ac7fd/syd_project` | **[INSPECTED] Owner** on :resource[ri.compass.main.folder.b8d3ceb6-3961-4316-af7b-a2c5c141ac41]. Contains an existing shipment application and pipeline. **UNVERIFIED:** whether its owner approves demo use. |
| `/TD SYNNEX-5ac7fd/[personal project name redacted]/Speedrun: Your First E2E workflow` | **[INSPECTED] Owner** on the containing project, :resource[ri.compass.main.folder.dc85068a-5350-4ff5-a7e4-70f810d2b390]. Existing folder: :resource[ri.compass.main.folder.7760c2d2-07fe-4d25-91e2-4889562fe35c]. Redacted path is not a literal copy/paste path. |

**[INFERRED]** These Owner results establish potential resource-authoring locations, but actual creation was intentionally not tested. **UNVERIFIED:** feature-specific creation entitlements, quota, import restrictions, or approval requirements.

### Feature availability

| Feature | Enabled/present evidence | Usable by you |
|---|---|---|
| Ontology Manager | **[INSPECTED]** Ontologies and schema definitions readable; Ontology Editor effective role returned. | **[INFERRED]** Ontology authoring is plausible; resource-level restrictions still apply. No save tested. |
| Pipeline Builder | **[INSPECTED]** Existing pipelines found; one pipeline definition read in an Owner-access project. | **[INFERRED]** Authoring in that project is plausible. **UNVERIFIED:** deploy/build execution. |
| Code Repositories / Transforms | **[INSPECTED]** Existing repositories and Python/Polars transform code read. | **UNVERIFIED:** repository creation, code editing, build permissions and compute quota. |
| Workshop | **[INSPECTED]** Two module definitions read; one is in an Owner-access project. | **[INFERRED]** Authoring there is plausible. No save/publish tested. |
| AIP Logic | **UNVERIFIED:** no usable Logic resource or entitlement was established. | **UNVERIFIED.** |
| AIP Evals | **UNVERIFIED:** no evaluation suite was established. | **UNVERIFIED.** |
| AIP Chatbot Studio | **UNVERIFIED:** not inspected. | **UNVERIFIED.** |
| Automate | **UNVERIFIED:** no automation configuration or entitlement established. | **UNVERIFIED.** |
| Developer Console / OSDK | **[INSPECTED]** Existing Workshop uses custom widget sets; related code repositories were discoverable. | **UNVERIFIED:** your application registration, SDK generation and deployment permissions. |
| Global Branching | **[INSPECTED]** Active global branches listed; one branch’s ontology association and modified repository were read. | **[INFERRED]** Present in the environment. **UNVERIFIED:** your ability to create a branch and edit each intended resource. |
| Action log | **[INSPECTED]** An existing generated Route Alert Status action-log object type was loaded. | **UNVERIFIED:** your ability to configure a new log or execute the associated action. |

### Model catalog and limits

**[INSPECTED]** Model discovery returned **76 catalog entries**. **UNVERIFIED:** successful invocation by you, project-specific allowlists, actual TPM/RPM, context limits, output-token limits, and credit budget. A discoverable model is not an invocation test.

| Catalog family | Names returned |
|---|---|
| OpenAI GPT-4 | **[INSPECTED]** GPT-4o; GPT-4.1; GPT-4.1 mini; GPT-4.1 nano. |
| OpenAI GPT-5 | **[INSPECTED]** GPT-5; GPT-5 mini; GPT-5 nano; GPT-5 Codex; GPT-5.1; GPT-5.1 Codex; GPT-5.1 Codex mini; GPT-5.2; GPT-5.2 Pro; GPT-5.3 Codex; GPT-5.4; GPT-5.4 mini; GPT-5.4 nano; GPT-5.4 Pro; GPT-5.5; GPT-5.6 Luna; GPT-5.6 Terra; GPT-5.6 Sol. |
| OpenAI GPT-6 | **[INSPECTED]** GPT-6 Luna; GPT-6 Sol; GPT-6 Astra; GPT-6.1 Terra; GPT-6.1 Sol; GPT-6.2 Astra; GPT-6.2 Sol. |
| Anthropic | **[INSPECTED]** Claude Opus 4.1, 4.5, 4.6, 4.7, 4.8; Claude Sonnet 4.5, 4.6; Claude Sonnet 5; Claude Opus 5; Claude Sonnet 5.5; Claude Opus 5.5; Claude Haiku 4.5, 5.5. |
| Google | **[INSPECTED]** Gemini 3 Flash (Preview); Gemini 3.1 Pro (Preview); Gemini 3.1 Flash Lite; Gemini 3.5 Flash; Gemini 3.5 Flash-Lite; Gemini 3.7 Flash; Gemini 3.8 Flash; Gemini 4 Hydrogen, Carbon, Neon, Argon; Gemma 4 31B; Gemma 4 26B A4B. |
| xAI | **[INSPECTED]** Grok 4.3, 4.5, 4.6, 4.7; Grok 420 Non-Reasoning Latest; Grok 420 Reasoning Latest. |
| Other generative / specialist entries | **[INSPECTED]** Llama 3.1 8b Instruct; Llama 3.3 70b Instruct; Llama 4 Scout 17b 16E Instruct; Llama 4 Maverick 17b 128E Instruct; Llama 3.3 Nemotron Super 49b v1.5; NVIDIA Nemotron 3 Nano 30B; NVIDIA Nemotron 3 Super 120B; Schematic 7B; Codex Auto Review; Whisper Large V3. |
| Embeddings | **[INSPECTED]** Text Embedding 3 Small; Text Embedding 3 Large; text-embedding-ada-002; Llama 3.2 NV EmbedQA 1B v2; Snowflake Arctic Embed Medium. |

**[INSPECTED]** Detailed catalog metadata marks :resource[ri.language-model-service..language-model.gpt-5-4-mini] **Stable**. It marks :resource[ri.language-model-service..language-model.gpt-4-1-mini] **Sunset**, with a returned deprecation date of **2027-03-31**. These are catalog observations, not model selections for the demo.

**[INSPECTED—documentation]** Actual model capacity is controlled at enrollment, project, and user levels; administrators can inspect limits in Resource Management. No published default is being substituted for this enrollment’s configuration. :citation[LLM capacity management / AIP usage and limits]{path="foundry/aip/llm-capacity-management" section="AIP usage and limits"}

### Markings and organization policies

| Item | Finding |
|---|---|
| Organization marking | **[INSPECTED]** TD SYNNEX organization marking appears on inspected ontology/project/data resources. Your access checks satisfied that organization requirement. |
| Customer data controls | **[INSPECTED]** Customer object metadata and its backing dataset access requirements were inspected. **UNVERIFIED:** a complete inventory of restricted-view policies, property-level policies and other granular controls across the ontology. |
| Synthetic-data policy | **UNVERIFIED:** no organization-specific synthetic-data policy found. |
| Screen sharing / external audience / demo accounts | **UNVERIFIED:** no permission or policy approval established. |
| Naming rules | **UNVERIFIED:** no mandatory demo prefix or sandbox naming policy found. |
| Custom documentation | **[INSPECTED]** The targeted custom-documentation search returned no results. This is not evidence that no internal policy exists. |

---

## B. EXISTING ONTOLOGY — INSPECTED SCOPE

### Ontology identity

| Ontology | Finding |
|---|---|
| Main organization ontology | **[INSPECTED]** TD SYNNEX Ontology — :resource[ri.ontology.main.ontology.0313c7a3-e1e6-484e-a519-d4d5fd3ac9bb] |
| Separate sandbox ontology | **[INSPECTED]** Sandbox Ontology — :resource[ri.ontology.main.ontology.d932a359-5ed5-4582-bf87-b4edea551831] |
| Intended showcase | **[INFERRED]** The main organization ontology is the likely intended showcase because it contains the inspected pricing model and application. **UNVERIFIED:** your explicit selection. |

### Loaded object definitions

**[INSPECTED]** Counts below are rounded results of read-only **indexed-object count queries on main**, not backing-dataset row counts. They are point-in-time observations, not future demo baselines.

| Display name / object reference | API name | PK API name : type | Title property ID | Edits | Approx. visible objects |
|---|---|---|---|---|---:|
| Customer — :resource[ri.ontology.main.object-type.d6c9e6d4-b808-4839-ad20-f979a17f840e] | `Customer` | `primaryKey_ : string` | `name` | N | 212,000 |
| Master Customer — :resource[ri.ontology.main.object-type.fcd7f58f-0510-4dfa-a4ea-b0f0eaffe370] | `MasterCustomer` | `primaryKey_ : string` | `name` | N | 185,000 |
| Product SKU — :resource[ri.ontology.main.object-type.9bac0e59-0c68-4a08-ba03-84163e188ec4] | `ProductSku` | `primaryKey_ : string` | `product_name` | N | 2,010,000 |
| Vendor — :resource[ri.ontology.main.object-type.b7647583-ddb5-4e47-ba99-40cf2a30bdd7] | `Vendor` | `primaryKey_ : string` | `name` | N | 2,100 |
| Customer-SKU Pricing Recommendation — :resource[ri.ontology.main.object-type.29ee9e7b-6dea-4a52-a32b-6898a3fdb75a] | `CustomerSkuPricingRecommendation` | `primaryKey_ : string` | `primary_key` | Y | 37,982,000 |
| Invoice Item — :resource[ri.ontology.main.object-type.5efbf572-afba-40d2-8a15-d07fb49bc79a] | `InvoiceItem` | `primaryKey_ : string` | `line_summary` | Y | 14,170,000 |
| Invoice Header — :resource[ri.ontology.main.object-type.bf783168-ce71-41d6-8d00-3812ce4cbfaf] | `InvoiceHeader` | `primaryKey_ : string` | `invoice_id` | N | 7,000,000 |
| Shipment — :resource[ri.ontology.main.object-type.18cbdab4-62fd-4303-a2a2-a9b6e02f820c] | `Shipment` | `shipmentId : string` | `shipment_name` | N | 83 |
| Example Route Alert Status log — :resource[ri.ontology.main.object-type.a878d5d1-9ca6-4f3c-a605-d7bca2c194da] | `ExampleBu22exampleLogUpdateRouteAlertStatus` | `actionRid : string` | `actionRid` | Y | **UNVERIFIED** |

**[INSPECTED] Backing sources:**

| Object type | Backing dataset(s) |
|---|---|
| Customer | :resource[ri.foundry.main.dataset.98ca9989-a98d-4abe-b631-03eb3efb5061] — `customers_unioned` |
| Master Customer | :resource[ri.foundry.main.dataset.814bf939-c455-470b-bec3-d231d34f2c16] — `master_customers_unioned` |
| Product SKU | :resource[ri.foundry.main.dataset.c04b8b47-9196-46ff-91e1-17a24497dbbd] — `product_skus_unioned`; :resource[ri.foundry.main.dataset.6f7e702f-ceae-4273-8f73-9519bda283fa] — A/B export-impact satellite |
| Vendor | :resource[ri.foundry.main.dataset.638e5520-f172-47d0-b4fe-44a32d6e6315] — `vendors_unioned` |
| Customer-SKU Pricing Recommendation | :resource[ri.foundry.main.dataset.ee673c1a-9977-4260-855f-bbc71cb04e4d] — assessed recommendations; :resource[ri.foundry.main.dataset.764a2b70-9fbe-4f06-82a1-1b8e5bff5ae6] — A/B export-scope satellite |
| Invoice Item | :resource[ri.foundry.main.dataset.940c9078-7179-4558-9a67-87e49c64c3d7] — `invoice_items_unioned`; :resource[ri.foundry.main.dataset.eb7304c7-8674-41b8-80cd-dd0452cd5f9c] — exported-condition satellite; :resource[ri.foundry.main.dataset.45c19688-ef5b-4762-b72d-0b631b28e0b4] — current export-coverage satellite |
| Invoice Header | :resource[ri.foundry.main.dataset.a252802c-f69f-443b-a4de-9ea8b62d471f] |
| Shipment | :resource[ri.foundry.main.dataset.26e91e60-56c5-4b82-bbba-c73be91a8277] |
| Example action log | :resource[ri.foundry.main.dataset.49b024a1-ff37-43ad-bbf1-ceaf81ffe3ac] |

**UNVERIFIED:** detailed schema, backing sources, counts and edit configuration for the **other 82 main-ontology object types**. Their search summaries included pricing/rebate/experiment/signal objects, aviation examples, learning objects, a Clinic type, and Evolution package objects. Search summaries are not full definitions.

### Properties and value patterns

**[INSPECTED]** The loaded definitions mark all properties below, including primary-key properties, `OPTIONAL`. That is the **returned schema metadata**, not a statement that null primary keys are valid.

**UNVERIFIED:** global “8–10 most connected” ranking and usage ranking. In loaded metadata, Product SKU has **24** links, Customer **22**, Recommendation **17**, Vendor **8**, Invoice Item **7**, Master Customer **5**, Shipment **4**, Invoice Header **3**, and the example log **1**. Only the Customer and Product SKU link definitions were expanded.

**[INSPECTED]** The following are complete API-property lists for the six smaller business types and the log type. Types apply to every property in the corresponding cell; nullability is `OPTIONAL` throughout.

| Type | Property API names grouped by type |
|---|---|
| Customer | **string:** `primaryKey_`, `salesOrganization`, `salesArea`, `marketSegment`, `masterCustomerId`, `masterCustomerPk`, `dataSource`, `salesTerritoryCode`, `customerGroup`, `masterCustomerRevenueTier`, `name`, `id`, `priceGrid`, `salesTerritoryName`.<br>**boolean:** `isActive`, `eligibleForRecommendation`, `freeFreight`.<br>**double:** `freightAbsorbedOrderShare`, `freightCostPerLb`. |
| Master Customer | **string:** `primaryKey_`, `name`, `id`, `dataSource`. |
| Vendor | **string:** `primaryKey_`, `name`, `id`, `dataSource`. |
| Product SKU | **string:** `primaryKey_`, `salesOrganization`, `profitCenterLevel1`, `profitCenter`, `productName`, `dataSource`, `profitCenterLevel2`, `productHierarchyName`, `vendorPk`, `currency`, `id`, `category`, `family`, `salesBlock`, `subcategory`.<br>**boolean:** `isActive`, `eligibleForRecommendation`, `inAbTesting`, `isEndpoint`.<br>**double:** `unitCost`, `weightLbs`.<br>**timestamp:** `abExportCoverageEvaluatedAt`. |
| Invoice Header | **string:** `primaryKey_`, `salesOrganization`, `invoiceId`, `salesChannel`, `currency`, `customerId`, `customerPk`, `dataSource`.<br>**date:** `date`.<br>**double:** `invoiceTotal`.<br>**long:** `totalQuantity`.<br>**boolean:** `isECommerce`. |
| Shipment | **string:** `shipmentId`, `shipmentName`, `destinationLocationGeohash`, `destinationLocationName`, `originLocationGeohash`, `originLocationId`, `originLocationName`, `destinationLocationId`, `vehicleId`, `vehicleName`, `status`.<br>**integer:** `totalUnitQuantity`, `vehicleUnitCapacity`.<br>**date:** `arrivingDestinationDate`, `departingOriginDate`. |
| Example Route Alert Status log | **string:** `actionRid`, `status`, `actionTriggerer`, `actionSummary`, `actionTypeRid`, `actionTypeVersion`.<br>**timestamp:** `actionTimestamp`.<br>**string array:** `exampleRouteAlert`. |

**[INSPECTED] Important properties from the two large loaded definitions—not complete property exports:**

| Type | Relevant inspected properties |
|---|---|
| Customer-SKU Pricing Recommendation | **string:** `primaryKey_`, `customerPk`, `productSkuPk`, `vendorPk`, `expertReview`, `expertReviewComment`, `currency`, `market`, `recommendationStatus`, `priceTestReadiness`, `readinessReason`, `rationale`, `scenarioWarning`, `evidenceConfidenceBand`, `selectedPeerBandPk`.<br>**double:** `currentPrice`, `finalPrice`, `recommendedPriceChangePct`, `evidenceConfidenceScore`, `projectedPocketContributionChange12m`, `projectedTotalPocketContribution12m`.<br>**boolean:** `isSelectedCandidate`, `hasSufficientEvidence`, `candidatePriceValid`, `inAbTesting`.<br>**date:** `validFrom`, `validTo`, `evidenceAsOfDate`.<br>**timestamp:** `createdAt`, `approvedAt`, `abExportCoverageEvaluatedAt`. |
| Invoice Item | **string:** `primaryKey_`, `customerPk`, `productSkuPk`, `invoicePk`, `invoiceId`, `customerSkuPricingRecommendationPk`, `exportedConditionPk`, `currency`, `lineSummary`, `matchesExportedCondition`.<br>**long:** `item`, `quantity`, `fromRefTypeCode`.<br>**date:** `date`, `orderFiledDate`.<br>**boolean:** `isPricingHistoryEligible`, `isElectronic`, `isECommerce`, `hasShipAndDebit`, `isCurrentExportCovered`.<br>**double:** `unitSellPrice`, `unitNetRevenue`, `unitAdjustedCost`, `unitPocketContribution`, `extendedNetRevenue`, `extendedPocketContribution`, `proposedMargin`, `conditionRateDifference`. |

**UNVERIFIED:** a full property export for these two large types in this handoff; actual value distributions and three observed non-sensitive values **per property**. No customer, vendor, invoice or personal record values were sampled.

**[INSPECTED] Metadata/code-derived patterns, not sampled rows:**

- Customer’s US source code supplies `marketSegment = "Mid-Market"` and typed nulls for EU-only fields.
- Customer PK construction calls a helper that concatenates **region + `-` + source identifier**.
- Product SKU metadata describes region-specific nulls, monetary values with `currency`, and a timestamp for export-coverage evaluation.
- Recommendation metadata/configuration includes readiness labels `READY`, `REVIEW`, `HOLD` and confidence labels `STRONG`, `MODERATE`, `LIMITED`, `WEAK`, `NOT_ASSESSABLE`.
- **UNVERIFIED:** exact regional PK prefix values and the complete key grammar of every linked type.

### Inspected link definitions

**[INSPECTED]** The expanded Customer and Product SKU neighborhoods contain the following foreign-key relationships. Each row is **many-to-one**, from the left type to the right type’s primary key. Property names below are returned **property IDs**, not necessarily API names.

| Many side | FK property ID | One side |
|---|---|---|
| Customer | `master_customer_pk` | Master Customer |
| Product SKU | `vendor_pk` | Vendor |
| Customer-SKU Pricing Recommendation | `customer_pk` / `product_sku_pk` | Customer / Product SKU |
| Example Demo Pricing Recommendation | `customer_pk` / `product_sku_pk` | Customer / Product SKU |
| Invoice Item | `customer_pk` / `product_sku_pk` | Customer / Product SKU |
| Invoice Header | `customer_pk` | Customer |
| Customer Rebate Estimate | `customer_pk` / `product_sku_pk` | Customer / Product SKU |
| Customer Rebate Estimate Component | `customer_pk` / `product_sku_pk` | Customer / Product SKU |
| Vendor Rebate Estimate, displayed on some links as “Vendor Rebate Application” | `customer_pk` / `product_sku_pk` | Customer / Product SKU |
| SPA Estimate | `customer_pk` / `product_sku_pk` | Customer / Product SKU |
| Ship & Debit Estimate | `customer_pk` | Customer |
| Recommendation Guardrail Result | `customer-pk` / `product-sku-pk` | Customer / Product SKU |
| Signal Scoring Result | `customer_pk` / `product_sku_pk` | Customer / Product SKU |
| US Customer-SKU Review Summary | `customer_pk` / `product_sku_pk` | Customer / Product SKU |
| Exported Condition | `customer_pk` / `product_sku_pk` | Customer / Product SKU |
| Price File Comparison | `bill_to_customer_pk` / `product_sku_pk` | Customer / Product SKU |
| AB Experiment Exclusion | `customer-pk` / `product-sku-pk` | Customer / Product SKU |
| Elasticity SKU–Week Panel | `product_sku_pk` | Product SKU |

**[INSPECTED]** Expanded many-to-many definitions:

| Both sides / relationship | Join-table columns |
|---|---|
| Customer ↔ Ship & Debit, included and excluded | `right-Customer-primary-key` ↔ `left-CustomerRebate-primary-key` |
| Product SKU ↔ Ship & Debit, included and excluded | `right-ProductSku-primary-key` ↔ `left-CustomerRebate-primary-key` |
| Customer ↔ AB Experiment Arm, control and treatment | `customer_pk` ↔ `experiment_id` |
| Customer ↔ Vendor Rebate Rule, included | `customer_pk` ↔ `rebate_pk` |
| Customer ↔ current Customer Rebate Rule | `customer_pk` ↔ `rebate_pk` |
| Product SKU ↔ Vendor Rebate Rule | `product_sku_pk` ↔ `rebate_pk` |
| Product SKU ↔ Customer Rebate Rule, included and excluded | `product_sku_pk` ↔ `rebate_pk` |
| Product SKU ↔ S&D Product Hierarchy Scope | `product_sku_pk` ↔ `scope_id` |
| Product SKU ↔ Product Pricing Signal Context | `primary_key` ↔ `material` |
| Product SKU ↔ AB Experiment Pair, enrolled | `product_sku` ↔ `experiment_pair` |
| Product SKU ↔ AB Experiment Arm, in scope | `product_sku_pk` ↔ `experiment_id` |

**UNVERIFIED:** all other ontology link definitions, end-to-end join success, orphan rates, and data-level cardinality. The tables above are **not** a complete ontology-wide link inventory.

### Inspected actions

| Action | Parameters and edits | Criteria / side effects / permissions / log |
|---|---|---|
| :resource[ri.actions.main.action-type.76303527-e342-47dd-a73d-844176eed3f2] | **[INSPECTED]** API `review-customer-sku-pricing-recommendation`.<br>Required object parameter `customerSkuPricingRecommendation`; required string `expertReview` constrained to `Approve`, `Reject`, `Unsure`; optional string `expertReviewComment`.<br>Modifies property IDs `expert_review`, `expert_review_comment`. | **[INSPECTED]** Submission rule requires TD SYNNEX organization membership. Your effective resource role is Viewer and organization access succeeds.<br>**UNVERIFIED:** complete execution authorization, webhook/notification configuration, action-log enablement. No execution tested. |
| :resource[ri.actions.main.action-type.807a217c-d328-4c89-a049-5671f4eaabd0] | **[INSPECTED]** API `example-bu22-one-state-route-alert-update-statusc36-ffe76-39-ed-4-daa-97-b7-d04641-f838-c3`.<br>Required Route Alert object and required string `status`, constrained to `Pending Triage`, `Resolved`, `Auto-Closed`.<br>Modifies Route Alert `status`. | **[INSPECTED]** A submission rule compares a referenced object property with null; the returned representation did not identify that property precisely enough to restate it.<br>**[INSPECTED]** Associated generated log object exists and appears among affected object types.<br>**UNVERIFIED:** current runtime logging health, complete side effects and who can execute. |

**UNVERIFIED:** full definitions, parameters, rules, criteria, side effects, runtime permissions and action-log state for the **other 107 action types**.

### Reuse, applications and naming

| Area | Finding |
|---|---|
| Interfaces | **[INSPECTED]** Interface search across both ontologies returned no results; the nine loaded types implement none. **UNVERIFIED:** whether inaccessible interfaces exist. |
| Shared properties / value types | **UNVERIFIED:** no exhaustive listing or constraints inventory completed. |
| Reusable functions | **[INSPECTED]** The pricing Workshop definition references functions for applicable peers, peer invoices, EU economics and 12-month invoices. Their implementations, signatures and branch-awareness were **not** inspected; reuse suitability is **UNVERIFIED**. |
| Transform implementation | **[INSPECTED]** The inspected union transforms use Python/Polars and primary-key checks in :resource[ri.stemma.main.repository.c3f0cf99-a6e5-4fea-93c4-e2c6490ce755]. |
| Main pricing application | **[INSPECTED]** :resource[ri.workshop.main.module.b462b1aa-f8c2-4df3-bf84-eae77287adc0] uses pricing recommendations, customers, master customers, SKUs, vendors, invoice items, peer evidence and other pricing-related types. It binds the review action above. |
| Shipment application | **[INSPECTED]** :resource[ri.workshop.main.module.4476669f-b12d-401f-85d0-fa88e2b82d34] uses Shipment and traverses to Product Shipment; includes filters, a table, XY chart and Gantt chart. |
| Other discovered modules | **[INSPECTED]** Search found rebate explorers, an A/B evaluation dashboard, price-file comparisons and pricing-opportunity modules. **UNVERIFIED:** their definitions and exact type dependencies. |
| Pricing styles | **[INSPECTED]** Local colors include teal `#10454D`, blue `#2D72D2`, light teal backgrounds, cream `#F7F0E3`, dark text `#2F343C`; compact stacks, tabs, drawers, icons and custom widgets. |
| Shipment styles | **[INSPECTED]** Gray panels, blue header icon, orange `#C87619` and purple `#7961DB` callouts, a 300-pixel filter region and tabbed content. |
| Fonts / brand tokens | **UNVERIFIED:** organization-wide typography or brand-token library. Local saved colors are not proof of organization-wide brand tokens. |
| Observed naming | **[INSPECTED]** Business object API names use PascalCase; property APIs mostly lowerCamelCase; backing columns mostly snake_case; inspected action APIs use kebab-case. Generated/example names are less uniform. **UNVERIFIED:** mandatory conventions. |

---

## C. BRANCHING — ISOLATION BOUNDARIES

### Critical finding

**[INSPECTED—documentation] A global branch is not an isolation boundary for every operation.** Editing supported existing resources is isolated, but **creating or deleting non-ontology Foundry resources on a branch affects main**. Ontology entity creation/modification/deletion is the documented exception and remains branch-scoped. Therefore, “a new dataset + a new Workshop module, with absolutely nothing touching main” is **not a guarantee supported by these docs**. :citation[Core concepts / Editing resources]{path="foundry/global-branching/core-concepts" section="Editing resources"}

**[INFERRED]** Your “production untouched” claim must distinguish:

1. Existing production **object data and definitions**.
2. Existing production **pipeline/app configuration**.
3. Shared filesystem/catalog **resource creation and deletion**.

**UNVERIFIED:** a literal zero-change-to-main workflow satisfying all three while creating the requested new non-ontology resources.

### Mechanisms

| Mechanism | Environment evidence and documented scope |
|---|---|
| Global Branching | **[INSPECTED]** Active branches exist and one is associated with the main ontology. **[INSPECTED—documentation]** Global branches coordinate supported application resources. :citation[Integrations / Application-specific documentation]{path="foundry/global-branching/integrations" section="Application-specific documentation"} |
| Pipeline / dataset branches | **[INSPECTED—documentation]** Pipeline Builder supports local pipeline branches and global branches, with configurable input fallback. Dataset Preview can branch historical retained transactions. **UNVERIFIED:** your execution permissions and intended pipeline configuration. :citation[Core concepts / Branches]{path="foundry/pipeline-builder/core-concepts" section="Branches"} :citation[Dataset Preview / Upload files manually]{path="foundry/dataset-preview/overview" section="Upload files manually"} |
| Ontology proposals | **[INSPECTED—documentation]** Current ontology proposals are created as part of Global Branching proposals containing ontology changes. Legacy standalone ontology branches are being sunset and cannot be newly created on Global-Branching-enabled enrollments. :citation[Branching the ontology / Resource protection]{path="foundry/ontologies/branching-ontology" section="Resource protection"} :citation[Ontology proposals [Legacy]]{path="foundry/ontologies/ontology-branches-legacy" section="Ontology proposals [Legacy]"} |

### Documented sequence for one shared branch — not executed

**UNVERIFIED:** an exact enrollment-tested click path for a **brand-new dataset and brand-new module** with no main resource-creation effects. The following is the documented branch workflow and its boundary:

| Step | Documented operation and limitation |
|---|---|
| 1 | **[INSPECTED—documentation]** In Ontology Manager on main, use the branch selector → **Create new branch**, providing title and description. Ontology branching starts from main. :citation[Branching the ontology / Resource protection]{path="foundry/ontologies/branching-ontology" section="Resource protection"} |
| 2 | **[INSPECTED—documentation]** Select the intended ontology at branch creation; it cannot subsequently be changed. Branch ownership does not grant project/resource editing rights. :citation[Branch security / Space]{path="foundry/global-branching/branch-security" section="Space"} |
| 3 | **[INSPECTED—documentation]** Select that same global branch in Pipeline Builder. Inputs can fall back to main where the branch input does not exist. **UNVERIFIED:** exact new-output setup for this demo. :citation[Create a branch]{path="foundry/pipeline-builder/branches-create-a-branch" section="Create a branch"} |
| 4 | **[INSPECTED—documentation]** Save ontology changes on that branch and index the relevant types. New/modified types and edited many-to-many links need branch indexing for testing. :citation[Indexing on a branch / Indexing status]{path="foundry/ontologies/indexing-on-branch" section="Indexing status"} |
| 5 | **[INSPECTED—documentation]** Select the same branch in Workshop, open a module and save changes to add that module to the branch. **Important:** this documents branching module configuration, not branch-private creation of a new resource. :citation[Branching Workshop modules / Resource protection]{path="foundry/workshop/branching-integration" section="Resource protection"} |
| 6 | **[INSPECTED—documentation]** Before testing an action, index **all** object/link types it edits. That includes a generated log type when applicable. If edited resources are not indexed, the action does not apply edits. :citation[Branching action types]{path="foundry/action-types/branching-action-types" section="Branching action types"} |
| 7 | **[INSPECTED—documentation]** View supported resources using the selected branch and visible branch taskbar. A code branch or editor mode alone is not proof of a branched data context. :citation[Core concepts / Editing resources]{path="foundry/global-branching/core-concepts" section="Editing resources"} :citation[Work with data / Production data on a Foundry branch]{path="foundry/pilot/work-with-data" section="Production data on a Foundry branch"} |

### Branch capability answers

**[INSPECTED]** No new branch was created, so none of these capabilities was runtime-tested in this environment.

| Question | Answer | Evidence |
|---|---|---|
| a) New/changed object types indexed and queried? | **YES — documented; environment execution UNVERIFIED.** | Branch indexing makes data available for preview/testing; indexing does not affect main. :citation[Indexing on a branch / Indexing status]{path="foundry/ontologies/indexing-on-branch" section="Indexing status"} |
| b) Workshop previews branch ontology? | **YES — documented; environment execution UNVERIFIED.** | Workshop participates in Global Branching and supports testing actions in branch context. :citation[Branching Workshop modules / Resource protection]{path="foundry/workshop/branching-integration" section="Resource protection"} :citation[Branching action types]{path="foundry/action-types/branching-action-types" section="Branching action types"} |
| c) Actions execute and edits stay on branch? | **YES — documented, with prerequisites.** | Every edited type/link must be branch-indexed. Branch action edits do **not** merge to main. :citation[Branching action types]{path="foundry/action-types/branching-action-types" section="Branching action types"} |
| d) Action log recorded on branch? | **INFERRED YES, conditional; runtime UNVERIFIED.** | Successful actions create log objects; edited object types must be indexed on the branch. I did not find a separate explicit branch-log guarantee or test one. :citation[Action log / Troubleshooting]{path="foundry/action-types/action-log" section="Troubleshooting"} :citation[Branching action types]{path="foundry/action-types/branching-action-types" section="Branching action types"} |
| e) AIP Logic and Evals against branch objects? | **YES — documented; entitlements and execution UNVERIFIED.** | Branched Logic interacts with objects on the same branch; Evals supports selecting a branch and derives it from Logic when run there. :citation[Branching AIP Logic]{path="foundry/logic/branching-logic" section="Branching AIP Logic"} :citation[Run an evaluation suite / Target to test]{path="foundry/aip-evals/run-suite" section="Target to test"} |
| f) Read existing production data while adding new types? | **YES — documented, but not a frozen clone.** | Pipeline inputs can fall back to main. Initial branch indexing can import main user edits **once**; later main edits do not continuously synchronize. Joins depend on actual FK or join-table configuration. **UNVERIFIED:** this demo’s complete data resolution and joins. :citation[Create a branch]{path="foundry/pipeline-builder/branches-create-a-branch" section="Create a branch"} :citation[Indexing on a branch / Indexing status]{path="foundry/ontologies/indexing-on-branch" section="Indexing status"} |

**[INSPECTED—documentation] External side effects are a separate risk:** action webhooks and notifications are disabled on branches by default; functions with external calls fail by default. Overrides can enable the same production endpoint calls as main. Branching does not make those external systems into sandboxes. :citation[Branching action types]{path="foundry/action-types/branching-action-types" section="Branching action types"}

### Evidence of production being untouched

| Evidence item | Discovery status |
|---|---|
| Main vs branch definition comparison | **[INSPECTED—documentation]** Proposal/change views expose configuration differences. **UNVERIFIED:** no demo branch or comparison exists from this session. :citation[Core concepts / Editing resources]{path="foundry/global-branching/core-concepts" section="Editing resources"} |
| Main object counts | **[INSPECTED]** Main aggregate counts are recorded in B. **[INFERRED]** Equal counts alone cannot prove property values were untouched. |
| Same-object before/after read-back | **UNVERIFIED:** no record-level baseline, action or after-state was collected. |
| Dataset history | **[INSPECTED—documentation]** Dataset Preview exposes build/transaction history. **[INFERRED]** That history does not by itself prove no ontology action edits occurred. :citation[Dataset Preview / Upload files manually]{path="foundry/dataset-preview/overview" section="Upload files manually"} |
| Object edit history | **UNVERIFIED:** whether enabled for intended demo objects. **[INSPECTED—documentation]** Action log and full object edit history serve different purposes. :citation[Action log / Troubleshooting]{path="foundry/action-types/action-log" section="Troubleshooting"} |
| Broad statement “production untouched” | **UNVERIFIED:** no pre/post production audit was performed. This session made no requested resource mutations, but that is not evidence about other users’ concurrent activity. |

### Merge, discard, cleanup and timing

- **[INSPECTED—documentation] Merge:** create a proposal, pass rebase/merge checks, obtain required resource approvals, then select **Merge proposal**. Merge changes main; branch action edits are excluded. **No proposal was created here.** :citation[Core concepts / Editing resources]{path="foundry/global-branching/core-concepts" section="Editing resources"} :citation[Branching action types]{path="foundry/action-types/branching-action-types" section="Branching action types"}
- **[INSPECTED—documentation] Discard lifecycle:** a branch owner can close a proposal and archive the branch. Archiving de-indexes branch ontology resources; branch data deletion follows retention rules. Exact enrollment retention settings are **UNVERIFIED**. :citation[Branch security / Space]{path="foundry/global-branching/branch-security" section="Space"} :citation[Core concepts / Editing resources]{path="foundry/global-branching/core-concepts" section="Editing resources"}
- **[INSPECTED—documentation] Cleanup caveat:** removing a resource from the branch returns it to main’s version and can break branched dependents. Deleting non-ontology resources is not branch-private cleanup. Archiving is not proof that newly created shared catalog resources have disappeared. :citation[Core concepts / Editing resources]{path="foundry/global-branching/core-concepts" section="Editing resources"}
- **[INSPECTED—documentation] Rollback limitation:** a partially failed global merge cannot currently be automatically reverted; errors must be resolved and merge retried. **UNVERIFIED:** a complete automatic rollback for the intended multi-resource change. :citation[Core concepts / Editing resources]{path="foundry/global-branching/core-concepts" section="Editing resources"}
- **UNVERIFIED:** typical build/indexing time on this stack.
- **[INSPECTED—documentation] Scale risk:** branch indexing indexes **all data** for the selected type/link; subset indexing is not supported. **[INFERRED]** The approximately 38-million-object recommendation type is therefore a substantial live-demo indexing risk, despite a new fake dataset having at most 2,000 rows. :citation[Indexing on a branch / Indexing status]{path="foundry/ontologies/indexing-on-branch" section="Indexing status"}
- **[INSPECTED—documentation] Potential blockers:** resource permissions, protected-resource approvals, required reviewers, rebase conflicts, indexing errors, and missing branch-indexed action dependencies. **UNVERIFIED:** which policies/reviewers apply to the final demo resources. :citation[Branch security / Space]{path="foundry/global-branching/branch-security" section="Space"} :citation[Branching the ontology / Resource protection]{path="foundry/ontologies/branching-ontology" section="Resource protection"}

---

## D. WRITE / READ-BACK

**[INSPECTED] Existing local evidence:** the inspected pricing-review action performs **ontology property edits** without a function rule in its returned definition. It changes review decision/comment fields, not the underlying price-source dataset.

**[INFERRED] Pattern assessment—not a new action proposal:** ontology edits match the requested “no external system” demonstration more directly than an external webhook. **UNVERIFIED:** the simplest fully executable pattern for your final fake object type, because that type, its edit settings, log and runtime permissions do not yet exist.

| Question | Finding |
|---|---|
| Writeback dataset vs ontology state | **[INSPECTED—documentation]** Action logs are ontology objects; downstream dataset/history views are not interchangeable with ontology edit state. **UNVERIFIED:** a separately materialized writeback dataset and its refresh delay for the intended action. :citation[Action log / Troubleshooting]{path="foundry/action-types/action-log" section="Troubleshooting"} |
| When visible? | **[INSPECTED—documentation]** After an action completes, a subsequent action/query sees its edits. Default batched writes are not visible to reads inside the same execution. **UNVERIFIED:** measured action latency and UI refresh latency here. :citation[Consistency and isolation / Current staged writes behavior]{path="foundry/action-types/consistency-guarantees" section="Current staged writes behavior"} |
| Where visible? | **[INSPECTED—documentation]** A fresh ontology query can read committed state; Workshop supports branch action testing, and configured action-log objects can be displayed in Workshop. **UNVERIFIED:** final object-view configuration and refresh behavior. :citation[Branching action types]{path="foundry/action-types/branching-action-types" section="Branching action types"} :citation[Action Log Timeline / Configuration options]{path="foundry/workshop-widgets/action-log-timeline" section="Configuration options"} |
| Read-back proof obtained now? | **UNVERIFIED:** no write was authorized or executed; consequently no before/action/after proof exists. |

**[INSPECTED—documentation] Failure modes:** missing branch indexing, failed submission criteria, insufficient target/log permissions, invalid property constraints, concurrent-write conflicts, and missing/misconfigured log backing can prevent the intended result. Webhook side effects do not share the ontology transaction’s atomicity. :citation[Branching action types]{path="foundry/action-types/branching-action-types" section="Branching action types"} :citation[Action log / Troubleshooting]{path="foundry/action-types/action-log" section="Troubleshooting"} :citation[Consistency and isolation / Current staged writes behavior]{path="foundry/action-types/consistency-guarantees" section="Current staged writes behavior"}

---

## E. ACTION LOG, AIP EVALS, WORKSHOP STYLING

### Action log

| Topic | Documented behavior / inspected local evidence |
|---|---|
| Enable | **[INSPECTED—documentation]** Ontology Manager → action type → **Capabilities** → **Create action log objects** → enable → **Generate object type**. No enablement was performed. :citation[Action log / Troubleshooting]{path="foundry/action-types/action-log" section="Troubleshooting"} |
| Generated type | **[INSPECTED—documentation]** One log object type per action type, normally named `[Log] <action type name>`, with one object per successful submission and links to edited objects. :citation[Action log / Troubleshooting]{path="foundry/action-types/action-log" section="Troubleshooting"} |
| Required context | **[INSPECTED—documentation]** Action RID, action-type RID/version, UTC timestamp, submitting user and edited-object keys; additional provenance includes side effects/scenarios/reverts as documented. Optional parameter/property snapshots can be configured. :citation[Action log / Troubleshooting]{path="foundry/action-types/action-log" section="Troubleshooting"} |
| Local example schema | **[INSPECTED]** The loaded example exposes `actionRid`, `actionTriggerer`, `actionSummary`, `actionTimestamp`, `actionTypeRid`, `actionTypeVersion`, `status` and `exampleRouteAlert[]`. |
| Display | **[INSPECTED—documentation]** Action Log Timeline takes an edited-object set, selected log object types and properties to display. The Comments widget can also include action logs. :citation[Action Log Timeline / Configuration options]{path="foundry/workshop-widgets/action-log-timeline" section="Configuration options"} :citation[Action log / Troubleshooting]{path="foundry/action-types/action-log" section="Troubleshooting"} |
| Caveats | **[INSPECTED—documentation]** Successful actions only; no failure logging here, no historical backfill, and log access is part of action permissions. The log timestamp is not the exact moment query visibility begins. :citation[Action log / Troubleshooting]{path="foundry/action-types/action-log" section="Troubleshooting"} |

### AIP Evals

| Topic | Finding |
|---|---|
| Local readiness | **UNVERIFIED:** usable suite, target function, selected model, project imports and run authorization. |
| Suite structure | **[INSPECTED—documentation]** A suite comprises target function(s), typed test-case inputs/expected values, input mappings and evaluators. Tests may be manual or object-set-backed. :citation[Create an evaluation suite / Add an evaluator]{path="foundry/aip-evals/create-suite" section="Add an evaluator"} |
| Supported evaluators | **[INSPECTED—documentation]** Exact Boolean/string/numeric/temporal/object matches and array variants; regex; keyword checks; string length; Levenshtein distance; numeric/temporal ranges; object-set membership/size; generic exact match; ROUGE; LLM-as-judge; ontology-edits LLM-as-judge; custom published evaluator functions returning Boolean/numeric metrics. :citation[Create an evaluation suite / Add an evaluator]{path="foundry/aip-evals/create-suite" section="Add an evaluator"} |
| CSV import | **UNVERIFIED:** direct CSV test-case import. The inspected creation documentation establishes manual and object-set-backed cases, not a CSV import button. |
| Branch selection | **[INSPECTED—documentation]** Run configuration can target a branch; runs launched from Logic derive its branch. :citation[Run an evaluation suite / Target to test]{path="foundry/aip-evals/run-suite" section="Target to test"} |
| Run sizing | **[INSPECTED—documentation]** 1–100 iterations; up to 15,000 test-case executions per full run; default/max parallelism 10. These are documented limits, not this stack’s measured throughput. :citation[Run an evaluation suite / Target to test]{path="foundry/aip-evals/run-suite" section="Target to test"} |
| Audience visibility | **[INSPECTED—documentation]** Project-scoped runs require imports and expose appropriately marked results to project viewers; user-scoped results are visible only to the executing user for 24 hours. :citation[Run an evaluation suite / Target to test]{path="foundry/aip-evals/run-suite" section="Target to test"} |
| “Short” eval time / credits | **UNVERIFIED:** no target/model/token payload/run was established. No seconds-or-credits estimate can be justified. |
| Model | **UNVERIFIED:** Evals does not establish a single automatic model for this demo. The target’s model and any LLM judge model remain unspecified. |
| Single-prompt app + action + log + eval | **UNVERIFIED:** this combined end-to-end generation workflow was not tested, and no prompt is supplied during this discovery-only step. |

### Workshop styling

| Capability | Finding |
|---|---|
| Layout | **[INSPECTED—documentation]** Rows, columns, tabs, flow, toolbars, loops, drawers and modals; conditional visibility and variable-driven layouts are documented. :citation[Layouts / Style formatting]{path="foundry/workshop/concepts-layouts" section="Style formatting"} |
| Headers / sections | **[INSPECTED—documentation]** Header titles, icons/images, orientation and colors; section-header formats; page/section/widget backgrounds; borders/shadows; padding. :citation[Layouts / Style formatting]{path="foundry/workshop/concepts-layouts" section="Style formatting"} |
| Themes / reusable colors | **[INSPECTED—documentation]** Saved colors are module-scoped, can have separate light/dark values, and propagate to referencing components. **UNVERIFIED:** organization-wide theme/brand tokens. :citation[Used colors / Saved colors]{path="foundry/workshop/used-colors" section="Saved colors"} |
| Variables | **[INSPECTED]** Both inspected modules use Workshop variables; the pricing definition includes variable-driven configuration. |
| Conditional formatting | **[INSPECTED]** Recommendation properties contain configured intent colors for readiness/confidence values; the pricing application has conditional-format configuration. |
| Native arbitrary CSS / font replacement | **UNVERIFIED:** a supported native-Workshop arbitrary stylesheet or global custom-font mechanism. Slate CSS documentation was not treated as Workshop evidence. |
| Custom widgets | **[INSPECTED]** Custom widget sets are used in the pricing app. **[INSPECTED—documentation]** Custom widget code/styles can be developed and previewed; first publication is required before a new widget can be selected in Workshop. :citation[Develop and preview a widget set / Theming]{path="foundry/custom-widgets/development" section="Theming"} |
| Custom-widget restrictions | **[INSPECTED—documentation]** Restrictive CSP blocks external requests; persistent browser storage APIs, shared workers and service workers are unsupported. Supported Foundry API access is distinct from unrestricted network access. :citation[Develop and preview a widget set / Theming]{path="foundry/custom-widgets/development" section="Theming"} |
| Standalone OSDK/React alternative permitted? | **UNVERIFIED:** your organizational permission to register, deploy and screen-share one. Existing widgets do not establish approval for a new standalone application. |

---

## F. WHAT IS KNOWN FOR THE FAKE-DATASET HANDOFF

### Ingest and data constraints

| Topic | Finding |
|---|---|
| Preferred ingest path | **UNVERIFIED / not selected:** no recommendation is made during this no-proposal step. CSV upload, Pipeline Builder generation and transforms have different evidence below. |
| Existing ingestion/transform convention | **[INSPECTED]** Main pricing sources include Python/Polars transforms with explicit primary-key checks and region unions. |
| Pipeline Builder notional data | **[INSPECTED—documentation]** Generated manual tables support **1–1,000 rows** per generation, including foreign-key generation from another dataset. Lightweight/faster-pipeline restrictions apply. **UNVERIFIED:** availability in the exact pipeline mode you will use. :citation[Automatically generate input data]{path="foundry/pipeline-builder/datasets-generated" section="Automatically generate input data"} |
| CSV / JSON | **[INSPECTED—documentation]** Dataset Preview can infer schemas for CSV and JSON and exposes parsing/encoding options. **UNVERIFIED:** upload size limit and comprehensive accepted-format list for your chosen ingestion surface. :citation[Dataset Preview / Upload files manually]{path="foundry/dataset-preview/overview" section="Upload files manually"} |
| CSV encoding | **[INSPECTED—documentation]** The Pipeline Builder CSV parser documents UTF-8, UTF-16 variants, ASCII, ISO-8859-1 and Windows-31J. This is parser-specific, not a universal upload guarantee. :citation[Extract rows from a CSV file / Declared arguments]{path="foundry/pb-functions-transform/parseCsvV1" section="Declared arguments"} |
| Date/timestamp format | **UNVERIFIED:** one universal enrollment import format. **[INSPECTED—documentation]** Manual-entry tables document dates as `mm/dd/yyyy` and timestamps with time, while allowing additional timestamp formats. Final CSV parsing configuration must be explicit. :citation[Add datasets / Manually enter data in Pipeline Builder]{path="foundry/pipeline-builder/datasets-add" section="Manually enter data in Pipeline Builder"} |
| Null handling | **[INSPECTED]** Existing transforms use typed nulls for unavailable regional fields. **UNVERIFIED:** intended CSV null token and coercion rules. |
| PK rules | **[INSPECTED—documentation]** OSv2 requires unique keys; duplicate keys within a batch dataset transaction fail indexing. Unsupported PK types include floating-point/decimal, arrays and geospatial/time-series types. **UNVERIFIED:** storage-version/configuration details for a not-yet-created fake type. :citation[Data restrictions / Primary keys and uniqueness]{path="foundry/object-indexing/data-restrictions" section="Primary keys and uniqueness"} |
| Bad-value exceptions | **[INSPECTED—documentation]** OSv2 rejects empty strings, NaN/infinities and arrays containing null elements. Deliberately duplicated PKs are an indexing failure case, not automatically a usable exception-queue record. :citation[Data restrictions / Primary keys and uniqueness]{path="foundry/object-indexing/data-restrictions" section="Primary keys and uniqueness"} |
| Can I generate synthetic data? | **[INFERRED]** A subsequent authorized build could use code or documented notional-data generation. **[INSPECTED]** No synthetic data was generated here. Reliability of a specific implementation is **UNVERIFIED**. |

### Candidate NEW datasets

**Not proposed, to honor your discovery-only instruction.** No dataset names, columns, row designs, actions or exception policies have been invented.

**[INSPECTED] Existing concepts available to a later designer:** Customer, Master Customer, Product SKU, Vendor, Pricing Recommendation, Invoice Header/Item and Shipment, with the inspected join fields in B.

**UNVERIFIED:** which business story you want, whether production-key references are approved, and whether the demo must be fully synthetic or may display production-linked context.

### Existing keys

| Item | Finding |
|---|---|
| Customer joins | **[INSPECTED]** Existing links use Customer’s `primaryKey_`; the backing column is `primary_key`. Related types commonly use `customer_pk`. |
| SKU joins | **[INSPECTED]** Existing links use Product SKU’s `primaryKey_`; related types commonly use `product_sku_pk`. |
| Master-customer join | **[INSPECTED]** Customer `master_customer_pk` targets Master Customer’s primary key. |
| Vendor join | **[INSPECTED]** Product SKU `vendor_pk` targets Vendor’s primary key. |
| Key construction | **[INSPECTED]** A loaded helper joins a region string and source ID with `-`; loaded US customer code invokes it for Customer and Master Customer references. |
| 10–20 example production keys | **Not disclosed.** No production keys were sampled or classified as safe. |
| Safe sampling status | **UNVERIFIED:** approval to sample/export keys. **[INFERRED]** A key-only sample reviewed within the existing access-controlled environment would expose less than full records, but keys must not be assumed non-sensitive or anonymized. No sample was created. |
| “Fake data” with production links | **[INFERRED]** Fake rows referencing real objects are not an entirely synthetic context; linked titles/properties may expose production information. Screen-sharing approval remains **UNVERIFIED**. |

---

## G. RISKS & WHAT IS NEEDED FROM YOU

### Top five live-demo risks identified

| Rank | Risk | Evidence |
|---:|---|---|
| 1 | Overstating branch isolation | **[INSPECTED—documentation]** New/deleted non-ontology resources affect main; enabled external side effects can still hit production systems. :citation[Core concepts / Editing resources]{path="foundry/global-branching/core-concepts" section="Editing resources"} :citation[Branching action types]{path="foundry/action-types/branching-action-types" section="Branching action types"} |
| 2 | Permissions differ across ontology, projects and applications | **[INSPECTED]** Ontology Editor is present, but the pricing project is Viewer and the named Sandbox installation is Viewer. **UNVERIFIED:** the complete intended authoring/execution permission chain. |
| 3 | Branch indexing consumes the live session | **[INSPECTED]** Pricing Recommendation has roughly 38 million visible objects. **[INSPECTED—documentation]** Branch indexing cannot select a subset. **UNVERIFIED:** indexing duration. :citation[Indexing on a branch / Indexing status]{path="foundry/ontologies/indexing-on-branch" section="Indexing status"} |
| 4 | Action succeeds incompletely for the intended proof, or cannot run | **[INFERRED]** Missing log indexing, invalid criteria, permissions or incorrect UI branch context could invalidate the write/read-back demonstration. **UNVERIFIED:** no rehearsal exists. |
| 5 | AI-generation/eval segment is unavailable or unpredictable | **UNVERIFIED:** Logic/Evals/Chatbot entitlements, combined single-prompt generation, model invocation, actual rate limits, run duration and credits. |

### Information and decisions needed

1. **UNVERIFIED — ontology selection:** confirm the main TD SYNNEX ontology is the intended showcase, rather than the separate Sandbox ontology.
2. **UNVERIFIED — meaning of “untouched”:** confirm whether shared catalog/resource creation is allowed, while existing production data/configuration remains unchanged.
3. **UNVERIFIED — approved location:** identify an approved writable demo project/folder. Owner access was inspected in two existing learning projects, but approval to use them was not.
4. **UNVERIFIED — audience authorization:** obtain the applicable screen-sharing, synthetic-data, production-key and demo-account policy decisions.
5. **UNVERIFIED — feature access:** establish Logic, Evals, model invocation and any Developer Console/OSDK permissions needed for the selected segment.
6. **UNVERIFIED — approval path:** identify resource owners, protected-resource policies, required reviewers and whether any merge is actually intended.
7. **UNVERIFIED — discovery completeness:** authorize/identify the desired scope for the remaining 82 object definitions, 107 action definitions, ontology-wide links, shared properties/value types and application dependencies.
8. **UNVERIFIED — design authorization:** clarify whether “do not propose anything” applies only to platform proposal submission or also to dataset/design recommendations. I treated it as both.

### Five-line summary
**[INSPECTED] Ready:** read-only access to the main ontology, selected schemas, two applications, aggregate counts and existing branch metadata is established.  
**[INSPECTED] Access:** Ontology Editor and two Owner-access learning projects were found; the pricing project and named Sandbox installation are Viewer-access.  
**[INSPECTED—documentation] Isolation caveat:** branch ontology edits are isolated, but creating/deleting non-ontology resources can affect main.  
**UNVERIFIED:** action/read-back, branch logging, indexing duration, AI generation, Evals execution, model limits, credits and screen-sharing approval.  
**[INSPECTED] Not performed:** no branch, fake dataset, app, action, log, eval, build, edit, deletion or proposal was created or executed.