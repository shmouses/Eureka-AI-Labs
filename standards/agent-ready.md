# Agent-ready scientific repositories (draft v0.1)

**State:** experimental Eureka convention. Not a claim of universal interoperability or a formal external standard.

## Purpose

A repository should communicate its scientific purpose and operational contract to researchers and agents. Agent readiness is both a software engineering concern and a research opportunity: can an agent discover, reproduce, and safely interact with a scientific capability without extensive project-specific glue?

## Layer 1: humans and coding agents

| Component | Required information |
|---|---|
| README | Research question, methods, evidence, limitations, quick start, ownership |
| [AGENTS.md](https://agents.md/) | Agent-specific project navigation, setup, tests, conventions and boundaries |
| Repository manifest | Stable ID, role, maturity, real entry-point paths, command argument arrays, artifact destinations and side effects |
| Reproducible execution | Versioned dependencies, small runnable example, configuration, seeds, deterministic tests where practical |
| Data and artifact provenance | Source, version, license/permission, splits, scientific assumptions, known limitations |
| Evidence | Tests and documented experiment results; negative findings and failures |

The Eureka pilot manifest is named `agent-manifest.json`. See the [hub example](../agent-manifest.json) and [template](../templates/agent-ready/README.md). The manifest is descriptive: agents must inspect commands and obey the user's authorization, not execute arbitrary metadata automatically.

## Layer 2: optional scientific runtime

For a lab or benchmark, document the versioned scientific environment interface:

- A task ID, environment revision, science objective and seed.
- Observation schema that excludes hidden simulator truth.
- Action schema with types, ranges, constraints and invalid-action behavior.
- Deterministic or explicitly stochastic transitions; documented physical assumptions and noise.
- Budget accounting, reward definition, termination and truncation, trackable metrics, and separate evaluation protocol.
- A runnable local example and tests for reproducibility, invalid actions, budget exhaustion, and observation leakage.
- Permission and safety boundaries. Simulation should be distinguished from real-world execution; actual instrument control requires explicit authorization and domain-specific safeguards.

A future MCP interface may expose a deliberately bounded subset of safe operations, but is **optional** and not equivalent to agent readiness. Do not introduce network services or grant tool access until the local interface, validation, and approval boundaries work.

## Adoption ladder

1. Document an existing repository truthfully.
2. Test a clean setup and a minimal example.
3. Add manifest validation and deterministic checks to CI.
4. Compare agent task completion with and without agent-specific context.
5. For eligible labs, implement and validate the scientific runtime contract.
6. Consider interoperable tools only after the interface is useful and safe.

## Evaluation

Measure discovery accuracy, successful setup and reproducible execution, correct interpretation of the scientific claim, retries, time, compute/token cost where available, and unauthorized actions. Compare with a README-only baseline using identical tasks and report limitations. Scientific success is measured separately under the [evaluation standard](evaluation.md).

## Project status

The hub pilots layer 1 with an AGENTS.md and metadata manifest. No scientific runtime, external server, or cross-repository integration is implemented here. Use only assets whose ownership and permissions have been reviewed.
