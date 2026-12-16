# Data pipeline
The supplied flow contains 18 top-level nodes: three inputs, 14 numbered steps and one additional rename step. FY2025 and FY2026 are fixed, with an October fiscal-year start.
## Flow graph and transformations

### 01 - Clean Product Master
Node type: `.v1.Container`. Next: 06 - Enriched Product Master

### 02 - Clean Customer Master
Node type: `.v1.Container`. Next: 08 - Customer Scaffold Key

### 03 - Clean Sales Transactions
Node type: `.v1.Container`. Next: 04 - Aggregate Product Sales, 11 - Aggregate Account Product Sales
- Add PY Contribution
```tableau
IF [Fiscal Year] = 2025
THEN [units]
ELSE 0
END
```
- Add CY Contribution
```tableau
IF [Fiscal Year] = 2026
THEN [units]
ELSE 0
END
```
- Add Transaction Count
```tableau
1
```
- Add Fiscal Year
```tableau
IF DATEPART('month', [sale_date]) >= 10
THEN DATEPART('year', [sale_date]) + 1
ELSE DATEPART('year', [sale_date])
END
```

### 04 - Aggregate Product Sales
Node type: `.v2018_2_3.SuperAggregate`. Next: 05 - Product Opportunity Ranking
```json
{
  "groupByFields": [
    {
      "columnName": "product_id",
      "function": "GroupBy",
      "newColumnName": null,
      "specialFieldType": null
    }
  ],
  "aggregateFields": [
    {
      "columnName": "CY Contribution",
      "function": "SUM",
      "newColumnName": null,
      "specialFieldType": null
    }
  ]
}
```

### 05 - Product Opportunity Ranking
Node type: `.v1.Container`. Next: 06 - Enriched Product Master
- renamed CY Contribution to Product CY Sales 1
- Add Opportunity Rank
```tableau
{{ ORDERBY [Product CY Sales] DESC : RANK_DENSE() }}
```

### 06 - Enriched Product Master
Node type: `.v2018_2_3.SuperJoin`. Next: 07 - Product Scaffold Key
```json
{
  "joinType": "left",
  "conditions": [
    {
      "leftExpression": "[product_id]",
      "rightExpression": "[product_id]",
      "comparator": "=="
    }
  ]
}
```

### 07 - Product Scaffold Key
Node type: `.v1.Container`. Next: 09 - Product Account Scaffold
- Add Cross Join Key
```tableau
1
```
- Remove product_id-1 1

### 08 - Customer Scaffold Key
Node type: `.v1.Container`. Next: 09 - Product Account Scaffold
- Add Cross Join Key
```tableau
1
```

### 09 - Product Account Scaffold
Node type: `.v2018_2_3.SuperJoin`. Next: 10 - Clean Product Account Scaffold
```json
{
  "joinType": "inner",
  "conditions": [
    {
      "leftExpression": "[Cross Join Key]",
      "rightExpression": "[Cross Join Key]",
      "comparator": "=="
    }
  ]
}
```

### 10 - Clean Product Account Scaffold
Node type: `.v1.Container`. Next: 12 - Join Scaffold to Historical Sales
- Remove Cross Join Key + 1 more 1

### 11 - Aggregate Account Product Sales
Node type: `.v2018_2_3.SuperAggregate`. Next: Rename Field
```json
{
  "groupByFields": [
    {
      "columnName": "account_id",
      "function": "GroupBy",
      "newColumnName": null,
      "specialFieldType": null
    },
    {
      "columnName": "product_id",
      "function": "GroupBy",
      "newColumnName": null,
      "specialFieldType": null
    }
  ],
  "aggregateFields": [
    {
      "columnName": "CY Contribution",
      "function": "SUM",
      "newColumnName": null,
      "specialFieldType": null
    },
    {
      "columnName": "PY Contribution",
      "function": "SUM",
      "newColumnName": null,
      "specialFieldType": null
    },
    {
      "columnName": "Transaction Count",
      "function": "SUM",
      "newColumnName": null,
      "specialFieldType": null
    }
  ]
}
```

### 12 - Join Scaffold to Historical Sales
Node type: `.v2018_2_3.SuperJoin`. Next: 13 - Opportunity Classification
```json
{
  "joinType": "left",
  "conditions": [
    {
      "leftExpression": "[account_id]",
      "rightExpression": "[account_id]",
      "comparator": "=="
    },
    {
      "leftExpression": "[product_id]",
      "rightExpression": "[product_id]",
      "comparator": "=="
    }
  ]
}
```

### 13 - Opportunity Classification
Node type: `.v1.Container`. Next: 14 - Sales Opportunity Analytical Output
- Add Purchasing Status
```tableau
IF ZN([CY Sales Units]) > 0 THEN
    "Currently Purchased"
ELSE
    "Sales Opportunity"
END
```
- Add Sales Variance
```tableau
[CY Units] - [PY Units]
```
- Add Opportunity Type
```tableau
IF ZN([CY Sales Units]) > 0 THEN
    "Currently Purchased"
ELSEIF ZN([PY Sales Units]) > 0 THEN
    "Previously Purchased"
ELSE
    "No Historical Purchases"
END
```
- Add CY Units
```tableau
ZN([CY Sales Units])
```
- Add PY Units
```tableau
ZN([PY Sales Units])
```
- Add Sales Variance %
```tableau
IF [PY Units] = 0 THEN
    NULL
ELSE
    ([CY Units] - [PY Units]) / [PY Units]
END
```
- Add Opportunity Flag
```tableau
IF [Purchasing Status] = "Sales Opportunity"
THEN 1
ELSE 0
END
```
- Remove account_id-1 + 1 more 1
- Add Purchased Flag
```tableau
IF [Purchasing Status] = "Currently Purchased"
THEN 1
ELSE 0
END
```
- Add Product Account Key
```tableau
[account_id] + "|" + [product_id]
```

### 14 - Sales Opportunity Analytical Output
Node type: `.v1.WriteToCsv`. Next: None

### Rename Field
Node type: `.v1.Container`. Next: 12 - Join Scaffold to Historical Sales
- renamed PY Contribution to PY Sales Units 1
- renamed CY Contribution to CY Sales Units 1
- renamed Transaction Count to Historical Transaction Count 1

### customers
Node type: `.v1.LoadCsv`. Next: 02 - Clean Customer Master

### products
Node type: `.v1.LoadCsv`. Next: 01 - Clean Product Master

### sales_transactions
Node type: `.v1.LoadCsv`. Next: 03 - Clean Sales Transactions

## Reproduction
Open the packaged flow, confirm the three inputs, set the output to `data/processed/sales_opportunity_output.csv` in your own repository and run all steps. The unpackaged flow requires reconnecting inputs. The initial clean master steps have no nested transforms recorded; uniqueness is checked independently. Prep opportunity flags indicate absence of CY purchases, while Tableau dynamically requires eligible peer demand.
