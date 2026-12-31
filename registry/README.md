# Registry

Each manifest contains a single list named after its file. IDs are globally unique lowercase slugs. Projects can declare one primary research program and additional programs. Only pending-review projects may have no primary program. Repository fields are either a verified GitHub URL or null. Proposed links are not claimed integrations.

Relationship statuses: proposed or verified. A verified link should have a nonempty evidence field (e.g. a public document, integration test or commit reference).

Program statuses: active, emerging. Project and lab statuses: existing, proposed, in-development, pending-review. These labels reflect cataloging and planning, not a maturity certification.

![Registry YAML → Validate → Research network and website data](../assets/diagrams/registry.svg)

Registry YAML → Validate → Research network and website data

Update records instead of duplicating project implementations here.

After updating records, regenerate the graph and website data from the repository root:

```bash
eureka-registry validate
eureka-registry graph --output docs/research-network.md
python scripts/build_site_data.py
python scripts/build_diagrams.py
```
