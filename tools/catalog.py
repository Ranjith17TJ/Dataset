"""Validate catalog.yaml and refresh the catalog table in README.md.

Usage: python tools/catalog.py          # validate and rewrite the README table
       python tools/catalog.py --check  # validate only; exit 1 on errors (use in CI)
"""
import os, sys, yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REQUIRED = ["id", "name", "kind_of_entry", "use_case", "industry", "eval_kinds", "layers", "approach", "status", "visibility"]
ENUMS = {
    "kind_of_entry": {"internal", "reference"},
    "eval_kinds": {"capability", "regression", "safety", "comparison"},
    "layers": {"MEM", "CTX", "TOOL", "PLAN", "INT", "SAFE", "EFF"},
    "approach": {"from-policy", "from-transcripts", "synthetic-world", "adapted-benchmark", "expert-authored"},
    "status": {"draft", "in-review", "verified", "retired", "public"},
    "visibility": {"public", "internal", "client-confidential"},
}
START, END = "<!-- catalog:start -->", "<!-- catalog:end -->"

def validate(entries):
    errors, seen = [], set()
    for e in entries:
        eid = e.get("id", "?")
        for f in REQUIRED:
            if f not in e: errors.append(f"{eid}: missing {f}")
        if eid in seen: errors.append(f"{eid}: duplicate id")
        seen.add(eid)
        for f, allowed in ENUMS.items():
            vals = e.get(f, [])
            vals = vals if isinstance(vals, list) else [vals]
            bad = [v for v in vals if v not in allowed]
            if bad: errors.append(f"{eid}: {f} has unknown value(s) {bad}")
        if e.get("kind_of_entry") == "internal":
            folder = os.path.join(ROOT, "datasets", eid)
            if not os.path.isdir(folder): errors.append(f"{eid}: no folder datasets/{eid}")
            for need in ["DATASHEET.md", "CHANGELOG.md"]:
                if not os.path.exists(os.path.join(folder, need)): errors.append(f"{eid}: datasets/{eid}/{need} missing")
            if not e.get("owner"): errors.append(f"{eid}: internal entries need an owner")
        if e.get("kind_of_entry") == "reference" and not e.get("source"):
            errors.append(f"{eid}: reference entries need a source URL")
    return errors

def table(entries):
    rows = ["| Dataset | Use case | Industry | Eval kinds | Layers | Size | Status |", "|---|---|---|---|---|---|---|"]
    for kind, title in [("internal", "Internal"), ("reference", "Public reference")]:
        for e in [x for x in entries if x["kind_of_entry"] == kind]:
            link = e.get("datasheet") or e.get("source")
            ver = f" v{e['version']}" if e.get("version") else ""
            rows.append(f"| [{e['name']}]({link}){ver} | {e['use_case']} | {e['industry']} | {', '.join(e['eval_kinds'])} | "
                        f"{', '.join(e['layers'])} | {e.get('size', '')} | {title}, {e['status']} |")
    return "\n".join(rows)

def main():
    cat = yaml.safe_load(open(os.path.join(ROOT, "catalog.yaml")))
    entries = cat.get("datasets", [])
    errors = validate(entries)
    print(f"{len(entries)} entries, {len(errors)} errors")
    for e in errors: print(" -", e)
    if errors: sys.exit(1)
    if "--check" in sys.argv: return
    readme = os.path.join(ROOT, "README.md")
    text = open(readme).read()
    a, b = text.index(START) + len(START), text.index(END)
    open(readme, "w").write(text[:a] + "\n" + table(entries) + "\n" + text[b:])
    print("README catalog table refreshed")

if __name__ == "__main__":
    main()
