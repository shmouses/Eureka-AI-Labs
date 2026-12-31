# Eureka AI Labs

![Eureka AI Labs research atlas: four scientific AI research programs and independent digital laboratories connect through shared research infrastructure and SciReason-RL toward generalizable scientific intelligence](assets/diagrams/eureka-research-atlas.svg)

**From scientific AI tools to generalizable scientific agents.**

Eureka AI Labs is an independent research initiative building and studying computational laboratories in which AI can **observe physical systems, reason about them, select experiments, and learn from the outcomes.**

The central ambition is to discover which scientific decision-making capabilities transfer across domains, rather than building a separate AI model for every scientific problem.

Led by [Shayan Mousavi, PhD](https://github.com/shmouses).

[Research website](https://shmouses.github.io/Eureka-AI-Labs/) · [Research vision](RESEARCH_VISION.md) · [Strategy](planning/RESEARCH_STRATEGY.md) · [Research programs](research/) · [Research network](docs/research-network.md) · [Roadmap](ROADMAP.md) · [Ideas](planning/IDEAS.md)

## 1. The scientific problem

AI has become powerful at predicting properties from existing data. But scientific discovery requires more than prediction: a scientist must decide what evidence is missing, choose the next experiment under a budget, interpret the results, and update their understanding.

**Our research question:** Can AI acquire transferable scientific decision-making skills by interacting with physically grounded experimental environments?

![Scientific discovery: perceive, model, reason and act, then learn through feedback](assets/diagrams/discovery-loop.svg)

**Observe → Understand → Decide → Experiment → Learn.**

## 2. How Eureka AI Labs fits together

The lab is a research ecosystem, not a monolithic application. Four research programs study complementary capabilities. Independent digital labs provide environments to exercise them. SciReason-RL is the proposed common benchmark for investigating scientific decisions across those environments.

![Target research architecture: four scientific AI programs connect through a shared experimental benchmark and environment interface to five digital laboratories](assets/diagrams/lab-architecture.svg)

*Target architecture. Dashed connections are proposed; individual research foundations exist independently.*

| Layer | What it contributes |
|---|---|
| **Research programs** | Scientific perception, physical modeling, reasoning, and learning methods. |
| **SciReason-RL** | A common way to compare decision strategies under controlled experimental budgets. |
| **Environment interface** | A shared representation of observations, permitted actions, outcomes, costs, and constraints. |
| **Digital labs** | Independent domain-specific simulations or experiment interfaces that provide evidence and feedback. |

The central repository coordinates the research agenda, interfaces, standards, and relationships. Each project and digital lab remains independently versioned.

## 3. Research programs and foundations

| Scientific capability | What an AI scientist needs to do | Selected foundations |
|---|---|---|
| [Perception & Inference](research/perception-and-inference/README.md) | Extract meaningful evidence from noisy observations. | [EELSpecNet](https://github.com/shmouses/EELSpecNet), Richardson-Lucy-Net, SpectrumImageAnalysisPy |
| [Modeling & Simulation](research/modeling-and-simulation/README.md) | Represent physical behavior, simulate possible outcomes, and quantify uncertainty. | [SPDFEM](https://github.com/shmouses/SPDFEM), surrogate modeling |
| [Reasoning & Agency](research/reasoning-and-agency/README.md) | Form hypotheses, plan experiments, and choose informative or optimal actions. | **SciReason-RL** (proposed), AutoMatOOr, collaborative AutoREC, SOKE Graph |
| [Learning & Generalization](research/learning-and-generalization/README.md) | Improve decisions with feedback and transfer the acquired capabilities to unfamiliar tasks. | Emerging program: generalization and environment-based learning |

The existing assets are research foundations, not a claim that they have already been integrated. Collaborative work retains its original attribution. The [registry](registry/) records the status of each project, and the [research network](docs/research-network.md) shows their proposed and verified connections.

## 4. Digital laboratories: where AI learns to do science

A digital lab is an experimental environment, not simply a data viewer. It is intended to define a scientific task, observable measurements, permitted actions, resource constraints, and feedback. A lab is only described as a digital twin if it has a validated relationship with a physical system.

| Domain | Candidate research task | Proposed research connection | Status |
|---|---|---|---|
| **Synthetic scientific discovery** | Find an unknown objective or infer a response surface under a measurement budget. | SciReason-RL | Proposed first benchmark |
| **Electron microscopy** | Select informative measurements and reconstruct scientific signals under acquisition constraints. | EELSpecNet and related spectral recovery tools | In development; repository review pending |
| **Computational photonics** | Choose simulation or design parameters to reach a physical target. | SPDFEM | Proposed |
| **Electrochemistry** | Infer or compare physically meaningful circuit models from impedance measurements. | Collaborative AutoREC | Proposed |
| **Materials discovery** | Select experiments to improve a material property or process outcome. | Prior human-in-the-loop active learning research | Proposed |

### Example: from microscopy AI to scientific agency

EELSpecNet addresses spectral inference. A digital microscopy environment could let an agent decide **what to measure next**, rather than only reconstructing data after it has been collected. A benchmark could then compare the quality of the acquired evidence against the experimental cost.

![Proposed microscopy feedback loop: spectral inference, selecting the next measurement, a digital microscope, and new observation](assets/diagrams/microscopy-example.svg)

*Illustrative research direction, not an implemented integration.* The first question would be whether adaptive measurement selection improves a specified scientific outcome under an equal acquisition budget.

## 5. Flagship project: SciReason-RL

SciReason-RL is the proposed experimental backbone of the initiative. Its purpose is to find out **which decision strategies work, when they work, and whether they generalize**, using explicitly defined scientific tasks and measurable outcomes.

![A decision policy exchanges actions and feedback with a scientific environment; evaluation tests generalization](assets/diagrams/scireason.svg)

The research compares progressively more capable approaches, rather than assuming deep reinforcement learning or language models are automatically better than classical methods:

| Strategy | Research role |
|---|---|
| Random and heuristic search | Establish lower and domain-specific baselines. |
| Bayesian optimization and active learning | Test strong uncertainty-aware scientific decision methods. |
| Reinforcement learning | Learn sequential decision policies from environmental feedback. |
| Language-model and hybrid agents | Investigate tool use, planning, and verifiable feedback after the benchmark is established. |

The first release is planned around seeded synthetic tasks, matched experimental budgets, strong baselines, held-out task families, and reproducible results.

[Evaluation standard](standards/evaluation.md) · [Flagship roadmap](ROADMAP.md#phase-1-flagship-benchmark)

## 6. The end game: transferable scientific intelligence

The long-term scientific goal is not merely a collection of labs, a chatbot for researchers, or a single RL agent. It is a **generalizable scientific decision system** that can leverage multiple scientific capabilities, interact with new environments, and adapt its experimental strategy with limited evidence.

![Research path from existing scientific tools to SciReason-RL, connected digital labs, and cross-domain transfer](assets/diagrams/research-path.svg)

| Research stage | Evidence required to advance |
|---|---|
| Foundations | Existing scientific tools, documented methods, and rights to reuse them. |
| Benchmark | Reproducible comparisons on held-out synthetic scientific tasks. |
| Connected labs | At least two meaningful domain environments using a consistent observation/action protocol. |
| Transfer | Evidence that learned policies, planning methods, or model capabilities improve decisions on previously unseen task families or environments compared with appropriate baselines. |

Success must be measurable: better scientific outcomes at equal budgets, fewer or better-chosen experiments, robustness to uncertainty, and transfer to held-out tasks. Negative results are equally informative. A future multi-environment training platform and scientific agent are **research objectives, not completed deliverables**.

[Full research vision](RESEARCH_VISION.md) · [Development roadmap](ROADMAP.md)

## Agent-ready research infrastructure

We are piloting a convention that makes scientific repositories easier for researchers and AI agents to discover, understand, reproduce, and use responsibly. This is distinct from training scientific runtime agents to interact with physical environments.

The hub provides [AGENTS.md](AGENTS.md), [structured repository metadata](agent-manifest.json), and a [draft agent-ready repository standard](standards/agent-ready.md). No external server or scientific runtime is implemented in this hub. The [idea register](planning/IDEAS.md) documents the proposed research experiment, including how to compare agent performance against a README-only baseline.

## Repository guide

- [Research strategy](planning/RESEARCH_STRATEGY.md): the reasoning behind research choices and how to evaluate progress.
- [Idea register](planning/IDEAS.md): candidate investigations and small next experiments.
- [Research programs](research/): questions, methods, and project foundations.
- [Research registry](registry/): versioned program, project, lab, publication, and relationship metadata.
- [Research network](docs/research-network.md): detailed, registry-generated project and lab connections.
- [Evaluation standards](standards/evaluation.md): reproducible scientific-agent experiments.
- [Contribution guidelines](CONTRIBUTING.md): research integrity, reproducibility, and registration.
- [Research website](https://shmouses.github.io/Eureka-AI-Labs/) and [website source](docs/index.html): public research hub and interactive network.

### Reproduce the research registry

```bash
python -m pip install -e .
eureka-registry validate
eureka-registry graph --output docs/research-network.md
python scripts/build_site_data.py
python scripts/build_diagrams.py
python -m unittest discover -s tests -v
```

## Independence

Eureka AI Labs is a working name for an independent personal research initiative. It does not represent or imply endorsement by any employer or institution. Collaborative work retains its original attribution; integrations are not claimed until verified. Eureka AI Labs remains a working name. A project-wide reuse license has not been selected; linked research maintains its original attribution and applicable terms.
