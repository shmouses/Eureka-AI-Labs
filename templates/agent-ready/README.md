# Agent-ready repository starter

Use this pattern for an authorized new Eureka research project, or adapt it to an existing repository after technical review.

```text
README.md
AGENTS.md
agent-manifest.json
src/
tests/
examples/
configs/
docs/
```

Add only files and directories that actually exist and are useful in that project. Start with an ordinary human-readable README. In AGENTS.md, tell coding agents how to navigate the project, install dependencies, run the smallest example and tests, understand generated files, preserve scientific evidence, and respect authority boundaries. Copy `agent-manifest.example.json` to `agent-manifest.json`, fill in verified details, and remove placeholder entries before use.

For a digital laboratory or scientific benchmark, add the scientific runtime contract described in the [agent-ready standard](../../standards/agent-ready.md) and [evaluation standard](../../standards/evaluation.md). Do not claim a simulator or tool server exists when only the documentation exists.
