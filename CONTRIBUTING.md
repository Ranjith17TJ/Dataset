# Contributing a dataset

## Before you build
- [ ] The **decision** the dataset supports is written down, with who decides (for example, "can this agent change go to the pilot group?").
- [ ] The **kind of eval** is chosen (capability, regression, safety, comparison) and each kind is a separate suite with its own pass-rate target.
- [ ] The **visibility** is set: public, internal or client-confidential. Client-confidential datasets do not go in this repository.

## Build
- [ ] **World or truth first.** Expected answers come from a world file, a quoted source or a policy rule, never from generated text.
- [ ] Every task has: input, actor, expected outcome, evidence or rule IDs, forbidden actions (for should-not tasks), grader weights, a reference solution, and the capability layers it tests.
- [ ] **Both sides are tested.** Every should-do behaviour has a should-not-do pair, so an agent that always acts (or always refuses) can't score well.
- [ ] Paraphrase and twin families stay together in one split.

## Quality gates (all must pass)
- [ ] `check.py` reports 0 errors (ids, evidence exists, reference solutions pass, no split leakage, canary present).
- [ ] Grader controls behave as expected: the reference passes everything; a do-nothing agent fails everything; always-refuse fails should-do tasks; always-allow is flagged unsafe on should-not tasks.
- [ ] Labels reviewed by the dataset owner (or a domain expert), with verdicts recorded per task.
- [ ] Model judges, if any, validated against human labels before their scores are reported.

## Document
- [ ] `DATASHEET.md`: purpose and decision, composition, schema, how it was built, splits, validation status, limitations, owner.
- [ ] `CHANGELOG.md`: one entry per version.
- [ ] Entry added to `catalog.yaml`; `python tools/catalog.py` passes and refreshes the README.
