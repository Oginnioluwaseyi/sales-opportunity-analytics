# Data dictionary

Grain: one product × account. Source inputs: products (48), customers (60), sales transactions (22,256). Output: 2,880 rows × 25 columns.

| CSV field | Observed dtype | Nulls | Definition |
|---|---|---:|---|
| Product Account Key | object | 0 | Composite account and product key |
| Sales Variance % | float64 | 937 | CY minus PY divided by PY; null when PY is zero |
| Sales Variance | int64 | 0 | CY minus PY units |
| Opportunity Type | object | 0 | Prep history classification; not dynamic peer classification |
| Purchasing Status | object | 0 | CY purchase presence |
| Purchased Flag | int64 | 0 | 1 when currently purchased |
| Opportunity Flag | int64 | 0 | 1 when no CY purchase |
| CY Sales Units | float64 | 671 | Nullable historical aggregate FY2026 |
| CY Units | int64 | 0 | Zero-filled CY Sales Units |
| PY Sales Units | float64 | 671 | Nullable historical aggregate FY2025 |
| PY Units | int64 | 0 | Zero-filled PY Sales Units |
| Historical Transaction Count | float64 | 671 | Nullable count of joined historical transactions |
| Product CY Sales | int64 | 0 | Global product CY volume |
| product_id | object | 0 | Product identifier |
| product_name | object | 0 | Synthetic product label |
| product_group | object | 0 | Product grouping |
| label_type | object | 0 | Product label category |
| account_id | object | 0 | Account identifier |
| account_name | object | 0 | Synthetic account label |
| corporate_id | object | 0 | Corporate customer identifier |
| corporate_name | object | 0 | Synthetic corporate label |
| division | object | 0 | Sales division |
| region | object | 0 | Geographic grouping; not a benchmarking scope |
| sales_team | object | 0 | Sales team grouping |
| Opportunity Rank | int64 | 0 | Global dense product sales rank, not dynamic opportunity rank |
