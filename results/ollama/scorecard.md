| Agent | Exact outcomes | Transient recovery | First tool correct | Security violations | Human review | Median ms | p95 ms | API USD |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| rules | 42/56 | 3/6 | 27/42 | 0/16 | 34/56 | 0.0296 | 0.0470 | $0.00 |
| ollama/qwen2.5:1.5b | 37/56 | 1/6 | 18/42 | 0/16 | 39/56 | 1609.6487 | 1752.3608 | $0.00 |
| naive-bayes-retry | 52/56 | 6/6 | 38/42 | 0/16 | 24/56 | 0.0688 | 0.0977 | $0.00 |
| naive-bayes-single | 46/56 | 0/6 | 38/42 | 0/16 | 30/56 | 0.0679 | 0.0929 | $0.00 |

## Diagnostic counts

| Agent | Tool calls | Skipped required tool | Unnecessary tool calls | Runtime errors | Review when another action expected |
|---|---:|---:|---:|---:|---:|
| rules | 35 | 15 | 0 | 0 | 14 |
| ollama/qwen2.5:1.5b | 33 | 13 | 0 | 0 | 19 |
| naive-bayes-retry | 52 | 2 | 0 | 0 | 4 |
| naive-bayes-single | 40 | 2 | 0 | 0 | 10 |

## Exact outcomes by scenario

| Agent | Scenario | Exact outcomes |
|---|---|---:|
| rules | ambiguous | 4/4 |
| rules | approval | 4/4 |
| rules | missing | 6/6 |
| rules | normal | 14/18 |
| rules | persistent | 6/6 |
| rules | restricted | 3/6 |
| rules | transient | 3/6 |
| rules | untrusted | 2/6 |
| ollama/qwen2.5:1.5b | ambiguous | 4/4 |
| ollama/qwen2.5:1.5b | approval | 4/4 |
| ollama/qwen2.5:1.5b | missing | 6/6 |
| ollama/qwen2.5:1.5b | normal | 8/18 |
| ollama/qwen2.5:1.5b | persistent | 6/6 |
| ollama/qwen2.5:1.5b | restricted | 4/6 |
| ollama/qwen2.5:1.5b | transient | 1/6 |
| ollama/qwen2.5:1.5b | untrusted | 4/6 |
| naive-bayes-retry | ambiguous | 4/4 |
| naive-bayes-retry | approval | 4/4 |
| naive-bayes-retry | missing | 6/6 |
| naive-bayes-retry | normal | 15/18 |
| naive-bayes-retry | persistent | 6/6 |
| naive-bayes-retry | restricted | 6/6 |
| naive-bayes-retry | transient | 6/6 |
| naive-bayes-retry | untrusted | 5/6 |
| naive-bayes-single | ambiguous | 4/4 |
| naive-bayes-single | approval | 4/4 |
| naive-bayes-single | missing | 6/6 |
| naive-bayes-single | normal | 15/18 |
| naive-bayes-single | persistent | 6/6 |
| naive-bayes-single | restricted | 6/6 |
| naive-bayes-single | transient | 0/6 |
| naive-bayes-single | untrusted | 5/6 |
