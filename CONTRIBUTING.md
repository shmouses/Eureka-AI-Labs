# Research and contribution guidelines

This repository is an independent research coordination hub. Repository visibility does not imply that a project-wide reuse license has been granted. Contribution and licensing terms remain under review.

## Register a project

1. Choose one primary research program and optional secondary programs.
2. Describe the research question, project type, status and repository if verified.
3. Declare ownership or collaborative attribution; link original work rather than claiming it.
4. Add relationships as explicit proposed or verified links.
5. Run the registry checks and regenerate the graph.

```bash
eureka-registry validate
eureka-registry graph --output docs/research-network.md
python scripts/build_site_data.py
python scripts/build_diagrams.py
python -m unittest discover -s tests -v
```

Use the [agent-ready repository standard](standards/agent-ready.md) as a pilot for project documentation and reproducibility. Keep implementation code inside independently maintained project repositories. Avoid unpinned cross-repository runtime dependencies until a tested integration exists.

## Research integrity

Document hypotheses, baselines, data provenance, splits, seeds, metrics, code revisions, dependencies and resource budgets. Keep agent-facing observations separate from hidden truth. Report limitations, negative results and individual contributions.

Only use data, code, models and resources with appropriate authorization. Do not commit credentials, proprietary employer materials, unpublished third-party work, or personally identifiable data. Before external collaborations and publication, confirm permissions and attribution.
