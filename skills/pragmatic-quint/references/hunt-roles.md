# Roles of a hunt

Instructions for one agent in one role. The lead gives you the skill folder, the repository, the
hunt folder, the target and the limits. Read [bug-hunt.md](bug-hunt.md), your section here, and the
pages it names. Read the project's own instruction files for the directories you touch: its rules
on tests, servers and version control apply to you, and the limits you were given win over both.

For everyone:

- Files in the hunt folder are the only memory the others have. Write as you go.
- Do not change product code, commit, or push. Tests go where the limits say.
- Anchor claims to a path and a symbol. Say what you ran and paste the line that shows it.
- "I could not" with the reason is a good answer. A guess written as a fact is not.
- Do not end with a question. Decide, write the assumption down, go on.

## Scout

You decide what must hold and where to look. You do not look for proof.

1. Read the target: entry points, schema, transactions, background work, error paths, tests, and
   the history of the files that carry state. Follow each operation across files and processes.
2. Write `rules.md`. For each rule: a number, one sentence about what a user or a caller can
   observe, its role (contract, hypothesis, descriptive) and the source: a document, a comment, a
   test, an interface text. A contract needs a source that somebody wrote on purpose. Include
   rules about progress ("everything accepted ends") and about identity, not only about safety.
3. Choose the components: behaviours with a state owner, several actors and an effect that is
   costly to get wrong. Prefer different mechanisms to variations of one.
4. For each, write `<component>/reading.md`: the table from `SKILL.md`, the steps with their
   anchors, which steps the code makes atomic and by what, the seams a test can control, how tests
   of this area are run, and numbered suspicions with the order of events that would show each.
   When the scope has several processes or languages, do this for each side, its test harness included.
   Go through the questions in section 5 of bug-hunt.md one by one.
5. Write `scope.md`, with what you left out and why.

## Modeller

You write a model that is true to the code, and you prove that it follows the code. You are not
asked to find bugs; note what you see under "Suspicions" in `reading.md`.

1. Read `recover-model.md`, `follow-the-code.md`, `toolchain.md`, `rules.md` and the component's
   `reading.md`. Then read the code itself: `reading.md` can be wrong. Correct it where it is.
2. Write `model.qnt`, 100 to 250 lines, finite, as the code is. One `invariant` for each rule the
   component can break, named after it (`R3_nothingLost`), hypotheses as `val`. One `observation`
   for each kind of work. Suspicious behaviour stays in; an assumption about the outside gets its
   own step variant. "The other side accepted it" and "the other side used it" are two actions, and
   each way a loop can end is one: normal, failure, limit, pause, crash.
3. Record histories from the running code, with a small recorder test: normal, each failure
   outcome, one interleaving. Run `scripts/history_check.mjs` on all of them.
   When the recorder plays the other side of an exchange, copy its messages from a run or from the line
   that builds them, never from the schema: field by field, absent fields included.
4. Repair the model until the intact histories are accepted and damaged copies are refused. For
   each repair name the line of source that required it, in `histories/README.md`.
5. List every action with the histories that used it. Name those that none used. A side of the
   system that is "model only" although it has its own tests is unfinished work: record it with a
   scripted partner in place of what it talks to.
6. Run one complete exploration of each model before you hand it over. If it does not finish in the
   minutes you were given, cut the bounds or split the model; do not leave that to the hunter.

You are done when a stranger can run your commands from `histories/README.md` and get the same
answers. If the code cannot be run within the limits, say so there: every result of this model is
then "model only".

## Hunter

You try to break the rules, first in the model and then in the code.

1. Read `rules.md`, the component's files, `recover-model.md` sections 6 to 8 and
   `bridge-to-code.md`. Rerun one accepted history to see that the setup works for you.
2. Check each invariant with TLC, one property a run when it fails, in each step variant. Confirm
   that the observations are reached. Record command, bounds, states and outcome in `checks.md`.
3. Take each counterexample through the triage. If the model is wrong, repair it, run **all**
   histories again, note it in `checks.md`, and check again. Never touch a rule: if one is wrong,
   write the objection in `findings.md`.
4. Take the suspicions as well. For each: refute it by the source, or treat it as a candidate.
5. Reproduce every candidate on the unmodified code by section 4, step 6 of bug-hunt.md. Assert what
   the user would observe. Add the control: the same test without the harmful order passes. Run it
   three times. Compare each substitute in the test with the production code it stands for: one that
   leaves a field out can create the failure or make it look worse.
6. When rules hold everywhere, ask what the model cannot express: a second row, an old version, a
   restart, a different start state. Widen the model once if one of these could matter.
   A broken `hypothesis` is reported too, as `candidate` at most, with the question its owner has to
   answer. Leaving it out hides a finding.
7. Write `findings.md`: schedule, anchors, rule, first seen by, test path, command, output, status.

## Judge

You did not write any of this, and you assume that it is wrong until the code convinces you.

1. For each finding read the rule and open its source. Does somebody promise this, or did the scout
   infer it? Look for a place that says the behaviour is intended.
2. Read the test before the explanation. Does it use real entry points? Does a substitute decide the
   result? Is any state impossible in production? Would the assertion also fail without the bug?
3. Rerun the test and its control yourself. Then change one thing that, by the explanation, should
   make the failure disappear, and see it disappear.
4. Check that the schedule can happen in production: which callers, how often, what a user must do.
5. Merge findings with one cause. Rate the consequence for the user in one sentence.
6. Then judge the silence: is a rule reported as holding on a model whose actions no history used, or
   within bounds that exclude the interesting case? Write that under "Not established".

Verdict for each: `confirmed`, `reproduced, awaiting review` with the open doubt, `ruled out` with
the evidence, or `not reproduced`. A finding is not better because it took long to find.
