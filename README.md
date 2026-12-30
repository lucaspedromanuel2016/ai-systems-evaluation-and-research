# AI Systems Evaluation and Research

A reproducible benchmark for local IT help desk agents. It compares a keyword baseline and a trained Naive Bayes agent, isolates the effect of a bounded retry, and supports adding local Ollama models. The benchmark measures accuracy, reliability, tool use, cost, latency, security outcomes, and escalation to human review.

## What the experiment found

Across 56 synthetic cases repeated three times per configuration, the trained agent with retries produced 156 exact outcomes out of 168 trials (92.9%). The keyword baseline with the same retry policy produced 126/168 (75.0%). With the classifier held fixed, one retry recovered all 18 transient-failure trials and lowered review referrals from 90/168 to 72/168. See the [research report](REPORT.md) and [reference scorecard](results/reference/scorecard.md).

## Reproduce the experiment

Use Python 3.10 or newer on Windows, macOS, or Linux. The reference experiment uses only the Python standard library. It requires no API keys, package installs, or paid services. On Windows, substitute `py -3` for `python` when needed.

```sh
python -m unittest -v
python benchmark.py --out results/local
python verify_reference.py results/local/trials.jsonl
```

Each run writes `trials.jsonl`, `scorecard.md`, and `manifest.json`. The verifier checks all per-trial fields except elapsed time against the committed reference run. Keep other experiments in separate output directories.

## Compare local language models

Start Ollama locally and run `ollama list` to see installed model names. Replace both placeholders with exact names from the list, including tags. If necessary, download models separately with `ollama pull MODEL_NAME`. Model suitability depends on your hardware, disk space, and model license.

```sh
python benchmark.py --model MODEL_A --model MODEL_B --repeats 1 --out results/ollama
```

Use one repeat for a first full-suite run and three for a repeated comparison. Increase `--timeout` if inference on your hardware needs more time. The runner uses only the local Ollama endpoint, saves its version and model digests, and records token counts where available. The committed report contains measured rules and classifier results. The Ollama adapter passed a mocked contract test and awaits a live local run.

## Repository contents

| Path | Contents |
|---|---|
| [METHODOLOGY.md](METHODOLOGY.md) | Experimental design, metric definitions, and controls |
| [REPORT.md](REPORT.md) | Measured findings, failure analysis, and limitations |
| [FDE.md](FDE.md) | Scope, acceptance evidence, and handover |
| [data/](data/) | Training phrases and 56 synthetic test cases |
| [results/reference/](results/reference/) | Raw trial records, scorecard, and manifest |
| [benchmark.py](benchmark.py) | Agent implementations, simulator, and experiment runner |
| [test_benchmark.py](test_benchmark.py) | Control and regression tests |
| [PUBLISH.md](PUBLISH.md) | GitHub setup and short repository description |

Created by Lucas Pedro Manuel
