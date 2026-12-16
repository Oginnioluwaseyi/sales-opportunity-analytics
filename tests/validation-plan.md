# Validation plan

Expected values independently computed from the supplied fictional input files. Tableau execution remains pending.

| Test | Expected |
|---|---:|
| Products | 48 |
| Accounts | 60 |
| Transactions | 22256 |
| Ranked products | 48 |
| Unique scaffold rows | 2880 |
| CY purchased combinations | 1781 |
| CY gaps | 1099 |
| No purchase in either FY | 671 |
| Prior-only gaps | 428 |
| CY unit total | 15999395 |
| PY unit total | 17169849 |

Compare each account-product key and CY/PY value with data/expected/opportunity_reference.csv. Verify unique keys, null handling and rank tie behavior. For each selected account, verify peer scope excludes self, peer opportunities have positive peer CY and zero selected CY; repeat at corporate level. Check filters and export rows, zero-PY handling and absence of identifiers from real organizations. Record actual results after running Tableau. No Tableau tests have been executed.
