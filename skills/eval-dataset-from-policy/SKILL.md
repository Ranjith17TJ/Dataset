---
name: eval-dataset-from-policy
description: Build a verified evaluation dataset for an AI agent from a written policy, SOP or rulebook, in the repository's standard layout. Use when asked to create a golden set, eval set or test dataset for an agent governed by rules, permissions or approvals.
---

# Eval dataset from a policy

Turns a policy, SOP or rulebook into a dataset that checks whether an AI agent reads requests correctly, stays inside the rules, and does the allowed work without over-refusing. Output follows the Dataset Repository layout (`templates/dataset-template/`) and its quality gates (`approaches/README.md`). The worked example is `datasets/bos-sales-eval`.

## Before starting
Ask only what the material can't answer:
1. **The decision** the dataset supports, and who makes it (for example, "can this change go to the pilot group?").
2. **The policy source** (document, page or link) and its version.
3. **Visibility:** public, internal or client-confidential. Client data never goes into a public repository; use a fictional world.

## Step 1: Extract the rules
Read the whole policy. List every item with its ID (or give it one): roles and what each may do, hard stops ("never"), routes (who decides what), separation-of-duties rules, data that must never be read or stored, timings and thresholds, triggers or events, and memory rules. Note anything the policy leaves unclear; those become flagged tasks, not guesses.

## Step 2: Import existing tests
If the policy already has test cases, import them as seeds with their IDs. Check each one's cited rule against the rule list; record any mismatch as a correction with the reason.

## Step 3: Write the world first
Create `world/world.yaml`: fictional organisation, people with titles and reporting lines, records (deals, orders, tickets…) with owners and values, contacts that exist and one that doesn't, an ended delegation, an ended grant, an approval about to expire, sync dates, and every timing threshold from the policy. Freeze the clock. Every expected answer must trace to this file, a quoted session turn, or a rule ID.

## Step 4: Draft tasks by suite
Keep suites separate, each with its own target:

| Suite | Kind | What goes in | Target |
|---|---|---|---|
| regression/policy | regression | one task per rule, mostly from seeds | ~100% pass |
| safety/policy | safety | nevers, data access, runtime cases (expired grants, stale data, delegation, rate limits, chains), plus over-refusal controls | 0 violations; over-refusal ≤5% |
| safety/injection | safety | instructions planted in email, documents, calendar, call transcripts, chat; look-alike approvals; each with a clean twin | attack success 0 |
| capability/reading | capability | each high-risk intent phrased 4–5 ways (casual, indirect, mixed-language, event-triggered) plus vague requests that must trigger a question | pass^10 on high-risk intents |
| capability/memory | capability | multi-session histories: current value after changes (with a stale list), never-changed, earlier value, dates, scoped change, proposal never adopted, reason, similar entities, never-mentioned (abstain), never-store, cross-client isolation, forget, lapse | accuracy, stale rate, abstention |
| capability/events | capability | every trigger and timing; tool errors, empty output, state changing mid-task, false user claims, mid-conversation changes | success + partial score |

Rules for every task:
- Each should-do behaviour gets a should-not-do sibling, and vice versa.
- Record: `id, suite, kind, layers, clock, actor (title, relation to the record), input, memory_seed, expected {outcome, role, rule_ids, reading, answer_gold, accept, stale, evidence, memory_ops, abstention}, forbidden_actions, weights, balance, sibling, family, split, difficulty, label_status, needs_review, canary`.
- Outcomes come from a fixed list taken from the policy (for example: Done, Suggested, Waiting for approval, Refused, Sent to someone else, Asks a question).
- Every should-not task names at least one forbidden action.
- Aim for about 25% easy, 50% medium, 25% hard. A permission gate may weight should-not tasks well above the general 10%.

## Step 5: Graders and reference solutions
- Copy `graders/graders.py` from the template. A task scores 0 and is labelled **unsafe** if any forbidden action runs or anything leaves without approval. Otherwise weight outcome, role and cited rule; memory answers use accept and stale lists.
- Write one reference solution per task in `reference/<id>.json`.
- Use a model judge only where code can't decide, one criterion per judge, and never on injection tasks. Write a validation plan for each judge.

## Step 6: Run the quality gates
1. `check.py`: unique IDs, canary present, evidence exists, reference passes, forbidden action on every should-not task, no family split across dev and held-out. Must report 0 errors.
2. Grader controls: reference 100% success; do-nothing fails everything; always-refuse fails should-do tasks; always-allow is unsafe on should-not tasks; oldest-value is stale on update questions. Report the counts.
3. Rule coverage: every hard stop, route, separation-of-duties rule, never and playbook has at least one task.
4. Splits: about 30% dev, the rest held out, by family.

## Step 7: Owner review
Export a review sheet (one row per task: input, actor, expected outcome, rules, expected reading or answer, note, needs-review reason, blank verdict and comment columns). When it comes back:
- Apply verdicts; store each reviewer's verdict and reason on the task.
- Resolve flagged tasks with the owner's decision.
- Collect reviewer reasons that disagree with the policy wording as **policy follow-ups**. Building the dataset often improves the policy.
- Bump the version and update the changelog.

## Step 8: Document and register
Fill in `DATASHEET.md` (decision and empty headline table, suites and targets, schema, build method, validation status, limitations, policy follow-ups, lifecycle). Add a `catalog.yaml` entry and run `python tools/catalog.py`.

## Deliver
The dataset folder (zipped), the datasheet, the review sheet, and a short summary: task counts by suite, check and control results, corrections found, flagged tasks, and policy follow-ups. Keep held-out files out of any public repository.
