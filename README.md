# Sales Opportunity Intelligence & Customer Benchmarking

**Oluwaseyi Oginni | Business Intelligence Engineering Portfolio**

## Live Interactive Dashboard

[Explore the interactive Tableau dashboard](https://public.tableau.com/views/sales-opportunity-intelligence/DB01-AccountBenchmarking)

Explore three dynamic customer benchmarking scenarios, identify sales recovery and new penetration opportunities, and interact with portfolio coverage and prioritized sales recommendations.

No Tableau installation is required. All data is synthetic and used for demonstration purposes.

| Project Information | Details |
|---|---|
| Original Implementation | March 2025 |
| Independent Portfolio Recreation | December 2026 |
| Project Category | Enterprise Business Intelligence |
| Business Domain | Sales & Commercial Analytics |
| Development Role | Primary Developer |
| Portfolio Status | Published |
| Data Classification | Synthetic |

## Business Problem

Sales teams need a systematic approach to identifying products that an account or corporate customer does not currently purchase but comparable peers do.

Without a structured benchmarking solution, identifying untapped sales opportunities across complex customer hierarchies and product portfolios can require significant manual analysis.

Historical purchasing behavior distinguishes recovery opportunities from new penetration opportunities, while demonstrated peer demand provides a measurable basis for commercial prioritization.

Peer purchasing benchmarks support decision-making rather than representing guaranteed future sales.

## Business Objectives

- Identify untapped product purchasing opportunities.
- Benchmark purchasing behavior across customer hierarchies.
- Identify previously purchased products with recovery potential.
- Discover new product penetration opportunities.
- Measure customer product portfolio coverage.
- Prioritize sales opportunities using demonstrated peer demand.
- Enable self-service commercial analytics through interactive dashboards.

## Enterprise Context

The original solution was implemented in March 2025 within an enterprise data and analytics environment, leveraging SAP ERP/ECC sales data, Snowflake, Qlik Attunity, Tableau Prep, Tableau Desktop and Tableau Server.

This independent portfolio recreation preserves the core business problem and analytical methodology while replacing proprietary enterprise data sources with Python-generated synthetic datasets.

The recreation introduces enhanced analytical modeling, dynamic peer selection, opportunity classification, data validation, interactive dashboard actions and comprehensive technical documentation.

No proprietary enterprise datasets, credentials, internal infrastructure details or confidential business information are intentionally included in this portfolio recreation.

## Technology Stack

| Architecture Layer | Original Enterprise Implementation | Independent Portfolio Recreation |
|---|---|---|
| Source Systems | SAP ERP/ECC | Synthetic CSV datasets |
| Data Integration | Qlik Attunity | Python-generated datasets and Tableau Prep |
| Data Platform | Snowflake | File-based analytical data model |
| Data Transformation | Tableau Prep | Tableau Prep |
| Analytical Modeling | Tableau | Tableau |
| Business Intelligence | Tableau Desktop | Tableau Desktop |
| Deployment | Tableau Server | Tableau Public |
| Version Control | Not disclosed | GitHub |
| Technical Documentation | Not disclosed | Markdown and SVG |

## Solution Overview

The solution delivers three customer benchmarking scenarios across two interactive dashboards.

### Benchmarking Scenarios

| Scenario | Analytical Grain | Comparison Population |
|---|---|---|
| Within-Customer Benchmarking | Customer Account | Other accounts belonging to the same corporate customer |
| Within-Division Benchmarking | Customer Account | Other accounts operating within the same sales division |
| Between-Customer Benchmarking | Corporate Customer | Other consolidated corporate customers |

Tableau Prep constructs a complete product-account scaffold and integrates historical sales activity at the appropriate analytical grain.

Tableau Desktop evaluates dynamic peer populations, product coverage, opportunity classification and prioritization using parameters, conditional aggregation, FIXED Level of Detail expressions and dense ranking.

## Dashboard 01 - Account Benchmarking

Provides account-level commercial analysis through dynamic within-customer and within-division benchmarking.

### Key Capabilities

- Dynamic account selection.
- Corporate and division comparison scopes.
- Current-year and prior-year sales analysis.
- Product portfolio coverage assessment.
- Recovery and new penetration opportunity classification.
- Peer purchasing penetration and volume benchmarks.
- Dynamic Top N opportunity prioritization.
- Interactive product group filtering.

![Account Benchmarking Dashboard](dashboards/screenshots/account-benchmarking.png)

## Dashboard 02 - Between-Customer Benchmarking

Provides consolidated corporate customer analysis by comparing purchasing behavior across eligible corporate customers.

### Key Capabilities

- Dynamic corporate customer selection.
- Consolidated customer sales performance.
- Customer product portfolio coverage.
- Cross-customer product adoption analysis.
- Peer-supported opportunity identification.
- Interactive customer selection through parameter actions.
- Prioritized corporate customer sales opportunities.

![Between-Customer Benchmarking Dashboard](dashboards/screenshots/customer-benchmarking.png)

## Opportunity Classification

| Classification | Business Definition |
|---|---|
| Currently Purchased | Product purchased by the selected entity during the current fiscal year |
| Recovery Opportunity | Product purchased in the prior year but not in the current year, with demonstrated current-year peer demand |
| New Penetration Opportunity | Product not purchased in either analyzed fiscal year, with demonstrated current-year peer demand |
| No Peer Demand | Product not currently purchased by the selected entity and without demonstrated current-year demand among eligible peers |

Opportunities are prioritized using current-year peer purchasing volumes.

Volume benchmarks represent average current-year sales units among eligible peers purchasing the corresponding product.

## Solution Architecture

The architecture below represents the independently recreated, reproducible portfolio implementation rather than the original proprietary enterprise infrastructure.

![Solution Architecture](architecture/solution-architecture.svg)

## Data Engineering

The Tableau Prep pipeline integrates three synthetic source datasets:

- Product master data.
- Customer account and hierarchy data.
- Historical sales transactions.

The transformation pipeline includes:

- Source data preparation and standardization.
- Fiscal year classification.
- Current-year and prior-year sales contributions.
- Product-level sales aggregation and ranking.
- Customer hierarchy preparation.
- Product-account cross-join scaffolding.
- Historical sales aggregation.
- Left-join integration with the analytical scaffold.
- Null normalization and purchasing classification.
- Analytical dataset generation.

The resulting dataset provides a complete product-account analytical grain, including combinations without historical sales activity.

This enables the identification of purchasing gaps that would otherwise be absent from transaction-only datasets.

## Technical Scope

| Component | Quantity |
|---|---:|
| Synthetic Source Datasets | 3 |
| Historical Sales Transactions | 22,256 |
| Products | 48 |
| Customer Accounts | 60 |
| Corporate Customers | 12 |
| Sales Divisions | 4 |
| Analytical Records | 2,880 |
| Analytical Output Fields | 25 |
| Documented Tableau Calculations | 91 |
| Tableau Parameters | 4 |
| Production Worksheets | 18 |
| Quality Assurance Worksheets | 4 |
| Production Dashboards | 2 |
| Quality Assurance Dashboards | 1 |
| Benchmarking Scenarios | 3 |
| Chart-Driven Dashboard Actions | 2 |

Development Environment:

- Tableau Desktop 2025.1.21
- Tableau Prep Builder
- Python
- GitHub
- Tableau Public

## Analytical Engineering

The solution demonstrates the application of advanced analytical engineering techniques, including:

- Parameter-driven analytical modeling.
- Dynamic peer population selection.
- FIXED Level of Detail expressions.
- Conditional aggregation.
- Distinct-count calculations.
- Product-account scaffolding.
- Fiscal year comparison logic.
- Dynamic opportunity classification.
- Dense ranking and Top N prioritization.
- Peer penetration and volume benchmarking.
- Dynamic KPI formatting.
- Filter and parameter actions.
- Calculation dependency management.
- Documented calculation definitions and business rules.

## Data Quality & Validation

Independent programmatic validation was performed against the synthetic source transactions and generated analytical output.

Validation activities included:

- Product-account grain uniqueness.
- Product-account scaffold completeness.
- Current-year sales reconciliation.
- Prior-year sales reconciliation.
- Master data key reconciliation.
- Null and nonnegative sales validation.
- Sales variance reconciliation.
- Purchasing status validation.
- Opportunity flag validation.
- Packaged workbook data consistency.

All 11 programmatic validation checks passed.

The solution also includes dedicated Tableau quality assurance worksheets and a QA dashboard for analytical reconciliation and diagnostic inspection.

See [Validation Results](docs/validation-results.md) for the documented evidence and scope of validation.

## Repository Structure

```text
sales-opportunity-analytics/
|
|-- architecture/
|   |-- README.md
|   `-- solution-architecture.svg
|
|-- assets/
|   `-- themes/
|       `-- Preferences.tps
|
|-- dashboards/
|   |-- sales-opportunity-intelligence.twbx
|   `-- screenshots/
|       |-- account-benchmarking.png
|       `-- customer-benchmarking.png
|
|-- data/
|   |-- raw/
|   |   |-- customers.csv
|   |   |-- products.csv
|   |   `-- sales_transactions.csv
|   |-- processed/
|   |   `-- sales_opportunity_output.csv
|   `-- expected/
|       `-- opportunity_reference.csv
|
|-- docs/
|   |-- business-requirements.md
|   |-- calculation-catalog.md
|   |-- dashboard-design-standards.md
|   |-- data-dictionary.md
|   |-- data-pipeline.md
|   |-- release-checklist.md
|   |-- user-guide.md
|   `-- validation-results.md
|
|-- src/
|   |-- generate_synthetic_data.py
|   `-- sales-opportunity-preparation.tflx
|
|-- tests/
|   `-- validation-plan.md
|
|-- .gitignore
|-- CONFIDENTIALITY.md
|-- CONTRIBUTIONS.md
`-- README.md
```

The repository structure above highlights the principal technical deliverables.

## Reproduce the Solution

### Option 1 - Interactive Online Demonstration

Access the published solution through Tableau Public:

[Launch Interactive Dashboard](https://public.tableau.com/views/sales-opportunity-intelligence/DB01-AccountBenchmarking)

No software installation is required.

### Option 2 - Tableau Desktop

1. Clone or download this repository.
2. Open `dashboards/sales-opportunity-intelligence.twbx` using a compatible Tableau Desktop installation.
3. Review the analytical model, calculated fields and interactive dashboards.
4. Explore the benchmarking scenarios using the available parameters and filters.

The packaged workbook includes its supporting analytical dataset.

### Option 3 - Tableau Prep Builder

1. Open `src/sales-opportunity-preparation.tflx` in a compatible Tableau Prep Builder installation.
2. Verify the embedded synthetic source connections.
3. Configure a valid local output destination.
4. Run the flow to regenerate the analytical dataset.
5. Compare the generated output against the provided reference and validation documentation.

### Optional - Custom Design Palette

The custom Tableau color palettes are available in:

`assets/themes/Preferences.tps`

Back up your existing Tableau preferences before merging the reviewed palette definitions into your personal Tableau Repository.

## Technical Documentation

| Document | Description |
|---|---|
| [Business Requirements](docs/business-requirements.md) | Business objectives and analytical scope |
| [Data Pipeline](docs/data-pipeline.md) | Tableau Prep transformations and data engineering methodology |
| [Data Dictionary](docs/data-dictionary.md) | Analytical field definitions and data model |
| [Calculation Catalog](docs/calculation-catalog.md) | Tableau calculations, formulas and descriptions |
| [Validation Results](docs/validation-results.md) | Independent data validation and reconciliation evidence |
| [Dashboard Design Standards](docs/dashboard-design-standards.md) | Reusable visual and interaction design standards |
| [User Guide](docs/user-guide.md) | Dashboard functionality and business interpretation |
| [Validation Plan](tests/validation-plan.md) | Analytical and functional testing framework |
| [Confidentiality](CONFIDENTIALITY.md) | Data protection and disclosure |
| [Contributions](CONTRIBUTIONS.md) | Project ownership and technical contributions |

## Business Value

The solution demonstrates how structured customer benchmarking and historical purchasing analysis can support:

- Commercial growth strategy.
- Sales opportunity identification.
- Customer account planning.
- Product penetration analysis.
- Customer portfolio optimization.
- Sales recovery initiatives.
- Data-driven commercial prioritization.
- Self-service business intelligence.

The portfolio demonstrates analytical capabilities and potential business applications. No production revenue uplift or realized financial impact is claimed.

## Limitations & Attribution

The portfolio recreation uses synthetic datasets and fixed fiscal years FY2025 and FY2026.

Peer benchmarks represent observed purchasing volumes within the synthetic dataset rather than forecasts or guaranteed future sales.

The original enterprise implementation, this independent portfolio recreation and any subsequent modernization initiative are distinct projects.

Enterprise technologies are referenced to provide professional implementation context. The publicly available Tableau workbook does not connect to proprietary SAP or Snowflake environments.

Programmatic data validation has been completed. Tableau runtime behavior and public-release checks are documented separately.

See [Confidentiality](CONFIDENTIALITY.md) and [Contributions](CONTRIBUTIONS.md) for additional information.

---

**Oluwaseyi Oginni**

Business Intelligence Engineer | Tableau Certified Data Analyst

Enterprise Analytics | Data Engineering | BI Modernization | Intelligent Automation

[GitHub Profile](https://github.com/oginnioluwaseyi)