# Research idea register

Record ideas before they become roadmap commitments. Each entry should include the rationale, smallest informative experiment, success criteria, and a status of proposed, piloting, active, deferred, or validated.

## IDEA-001: Agent-friendly scientific repositories

**Status:** piloting (hub documentation and metadata only).  
**Scope:** shared research infrastructure across all programs and digital laboratories.

**Question:** Can a repository be structured so an AI agent can discover its capabilities, understand scientific assumptions, reproduce an experiment, and use a scientific tool safely with minimal bespoke prompting?

**Two distinct use cases**

1. **Agent-assisted software and research work:** predictable project instructions, reproducible setup, entry points, tests, data provenance, method documentation, and structured discovery metadata.
2. **Scientific runtime agents:** a versioned interface to scientific environments, including observation/action schemas, experiment budgets, constraints, feedback, evaluation, and explicit permission limits.

**First implementation:** the hub now provides [AGENTS.md](../AGENTS.md) and a [machine-readable repository manifest](../agent-manifest.json). These are a pilot discovery and maintenance convention, not a deployed AI agent or external tool server.

**Smallest experiment:** compare a baseline coding agent using the ordinary README with an agent given the additional structured context. Ask both to find the research question, identify the appropriate entry point, run the deterministic validation suite, and produce an accurate summary of current versus proposed capabilities. Record success, retries, elapsed time, token use where available, and any unauthorized or incorrect actions.

**Next experiment:** apply the convention to one authorized independent repository, ideally SciReason-RL when implemented. Add a small, deterministic environment task and evaluate whether an agent can use its observation/action interface without accessing hidden state or exceeding the budget.

**Success evidence:** accurate capability discovery, a reproducible test run, fewer clarification steps or failures, and no permission boundary violations. A negative or inconclusive comparison is a valid research outcome.

**Open questions:** Which metadata is actually useful across different coding agents? What level of standardized scientific interface is practical without hiding domain physics? When, if ever, should a project expose an MCP server? Avoid claiming universal compatibility until it is tested.

See the [draft agent-ready repository standard](../standards/agent-ready.md) and [starter template](../templates/agent-ready/README.md).

## IDEA-002: Transfer of scientific decision policies

**Status:** proposed.  
Compare performance on held-out synthetic task families, then evaluate whether an approach trained or adapted in one scientific environment improves decisions in another under matched budgets. Defer domain transfer claims until at least two independently validated environments exist. This is the central scientific hypothesis, developed through SciReason-RL.
