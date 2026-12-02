#!/usr/bin/env python3
"""Offline artifact tooling. Host agents supply authenticated design evidence."""
import argparse
import hashlib
import json
import os
import re
import tempfile
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from validate_artifacts import load, validate_schema, validate_bundle, unique

PHASES = ("design", "requirements", "srs", "jira", "codebase", "architecture", "implementation", "unit-tests", "ui-tests", "xcode", "review", "github")

def parse_figma(url):
    u=urlsplit(url)
    if u.scheme != "https" or u.hostname not in ("figma.com", "www.figma.com") or u.username or u.password or u.port not in (None,443):
        raise ValueError("Use an HTTPS Figma design/file URL")
    m=re.fullmatch(r"/(design|file)/([A-Za-z0-9_-]+)(?:/[^/]*)?/?",u.path)
    if not m: raise ValueError("Figma URL has no supported file key")
    values=parse_qs(u.query,keep_blank_values=True).get("node-id",[])
    node=None
    if values:
        if len(values)!=1 or not re.fullmatch(r"[0-9]+[-:][0-9]+",values[0]):
            raise ValueError("Invalid or ambiguous node-id")
        node=values[0].replace("-", ":")
    return {"url":url,"fileKey":m[2],"nodeId":node}

def parse_source(value):
    match=re.fullmatch(r'urn:ios-adlc:export:([a-f0-9]{64})',value)
    if match:return {'url':value,'fileKey':'LOCAL-'+match[1],'nodeId':None,'sourceKind':'local-export','archiveSha256':match[1]}
    return parse_figma(value)

def export_identity(path):
    return 'urn:ios-adlc:export:'+hashlib.sha256(Path(path).read_bytes()).hexdigest()

def atomic(path, data):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    fd,tmp=tempfile.mkstemp(dir=path.parent)
    try:
        with os.fdopen(fd,"w",encoding="utf-8") as f:
            f.write(data if isinstance(data,str) else json.dumps(data,indent=2)+"\n")
            f.flush();os.fsync(f.fileno())
        os.replace(tmp,path)
    finally:
        if os.path.exists(tmp): os.unlink(tmp)

def compile_models(design, requirements):
    validate_schema("design-model",design);validate_schema("requirements",requirements)
    issues=[];links=[]
    for i,q in enumerate(sorted(requirements["requirements"],key=lambda x:x["id"]),1):
        issues.append({"planId":"PLAN-"+str(int(hashlib.sha256(q["id"].encode()).hexdigest()[:16],16)),"issueType":"Story" if q["type"]=="functional" else "Task",
            "summary":q["id"]+": "+q["statement"][:180],"description":q["statement"],
            "sourceRequirements":[q["id"]],"sourceScreens":q.get("screens",[]),
            "acceptanceCriteria":q["acceptanceCriteria"],"duplicateSearch":{"performed":False,"matches":[]}})
        node=q["source"].get("figmaNodeId")
        links.append({"requirementId":q["id"],"figmaNodeIds":[node] if node else [],"screenIds":q.get("screens",[]),
                      "jiraKeys":[],"sourceFiles":[],"testIds":[],"buildEvidence":[]})
    bundle={"design-model":design,"requirements":requirements,
        "jira-plan":{"schemaVersion":"1.0","mode":"plan_only","issues":issues,"createdKeys":[]},
        "traceability":{"schemaVersion":"1.0","links":links}}
    validate_bundle(bundle)
    lines=["# "+design["project"]["name"]+" — Software Requirements Specification", "", "Generated from validated models. Unknowns require product decisions.", "", "## Design source",design["figma"]["url"],"", "## Screens"]
    for s in sorted(design["screens"],key=lambda x:x["id"]):
        lines += ["", "### "+s["id"]+" — "+s["name"],"Figma node: "+s["figmaNodeId"],"Evidence: "+s["source"]["kind"],"States: "+", ".join(s.get("states",[])),"Components: "+", ".join(s.get("components",[]))]
    lines += ["", "## Requirements and acceptance criteria"]
    for q in sorted(requirements["requirements"],key=lambda x:x["id"]):
        lines += ["", "### "+q["id"],q["statement"],"Evidence: "+q["source"]["kind"],"Screens: "+", ".join(q.get("screens",[])),""]
        lines += ["- "+ac for ac in q["acceptanceCriteria"]]
    lines += ["", "## Open questions"]
    questions=list(dict.fromkeys(design["openQuestions"]+requirements["openQuestions"]))
    lines += ["- "+q for q in questions] or ["No recorded questions; this is not evidence that backend behavior is specified."]
    lines += ["", "## Unspecified engineering contracts", "API endpoints, payloads, offline behavior, accessibility details, navigation and test implementation require evidenced specifications before coding. This generated document is a baseline, not approval to invent them.", ""]
    return bundle,"\n".join(lines)

def generate(design_path,requirements_path,out):
    out=Path(out)
    if out.exists() and any(out.iterdir()):
        raise ValueError("Output directory must be empty; preserve existing Jira keys and traceability")
    bundle,srs=compile_models(load(design_path),load(requirements_path))
    for n,data in bundle.items(): atomic(out/(n+".json"),data)
    atomic(out/"SRS.md",srs)
    digest=hashlib.sha256(json.dumps(bundle,sort_keys=True).encode()).hexdigest()
    state={"schemaVersion":"1.0","runId":"ADLC-"+digest[:12],"input":{"figma":parse_source(bundle["design-model"]["figma"]["url"]),"modelDigest":digest},"phases":{}}
    for phase in PHASES:
        state["phases"][phase]={"status":"pending","evidence":[],"outputs":[],"issues":[]}
    for phase,names in (("design",["design-model.json"]),("requirements",["requirements.json"]),("srs",["SRS.md"])):
        state["phases"][phase]={"status":"passed","evidence":["Validated model compilation; source authenticity must be checked by host agent"],"outputs":names,"issues":[]}
    state["phases"]["jira"]={"status":"blocked","evidence":[],"outputs":["jira-plan.json"],"issues":["Live duplicate search and authorized issue creation not performed"]}
    validate_schema("adlc-run",state);atomic(out/"run.json",state)
    return state

def diff_models(before,after):
    validate_schema("design-model",before);validate_schema("design-model",after)
    if before["figma"]["fileKey"] != after["figma"]["fileKey"]:
        raise ValueError("Cannot diff different Figma files")
    unique(before["screens"],"id","before screen");unique(after["screens"],"id","after screen")
    b={s["id"]:s for s in before["screens"]};a={s["id"]:s for s in after["screens"]}
    return {"added":sorted(a.keys()-b.keys()),"removed":sorted(b.keys()-a.keys()),"changed":sorted(k for k in a.keys()&b.keys() if a[k]!=b[k]),
        "sharedDesignChanged":any(before[k]!=after[k] for k in ("components","tokens","flows")),
        "policy":"Review affected requirements, tests and Jira items; no automatic deletion or update"}

def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest="command",required=True)
    u=sub.add_parser("parse-url");u.add_argument("url")
    g=sub.add_parser("generate");g.add_argument("--design",required=True);g.add_argument("--requirements",required=True);g.add_argument("--out",required=True)
    d=sub.add_parser("diff");d.add_argument("before");d.add_argument("after")
    a=p.parse_args()
    try:
        if a.command=="parse-url": result=parse_figma(a.url)
        elif a.command=="generate": result=generate(a.design,a.requirements,a.out)
        else: result=diff_models(load(a.before),load(a.after))
        print(json.dumps(result,indent=2));return 0
    except (ValueError,OSError,KeyError,TypeError) as e:
        p.exit(1,f"ERROR: {e}\n")
if __name__=="__main__": raise SystemExit(main())
