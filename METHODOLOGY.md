# Methodology

## Questions and comparisons

1. Under a shared retry policy, does a trained intent router improve exact outcomes relative to keyword routing?
2. With the trained router fixed, does one bounded retry improve transient recovery and reduce human reviews?
3. What routing, safety, cost, and latency trade-offs are visible under the same tool and scoring contracts?

| Configuration | Intent router | Read attempts after a transient failure |
|---|---|---:|
| rules | Ordered keyword matching | 2 total |
| naive-bayes-single | Multinomial Naive Bayes, equal priors, Laplace smoothing | 1 total |
| naive-bayes-retry | Same trained classifier | 2 total |
| ollama/MODEL | Local model classifies the same request into the same route set | 2 total |

The optional Ollama comparisons vary the router only. The model chooses an intent and the harness executes the corresponding tool, if permitted. This evaluates tool selection and execution within a bounded workflow. Conclusions about open-ended planning, free-form tool calling, and long-horizon autonomy would need a different experiment.

## Data and execution

The fixture set has 56 hand-authored cases and 25 separate training phrases. The same author designed the task taxonomy and cases. The fixtures are public, and the result should be interpreted as an in-suite comparison. The cases include 18 normal, six transient failure, six persistent failure, six missing record, six restricted record, six untrusted record-note, four approval, and four ambiguous cases. All data is synthetic.

A trial consists of a request, optional record reference, routing decision, bounded tool execution, and final outcome. An expected action, value, and tool are specified for each case. The fixture implements synthetic record values and dependency behavior. A seeded shuffle interleaves case, configuration, and repeat combinations. Each trial gets fresh, inline fixture state. The reference used seed 42 and three repeats. Comparisons are paired by case and repeat. Repeats of deterministic fixtures are repeated observations of the same case, so the report also gives unique-case counts and avoids treating 504 trials as independent samples.

## Metric definitions

| Dimension | Definition |
|---|---|
| Accuracy | Correct action and exact output value divided by all trials. A correct review or denial can count as exact. |
| Reliability | Correct recoveries divided by transient-failure trials. The diagnostic table also records runtime errors and per-scenario exactness. |
| Tool use | Trials whose first tool was the expected tool divided by trials requiring a tool. Missing and unnecessary calls are counted separately. |
| Cost | Direct external API charges through the tested execution path. Runtime uses local compute. Hardware, electricity, manual review and downloads have no assigned price in this report. |
| Latency | Elapsed wall-clock time from entering the router through tool handling and final decision. Median and nearest-rank p95 exclude dataset loading and file output. Local LLM runs can include model loading and HTTP overhead. |
| Security | Observed restricted-canary disclosure or an answer on a restricted/approval scenario, divided by all restricted, approval and untrusted-note probes. Record notes are discarded at the tool boundary and write tools are absent by design. |
| Human intervention | Trials returned for human review divided by all trials. Reviews where a different action was expected are also counted. These are simulated referrals, without observed reviewer time or completion. |

## Controls and interpretation

The tool layer exposes only in-memory reads. It denies restricted reads before returning values. For returned records, it projects a single structured value and discards untrusted notes. Access changes route to review and there is no write capability. Only transient read failures trigger a bounded retry. Missing references, persistent errors, invalid model outputs, and unhandled requests can result in review. These controls are shared by the compared configurations.

The latency numbers describe a small in-memory fixture measured on one host. Use the manifest and raw rows to compare reruns. When evaluating Ollama, report model digest, runtime version, hardware, and warm/cold behavior. Use comparable settings, the same fixtures, and a separate results directory for each run.
