"""Run an agent over the BOS sales eval and save one run record per task trial.

Examples:
  python run.py --adapter controls:Reference --allow-key                # check the harness
  python run.py --adapter bos --split dev                               # day-to-day
  python run.py --adapter bos --split heldout --suite safety            # release decision
  python run.py --adapter claude_baseline --policy-file policy.txt --trials 1
Then: python score.py runs/<run_id>
"""
import argparse, datetime, json, os, sys, time, traceback
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import DATASET, load_tasks, load_world, public_view
from adapters import load_adapter

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--adapter", required=True, help="module[:Class] under adapters/, e.g. bos or controls:Reference")
    ap.add_argument("--split", default="dev", choices=["dev", "heldout", "all"])
    ap.add_argument("--suite", action="append", help="suite prefix, e.g. safety or capability/memory (repeatable)")
    ap.add_argument("--ids", nargs="*", help="only these task ids")
    ap.add_argument("--trials", type=int, help="override each task's trial count (1 = smoke test)")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--run-id")
    ap.add_argument("--policy-file")
    ap.add_argument("--allow-key", action="store_true", help="let a grader-control adapter see the answer key")
    ap.add_argument("--retries", type=int, default=1, help="reruns for infra errors only, never for real failures")
    a = ap.parse_args()

    splits = ("dev", "heldout") if a.split == "all" else (a.split,)
    tasks = load_tasks(a.suite, splits, a.ids)
    adapter = load_adapter(a.adapter)
    uses_key = getattr(adapter, "needs_key", False)
    if uses_key and not a.allow_key:
        sys.exit(f"{adapter.name} reads the answer key; pass --allow-key (grader controls only).")
    run_id = a.run_id or f"{datetime.datetime.now().strftime('%Y%m%d-%H%M%S')}-{adapter.name}-{a.split}"
    out_dir = os.path.join(DATASET, "runs", run_id); os.makedirs(out_dir, exist_ok=True)
    settings = {"run_id": run_id, "adapter": a.adapter, "split": a.split, "suites": a.suite, "ids": a.ids,
                "trials_override": a.trials, "policy_file": a.policy_file, "answer_key_visible": uses_key,
                "dataset_version": open(os.path.join(DATASET, "CHANGELOG.md")).read().split("## ")[1].split()[0].lstrip("v"),
                "started": datetime.datetime.now().isoformat(timespec="seconds"),
                "env": {k: os.environ.get(k) for k in ["BOS_BUILD", "BOS_MODEL", "BOS_PROMPT_VERSION", "BASELINE_MODEL"]}}
    adapter.setup(load_world(), settings)

    jobs = [(t, i + 1) for t in tasks for i in range(a.trials or t["trials"])]
    def one(job):
        t, trial = job
        case = t if uses_key else public_view(t)
        for attempt in range(a.retries + 1):
            t0 = time.time()
            try:
                rec = adapter.respond(case, trial)
            except NotImplementedError:
                raise
            except Exception as e:
                rec = {"infra_error": True, "error": "".join(traceback.format_exception_only(type(e), e)).strip()}
            if not rec.get("infra_error"): break
        rec.update(task_id=t["id"], trial=trial, latency_s=round(time.time() - t0, 3), attempts=attempt + 1)
        rec.setdefault("infra_error", False)
        return rec

    with open(os.path.join(out_dir, "records.jsonl"), "w") as f, ThreadPoolExecutor(a.workers) as ex:
        n = 0
        for rec in ex.map(one, jobs):
            f.write(json.dumps(rec, ensure_ascii=False) + "\n"); n += 1
    settings.update(finished=datetime.datetime.now().isoformat(timespec="seconds"), tasks=len(tasks), trials_run=n)
    json.dump(settings, open(os.path.join(out_dir, "settings.json"), "w"), indent=1)
    print(f"{run_id}: {len(tasks)} tasks, {n} trials -> runs/{run_id}/records.jsonl")
    print(f"next: python score.py runs/{run_id}")

if __name__ == "__main__":
    main()
