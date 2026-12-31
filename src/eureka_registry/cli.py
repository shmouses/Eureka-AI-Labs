"""Validate a research registry and generate its version-controlled research network."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

import yaml

KINDS = ("programs", "projects", "laboratories", "relationships", "publications")
NODE_KINDS = ("programs", "projects", "laboratories", "publications")
SLUG = re.compile(r"^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$")
COLOR = re.compile(r"^#[0-9a-fA-F]{6}$")
PROJECT_STATUS = {"existing", "proposed", "in-development", "pending-review"}
PROGRAM_STATUS = {"active", "emerging"}


def load_registry(root: Path) -> dict:
    result = {}
    for kind in KINDS:
        path = root / "registry" / f"{kind}.yaml"
        with path.open(encoding="utf-8") as stream:
            data = yaml.safe_load(stream)
        if not isinstance(data, dict) or set(data) != {kind} or not isinstance(data[kind], list):
            raise ValueError(f"{path}: expected one top-level '{kind}' list")
        if any(not isinstance(item, dict) for item in data[kind]):
            raise ValueError(f"{path}: every entry must be a mapping")
        result[kind] = data[kind]
    return result


def is_url(value: object, github_only: bool = False) -> bool:
    if not isinstance(value, str):
        return False
    try:
        parsed = urlsplit(value)
    except ValueError:
        return False
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        return False
    if github_only:
        return parsed.hostname == "github.com" and len([x for x in parsed.path.split("/") if x]) == 2
    return True


def validate(data: dict) -> list[str]:
    errors: list[str] = []
    ids: dict[str, str] = {}
    for kind in NODE_KINDS:
        for pos, record in enumerate(data[kind], 1):
            entity_id = record.get("id")
            label = f"{kind}[{pos}]"
            if not isinstance(entity_id, str) or not SLUG.fullmatch(entity_id):
                errors.append(f"{label}: invalid id")
            elif entity_id in ids:
                errors.append(f"{label}: duplicate id {entity_id}")
            else:
                ids[entity_id] = kind
            field = "title" if kind == "publications" else "name"
            if not isinstance(record.get(field), str) or not record[field].strip():
                errors.append(f"{label}: missing {field}")

    programs = {k for k, v in ids.items() if v == "programs"}
    projects = {k for k, v in ids.items() if v == "projects"}
    for record in data["programs"]:
        entity_id = record.get("id")
        if record.get("status") not in PROGRAM_STATUS:
            errors.append(f"{entity_id}: invalid program status")
        color = record.get("color")
        if not isinstance(color, str) or not COLOR.fullmatch(color):
            errors.append(f"{entity_id}: invalid program color")
        if not isinstance(record.get("question"), str) or not record["question"].strip():
            errors.append(f"{entity_id}: missing research question")

    for kind in ("projects", "laboratories"):
        for record in data[kind]:
            entity_id = record.get("id")
            status = record.get("status")
            if status not in PROJECT_STATUS:
                errors.append(f"{entity_id}: invalid status")
            if record.get("repository") is not None and not is_url(record["repository"], True):
                errors.append(f"{entity_id}: invalid GitHub repository URL")
            if kind == "projects":
                primary = record.get("primary_program")
                if primary is None:
                    if status != "pending-review":
                        errors.append(f"{entity_id}: only pending-review projects may omit primary program")
                elif not isinstance(primary, str) or primary not in programs:
                    errors.append(f"{entity_id}: unknown primary_program")
                secondary = record.get("secondary_programs")
                if not isinstance(secondary, list) or any(not isinstance(p, str) or p not in programs for p in secondary):
                    errors.append(f"{entity_id}: invalid secondary_programs")
                elif len(secondary) != len(set(secondary)) or primary in secondary:
                    errors.append(f"{entity_id}: duplicate program membership")
                for field in ("type", "description", "attribution"):
                    if not isinstance(record.get(field), str) or not record[field].strip():
                        errors.append(f"{entity_id}: missing {field}")
            elif not isinstance(record.get("domain"), str) or not record["domain"].strip():
                errors.append(f"{entity_id}: missing domain")

    seen_relationships = set()
    valid_endpoints = {k for k, v in ids.items() if v in {"projects", "laboratories"}}
    for record in data["relationships"]:
        source, target, kind = (record.get(key) for key in ("source", "target", "kind"))
        if not all(isinstance(x, str) for x in (source, target, kind)):
            errors.append("relationship: source, target and kind must be strings")
            continue
        if source not in valid_endpoints or target not in valid_endpoints:
            errors.append(f"relationship {source} -> {target}: unresolved endpoint")
        if source == target:
            errors.append(f"relationship {source} -> {target}: self-link")
        if not SLUG.fullmatch(kind):
            errors.append(f"relationship {source} -> {target}: invalid kind")
        key = (source, target, kind)
        if key in seen_relationships:
            errors.append(f"relationship {source} -> {target}: duplicate")
        seen_relationships.add(key)
        status = record.get("status")
        if status not in {"proposed", "verified"}:
            errors.append(f"relationship {source} -> {target}: invalid status")
        if status == "verified" and (not isinstance(record.get("evidence"), str) or not record["evidence"].strip()):
            errors.append(f"relationship {source} -> {target}: verified relationship requires evidence")

    for record in data["publications"]:
        entity_id = record.get("id")
        refs = record.get("projects")
        if not isinstance(refs, list) or not refs or any(not isinstance(p, str) or p not in projects for p in refs):
            errors.append(f"{entity_id}: unknown or empty publication project references")
        if not is_url(record.get("url")):
            errors.append(f"{entity_id}: invalid publication URL")
        if not isinstance(record.get("year"), int):
            errors.append(f"{entity_id}: invalid publication year")
    return errors


def render_graph(data: dict) -> str:
    """Render an accessible relationship index and directly embedded vector map."""
    errors = validate(data)
    if errors:
        raise ValueError("; ".join(errors))

    def cell(value):
        return str(value).replace("|", "\\|").replace("\n", " ")

    programs = {p["id"]: p["name"] for p in data["programs"]}
    entities = {p["id"]: p["name"] for p in data["projects"] + data["laboratories"]}
    lines = [
        "# Research network",
        "",
        "Generated from the YAML registry. Proposed relationships are not claims of completed integrations.",
        "",
        "## Research portfolio",
        "",
        "| Research asset | Primary program | Secondary programs | Status |",
        "|---|---|---|---|",
    ]
    for project in data["projects"]:
        primary = programs.get(project.get("primary_program"), "Pending classification")
        secondary = ", ".join(programs[p] for p in project["secondary_programs"]) or "None recorded"
        lines.append("| " + " | ".join(map(cell, (project["name"], primary, secondary, project["status"]))) + " |")
    lines += ["", "## Digital laboratories", "", "| Laboratory | Domain | Status |", "|---|---|---|"]
    for lab in data["laboratories"]:
        lines.append("| " + " | ".join(map(cell, (lab["name"], lab["domain"], lab["status"]))) + " |")
    lines += [
        "", "## Research connections", "",
        "![Research asset to laboratory and project connections](../assets/diagrams/research-links.svg)",
        "", "Dashed lines indicate proposed links; solid lines indicate verified links.", "",
        "| Source | Relationship | Target |", "|---|---|---|",
    ]
    for relation in data["relationships"]:
        label = relation["kind"].replace("-", " ") + " (" + relation["status"] + ")"
        lines.append("| " + " | ".join(map(cell, (entities[relation["source"]], label, entities[relation["target"]]))) + " |")
    lines.extend(["", "## Recorded publications", ""])
    for publication in data["publications"]:
        lines.append(f'- [{publication["title"]}]({publication["url"]}) ({publication["year"]}; {publication["status"]})')
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path.cwd(), help="Path to hub repository")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("validate", help="Validate IDs, links, membership and evidence")
    graph = sub.add_parser("graph", help="Generate Markdown research network")
    graph.add_argument("--output", type=Path, help="Output path relative to repository root")
    args = parser.parse_args(argv)
    try:
        data = load_registry(args.root)
        errors = validate(data)
        if errors:
            print("\n".join(errors), file=sys.stderr)
            return 1
        if args.command == "validate":
            print("; ".join(f"{len(data[k])} {k}" for k in KINDS) + " validated")
        else:
            content = render_graph(data)
            if args.output:
                path = args.root / args.output
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
                print(f"Wrote {path}")
            else:
                print(content)
    except (OSError, ValueError, TypeError, yaml.YAMLError) as exc:
        print(f"Registry error: {exc}", file=sys.stderr)
        return 1
    return 0
