# Dataset template
Copy this folder to `datasets/<your-id>/`, then:
1. Write `world/world.yaml` (or your source of truth) first.
2. Put tasks in `suites/<kind>/<suite>/tasks.dev.jsonl` and `tasks.heldout.jsonl`.
3. Write one reference solution per task in `reference/<id>.json`.
4. Adapt `graders/graders.py` to your task fields; keep code graders before judges.
5. Run `python check.py` until it reports 0 errors.
6. Fill in `DATASHEET.md` and `CHANGELOG.md`, then add your entry to `catalog.yaml`.

`check.py` and `graders.py` come from the BOS sales eval and expect its task fields (`expected.outcome`, `forbidden_actions`, `weights`, `memory_seed`, `family`, `split`, `reference_solution`, `canary`). Rename or extend them to fit your task format.

To run and score your dataset, copy `datasets/bos-sales-eval/harness/` next to it, replace `adapters/bos.py` with an adapter for your agent, and adjust the suite targets at the top of `score.py`.
