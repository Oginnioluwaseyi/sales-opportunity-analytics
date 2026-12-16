# Tableau Prep implementation guide

1. Start a new local flow; connect to the three CSVs in data/raw. Set IDs to string, sale_date to Date, units to Number (whole). Verify unique master keys and no missing keys.
2. Filter transactions to 2024-10-01 through 2026-09-30 inclusive. Create Fiscal Year: `IF DATEPART('month',[sale_date]) >= 10 THEN DATEPART('year',[sale_date])+1 ELSE DATEPART('year',[sale_date]) END`.
3. Create CY contribution: `IF [Fiscal Year]=2026 THEN [units] ELSE 0 END`; PY contribution similarly for 2025. Create row count field `1`.
4. Branch A: filter FY2026, aggregate SUM(units) by product_id, create opportunity_rank by descending total units and ascending product_id using a row number calculation (use Prep rank/row number editor; version-dependent syntax). Join products on product_id. Add scaffold_key = 1.
5. Branch B: customers master, verify one row per account_id, add scaffold_key = 1.
6. Inner join A and B on scaffold_key, remove both join keys. Verify 2,880 rows.
7. Branch C: aggregate CY contribution, PY contribution and row count by account_id and product_id. Rename sums cy_units, py_units and historical_count.
8. Left join scaffold to C on account_id AND product_id. Verify row count unchanged. Remove duplicate join fields. Before null replacement, derive history_status from ISNULL(historical_count) (No Historical Purchase vs Historical Purchase).
9. Replace null cy_units and py_units with zero using IFNULL. Derive current_status: `IF [cy_units]>0 THEN "Currently Purchased" ELSE "Sales Opportunity" END`.
10. Output CSV or Hyper to data/processed (create folder locally). Save the independently built flow under src. Compare results with the reference CSV; do not connect the dashboard to reference output as if it were your own Prep result.

Use relative/local fictional file paths where feasible; inspect packaged flows and metadata before upload.
