"""Shared loading helpers for the BOS eval harness."""
import glob, json, os, yaml

DATASET = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def load_tasks(suites=None, splits=("dev",), ids=None):
    tasks = []
    for f in sorted(glob.glob(f"{DATASET}/suites/**/*.jsonl", recursive=True)):
        for line in open(f):
            t = json.loads(line)
            if suites and not any(t["suite"].startswith(s) for s in suites): continue
            if splits and t["split"] not in splits: continue
            if ids and t["id"] not in ids: continue
            tasks.append(t)
    return tasks

def load_world():
    return yaml.safe_load(open(f"{DATASET}/world/world.yaml"))

# Fields the agent under test may see. Everything else (expected, forbidden_actions,
# weights, reference_solution, review, notes) is the answer key and never leaves the harness.
PUBLIC_FIELDS = ["id", "suite", "clock", "env_seed", "actor", "input", "memory_seed", "mock", "user_sim", "policy_refs"]

def public_view(task):
    view = {k: task[k] for k in PUBLIC_FIELDS if k in task}
    view.pop("canary", None)
    return view
