# Sales Opportunity Intelligence & Customer Benchmarking

**Oluwaseyi Oginni | Business Intelligence Engineering Portfolio**

## Live Interactive Dashboard

[Explore the interactive Tableau dashboard](https://public.tableau.com/views/sales-opportunity-intelligence/DB01-AccountBenchmarking)

Explore three dynamic customer benchmarking scenarios, identify sales recovery and new penetration opportunities, and interact with portfolio coverage and prioritized sales recommendations.

No Tableau installation is required. All data is synthetic and used for demonstration purposes.

Independent recreation of a solution originally implemented in March 2025. Portfolio recreation completed in December 2026 using synthetic data. Release candidate; interactive verification and confidentiality review remain pending.

## Business problem
Sales teams need to identify products an account or corporate customer does not currently purchase, but comparable peers do. Historical purchases distinguish recovery from new penetration opportunities. Peer demand supports prioritization rather than a guaranteed sales forecast.

## Solution
Three benchmarking scenarios are delivered through two dashboards: within-customer account comparisons, within-division account comparisons, and between-customer consolidated comparisons. Tableau Prep builds a complete product-account scaffold and joins historical sales. Tableau Desktop evaluates dynamic peer populations, product coverage, opportunity classification and dense ranking using parameters, conditional aggregation and FIXED LOD expressions.

![Account benchmarking](dashboards/screenshots/account-benchmarking.png)

![Between-customer benchmarking](dashboards/screenshots/customer-benchmarking.png)

## Architecture
![Solution architecture](architecture/solution-architecture.svg)

## Technical scope
- 3 synthetic input datasets; 22,256 transactions, 48 products, 60 accounts, 12 corporate customers and 4 divisions.
- 2,880 analytical records, 25 output columns, 91 documented Tableau calculations and 4 parameters.
- 18 production worksheets, 4 QA worksheets, 2 production dashboards and 1 QA dashboard.
- Chart filter action, customer parameter action, navigation and contextual user guidance.
- Tableau Desktop 2025.1.21, Tableau Prep Builder, Python-generated synthetic data and GitHub.

## Reproduce
Open `dashboards/sales-opportunity-intelligence.twbx` in a compatible Tableau Desktop installation. The packaged workbook includes the processed CSV. Open `src/sales-opportunity-preparation.tflx` in Tableau Prep Builder, verify source connections, choose a local output path and run the flow. Unpackaged definitions may need reconnection. Install the optional palette by merging reviewed entries from `assets/themes/Preferences.tps` into your personal Tableau Repository preferences (back up first).

## Documentation
- [Business requirements](docs/business-requirements.md)
- [Data pipeline](docs/data-pipeline.md)
- [Data dictionary](docs/data-dictionary.md)
- [Calculation catalog](docs/calculation-catalog.md)
- [Validation results](docs/validation-results.md)
- [Dashboard design standards](docs/dashboard-design-standards.md)
- [User guide](docs/user-guide.md)

## Limitations and attribution
The demo uses fixed fiscal years FY2025 and FY2026. Peer benchmarks are observed unit volumes, not forecasts. No production financial impact is claimed. The original implementation and ongoing modernization initiative are distinct from this independent recreation. See [confidentiality](CONFIDENTIALITY.md) and [contributions](CONTRIBUTIONS.md).
