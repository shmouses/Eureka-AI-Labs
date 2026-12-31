# Scientific agent evaluation standard (draft v0.1)

Every benchmark should specify:

| Field | Requirement |
|---|---|
| Scientific task | Falsifiable objective and documented physical assumptions |
| Environment | Versioned implementation, initial-state distribution and transition model |
| Observations | Exact agent-visible information, measurements, noise and history |
| Actions | Constraints, supported operations and invalid-action handling |
| Rewards | Transparent reward definition and separate reporting metrics |
| Budgets | Matching experimental budgets; disclose compute and token usage |
| Baselines | Random, conventional domain-appropriate methods and relevant learned policies |
| Splits | Training, validation and test separation, including held-out task families |
| Reproducibility | Seeds, code revision, dependencies, config, raw per-run metrics |
| Reporting | Aggregate uncertainty, limitations, failures and negative results |

## Minimal environment contract

A Python environment should expose reset and step semantics compatible with Gymnasium where practical. Observations must not include hidden simulator state or ground-truth optimum unless the task explicitly makes that information observable. Track episode termination separately from budget truncation.

A laboratory is not automatically a digital twin: a digital twin requires a meaningful calibration or synchronization relationship to a physical system.

## Recommended initial SciReason-RL protocol

Use a configurable, seeded benchmark of noisy objective functions with a fixed measurement budget. Compare random search, Bayesian optimization and a learned policy under the same observable information. Report simple regret and success at budget, optimization cost, invalid actions, and performance over multiple seeds. Hold out complete function families rather than only random points. Model comparison claims must be supported by real results.
