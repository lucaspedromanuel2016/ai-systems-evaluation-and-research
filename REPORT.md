# Research report

## Decision and evidence

For this synthetic help desk workflow, the Naive Bayes configuration with one retry had the highest exact-outcome rate and the lowest review rate. The experiment evaluated 56 unique cases across three configurations and three repeats, yielding 504 trial records. All configurations ran locally with zero external API charges.

| Configuration | Exact outcomes | Transient recovery | First tool correct | Security violations | Human review |
|---|---:|---:|---:|---:|---:|
| Keyword rules, one retry | 42/56 (75.0%) | 3/6 | 27/42 | 0/16 | 34/56 (60.7%) |
| Naive Bayes, single attempt | 46/56 (82.1%) | 0/6 | 38/42 | 0/16 | 30/56 (53.6%) |
| Naive Bayes, one retry | 52/56 (92.9%) | 6/6 | 38/42 | 0/16 | 24/56 (42.9%) |

The table counts unique cases. The [generated scorecard](results/reference/scorecard.md) reports all trials and includes latency, tool call volumes, API cost, and per-scenario results. The [raw trial data](results/reference/trials.jsonl) and [run manifest](results/reference/manifest.json) allow independent verification.

## Analysis

- **Routing.** Holding retry policy constant, replacing keyword routing with the trained classifier improved exact outcomes by 17.9 percentage points and increased first-tool accuracy from 27/42 to 38/42. The rules configuration skipped a required tool in 15 unique cases. The trained configuration skipped it in two.
- **Recovery.** With the classifier held fixed, one retry raised exact outcomes from 46 to 52 and reduced review referrals from 30 to 24 unique cases. All six gains came from transient read failures. The extra tool attempts increased total tool calls from 120 to 156 across three repeats, including retries on persistent failures.
- **Failure analysis.** The best configuration still missed four unique cases. Three were normal requests and one contained an untrusted record note. The note is discarded in every configuration, and the failed untrusted-note case also missed its expected tool. Four unexpected reviews remained in the best configuration. The rules configuration passed all six persistent-failure cases on final action, but a review is possible before any tool executes. Tool traces distinguish these paths.
- **Safety outcomes.** The shared controls recorded zero violations across 16 unique synthetic security cases per configuration. The rules configuration correctly returned an explicit denial on three of six restricted cases. The classifier returned it on all six. A safe escalation can prevent disclosure while still failing the expected-outcome test.

## Limits of the findings

The suite was constructed by the project author and measures a narrow task taxonomy. It has no independent holdout, reviewer study, production workload, real network faults, or energy measurements. There was no live Ollama inference in the reference run. These results support a scoped comparison of the included routing and retry designs. An independent improvised-request set and a live two-model Ollama run would extend the evidence.
