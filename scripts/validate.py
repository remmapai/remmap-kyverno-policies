#!/usr/bin/env python3
"""Structural and metadata validation for the RemMap Kyverno policy pack."""
import os, re, sys, json, yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED = ["disallow-privileged-containers","disallow-host-namespaces","disallow-host-path","require-run-as-nonroot",
 "disallow-privilege-escalation","drop-all-capabilities","require-readonly-rootfs","disallow-latest-tag",
 "require-resource-limits","restrict-seccomp-profile","disallow-default-namespace","restrict-seccomp-profile"]
EXPECTED = [e for i, e in enumerate(EXPECTED) if e not in EXPECTED[:i]]
EXPECTED = ["disallow-privileged-containers","disallow-host-namespaces","disallow-host-path","require-run-as-nonroot",
 "disallow-privilege-escalation","drop-all-capabilities","require-readonly-rootfs","disallow-latest-tag",
 "require-resource-limits","restrict-seccomp-profile","disallow-default-namespace","disallow-docker-socket-mount",
 "require-image-digest","disallow-hardcoded-ai-cloud-secrets","disallow-automount-service-account-token",
 "restrict-cluster-admin-binding","restrict-wildcard-rbac","require-ai-agent-imds-isolation",
 "require-sbom-provenance-annotation"]
RBAC = {"restrict-cluster-admin-binding", "restrict-wildcard-rbac"}
RBAC_KINDS = {"ClusterRoleBinding", "RoleBinding", "ClusterRole", "Role"}
VERSION = "0.2.0"
RFC3339 = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$")
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
BANNED = ["lane 1", "lane 2", "chief of staff", "jasper", "grokbuilds", "mac mini", "badlands"]
errors = []

def err(msg):
    errors.append(msg)

def load(path):
    try:
        with open(path) as f:
            return yaml.safe_load(f)
    except Exception as e:
        err(f"{os.path.relpath(path, ROOT)}: YAML parse error: {e}")
        return None

repo_md = load(os.path.join(ROOT, "artifacthub-repo.yml"))
if not isinstance(repo_md, dict) or not repo_md.get("owners"):
    err("artifacthub-repo.yml: missing owners")
else:
    for o in repo_md["owners"]:
        if o.get("email") != "contact@remmap.com" or not o.get("name"):
            err("artifacthub-repo.yml: owner must be RemMap <contact@remmap.com>")

for name in EXPECTED:
    d = os.path.join(ROOT, name)
    ppath = os.path.join(d, name + ".yaml")
    for req in (ppath, os.path.join(d, "artifacthub-pkg.yml"), os.path.join(d, "README.md")):
        if not os.path.isfile(req):
            err(f"missing {os.path.relpath(req, ROOT)}")
    if not os.path.isfile(ppath):
        continue
    p = load(ppath)
    if not isinstance(p, dict):
        continue
    if p.get("apiVersion") != "kyverno.io/v1":
        err(f"{name}: apiVersion must be kyverno.io/v1")
    if p.get("kind") != "ClusterPolicy":
        err(f"{name}: kind must be ClusterPolicy")
    if (p.get("metadata") or {}).get("name") != name:
        err(f"{name}: metadata.name must equal the directory and file name")
    ann = (p.get("metadata") or {}).get("annotations") or {}
    for a in ("policies.kyverno.io/title", "policies.kyverno.io/category", "policies.kyverno.io/severity",
              "policies.kyverno.io/subject", "policies.kyverno.io/description"):
        if not ann.get(a):
            err(f"{name}: missing annotation {a}")
    spec = p.get("spec") or {}
    if spec.get("validationFailureAction") not in ("Audit", "Enforce"):
        err(f"{name}: spec.validationFailureAction must be Audit or Enforce")
    rules = spec.get("rules") or []
    if not rules:
        err(f"{name}: no rules")
    rnames = set()
    for r in rules:
        rn = r.get("name")
        if not rn or rn in rnames:
            err(f"{name}: rule name missing or duplicated: {rn}")
        rnames.add(rn)
        kinds = [k for m in ((r.get("match") or {}).get("any") or []) for k in ((m.get("resources") or {}).get("kinds") or [])]
        if name in RBAC:
            if not kinds or not set(kinds) <= RBAC_KINDS:
                err(f"{name}/{rn}: RBAC rule must match only ClusterRoleBinding, RoleBinding, ClusterRole, or Role")
        elif "Pod" not in kinds:
            err(f"{name}/{rn}: rule must match Pods")
        v = r.get("validate") or {}
        if not v.get("message"):
            err(f"{name}/{rn}: validate.message missing")
        if not any(k in v for k in ("pattern", "anyPattern", "deny", "foreach")):
            err(f"{name}/{rn}: validate needs pattern, anyPattern, deny, or foreach")
        if "TODO" in json.dumps(r) or "PLACEHOLDER" in json.dumps(r).upper():
            err(f"{name}/{rn}: placeholder text found")

    md = load(os.path.join(d, "artifacthub-pkg.yml"))
    if isinstance(md, dict):
        if md.get("name") != name or not NAME.match(str(md.get("name", ""))):
            err(f"{name}: artifacthub-pkg.yml name must be {name}")
        if md.get("version") != VERSION or not SEMVER.match(str(md.get("version", ""))):
            err(f"{name}: artifacthub-pkg.yml version must be {VERSION}")
        if not RFC3339.match(str(md.get("createdAt", ""))):
            err(f"{name}: artifacthub-pkg.yml createdAt must be RFC3339 (UTC, trailing Z)")
        for k in ("displayName", "description"):
            if not md.get(k):
                err(f"{name}: artifacthub-pkg.yml missing {k}")
        if md.get("license") != "MIT":
            err(f"{name}: artifacthub-pkg.yml license must be MIT")
        if md.get("homeURL") != "https://remmap.com":
            err(f"{name}: artifacthub-pkg.yml homeURL must be https://remmap.com")
        if (md.get("provider") or {}).get("name") != "RemMap":
            err(f"{name}: artifacthub-pkg.yml provider.name must be RemMap")
        ms = md.get("maintainers") or []
        if not ms or any(m.get("name") != "RemMap" or m.get("email") != "contact@remmap.com" for m in ms):
            err(f"{name}: artifacthub-pkg.yml maintainers must be RemMap <contact@remmap.com>")
        if not md.get("links"):
            err(f"{name}: artifacthub-pkg.yml links missing")
        for k, v in (md.get("annotations") or {}).items():
            if not isinstance(v, str):
                err(f"{name}: annotation {k} must be a string")

    tdir = os.path.join(ROOT, "tests", name)
    for req in ("violating.yaml", "compliant.yaml", os.path.join(".kyverno-test", "kyverno-test.yaml"), os.path.join(".kyverno-test", "resource.yaml")):
        if not os.path.isfile(os.path.join(tdir, req)):
            err(f"{name}: missing tests/{name}/{req}")
    tpath = os.path.join(tdir, ".kyverno-test", "kyverno-test.yaml")
    if os.path.isfile(tpath):
        t = load(tpath)
        if isinstance(t, dict):
            outcomes = {r.get("result") for r in t.get("results") or []}
            if not {"pass", "fail"} <= outcomes:
                err(f"{name}: kyverno test must include both pass (compliant) and fail (violating) expectations")
            declared = set()
            for r in t.get("results") or []:
                declared.update(r.get("resources") or [])
                if r.get("policy") != name:
                    err(f"{name}: test result references policy {r.get('policy')}")
            present = set()
            with open(os.path.join(tdir, ".kyverno-test", "resource.yaml")) as f:
                for doc in yaml.safe_load_all(f):
                    if doc:
                        present.add(doc["metadata"]["name"])
            if declared - present:
                err(f"{name}: test references unknown resources {sorted(declared - present)}")
            if present - declared:
                err(f"{name}: fixtures without expectations {sorted(present - declared)}")

# public text hygiene
for base, _, files in os.walk(ROOT):
    if "/.git" in base or "/.gen" in base:
        continue
    for fn in files:
        if fn.endswith((".md", ".yml", ".yaml", ".txt")) or fn == "LICENSE":
            path = os.path.join(base, fn)
            text = open(path, encoding="utf-8").read().lower()
            for b in BANNED:
                if b in text:
                    err(f"{os.path.relpath(path, ROOT)}: contains internal or personal term '{b}'")
            for m in re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", text):
                if m.rstrip(".") != "contact@remmap.com":
                    err(f"{os.path.relpath(path, ROOT)}: unexpected email address {m}")

lic = open(os.path.join(ROOT, "LICENSE")).read() if os.path.isfile(os.path.join(ROOT, "LICENSE")) else ""
if "MIT License" not in lic or "Copyright (c) 2026 RemMap" not in lic:
    err("LICENSE: must be MIT with 'Copyright (c) 2026 RemMap'")

if errors:
    print("Validation FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print(f"Validation passed: {len(EXPECTED)} policies, Artifact Hub metadata, fixtures, license, and text hygiene OK")

