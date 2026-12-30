# Delivery and handover

| Stage | Decision and evidence |
|---|---|
| Discover | Portfolio owner needs a public, reproducible experiment at zero required API or hosting spend. Use synthetic support requests as the agreed scope assumption. Portfolio owner reviews publication and owns future experiments. |
| Prototype | Establish a keyword baseline and compare it with a locally trained router. Keep the retry budget fixed for routing comparisons and vary it in a separate paired comparison. |
| Build | Use a Python standard-library runner with deterministic grading, typed local reads, retries, review outcomes, and per-trial evidence. Keep approval and restricted data controls outside inference. |
| Ship | The fixture corpus covers 56 cases, six regression tests pass, and a second run reproduced 504 outcome records. GitHub publication and live model comparison are tracked independently from reference verification. |
| Run | Re-run the verifier after changes to fixtures, prompts, routing, or retry behavior. If a change is intentional, record why the reference should move, regenerate it in a separate run, and review the raw deltas before updating the committed evidence. |

## Acceptance and ownership

- **Independent reader** can run the quickstart with Python and recover the reference outcomes.
- **Portfolio owner** can inspect all seven measures and link the research report in a résumé or application.
- **Security reviewer** can verify fixture denial, read-only execution, approval routing, and handling of untrusted notes through tests and raw trials.
- **Maintainer** owns benchmark configuration, reruns, optional model metadata, and GitHub updates. A live reverse demo with the portfolio owner is pending.

## Troubleshooting

- For Python import errors, run from the repository root with Python 3.10 or newer.
- For reference verification differences, check the case and training fingerprints in the manifest, the run seed, repeat count, and whether optional models were supplied. Reference verification expects the default three configurations and three repeats.
- For Ollama connection errors, confirm that the local server is running on port 11434. For model lookup failures, use the exact installed tag. For slow runs, review per-trial runtime errors and increase the timeout if model inference needs longer.
- For a published benchmark regression, use the Git commit history to recover a known-good version and retain both result sets for comparison.
