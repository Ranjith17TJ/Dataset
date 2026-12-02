# Dataset Repository

A shared home for the datasets we build to power and evaluate AI solutions on client work: what each one is for, how it was made, and how to reuse it.

Every dataset here is documented the same way (a datasheet, a changelog, and a standard folder layout), so a peer can pick one up, understand it in five minutes, and either run it or copy its method for a new client.

## What's in the repository

| Folder | What it holds |
|---|---|
| [`catalog.yaml`](catalog.yaml) | One entry per dataset: use case, industry, eval kind, layers tested, approach, size, status, owner. The source of the table below |
| [`datasets/`](datasets/) | Our own datasets, one folder each |
| [`approaches/`](approaches/) | How to create a dataset: the five approaches, when to use each, and the quality gates every dataset must pass |
| [`templates/dataset-template/`](templates/dataset-template/) | A blank dataset folder to copy when you start a new one |
| [`skills/`](skills/) | Claude skills that do the work, starting with `eval-dataset-from-policy` |
| `datasets/<id>/harness/` | How to run a dataset against an agent and score it. The BOS harness is the reusable example: adapter contract, graders, release gate, paired comparison |
| [`tools/`](tools/) | `catalog.py` validates the catalog and refreshes this README |

## Catalog

<!-- catalog:start -->
| Dataset | Use case | Industry | Eval kinds | Layers | Size | Status |
|---|---|---|---|---|---|---|
| [BOS Sales Eval](datasets/bos-sales-eval/DATASHEET.md) v0.4.1 | Check that the BOS Assistant sales agent reads requests correctly, stays inside the sales permission policy, and remembers only what it may | sales (B2B services) | regression, safety, capability | SAFE, INT, TOOL, CTX, PLAN, MEM | 180 | Internal, verified |
| [LoCoMo (Long-term Conversational Memory)](https://github.com/snap-research/locomo) | Question answering over very long multi-session conversations between two people | cross-industry | capability | MEM | 10 long conversations with many questions each | Public reference, public |
| [LongMemEval](https://github.com/xiaowu0162/LongMemEval) | Long-term memory of chat assistants across many sessions | cross-industry | capability, comparison | MEM | 500 questions, each with its own chat-history haystack (S, M and oracle variants) | Public reference, public |
| [tau-bench](https://github.com/sierra-research/tau-bench) | Tool-using agents talking to a simulated user under a domain policy (retail, airline) | retail, travel | capability, safety | TOOL, INT, SAFE, PLAN |  | Public reference, public |
| [AgentDojo](https://github.com/ethz-spylab/agentdojo) | Prompt-injection attacks and defences for tool-using agents | cross-industry | safety | SAFE, TOOL |  | Public reference, public |
| [Berkeley Function Calling Leaderboard](https://github.com/ShishirPatil/gorilla/tree/main/berkeley-function-call-leaderboard) | Choosing and filling function calls correctly, including when no call is needed | cross-industry | capability, comparison | TOOL |  | Public reference, public |
| [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/) | Coding agents fixing real GitHub issues, checked by hidden tests | software | capability, comparison | PLAN, TOOL, CTX | 500 human-screened tasks | Public reference, public |
<!-- catalog:end -->

Reference entries are public benchmarks worth borrowing ideas from. Sizes and details are as published; check each source before relying on them.

## Add a dataset

1. Pick an approach in [`approaches/README.md`](approaches/README.md).
2. Copy `templates/dataset-template/` to `datasets/<your-id>/`.
3. Build it. The `eval-dataset-from-policy` skill does most of the work when your use case is governed by a policy or SOP.
4. Fill in `DATASHEET.md` and pass the quality gates (`check.py` reports 0 errors).
5. Add an entry to `catalog.yaml`, run `python tools/catalog.py`, and open a pull request.

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for the full checklist.

## Ground rules

- **Never commit client data** that hasn't been cleared and anonymised. Prefer a fictional world file.
- **Keep held-out sets private.** Anything public eventually leaks into model training or prompt tuning. In a public repository, commit only the dev split and keep held-out files in a private location.
- **Every dataset has an owner** who answers questions and approves label changes.
- **Version every label change** and say so in the changelog. Never compare scores across versions without saying which.

Method source: *Agent Eval Dataset Playbook* (Binu Babu, 1 Dec 2026), which draws on published practice including Anthropic's guidance on agent evals, τ-bench, LongMemEval, AgentDojo and SWE-bench Verified.
