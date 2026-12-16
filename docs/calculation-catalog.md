# Calculation catalog
Extracted from the final Tableau workbook XML. Includes hidden calculations. Formulas below resolve Tableau internal field IDs to display captions for readability; the workbook remains authoritative. Duplicate display captions can occur (for example source and calculated Opportunity Type). Worksheet references are metadata references, not proof of direct use.
## Parameters
| Name | Default | Domain |
|---|---|---|
| p.Selected Account | "Demo Account 01" | list |
| p.Comparison Scope | "Corporate" | list |
| p.Top N Opportunities | 5 | range |
| p.Selected Customer | "Demo Corporate 12" | list |

## 01 - Foundation

### f.Account Benchmarking Role
- Type: string | Visibility: Visible
- Description: Field description: Classifies accounts according to their role in the active benchmarking scenario.
- Referenced fields: f.Is Peer Account, f.Is Selected Account
- Worksheet metadata: QA 01 - Benchmarking Population
```tableau
// Classifies accounts into selected, peer, or out-of-scope populations.

IF [f.Is Selected Account] THEN
    "Selected Account"
ELSEIF [f.Is Peer Account] THEN
    "Peer Account"
ELSE
    "Out of Scope"
END
```

### f.Is Peer Account
- Type: boolean | Visibility: Visible
- Description: Field description: Identifies eligible comparison accounts within the selected corporate entity or sales division, excluding the selected account.
- Referenced fields: Corporate Id, Division, f.Is Selected Account, f.Selected Corporate ID, f.Selected Division, p.Comparison Scope
- Worksheet metadata: AB 02: Portfolio Products, AB 03 - Purchased Products, AB 04 - Actionable Opportunities, AB 05 - Peer Population, AB 07A — Coverage Header, AB 07B — Coverage Summary, AB 07C — Coverage Bar, AB 08: Opportunity Mix, AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 01 - Benchmarking Population, QA 02 - Comparative Sales Measures, QA 03 — Opportunity Classification, QA 04 — KPI Reconciliation
```tableau
// Identifies eligible peer accounts based on the comparison scope,
// excluding the selected customer account.

IF [f.Is Selected Account] THEN
    FALSE
ELSE
    CASE [p.Comparison Scope]
        WHEN "Corporate" THEN
            IFNULL([Corporate Id] = [f.Selected Corporate ID], FALSE)
        WHEN "Division" THEN
            IFNULL([Division] = [f.Selected Division], FALSE)
        ELSE FALSE
    END
END
```

### f.Is Selected Account
- Type: boolean | Visibility: Visible
- Description: Field description: Identifies the customer account selected for benchmarking.
- Referenced fields: Account Name, p.Selected Account
- Worksheet metadata: AB 01 - CY Sales Performance, AB 02: Portfolio Products, AB 03 - Purchased Products, AB 04 - Actionable Opportunities, AB 05 - Peer Population, AB 06 - Sales Performance by Product Group, AB 07A — Coverage Header, AB 07B — Coverage Summary, AB 07C — Coverage Bar, AB 08: Opportunity Mix, AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 01 - Benchmarking Population, QA 02 - Comparative Sales Measures, QA 03 — Opportunity Classification, QA 04 — KPI Reconciliation
```tableau
// Identifies records belonging to the selected customer account.

[Account Name] = [p.Selected Account]
```

### f.Selected Corporate ID
- Type: string | Visibility: Visible
- Description: Field description: Resolves the corporate entity associated with the selected customer account.
- Referenced fields: Corporate Id, f.Is Selected Account
- Worksheet metadata: AB 02: Portfolio Products, AB 03 - Purchased Products, AB 04 - Actionable Opportunities, AB 05 - Peer Population, AB 07A — Coverage Header, AB 07B — Coverage Summary, AB 07C — Coverage Bar, AB 08: Opportunity Mix, AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 01 - Benchmarking Population, QA 02 - Comparative Sales Measures, QA 03 — Opportunity Classification, QA 04 — KPI Reconciliation
```tableau
// Returns the corporate identifier of the selected customer account.

{ FIXED :
    MAX(
        IF [f.Is Selected Account]
        THEN [Corporate Id]
        END
    )
}
```

### f.Selected Division
- Type: string | Visibility: Visible
- Description: Field description: Identifies the sales division used for divisional benchmarking.
- Referenced fields: Division, f.Is Selected Account
- Worksheet metadata: AB 02: Portfolio Products, AB 03 - Purchased Products, AB 04 - Actionable Opportunities, AB 05 - Peer Population, AB 07A — Coverage Header, AB 07B — Coverage Summary, AB 07C — Coverage Bar, AB 08: Opportunity Mix, AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 01 - Benchmarking Population, QA 02 - Comparative Sales Measures, QA 03 — Opportunity Classification, QA 04 — KPI Reconciliation
```tableau
// Returns the sales division of the selected customer account.

{ FIXED :
    MAX(
        IF [f.Is Selected Account]
        THEN [Division]
        END
    )
}
```

## 02 - Validation & Controls

### v.Account Hierarchy Valid
- Type: boolean | Visibility: Visible
- Description: Field description: Validates the completeness and consistency of the selected customer's organizational hierarchy.
- Referenced fields: Corporate Id, Division, f.Is Selected Account
- Worksheet metadata: AB 02: Portfolio Products, AB 03 - Purchased Products, AB 04 - Actionable Opportunities, AB 07A — Coverage Header, AB 07B — Coverage Summary, AB 07C — Coverage Bar, AB 08: Opportunity Mix, AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 01 - Benchmarking Population, QA 03 — Opportunity Classification, QA 04 — KPI Reconciliation
```tableau
// Validates that the selected account has one corporate entity,
// one division, and no missing hierarchy values.

{ FIXED :
    COUNTD(
        IF [f.Is Selected Account]
        THEN [Corporate Id]
        END
    )
} = 1

AND

{ FIXED :
    COUNTD(
        IF [f.Is Selected Account]
        THEN [Division]
        END
    )
} = 1

AND

{ FIXED :
    SUM(
        IF [f.Is Selected Account]
            AND (ISNULL([Corporate Id]) OR ISNULL([Division]))
        THEN 1
        ELSE 0
        END
    )
} = 0
```

### v.Account Selection Valid
- Type: boolean | Visibility: Visible
- Description: Field description: Detects missing or ambiguous customer account selections.
- Referenced fields: Account Id, f.Is Selected Account
- Worksheet metadata: AB 02: Portfolio Products, AB 03 - Purchased Products, AB 04 - Actionable Opportunities, AB 07A — Coverage Header, AB 07B — Coverage Summary, AB 07C — Coverage Bar, AB 08: Opportunity Mix, AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 01 - Benchmarking Population, QA 03 — Opportunity Classification, QA 04 — KPI Reconciliation
```tableau
// Validates that the selected account resolves to exactly one account ID.

{ FIXED :
    COUNTD(
        IF [f.Is Selected Account]
        THEN [Account Id]
        END
    )
} = 1
```

### v.Peer Population Count
- Type: integer | Visibility: Visible
- Description: Field description: Returns the base peer-account population for the active comparison scope, before ordinary dimension filters.
- Referenced fields: Account Id, f.Is Peer Account
- Worksheet metadata: QA 01 - Benchmarking Population
```tableau
// Counts distinct customer accounts eligible for peer benchmarking.

{ FIXED :
    COUNTD(
        IF [f.Is Peer Account]
        THEN [Account Id]
        END
    )
}
```

## 03 - Sales Measures

### m.Total Sales Variance
- Type: integer | Visibility: Visible
- Description: Field description: Absolute year-over-year sales volume change within the active visualization and filter context.
- Referenced fields: CY Units, PY Units
- Worksheet metadata: CB 05 — Customer Sales Comparison
```tableau
// Calculates year-over-year sales volume change at the active view grain.

SUM([CY Units]) - SUM([PY Units])
```

### m.Total Sales Variance %
- Type: real | Visibility: Visible
- Description: Field description: Percentage change in sales volume between fiscal years. Returns null when prior-year sales volume is zero.
- Referenced fields: PY Units, m.Total Sales Variance
- Worksheet metadata: CB 05 — Customer Sales Comparison
```tableau
// Calculates year-over-year sales growth at the active view grain.

IF SUM([PY Units]) <> 0 THEN
    [m.Total Sales Variance] / SUM([PY Units])
END
```

## 03 - Selected Account Measures

### m.Selected Account CY Units
- Type: integer | Visibility: Visible
- Description: Field description: Current fiscal-year sales volume attributable to the selected customer account.
- Referenced fields: CY Units, f.Is Selected Account
- Worksheet metadata: AB 01 - CY Sales Performance, AB 06 - Sales Performance by Product Group, AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 02 - Comparative Sales Measures, QA 03 — Opportunity Classification
```tableau
// Returns current-year sales units for the selected account.

SUM(
    IF [f.Is Selected Account]
    THEN [CY Units]
    ELSE 0
    END
)
```

### m.Selected Account PY Units
- Type: integer | Visibility: Visible
- Description: Field description: Prior fiscal-year sales volume attributable to the selected customer account.
- Referenced fields: PY Units, f.Is Selected Account
- Worksheet metadata: AB 01 - CY Sales Performance, AB 06 - Sales Performance by Product Group, AB 09: Prioritized Sales Opportunities, QA 02 - Comparative Sales Measures, QA 03 — Opportunity Classification
```tableau
// Returns prior-year sales units for the selected account.

SUM(
    IF [f.Is Selected Account]
    THEN [PY Units]
    ELSE 0
    END
)
```

### m.Selected Account Sales Variance
- Type: integer | Visibility: Visible
- Description: Field description: Absolute change in sales volume between the current and prior fiscal years.
- Referenced fields: m.Selected Account CY Units, m.Selected Account PY Units
- Worksheet metadata: AB 01 - CY Sales Performance, AB 06 - Sales Performance by Product Group
```tableau
// Calculates the selected account's year-over-year sales volume change.

[m.Selected Account CY Units] -
[m.Selected Account PY Units]
```

### m.Selected Account Sales Variance %
- Type: real | Visibility: Visible
- Description: Field description: Percentage change in selected-account sales volume. Returns null when prior-year volume is zero.
- Referenced fields: m.Selected Account PY Units, m.Selected Account Sales Variance
- Worksheet metadata: AB 01 - CY Sales Performance, AB 06 - Sales Performance by Product Group
```tableau
// Calculates year-over-year sales growth for the selected account.

IF [m.Selected Account PY Units] <> 0 THEN
    [m.Selected Account Sales Variance] /
    [m.Selected Account PY Units]
END
```

## 04 - Peer Measures

### m.Peer CY Units
- Type: integer | Visibility: Visible
- Description: Field description: Combined current-year sales volume of eligible comparison accounts, excluding the selected account.
- Referenced fields: CY Units, f.Is Peer Account
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 02 - Comparative Sales Measures, QA 03 — Opportunity Classification
```tableau
// Returns current-year sales units for eligible peer accounts.

SUM(
    IF [f.Is Peer Account]
    THEN [CY Units]
    ELSE 0
    END
)
```

### m.Peer PY Units
- Type: integer | Visibility: Visible
- Description: Field description: Combined prior-year sales volume of eligible comparison accounts.
- Referenced fields: PY Units, f.Is Peer Account
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, QA 02 - Comparative Sales Measures
```tableau
// Returns prior-year sales units for eligible peer accounts.

SUM(
    IF [f.Is Peer Account]
    THEN [PY Units]
    ELSE 0
    END
)
```

### m.Peer Sales Variance
- Type: integer | Visibility: Visible
- Description: Field description: Absolute change in peer-group sales volume between fiscal years.
- Referenced fields: m.Peer CY Units, m.Peer PY Units
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, QA 02 - Comparative Sales Measures
```tableau
// Calculates the peer group's year-over-year sales volume change.

[m.Peer CY Units] - [m.Peer PY Units]
```

### m.Peer Sales Variance %
- Type: real | Visibility: Visible
- Description: Field description: Percentage change in peer-group sales volume. Returns null when prior-year volume is zero.
- Referenced fields: m.Peer PY Units, m.Peer Sales Variance
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, QA 02 - Comparative Sales Measures
```tableau
// Calculates year-over-year sales growth for the peer group.

IF [m.Peer PY Units] <> 0 THEN
    [m.Peer Sales Variance] / [m.Peer PY Units]
END
```

## 05 - Portfolio Measures

### m.Portfolio CY Units
- Type: integer | Visibility: Visible
- Description: Field description: Total current-year sales volume within the active benchmarking portfolio.
- Referenced fields: m.Peer CY Units, m.Selected Account CY Units
- Worksheet metadata: QA 02 - Comparative Sales Measures
```tableau
// Returns combined current-year sales for the selected account and its peers.

[m.Selected Account CY Units] + [m.Peer CY Units]
```

### m.Portfolio PY Units
- Type: integer | Visibility: Hidden
- Description: Field description: Total prior-year sales volume within the active benchmarking portfolio.
- Referenced fields: m.Peer PY Units, m.Selected Account PY Units
- Worksheet metadata: No direct column declaration found
```tableau
// Returns combined prior-year sales for the selected account and its peers.

[m.Selected Account PY Units] + [m.Peer PY Units]
```

### m.Portfolio Sales Variance
- Type: integer | Visibility: Hidden
- Description: Field description: Absolute year-over-year sales volume change across the selected benchmarking portfolio.
- Referenced fields: m.Portfolio CY Units, m.Portfolio PY Units
- Worksheet metadata: No direct column declaration found
```tableau
// Calculates the portfolio's year-over-year sales volume change.

[m.Portfolio CY Units] - [m.Portfolio PY Units]
```

### m.Portfolio Sales Variance %
- Type: real | Visibility: Hidden
- Description: Field description: Percentage change in sales volume across the active benchmarking portfolio.
- Referenced fields: m.Portfolio PY Units, m.Portfolio Sales Variance
- Worksheet metadata: No direct column declaration found
```tableau
// Calculates year-over-year sales growth for the benchmarking portfolio.

IF [m.Portfolio PY Units] <> 0 THEN
    [m.Portfolio Sales Variance] /
    [m.Portfolio PY Units]
END
```

## 06 - Peer Penetration Measures

### m.Average Peer CY Units
- Type: real | Visibility: Visible
- Description: Field description: Average current-year sales volume across eligible peer accounts, including accounts with zero purchases.
- Referenced fields: m.Peer Account Count, m.Peer CY Units
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, QA 02 - Comparative Sales Measures
```tableau
// Calculates average current-year sales across all eligible peer accounts.

IF [m.Peer Account Count] > 0 THEN
    [m.Peer CY Units] / [m.Peer Account Count]
END
```

### m.Average Purchasing Peer CY Units
- Type: real | Visibility: Visible
- Description: Field description: Average current-year sales volume among peer accounts actively purchasing the product.
- Referenced fields: m.Peer CY Units, m.Peer Purchasing Account Count
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 02 - Comparative Sales Measures, QA 03 — Opportunity Classification
```tableau
// Calculates average current-year sales across purchasing peer accounts.

IF [m.Peer Purchasing Account Count] > 0 THEN
    [m.Peer CY Units] /
    [m.Peer Purchasing Account Count]
END
```

### m.Peer Account Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of distinct eligible peer accounts within the current visualization and filter context.
- Referenced fields: Account Id, f.Is Peer Account
- Worksheet metadata: AB 05 - Peer Population, AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 02 - Comparative Sales Measures, QA 03 — Opportunity Classification
```tableau
// Counts distinct eligible peer accounts in the active view.

COUNTD(
    IF [f.Is Peer Account]
    THEN [Account Id]
    END
)
```

### m.Peer Product Penetration %
- Type: real | Visibility: Visible
- Description: Field description: Percentage of eligible peer accounts with positive current-year purchasing activity for the product or product group under analysis.
- Referenced fields: m.Peer Account Count, m.Peer Purchasing Account Count
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, QA 02 - Comparative Sales Measures, QA 03 — Opportunity Classification
```tableau
// Calculates the proportion of peer accounts purchasing a product.

IF [m.Peer Account Count] > 0 THEN
    [m.Peer Purchasing Account Count] /
    [m.Peer Account Count]
END
```

### m.Peer Purchasing Account Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of eligible peer accounts purchasing the product or product group in the current fiscal year.
- Referenced fields: Account Id, CY Units, f.Is Peer Account
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 02 - Comparative Sales Measures, QA 03 — Opportunity Classification
```tableau
// Counts peer accounts with positive current-year sales.

COUNTD(
    IF [f.Is Peer Account] AND [CY Units] > 0
    THEN [Account Id]
    END
)
```

## 07 - Opportunity Intelligence

### Opportunity Type
- Type: string | Visibility: Visible
- Description: Field description: Differentiates peer-supported opportunities involving previously purchased products from products with no purchases during the observed fiscal periods.
- Referenced fields: m.Product Benchmarking Status, m.Selected Account PY Units
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, QA 03 — Opportunity Classification
```tableau
// Distinguishes recovery opportunities from new product penetration.

IF [m.Product Benchmarking Status] = "Sales Opportunity" THEN

    IF [m.Selected Account PY Units] > 0 THEN
        "Recovery Opportunity"
    ELSE
        "New Penetration Opportunity"
    END

ELSE
    [m.Product Benchmarking Status]
END
```

### f.Is Actionable Opportunity
- Type: boolean | Visibility: Visible
- Description: Field description: Boolean indicator identifying products not currently purchased by the selected account but purchased by eligible peers.
- Referenced fields: f.Product Peer CY Units, f.Product Selected CY Units, v.Account Hierarchy Valid, v.Account Selection Valid
- Worksheet metadata: AB 04 - Actionable Opportunities, AB 07B — Coverage Summary, AB 07C — Coverage Bar, AB 08: Opportunity Mix, QA 04 — KPI Reconciliation
```tableau
// Identifies product gaps supported by current-year peer demand.

[v.Account Selection Valid]
AND [v.Account Hierarchy Valid]
AND [f.Product Selected CY Units] = 0
AND [f.Product Peer CY Units] > 0
```

### f.Product Peer CY Units
- Type: integer | Visibility: Visible
- Description: Field description: Combined current-year sales volume across eligible peer accounts for each product.
- Referenced fields: CY Units, Product ID, f.Is Peer Account
- Worksheet metadata: AB 04 - Actionable Opportunities, AB 07B — Coverage Summary, AB 07C — Coverage Bar, AB 08: Opportunity Mix, QA 04 — KPI Reconciliation
```tableau
// Returns combined current-year peer sales at product level.

{ FIXED [Product ID] :
    SUM(
        IF [f.Is Peer Account]
        THEN [CY Units]
        ELSE 0
        END
    )
}
```

### f.Product Selected CY Units
- Type: integer | Visibility: Visible
- Description: Field description: Current-year sales volume for the selected account, calculated independently for each product.
- Referenced fields: CY Units, Product ID, f.Is Selected Account
- Worksheet metadata: AB 04 - Actionable Opportunities, AB 07B — Coverage Summary, AB 07C — Coverage Bar, AB 08: Opportunity Mix, QA 04 — KPI Reconciliation
```tableau
// Returns selected-account current-year sales at product level.

{ FIXED [Product ID] :
    SUM(
        IF [f.Is Selected Account]
        THEN [CY Units]
        ELSE 0
        END
    )
}
```

### f.Product Selected PY Units
- Type: integer | Visibility: Visible
- Description: Field description: Prior-year sales volume for the selected account, calculated independently for each product.
- Referenced fields: PY Units, Product ID, f.Is Selected Account
- Worksheet metadata: AB 04 - Actionable Opportunities, AB 08: Opportunity Mix, QA 04 — KPI Reconciliation
```tableau
// Returns selected-account prior-year sales at product level.

{ FIXED [Product ID] :
    SUM(
        IF [f.Is Selected Account]
        THEN [PY Units]
        ELSE 0
        END
    )
}
```

### m.Opportunity Volume Benchmark
- Type: real | Visibility: Visible
- Description: Field description: Average current-year sales among purchasing peer accounts, used as an indicative volume benchmark for actionable product opportunities.
- Referenced fields: m.Average Purchasing Peer CY Units, m.Product Benchmarking Status
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 03 — Opportunity Classification
```tableau
// Estimates indicative product volume using purchasing-peer averages.

IF [m.Product Benchmarking Status] = "Sales Opportunity" THEN
    [m.Average Purchasing Peer CY Units]
END
```

### m.Product Benchmarking Status
- Type: string | Visibility: Visible
- Description: Field description: Classifies products based on selected-account purchasing activity, eligible peer demand and benchmarking validity.
- Referenced fields: m.Peer Account Count, m.Peer CY Units, m.Selected Account CY Units, v.Account Hierarchy Valid, v.Account Selection Valid
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities, QA 03 — Opportunity Classification
```tableau
// Classifies products using selected-account sales and peer demand.

IF NOT MIN([v.Account Selection Valid])
    OR NOT MIN([v.Account Hierarchy Valid]) THEN
    "Invalid Selection"

ELSEIF [m.Selected Account CY Units] > 0 THEN
    "Currently Purchased"

ELSEIF [m.Peer Account Count] = 0 THEN
    "No Eligible Peers"

ELSEIF [m.Peer CY Units] > 0 THEN
    "Sales Opportunity"

ELSE
    "No Peer Demand"
END
```

## 08 - KPI Measures

### kpi.Actionable Opportunity Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of distinct products representing peer-supported purchasing opportunities for the selected account.
- Referenced fields: Product ID, f.Is Actionable Opportunity
- Worksheet metadata: AB 04 - Actionable Opportunities, AB 07B — Coverage Summary, AB 07C — Coverage Bar, AB 08: Opportunity Mix, QA 04 — KPI Reconciliation
```tableau
// Counts distinct product gaps supported by peer purchasing activity.

COUNTD(
    IF [f.Is Actionable Opportunity]
    THEN [Product ID]
    END
)
```

### kpi.New Penetration Opportunity Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of actionable opportunities involving products not purchased by the selected account during either observed fiscal year.
- Referenced fields: Product ID, f.Is Actionable Opportunity, f.Product Selected PY Units
- Worksheet metadata: AB 04 - Actionable Opportunities, AB 08: Opportunity Mix, QA 04 — KPI Reconciliation
```tableau
// Counts actionable opportunities without prior-year purchasing activity.

COUNTD(
    IF [f.Is Actionable Opportunity]
        AND [f.Product Selected PY Units] = 0
    THEN [Product ID]
    END
)
```

### kpi.New Penetration Opportunity Share %
- Type: real | Visibility: Visible
- Description: Field description: Percentage of actionable sales opportunities involving products without purchasing activity during either observed fiscal year.
- Referenced fields: kpi.Actionable Opportunity Count, kpi.New Penetration Opportunity Count
- Worksheet metadata: AB 08: Opportunity Mix
```tableau
// Calculates the new penetration share of actionable opportunities.

IF [kpi.Actionable Opportunity Count] > 0 THEN
    [kpi.New Penetration Opportunity Count] /
    [kpi.Actionable Opportunity Count]
END
```

### kpi.Opportunity Gap %
- Type: real | Visibility: Visible
- Description: Field description: Percentage of the active benchmarking product portfolio representing peer-supported purchasing gaps.
- Referenced fields: kpi.Actionable Opportunity Count, kpi.Portfolio Product Count
- Worksheet metadata: AB 04 - Actionable Opportunities, AB 07B — Coverage Summary, AB 07C — Coverage Bar, QA 04 — KPI Reconciliation
```tableau
// Calculates the actionable opportunity share of the active portfolio.

IF [kpi.Portfolio Product Count] > 0 THEN
    [kpi.Actionable Opportunity Count] /
    [kpi.Portfolio Product Count]
END
```

### kpi.Peer Portfolio Product Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of distinct products currently purchased by eligible peer accounts.
- Referenced fields: CY Units, Product ID, f.Is Peer Account, v.Account Hierarchy Valid, v.Account Selection Valid
- Worksheet metadata: QA 04 — KPI Reconciliation
```tableau
// Counts distinct products with current-year peer demand.

COUNTD(
    IF [v.Account Selection Valid]
        AND [v.Account Hierarchy Valid]
        AND [f.Is Peer Account]
        AND [CY Units] > 0
    THEN [Product ID]
    END
)
```

### kpi.Portfolio Product Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of distinct products with current-year purchasing activity across the active benchmarking portfolio.
- Referenced fields: CY Units, Product ID, f.Is Peer Account, f.Is Selected Account, v.Account Hierarchy Valid, v.Account Selection Valid
- Worksheet metadata: AB 02: Portfolio Products, AB 03 - Purchased Products, AB 04 - Actionable Opportunities, AB 07A — Coverage Header, AB 07B — Coverage Summary, AB 07C — Coverage Bar, QA 04 — KPI Reconciliation
```tableau
// Counts products purchased by the selected account or eligible peers.

COUNTD(
    IF [v.Account Selection Valid]
        AND [v.Account Hierarchy Valid]
        AND ([f.Is Selected Account] OR [f.Is Peer Account])
        AND [CY Units] > 0
    THEN [Product ID]
    END
)
```

### kpi.Product Portfolio Coverage %
- Type: real | Visibility: Visible
- Description: Field description: Percentage of products purchased by the selected account relative to the combined selected-account and peer product portfolio.
- Referenced fields: kpi.Portfolio Product Count, kpi.Purchased Product Count
- Worksheet metadata: AB 03 - Purchased Products, AB 04 - Actionable Opportunities, AB 07B — Coverage Summary, AB 07C — Coverage Bar, QA 04 — KPI Reconciliation
```tableau
// Calculates selected-account coverage of the active product portfolio.

IF [kpi.Portfolio Product Count] > 0 THEN
    [kpi.Purchased Product Count] /
    [kpi.Portfolio Product Count]
END
```

### kpi.Purchased Product Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of distinct products with positive current-year sales for the selected account.
- Referenced fields: CY Units, Product ID, f.Is Selected Account, v.Account Selection Valid
- Worksheet metadata: AB 03 - Purchased Products, AB 04 - Actionable Opportunities, AB 07B — Coverage Summary, AB 07C — Coverage Bar, QA 04 — KPI Reconciliation
```tableau
// Counts distinct products currently purchased by the selected account.

COUNTD(
    IF [v.Account Selection Valid]
        AND [f.Is Selected Account]
        AND [CY Units] > 0
    THEN [Product ID]
    END
)
```

### kpi.Recovery Opportunity Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of actionable opportunities involving products purchased during the prior fiscal year.
- Referenced fields: Product ID, f.Is Actionable Opportunity, f.Product Selected PY Units
- Worksheet metadata: AB 04 - Actionable Opportunities, AB 08: Opportunity Mix, QA 04 — KPI Reconciliation
```tableau
// Counts actionable opportunities with prior-year purchasing history.

COUNTD(
    IF [f.Is Actionable Opportunity]
        AND [f.Product Selected PY Units] > 0
    THEN [Product ID]
    END
)
```

### kpi.Recovery Opportunity Share %
- Type: real | Visibility: Visible
- Description: Field description: Percentage of actionable sales opportunities involving products purchased during the prior fiscal year.
- Referenced fields: kpi.Actionable Opportunity Count, kpi.Recovery Opportunity Count
- Worksheet metadata: AB 08: Opportunity Mix
```tableau
// Calculates the recovery share of actionable opportunities.

IF [kpi.Actionable Opportunity Count] > 0 THEN
    [kpi.Recovery Opportunity Count] /
    [kpi.Actionable Opportunity Count]
END
```

## 09 - Ranking & Prioritization

### Priority Rank
- Type: integer | Visibility: Visible
- Description: Field description: Dynamic ranking of actionable product opportunities based on current-year purchasing volume across eligible peers.
- Referenced fields: r.Opportunity Ranking Volume
- Worksheet metadata: AB 09: Prioritized Sales Opportunities
```tableau
// Ranks actionable opportunities by current-year peer sales volume.

RANK_DENSE(
    [r.Opportunity Ranking Volume],
    'desc'
)
```

### m.Peer Product Sales Share %
- Type: real | Visibility: Hidden
- Description: Field description: Relative contribution of an individual product to total peer sales within the table-calculation partition.
- Referenced fields: m.Peer CY Units
- Worksheet metadata: No direct column declaration found
```tableau
// Calculates a product's share of total peer sales in the view.

IF WINDOW_SUM([m.Peer CY Units]) <> 0 THEN
    [m.Peer CY Units] /
    WINDOW_SUM([m.Peer CY Units])
END
```

### r.Opportunity Ranking Volume
- Type: integer | Visibility: Visible
- Description: Field description: Current-year peer sales volume used as the ranking basis for actionable product opportunities.
- Referenced fields: m.Peer CY Units, m.Product Benchmarking Status
- Worksheet metadata: AB 09: Prioritized Sales Opportunities, CB 07 — Prioritized Customer Opportunities
```tableau
// Returns peer sales volume only for actionable opportunities.

IF [m.Product Benchmarking Status] = "Sales Opportunity" THEN
    [m.Peer CY Units]
END
```

### r.Show Top N Opportunities
- Type: boolean | Visibility: Visible
- Description: Field description: Boolean table-calculation filter controlling the displayed opportunity ranking threshold.
- Referenced fields: Priority Rank, p.Top N Opportunities
- Worksheet metadata: AB 09: Prioritized Sales Opportunities
```tableau
// Retains actionable opportunities within the user-selected rank threshold.

IFNULL(
    [Priority Rank] <= [p.Top N Opportunities],
    FALSE
)
```

## 10 - Presentation Layer

### ui.Benchmarking Validation Message
- Type: string | Visibility: Hidden
- Description: Field description: Communicates invalid selections, hierarchy exceptions or unavailable peer populations within the active view.
- Referenced fields: m.Peer Account Count, v.Account Hierarchy Valid, v.Account Selection Valid
- Worksheet metadata: No direct column declaration found
```tableau
// Returns the active benchmarking validation message.

IF NOT MIN([v.Account Selection Valid]) THEN
    "Invalid Account Selection"
ELSEIF NOT MIN([v.Account Hierarchy Valid]) THEN
    "Invalid Account Hierarchy"
ELSEIF [m.Peer Account Count] = 0 THEN
    "No Eligible Peer Accounts"
ELSE
    "Benchmarking Active"
END
```

### ui.Comparison Scope Label
- Type: string | Visibility: Visible
- Description: Field description: Business-friendly description of the active benchmarking scope.
- Referenced fields: p.Comparison Scope
- Worksheet metadata: AB 05 - Peer Population, AB 09: Prioritized Sales Opportunities
```tableau
// Returns the active peer comparison scope.

CASE [p.Comparison Scope]
    WHEN "Corporate" THEN "Corporate Benchmarking"
    WHEN "Division" THEN "Divisional Benchmarking"
    ELSE "Invalid Comparison Scope"
END
```

### ui.Customer Sales Decline Label
- Type: real | Visibility: Visible
- Description: Field description: Returns negative year-over-year customer sales variance for conditional formatting.
- Referenced fields: cm.Customer Sales Variance %
- Worksheet metadata: CB 01 - Customer Sales
```tableau
// Returns negative customer sales variance for decline formatting.

IF [cm.Customer Sales Variance %] < 0 THEN
    [cm.Customer Sales Variance %]
END
```

### ui.Customer Sales Growth Label
- Type: real | Visibility: Visible
- Description: Field description: Returns positive year-over-year customer sales variance for conditional formatting.
- Referenced fields: cm.Customer Sales Variance %
- Worksheet metadata: CB 01 - Customer Sales
```tableau
// Returns positive customer sales variance for growth formatting.

IF [cm.Customer Sales Variance %] > 0 THEN
    [cm.Customer Sales Variance %]
END
```

### ui.Customer Sales NA Label
- Type: string | Visibility: Visible
- Description: Field description: Indicates that customer sales percentage variance cannot be calculated.
- Referenced fields: cm.Customer Sales Variance %
- Worksheet metadata: CB 01 - Customer Sales
```tableau
// Displays N/A when customer sales variance is undefined.

IF ISNULL([cm.Customer Sales Variance %]) THEN
    "N/A"
END
```

### ui.Customer Sales Unchanged Label
- Type: real | Visibility: Visible
- Description: Field description: Returns zero year-over-year customer sales variance for neutral formatting.
- Referenced fields: cm.Customer Sales Variance %
- Worksheet metadata: CB 01 - Customer Sales
```tableau
// Returns zero variance when customer sales remain unchanged.

IF [cm.Customer Sales Variance %] = 0 THEN
    [cm.Customer Sales Variance %]
END
```

### ui.Opportunity Type Short Label
- Type: string | Visibility: Hidden
- Description: Field description: Returns abbreviated business-friendly opportunity classifications for compact analytical tables.
- Referenced fields: Opportunity Type
- Worksheet metadata: No direct column declaration found
```tableau
// Returns abbreviated opportunity labels for compact reporting.

CASE [Opportunity Type]
    WHEN "Recovery Opportunity" THEN "Recovery"
    WHEN "New Penetration Opportunity" THEN "New Penetration"
    ELSE [Opportunity Type]
END
```

### ui.Peer Purchasing Summary
- Type: string | Visibility: Visible
- Description: Field description: Displays the number of purchasing peer accounts relative to the eligible comparison population.
- Referenced fields: m.Peer Account Count, m.Peer Purchasing Account Count
- Worksheet metadata: AB 09: Prioritized Sales Opportunities
```tableau
// Displays purchasing peer accounts relative to eligible peers.

STR([m.Peer Purchasing Account Count]) +
" of " +
STR([m.Peer Account Count])
```

### ui.Sales Decline Label
- Type: real | Visibility: Visible
- Description: Field description: Returns negative year-over-year sales variance for conditional decline formatting.
- Referenced fields: m.Selected Account Sales Variance %
- Worksheet metadata: AB 01 - CY Sales Performance
```tableau
// Returns the sales variance when year-over-year performance declines.

IF [m.Selected Account Sales Variance %] < 0 THEN
    [m.Selected Account Sales Variance %]
END
```

### ui.Sales Growth Label
- Type: real | Visibility: Visible
- Description: Field description: Returns positive year-over-year sales variance for conditional growth formatting.
- Referenced fields: m.Selected Account Sales Variance %
- Worksheet metadata: AB 01 - CY Sales Performance
```tableau
// Returns the sales variance when year-over-year performance improves.

IF [m.Selected Account Sales Variance %] > 0 THEN
    [m.Selected Account Sales Variance %]
END
```

### ui.Sales Unchanged Label
- Type: real | Visibility: Visible
- Description: Field description: Returns zero year-over-year sales variance for neutral performance formatting.
- Referenced fields: m.Selected Account Sales Variance %
- Worksheet metadata: AB 01 - CY Sales Performance
```tableau
// Returns the sales variance when year-over-year performance is unchanged.

IF [m.Selected Account Sales Variance %] = 0 THEN
    [m.Selected Account Sales Variance %]
END
```

### ui.Sales Variance NA Label
- Type: string | Visibility: Hidden
- Description: Field description: Indicates that year-over-year percentage change cannot be calculated due to an unavailable or zero prior-year baseline.
- Referenced fields: m.Selected Account Sales Variance %
- Worksheet metadata: No direct column declaration found
```tableau
// Displays N/A when year-over-year sales variance is undefined.

IF ISNULL([m.Selected Account Sales Variance %]) THEN
    "N/A"
END
```

### ui.Selected Account Sales Trend
- Type: string | Visibility: Hidden
- Description: Field description: Categorizes selected-account sales performance for conditional formatting.
- Referenced fields: m.Selected Account Sales Variance %
- Worksheet metadata: No direct column declaration found
```tableau
// Classifies selected-account year-over-year sales performance.

IF ISNULL([m.Selected Account Sales Variance %]) THEN
    "Not Applicable"
ELSEIF [m.Selected Account Sales Variance %] > 0 THEN
    "▲"
ELSEIF [m.Selected Account Sales Variance %] < 0 THEN
    "▼"
ELSE
    "●"
END
```

### ui.Selected Account Title
- Type: string | Visibility: Hidden
- Description: Field description: Dynamic dashboard title reflecting the selected customer account.
- Referenced fields: p.Selected Account
- Worksheet metadata: No direct column declaration found
```tableau
// Generates the account benchmarking dashboard title.

[p.Selected Account] + " | Account Benchmarking"
```

### ui.Top N Opportunity Title
- Type: string | Visibility: Hidden
- Description: Field description: Dynamic worksheet title reflecting the selected account and opportunity ranking threshold.
- Referenced fields: p.Selected Account, p.Top N Opportunities
- Worksheet metadata: No direct column declaration found
```tableau
// Generates the dynamic opportunity ranking title.

"Top " + STR([p.Top N Opportunities]) +
" Opportunity Ranks | " + [p.Selected Account]
```

## 11 - Customer Benchmarking

### f.Customer Benchmarking Role
- Type: string | Visibility: Visible
- Description: Field description: Classifies accounts according to their corporate customer's role in between-customer benchmarking.
- Referenced fields: f.Is Peer Customer, f.Is Selected Customer
- Worksheet metadata: CB 05 — Customer Sales Comparison
```tableau
// Classifies records into selected and peer customer populations.

IF [f.Is Selected Customer] THEN
    "Selected Customer"
ELSEIF [f.Is Peer Customer] THEN
    "Peer Customer"
ELSE
    "Out of Scope"
END
```

### f.Is Peer Customer
- Type: boolean | Visibility: Visible
- Description: Field description: Identifies records associated with other valid corporate customers eligible for comparison.
- Referenced fields: Corporate Id, f.Is Selected Customer
- Worksheet metadata: CB 02 - Purchased Products, CB 03 - Customer Opportunities, CB 04 - Peer Customers, CB 05 — Customer Sales Comparison, CB 07 — Prioritized Customer Opportunities
```tableau
// Identifies corporate customers outside the selected customer.

NOT [f.Is Selected Customer]
AND NOT ISNULL([Corporate Id])
```

### f.Is Selected Customer
- Type: boolean | Visibility: Visible
- Description: Field description: Identifies records belonging to all accounts associated with the selected corporate customer.
- Referenced fields: Corporate Name, p.Selected Customer
- Worksheet metadata: CB 01 - Customer Sales, CB 02 - Purchased Products, CB 03 - Customer Opportunities, CB 04 - Peer Customers, CB 05 — Customer Sales Comparison, CB 07 — Prioritized Customer Opportunities
```tableau
// Identifies accounts belonging to the selected corporate customer.

[Corporate Name] = [p.Selected Customer]
```

### v.Customer Selection Valid
- Type: boolean | Visibility: Visible
- Description: Field description: Validates that the selected corporate customer resolves to exactly one unique corporate identifier.
- Referenced fields: Corporate Id, f.Is Selected Customer
- Worksheet metadata: CB 02 - Purchased Products, CB 03 - Customer Opportunities, CB 07 — Prioritized Customer Opportunities
```tableau
// Validates that the selected customer resolves to one corporate ID.

{ FIXED :
    COUNTD(
        IF [f.Is Selected Customer]
        THEN [Corporate Id]
        END
    )
} = 1
```

## 12 - Customer Analytical Measures

### cm.Average Purchasing Customer Units
- Type: real | Visibility: Visible
- Description: Field description: Average consolidated current-year sales volume among peer corporate customers purchasing the product.
- Referenced fields: cm.Peer Customer CY Units, cm.Purchasing Peer Customer Count
- Worksheet metadata: CB 07 — Prioritized Customer Opportunities
```tableau
// Calculates average sales volume among purchasing peer customers.

IF [cm.Purchasing Peer Customer Count] > 0 THEN
    [cm.Peer Customer CY Units] /
    [cm.Purchasing Peer Customer Count]
END
```

### cm.Customer Product Adoption %
- Type: real | Visibility: Visible
- Description: Field description: Percentage of available products purchased by a corporate customer within the displayed product group.
- Referenced fields: CY Units, Product ID
- Worksheet metadata: CB 06 — Customer Product Penetration Heatmap
```tableau
// Calculates the share of available products purchased by each customer.

COUNTD(
    IF [CY Units] > 0
    THEN [Product ID]
    END
)
/
COUNTD([Product ID])
```

### cm.Customer Sales Variance
- Type: integer | Visibility: Visible
- Description: Field description: Absolute year-over-year change in consolidated customer sales volume.
- Referenced fields: cm.Selected Customer CY Units, cm.Selected Customer PY Units
- Worksheet metadata: CB 01 - Customer Sales
```tableau
// Calculates year-over-year customer sales volume change.

[cm.Selected Customer CY Units] -
[cm.Selected Customer PY Units]
```

### cm.Customer Sales Variance %
- Type: real | Visibility: Visible
- Description: Field description: Percentage change in consolidated customer sales volume between fiscal years.
- Referenced fields: cm.Customer Sales Variance, cm.Selected Customer PY Units
- Worksheet metadata: CB 01 - Customer Sales
```tableau
// Calculates year-over-year customer sales growth.

IF [cm.Selected Customer PY Units] <> 0 THEN
    [cm.Customer Sales Variance] /
    [cm.Selected Customer PY Units]
END
```

### cm.Peer Customer CY Units
- Type: integer | Visibility: Visible
- Description: Field description: Combined current-year sales volume across corporate customers other than the selected customer.
- Referenced fields: CY Units, f.Is Peer Customer
- Worksheet metadata: CB 07 — Prioritized Customer Opportunities
```tableau
// Returns current-year sales across eligible peer customers.

SUM(
    IF [f.Is Peer Customer]
    THEN [CY Units]
    ELSE 0
    END
)
```

### cm.Peer Customer Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of distinct eligible corporate customers within the active filter context.
- Referenced fields: Corporate Id, f.Is Peer Customer
- Worksheet metadata: CB 04 - Peer Customers, CB 07 — Prioritized Customer Opportunities
```tableau
// Counts distinct corporate customers eligible for comparison.

COUNTD(
    IF [f.Is Peer Customer]
    THEN [Corporate Id]
    END
)
```

### cm.Peer Customer Penetration %
- Type: real | Visibility: Visible
- Description: Field description: Percentage of eligible corporate customers purchasing the product or product group.
- Referenced fields: cm.Peer Customer Count, cm.Purchasing Peer Customer Count
- Worksheet metadata: CB 07 — Prioritized Customer Opportunities
```tableau
// Calculates product adoption across eligible peer customers.

IF [cm.Peer Customer Count] > 0 THEN
    [cm.Purchasing Peer Customer Count] /
    [cm.Peer Customer Count]
END
```

### cm.Purchasing Peer Customer Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of distinct peer customers purchasing the product or product group during the current fiscal year.
- Referenced fields: CY Units, Corporate Id, f.Is Peer Customer
- Worksheet metadata: CB 07 — Prioritized Customer Opportunities
```tableau
// Counts distinct peer customers with current-year purchasing activity.

COUNTD(
    IF [f.Is Peer Customer]
        AND [CY Units] > 0
    THEN [Corporate Id]
    END
)
```

### cm.Selected Customer CY Units
- Type: integer | Visibility: Visible
- Description: Field description: Consolidated current-year sales volume across all accounts belonging to the selected corporate customer.
- Referenced fields: CY Units, f.Is Selected Customer
- Worksheet metadata: CB 01 - Customer Sales, CB 07 — Prioritized Customer Opportunities
```tableau
// Returns current-year sales across the selected customer's accounts.

SUM(
    IF [f.Is Selected Customer]
    THEN [CY Units]
    ELSE 0
    END
)
```

### cm.Selected Customer PY Units
- Type: integer | Visibility: Visible
- Description: Field description: Consolidated prior-year sales volume for the selected corporate customer.
- Referenced fields: PY Units, f.Is Selected Customer
- Worksheet metadata: CB 01 - Customer Sales, CB 07 — Prioritized Customer Opportunities
```tableau
// Returns prior-year sales across the selected customer's accounts.

SUM(
    IF [f.Is Selected Customer]
    THEN [PY Units]
    ELSE 0
    END
)
```

## 13 - Customer Opportunity Intelligence

### Customer Opportunity Type
- Type: string | Visibility: Visible
- Description: Field description: Classifies individual products according to consolidated customer purchasing activity and peer-customer demand.
- Referenced fields: cm.Peer Customer CY Units, cm.Peer Customer Count, cm.Selected Customer CY Units, cm.Selected Customer PY Units, v.Customer Selection Valid
- Worksheet metadata: CB 07 — Prioritized Customer Opportunities
```tableau
// Classifies customer-level recovery and new penetration opportunities.

IF NOT MIN([v.Customer Selection Valid]) THEN
    "Invalid Selection"

ELSEIF [cm.Selected Customer CY Units] > 0 THEN
    "Currently Purchased"

ELSEIF [cm.Peer Customer Count] = 0 THEN
    "No Eligible Peers"

ELSEIF [cm.Peer Customer CY Units] > 0 THEN

    IF [cm.Selected Customer PY Units] > 0 THEN
        "Recovery Opportunity"
    ELSE
        "New Penetration Opportunity"
    END

ELSE
    "No Peer Demand"
END
```

### f.Customer Product CY Units
- Type: integer | Visibility: Visible
- Description: Field description: Consolidated current-year sales for each product across the selected customer's accounts.
- Referenced fields: CY Units, Product ID, f.Is Selected Customer
- Worksheet metadata: CB 03 - Customer Opportunities
```tableau
// Returns selected-customer current-year sales at product level.

{ FIXED [Product ID] :
    SUM(
        IF [f.Is Selected Customer]
        THEN [CY Units]
        ELSE 0
        END
    )
}
```

### f.Customer Product PY Units
- Type: integer | Visibility: Visible
- Description: Field description: Consolidated prior-year sales for each product across the selected customer's accounts.
- Referenced fields: PY Units, Product ID, f.Is Selected Customer
- Worksheet metadata: CB 03 - Customer Opportunities
```tableau
// Returns selected-customer prior-year sales at product level.

{ FIXED [Product ID] :
    SUM(
        IF [f.Is Selected Customer]
        THEN [PY Units]
        ELSE 0
        END
    )
}
```

### f.Is Customer Opportunity
- Type: boolean | Visibility: Visible
- Description: Field description: Identifies products not purchased by any account within the selected corporate customer but purchased by eligible peer customers.
- Referenced fields: f.Customer Product CY Units, f.Peer Customer Product CY Units, v.Customer Selection Valid
- Worksheet metadata: CB 03 - Customer Opportunities
```tableau
// Identifies customer-level purchasing gaps supported by peer demand.

[v.Customer Selection Valid]
AND [f.Customer Product CY Units] = 0
AND [f.Peer Customer Product CY Units] > 0
```

### f.Peer Customer Product CY Units
- Type: integer | Visibility: Visible
- Description: Field description: Combined current-year product sales across eligible corporate customers.
- Referenced fields: CY Units, Product ID, f.Is Peer Customer
- Worksheet metadata: CB 03 - Customer Opportunities
```tableau
// Returns combined peer-customer sales at product level.

{ FIXED [Product ID] :
    SUM(
        IF [f.Is Peer Customer]
        THEN [CY Units]
        ELSE 0
        END
    )
}
```

## 14 - Customer KPI Measures

### ckpi.Customer New Penetration Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of actionable opportunities involving products not purchased during either observed fiscal year.
- Referenced fields: Product ID, f.Customer Product PY Units, f.Is Customer Opportunity
- Worksheet metadata: CB 03 - Customer Opportunities
```tableau
// Counts customer opportunities without prior-year purchasing activity.

COUNTD(
    IF [f.Is Customer Opportunity]
        AND [f.Customer Product PY Units] = 0
    THEN [Product ID]
    END
)
```

### ckpi.Customer Opportunity Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of actionable product opportunities identified for the selected corporate customer.
- Referenced fields: Product ID, f.Is Customer Opportunity
- Worksheet metadata: CB 03 - Customer Opportunities
```tableau
// Counts distinct peer-supported customer sales opportunities.

COUNTD(
    IF [f.Is Customer Opportunity]
    THEN [Product ID]
    END
)
```

### ckpi.Customer Portfolio Coverage %
- Type: real | Visibility: Visible
- Description: Field description: Percentage of the active product portfolio purchased by the selected corporate customer.
- Referenced fields: ckpi.Customer Portfolio Products, ckpi.Customer Purchased Products
- Worksheet metadata: CB 02 - Purchased Products
```tableau
// Calculates selected-customer product portfolio coverage.

IF [ckpi.Customer Portfolio Products] > 0 THEN
    [ckpi.Customer Purchased Products] /
    [ckpi.Customer Portfolio Products]
END
```

### ckpi.Customer Portfolio Products
- Type: integer | Visibility: Visible
- Description: Field description: Number of distinct products within the active customer benchmarking portfolio.
- Referenced fields: CY Units, Product ID, f.Is Peer Customer, f.Is Selected Customer, v.Customer Selection Valid
- Worksheet metadata: CB 02 - Purchased Products
```tableau
// Counts distinct products purchased by the selected customer or peers.

COUNTD(
    IF [v.Customer Selection Valid]
        AND ([f.Is Selected Customer] OR [f.Is Peer Customer])
        AND [CY Units] > 0
    THEN [Product ID]
    END
)
```

### ckpi.Customer Purchased Products
- Type: integer | Visibility: Visible
- Description: Field description: Number of distinct products purchased across all accounts belonging to the selected corporate customer.
- Referenced fields: CY Units, Product ID, f.Is Selected Customer, v.Customer Selection Valid
- Worksheet metadata: CB 02 - Purchased Products
```tableau
// Counts distinct products purchased by the selected customer.

COUNTD(
    IF [v.Customer Selection Valid]
        AND [f.Is Selected Customer]
        AND [CY Units] > 0
    THEN [Product ID]
    END
)
```

### ckpi.Customer Recovery Count
- Type: integer | Visibility: Visible
- Description: Field description: Number of actionable opportunities involving products previously purchased by the selected corporate customer.
- Referenced fields: Product ID, f.Customer Product PY Units, f.Is Customer Opportunity
- Worksheet metadata: CB 03 - Customer Opportunities
```tableau
// Counts customer opportunities with prior-year purchasing activity.

COUNTD(
    IF [f.Is Customer Opportunity]
        AND [f.Customer Product PY Units] > 0
    THEN [Product ID]
    END
)
```

## 15 - Customer Ranking & Prioritization

### Rank
- Type: integer | Visibility: Visible
- Description: Field description: Dynamic priority ranking of customer-level opportunities based on peer purchasing volume.
- Referenced fields: cr.Customer Opportunity Volume
- Worksheet metadata: CB 07 — Prioritized Customer Opportunities
```tableau
// Ranks customer opportunities by peer-customer sales volume.

RANK_DENSE(
    [cr.Customer Opportunity Volume],
    'desc'
)
```

### cr.Customer Opportunity Volume
- Type: integer | Visibility: Visible
- Description: Field description: Peer-customer sales volume used to prioritize actionable customer-level opportunities.
- Referenced fields: Customer Opportunity Type, cm.Peer Customer CY Units
- Worksheet metadata: CB 07 — Prioritized Customer Opportunities
```tableau
// Returns peer sales volume for eligible customer opportunities.

IF [Customer Opportunity Type] = "Recovery Opportunity"
    OR [Customer Opportunity Type] = "New Penetration Opportunity"
THEN
    [cm.Peer Customer CY Units]
END
```

### cr.Show Top N Customer Opportunities
- Type: boolean | Visibility: Hidden
- Description: Field description: Controls the number of displayed customer opportunity ranks using the existing Top N parameter.
- Referenced fields: Rank, p.Top N Opportunities
- Worksheet metadata: No direct column declaration found
```tableau
// Retains customer opportunities within the selected ranking threshold.

IFNULL(
    [Rank] <= [p.Top N Opportunities],
    FALSE
)
```
