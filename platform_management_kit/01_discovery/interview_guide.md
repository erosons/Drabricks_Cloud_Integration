# Discovery interview guide

Allow 45–60 minutes per session and take two people (one leads, one takes notes). Put
findings straight into `registers/raid_register.csv` (risks, assumptions, issues, dependencies),
`slo_register.csv` (candidate SLIs) and `data_product_register.csv`. Write facts that can be
checked in the evidence register. Don't attribute quotes to individuals.

## Opening (every session, 5 min)
- Explain the purpose: to understand the platform as it is today before changing anything.
- Ask what a good outcome of this engagement would look like for them in 90 days.

## Executive sponsor / Director
1. What business outcomes is the platform accountable for this year? How are they measured?
2. Which three decisions do you need from this engagement, and by when?
3. Who has final say on architecture, security exceptions, spend and production change?
4. What's the platform budget, and what spend trend worries you?
5. What failed or stalled before, and why?
6. Which programs depend on the platform (migrations, AI initiatives, regulatory deadlines)?

## Platform engineering
1. Walk me through how a new workspace, catalog, job and user get created today. What's automated?
2. Which Terraform or bundle repos exist? Who owns the state, and where do pipelines run?
3. What's built by hand that should be code? What breaks after a manual change?
4. Which cluster policies, runtimes and access modes are standard? Where are the exceptions?
5. What are the top three recurring incidents? How are they detected and who gets paged?
6. Where are the runbooks? When was recovery last tested?
7. Which platform limits or quotas have you hit (IP space, warehouses, API rate limits)?

## Security / IAM / network
1. How do identities flow (Entra ID → SCIM → account groups)? Who approves admin access?
2. Which service principals run production? How are credentials issued and rotated?
3. Are personal access tokens allowed? What's the policy and the reality?
4. What are the network patterns: VNet injection, secure cluster connectivity, private link (front-end/back-end), serverless NCC, storage firewalls?
5. Which audit logs reach the SIEM? Which detections exist, and when were they last tested?
6. What data classifications apply (PII, MNPI, trading, regulatory)? How are they enforced: row filters, masks, ABAC, separate catalogs?
7. What are the open audit findings or exceptions, and when do they expire?

## FinOps / finance
1. How is Databricks spend charged back or shown back today? Which tags are mandatory?
2. What's the commit / contract (DBCU, rates, renewal date)?
3. Which budgets and alerts exist, and who acts on them?
4. Which spend spikes are known, and were they ever explained?

## Data domain teams (3–5 teams)
1. Which data products do you own? Who consumes them, and how (BI, API, Genie, sharing)?
2. Describe a typical pipeline: source → ingestion → layers → serving. What tools and patterns do you use?
3. What freshness and quality do consumers expect? How do you know when you miss it?
4. How do you promote code dev → prd? How long does a change take to reach production?
5. Which source systems are hardest (volume, CDC, schema drift, access)?
6. If you could fix one thing about the platform, what would it be?

## Migration / modernization program (if in scope)
1. Which legacy systems are in scope (databases, ETL, reports)? What's the decommission target?
2. How is the work sliced (by domain, consumer or source)? What's the cutover approach?
3. How will parity be proven (row counts, financial totals, KPIs) and who signs off?
4. What's the parallel-run window, and who carries the dual-running cost?
5. Which downstream consumers must not break (trading, settlement, billing, regulatory reports)?

## Close (every session, 5 min)
- Read back the top three issues and any decisions they're waiting on.
- Ask who else you should talk to, and which documents or dashboards you should see.
