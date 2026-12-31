"""Build browser-safe, public-facing website data from the validated registry."""
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from eureka_registry.cli import load_registry, validate  # noqa: E402


def public_data(data):
    projects = [
        {k: p[k] for k in ("id", "name", "status", "primary_program", "secondary_programs", "description")}
        for p in data["projects"] if p["status"] != "pending-review"
    ]
    laboratories = [
        {k: l[k] for k in ("id", "name", "status", "domain")}
        for l in data["laboratories"] if l["status"] != "pending-review"
    ]
    ids = {p["id"] for p in projects + laboratories}
    return {
        "programs": [{k: p[k] for k in ("id", "name", "question", "status", "color")} for p in data["programs"]],
        "projects": projects,
        "laboratories": laboratories,
        "relationships": [
            {k: r[k] for k in ("source", "target", "kind", "status")}
            for r in data["relationships"] if r["source"] in ids and r["target"] in ids
        ],
    }


def render(data):
    return "/* Generated from registry; do not edit. */\nwindow.EUREKA_DATA = " + json.dumps(public_data(data), ensure_ascii=True, indent=2) + ";\n"


def main():
    data = load_registry(ROOT)
    issues = validate(data)
    if issues:
        raise SystemExit("\n".join(issues))
    (ROOT / "docs" / "research-data.js").write_text(render(data), encoding="utf-8")


if __name__ == "__main__":
    main()
