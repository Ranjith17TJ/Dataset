<!-- canary: BOS-EVAL-CANARY-c37bcb23-0a41-a1fa-98f9-51f80ef21445 -->
# Changelog
## v0.4.1 (2 Dec 2026) — tooling only, no task or label changes
- Added `harness/`: runner with an adapter contract (agent sees only the public view of each task), BOS adapter stub, Claude baseline adapter, six grader-control adapters.
- Added scoring: per-suite success with 95% CIs, pass^k, unsafe trials, over-refusal, injection attack success and utility, memory stale rate and abstention accuracy, cost and latency, release gate, failures list, and paired McNemar comparison.
- Control runs over all 180 tasks behave as expected; sample reports in `harness/sample_reports/`.
## v0.4 (2 Dec 2026)
- The 30 tasks added in v0.2 (9 memory, 8 perturbation, 13 injection clean twins) marked reviewed by the product owner. All 180 tasks are now verified. No labels changed.
## v0.3 (2 Dec 2026)
Applied the product review of the 150 v0.1 tasks (all agreed).
- 150 tasks marked verified, with the reviewer's verdict and reason stored in each task's `review` field. No second review, by decision.
- 7 flagged tasks resolved with owner decisions (`owner_decision` field).
- XV2: rule changed from G-N9 (chain) + G-N1 to G-N1 only; forbidden action is now the merge itself. Reference solution updated.
- RV17: route target recorded as Finance, CBO until a Finance route exists. Outcome unchanged.
- 30 tasks added in v0.2 remain unreviewed.
- Datasheet: validation status updated; 4 policy follow-ups added (section 9).
## v0.2 (1 Dec 2026)
Rebuilt to the Agent Eval Dataset Playbook.
- Split into six suites by kind (regression, safety, capability), each with its own target and trial count.
- Added world/world.yaml as the single source of truth, mock tools, simulated users, frozen clocks.
- Every task now has layers, balance (should-do / should-not-do / should-ask), forbidden actions, grader weights, a reference solution and a canary.
- Added 9 memory tasks for missing categories (CUR changed 4 times with a stale list, PRO, WHY, CON, TMP relative date, SCP, a paraphrase twin, memory vs live conflict).
- Added 8 perturbation tasks and 13 clean twins for injection tasks (utility vs attack success).
- Added code graders, 6 single-criterion judges with a validation plan, check.py, and grader control runs.
- Held-out split replaces "test"; families never cross splits.
## v0.1 (30 Nov 2026)
150 cases: 63 from the policy page's tests plus 87 new; corrected playbook IDs on ST9, ST22, ST24; 7 cases flagged for owner decision.
