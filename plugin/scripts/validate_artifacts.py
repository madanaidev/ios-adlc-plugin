#!/usr/bin/env python3
"""Validate actual schema instances and graph coverage; fail closed."""
import argparse
import json
import sys
from pathlib import Path
try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    raise SystemExit("Install dependencies first: python3 -m pip install -r requirements.txt")
ROOT = Path(__file__).resolve().parents[1]
NAMES = ("design-model", "requirements", "jira-plan", "traceability")

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def validate_schema(name, data):
    schema = load(ROOT / "schemas" / (name + ".schema.json"))
    Draft202012Validator.check_schema(schema)
    errors = sorted(Draft202012Validator(schema, format_checker=FormatChecker()).iter_errors(data), key=lambda e: str(e.path))
    if errors:
        raise ValueError("; ".join(f"{name}:{'/'.join(map(str,e.path))}: {e.message}" for e in errors))

def unique(items, field, label):
    ids = [item[field] for item in items]
    if len(ids) != len(set(ids)):
        raise ValueError(f"duplicate {label} identifiers")
    return set(ids)

def validate_bundle(bundle, complete=False):
    for name in NAMES:
        validate_schema(name, bundle[name])
    d, r, j, t = (bundle[n] for n in NAMES)
    screens = unique(d["screens"], "id", "screen")
    reqs = unique(r["requirements"], "id", "requirement")
    unique(j["issues"], "planId", "plan")
    linked = unique(t["links"], "requirementId", "traceability")
    if not screens or not reqs:
        raise ValueError("design and requirements must be nonempty")
    components = unique(d["components"], "id", "component")
    nodes = {s["figmaNodeId"] for s in d["screens"]}
    if len(nodes) != len(d["screens"]):
        raise ValueError("duplicate screen Figma nodes")
    nodes.update(c["figmaNodeId"] for c in d["components"])
    def refs(values, known, label):
        missing = set(values) - known
        if missing:
            raise ValueError(f"unknown {label}: {sorted(missing)}")
    for screen in d["screens"]:
        refs(screen.get("components", []), components, "component")
    unique(d["flows"], "id", "flow")
    for flow in d["flows"]:
        refs([flow["fromScreen"], flow["toScreen"]], screens, "flow screen")
    for q in r["requirements"]:
        refs(q.get("screens", []), screens, "screen")
        if q["source"].get("figmaNodeId"):
            refs([q["source"]["figmaNodeId"]], nodes, "requirement source node")
        if (q["type"] == "business_rule") != q["id"].startswith("BR-"):
            raise ValueError("requirement ID/type mismatch")
    covered = set()
    for issue in j["issues"]:
        refs(issue["sourceRequirements"], reqs, "Jira requirement")
        refs(issue.get("sourceScreens", []), screens, "Jira screen")
        covered.update(issue["sourceRequirements"])
        if j["mode"] != "plan_only" and not issue["duplicateSearch"]["performed"]:
            raise ValueError("creation requires duplicate search evidence")
    if covered != reqs or linked != reqs:
        raise ValueError("every requirement needs Jira plan and traceability coverage")
    by_req = {q["id"]: q for q in r["requirements"]}
    for link in t["links"]:
        refs(link["screenIds"], screens, "trace screen")
        refs(link["figmaNodeIds"], nodes, "trace node")
        refs(link["jiraKeys"], set(j["createdKeys"]), "created Jira key")
        if set(link["screenIds"]) != set(by_req[link["requirementId"]].get("screens", [])):
            raise ValueError("trace screen coverage differs from requirement")
        source_node = by_req[link["requirementId"]]["source"].get("figmaNodeId")
        if source_node and source_node not in link["figmaNodeIds"]:
            raise ValueError("trace missing requirement source node")
        if complete and any(not link[k] for k in ("sourceFiles", "testIds", "buildEvidence")):
            raise ValueError("completion requires source/test/build evidence for every requirement")
    return bundle

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--directory", type=Path, default=ROOT/"examples")
    p.add_argument("--complete", action="store_true")
    a=p.parse_args()
    try:
        validate_bundle({n:load(a.directory/(n+".json")) for n in NAMES}, a.complete)
    except (ValueError, OSError, KeyError, TypeError) as e:
        print(f"ERROR: {e}",file=sys.stderr); return 1
    print("PASS: schema validation and requirement coverage")
    return 0
if __name__ == "__main__":
    sys.exit(main())
