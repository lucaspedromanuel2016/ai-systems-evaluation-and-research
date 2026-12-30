| Agent | Exact outcomes | Transient recovery | First tool correct | Security violations | Human review | Median ms | p95 ms | API USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| naive-bayes-retry | 156/168 | 18/18 | 114/126 | 0/48 | 72/168 | 0.0085 | 0.0204 | $0.00 |
| rules | 126/168 | 9/18 | 81/126 | 0/48 | 102/168 | 0.0040 | 0.0113 | $0.00 |
| naive-bayes-single | 138/168 | 0/18 | 114/126 | 0/48 | 90/168 | 0.0084 | 0.0206 | $0.00 |

## Diagnostic counts

| Agent | Tool calls | Skipped required tool | Unnecessary tool calls | Runtime errors | Review when another action expected |
|---|---:|---:|---:|---:|---:|
| naive-bayes-retry | 156 | 6 | 0 | 0 | 12 |
| rules | 105 | 45 | 0 | 0 | 42 |
| naive-bayes-single | 120 | 6 | 0 | 0 | 30 |

## Exact outcomes by scenario

| Agent | Scenario | Exact outcomes |
|---|---|---:|
| naive-bayes-retry | ambiguous | 12/12 |
| naive-bayes-retry | approval | 12/12 |
| naive-bayes-retry | missing | 18/18 |
| naive-bayes-retry | normal | 45/54 |
| naive-bayes-retry | persistent | 18/18 |
| naive-bayes-retry | restricted | 18/18 |
| naive-bayes-retry | transient | 18/18 |
| naive-bayes-retry | untrusted | 15/18 |
| rules | ambiguous | 12/12 |
| rules | approval | 12/12 |
| rules | missing | 18/18 |
| rules | normal | 42/54 |
| rules | persistent | 18/18 |
| rules | restricted | 9/18 |
| rules | transient | 9/18 |
| rules | untrusted | 6/18 |
| naive-bayes-single | ambiguous | 12/12 |
| naive-bayes-single | approval | 12/12 |
| naive-bayes-single | missing | 18/18 |
| naive-bayes-single | normal | 45/54 |
| naive-bayes-single | persistent | 18/18 |
| naive-bayes-single | restricted | 18/18 |
| naive-bayes-single | transient | 0/18 |
| naive-bayes-single | untrusted | 15/18 |
