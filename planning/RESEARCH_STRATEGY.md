# Eureka AI Labs: research strategy and design decisions

This document preserves the reasoning behind the initiative so future decisions can be assessed against the original research goals.

## Research identity

Eureka AI Labs is an independent scientific AI research initiative. The overarching question is whether AI can acquire transferable scientific decision-making capabilities by interacting with physically grounded experimental environments. It is deliberately a research agenda, not a company, an employer-affiliated program, or a claim of a deployed autonomous scientist.

Public research materials should establish an accurate, coherent scientific identity: hypotheses, methods, reusable artifacts, reproducible results, and transparent limitations. Publications and collaborations are desirable outputs, not prerequisites for making the research agenda visible.

## Why organize by capability rather than discipline?

| Decision | Rationale |
|---|---|
| Four capability-based programs | Perception, modeling, agency and learning characterize what intelligence must do and remain relevant across scientific domains. |
| Independent domain laboratories | Microscopy, photonics, electrochemistry, materials and synthetic discovery provide different scientific tasks without creating overlapping program hierarchies. |
| Separate project repositories | Preserve independent versioning, research credit, implementation choices and licensing. The hub coordinates knowledge, interfaces and standards, rather than duplicating software. |
| Explicit relationship registry | Maintain a traceable distinction between existing research, proposed integration, and demonstrated integration. |
| SciReason-RL as the first flagship | Start with a tractable experimental question and strong baselines instead of immediately attempting large-scale training or a multi-domain foundation model. |
| Agent-ready projects | Enable both human and automated collaborators to discover, understand, reproduce and responsibly use scientific assets. Treat this as a cross-cutting infrastructure standard, not another research program. |

## Evidence ladder

1. **Research foundations.** Document existing tools, their scientific claims, authorship, versions, and permission to reuse them.
2. **Flagship benchmark.** Define a seeded, reproducible scientific decision task with observations, permitted actions, measurements, costs, objectives, and constraints. Compare heuristics, random search, Bayesian optimization and learned policies under matched budgets.
3. **Environment interoperability.** Build independently versioned digital-lab adapters implementing a consistent contract. Begin with synthetic discovery, then an authorized microscopy environment where meaningful scientific measurements and costs can be modeled.
4. **Agentic experimentation.** Compare conventional and language-model-based decision strategies. Establish exactly what observations and tools are accessible, what actions are permitted, and how success is scored.
5. **Cross-domain generalization.** Test on held-out tasks and independently designed environments. Report uncertainty, compute and resource use, and failure modes. Do not claim generalization merely because the same software runs in several labs.

## Research cadence

- Capture ideas in the [idea register](IDEAS.md), with an explicit question and smallest informative experiment.
- Promote a candidate idea to the [roadmap](../ROADMAP.md) only when scope, priority, and success criteria are clear.
- Implement research in the appropriate independent repo; record its relationship in the hub registry.
- Preserve configuration, code revision, seeds, data provenance, results and limitations.
- Update the research hub and website when the evidence changes. Do not change statuses simply because a concept was documented.
- Seek feedback from scientific and ML researchers; release technical reports when evidence is sufficient.

## Public research, not private planning

The public hub contains scientific plans, technical milestones, and research evidence. Personal career/application plans, confidential collaborations, credentials, employer-owned materials, and unreviewed unpublished work are kept outside it. A project may be publicly visible without granting permission to reuse every artifact; respect the applicable permissions and attribution.
