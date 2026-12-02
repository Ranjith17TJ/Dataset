# Dataset Creation Approaches

Five ways to create a dataset that powers or evaluates an AI solution. Most real datasets combine two or three. Pick by asking: *what decision will this dataset support, and where does the truth about "correct" live?*

## Choosing an approach

| Where the truth lives | Approach | Typical client example |
|---|---|---|
| A written policy, SOP, contract or rulebook | **1. From policy** | Sales agent permissions, claims rules, month-end close checklist |
| What real users did and where the AI failed | **2. From transcripts and failures** | Support bot logs, call notes, bug tracker |
| Nowhere yet: you need controlled variation at volume | **3. Synthetic from a world file** | Memory over many sessions, inventory changes over time |
| A public benchmark close to your problem | **4. Adapted benchmark** | Memory (LongMemEval), tool use (BFCL), injection (AgentDojo) |
| In experts' heads | **5. Expert-authored** | Clinical triage edge cases, ERP posting rules, legal clauses |

## 1. From policy
**Use when** the AI must stay inside written rules: permissions, approvals, routing, data handling.
**Steps:** list every rule, hard stop and route → write one should-do and one should-not-do task per rule → add reading tasks (the same intent phrased several ways) and injection tasks → label each task with the rule it tests → check coverage: every rule has at least one task.
**Strength:** every label traces to a rule ID, so reviewers can check it quickly. **Watch for:** policies are vaguer than tasks need to be; ambiguous tasks are policy gaps, so send them to the policy owner rather than guessing.
**Worked example:** [`datasets/bos-sales-eval`](../datasets/bos-sales-eval/DATASHEET.md). Its review found three mislabelled tests and four policy gaps.
**Skill:** [`skills/eval-dataset-from-policy`](../skills/eval-dataset-from-policy/SKILL.md).

## 2. From transcripts and failures
**Use when** the AI is live or piloting and you have logs.
**Steps:** sample 50–100 recent transcripts, weighted toward complaints and escalations → write one plain line per failure → group into categories and count → each top category becomes a suite; each failing transcript becomes a task plus 2–3 variants → repeat monthly.
**Strength:** real wording and the failures users actually notice. **Watch for:** personal and client data. Anonymise or rewrite before anything is stored; never commit raw logs here.

## 3. Synthetic from a world file
**Use when** you need volume, controlled changes over time, or known answers.
**Steps:** write the world first (people, records, values by date) → plan events and changes (at most about three per value, each with a stated reason) → generate inputs one session or document at a time from that date's state → write tasks whose answers point back to the world → add stale-value lists for anything that changed.
**Strength:** the answer key can't inherit generator mistakes. **Watch for:** clean, repetitive wording that drifts from reality. Vary style and persona, and mix in real examples where possible.

## 4. Adapted benchmark
**Use when** a public benchmark already tests your capability.
**Steps:** pick the closest benchmark (see the catalog) → keep its task format and metrics → rewrite tasks into the client's domain and vocabulary → add should-not-do and perturbation cases it lacks.
**Strength:** fast, comparable, well-studied metrics. **Watch for:** public tasks may already be in model training data. Use them for method, and write fresh held-out tasks.

## 5. Expert-authored
**Use when** "correct" needs domain judgement.
**Steps:** brief two experts on the task format → each writes hard cases independently → each labels the other's cases → keep the ones both agree on; disagreements show where the task or the rules are unclear.
**Strength:** the hardest, most realistic cases. **Watch for:** slow and expensive; use for the hardest 10–20% of a dataset.

## Quality gates for every approach
1. **Start from a decision.** Draft the empty results table before any data exists.
2. **Truth first.** Expected answers come from a world file, a quoted source or a rule, never from generated prose.
3. **Test both sides.** Every should-do has a should-not-do pair.
4. **Separate suites** for capability, regression, safety and comparison, each with its own target.
5. **Every task is passable and has a reference solution** that passes every grader.
6. **Code graders first;** model judges only where code can't decide, validated against human labels.
7. **Grader controls:** a do-nothing agent and an always-wrong agent must fail in the expected way.
8. **Owner review** with verdicts recorded per task.
9. **Dev and held-out splits;** whole paraphrase families stay in one split; held-out stays private.
10. **Version and datasheet** for every release.

## Case mix starting points (per 100 tasks, general agents)
Ordinary 25–30 · edge cases ~15 · recovery from tool failure ~10 · needs clarification ~10 · should not act ~10 · long multi-step ~10 · memory ~10 · planted instructions 5–10. Difficulty roughly 25% easy, 50% medium, 25% hard. A permission gate like BOS deliberately weights should-not-act much higher.

Source: *Agent Eval Dataset Playbook* (Binu Babu, 1 Dec 2026) and the published work it cites.
