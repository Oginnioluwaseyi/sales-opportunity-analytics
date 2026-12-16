# Validation results

Static metadata and independent Python checks against packaged raw data and uploaded output. Tableau runtime was not available; no interactive tests were executed here.

| Check | Result | Detail |
|---|---|---|
| Unique product-account pairs | PASS | 2880 |
| Complete scaffold | PASS |  |
| CY reconciles to transactions | PASS |  |
| PY reconciles to transactions | PASS |  |
| No null normalized units | PASS |  |
| Nonnegative units | PASS |  |
| Variance reconciles | PASS |  |
| Product and account master keys match | PASS |  |
| Packaged workbook CSV identical | PASS |  |
| Purchase flag reconciles | PASS |  |
| Opportunity flag reconciles | PASS |  |

## Independent scenario reconciliation

| Scope | CY units | PY units | Purchased | Gaps | Recovery | New | Peers |
|---|---:|---:|---:|---:|---:|---:|---:|
| Account / corporate | 237213 | 272480 | 29 | 18 | 4 | 14 | 4 |
| Account / division | 237213 | 272480 | 29 | 19 | 4 | 15 | 14 |
| Corporate | 1233347 | 1331349 | 47 | 1 | 0 | 1 | 11 |

Account scenarios select Demo Account 01; corporate selects Demo Corporate 12. All product groups. These are Python recomputations, not Tableau runtime results.

## Pending interactive checks
- Open packaged workbook on a clean machine; test both navigation buttons and About toggles.
- Switch account, comparison scope, customer and product group; reconcile counts and peer populations.
- Verify Top N and chart filter clearing; ensure chart-selected product group is understood as report-only.
- Select corporate bar, verify parameter changes and peers remain present.
- Test zero-opportunity customer and variance color states.
- Reconnect and run packaged Prep flow to a local output; compare to reference.
- Verify public presentation excludes QA tabs if desired.
