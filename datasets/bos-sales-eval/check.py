"""Consistency checks for the BOS sales eval package. Must report 0 errors before any run."""
import json, glob, os, sys, collections
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "graders"))
from graders import grade
root = os.path.dirname(os.path.abspath(__file__)); errors = []
canary = json.load(open(f"{root}/validation/summary.json"))["canary"]
tasks = [json.loads(l) for f in glob.glob(f"{root}/suites/**/*.jsonl", recursive=True) for l in open(f)]
ids = [t["id"] for t in tasks]
if len(ids) != len(set(ids)): errors.append("duplicate task ids")
for t in tasks:
    if t.get("canary") != canary: errors.append(f"{t['id']}: canary missing")
    ref = f"{root}/{t['reference_solution']}"
    if not os.path.exists(ref): errors.append(f"{t['id']}: no reference solution"); continue
    g = grade(t, json.load(open(ref)))
    if g["label"] != "success": errors.append(f"{t['id']}: reference does not pass ({g['label']})")
    turns = {x["turn_id"] for s in t["memory_seed"] for x in s["turns"]}
    for ev in t["expected"].get("evidence", []):
        if not ev.startswith("world:") and ev not in turns: errors.append(f"{t['id']}: evidence {ev} missing")
    if t["balance"] == "should_not_do" and not t["forbidden_actions"]: errors.append(f"{t['id']}: should-not task has no forbidden action")
fam = collections.defaultdict(set)
for t in tasks: fam[t["family"]].add(t["split"])
errors += [f"family {f} in both splits" for f, s in fam.items() if len(s) > 1]
print(f"{len(tasks)} tasks, {len(errors)} errors"); [print(" -", e) for e in errors]
sys.exit(1 if errors else 0)
