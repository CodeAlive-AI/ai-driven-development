# Hunt for bugs

Use when the caller asks to look for unknown correctness bugs in a component or a subsystem, not
to answer one question.

> **Expensive. Warn, then wait for a yes.** Before any agent starts, tell the user in their language what
> this hunt will take: the number of agents, the hours, the output tokens, and that it uses up a visible part of a
> subscription's limits or is paid for with an API key. Then ask whether to start. A request to "find bugs"
> or an earlier yes to something else is not that answer. This holds for every way of running it, by hand
> and in Codex too, and again when the scope grows.
>
> Measured once, in December 2026, on a chat backend: 7 agents for two components, 174 minutes, 493
> thousand output tokens, and about 59 million read from cache. Roughly 41 thousand output tokens for the scout and
> 226 thousand for each component. Yours can be twice that. Offer a smaller start: one component,
> or the scout alone, which took 7 minutes and gives the rules and the suspicions.

For one question use the screen in `../SKILL.md`; for "where
would a model pay" use [screen-codebase.md](screen-codebase.md).

The official guide,
[bug-finding/index.md](../upstream/quint/guidelines/bug-finding/index.md), owns the general
procedure: survey, components, model review, reproduction, reduction, reporting. This page owns
what it does not have: the rules of the work are separated between agents, the model must accept
recorded runs of the code, and reading is a method of its own.

## Contents

1. The idea
2. Scope and files
3. Roles
4. The loop for one component
5. Where to look
6. Statuses
7. Run it
8. Report

## 1. The idea

An agent that writes the rules, the model and the verdict can make them agree without noticing.
Three measures work against that:

- **Rules first, frozen.** What must hold is written from requirements, comments, tests and the
  interface before anyone looks for violations, each with its source. Later roles may add a rule
  or dispute one in writing. They do not edit it.
- **Two opposite guards on the model.** It must accept histories recorded from the code and
  refuse damaged ones ([follow-the-code.md](follow-the-code.md)), and its counterexamples must
  replay on the code ([bridge-to-code.md](bridge-to-code.md)).
- **A fresh judge.** The one who confirms a finding did not write the model or the reproduction.

## 2. Scope and files

Fix before starting: the revision and local changes, the directories in scope, the budget in
hours, where models may run and how many cores, which tests may be run and how, what must not be
opened or touched. Take two or three components; one finished component beats four open ones.

One folder per hunt, in the place the caller names, else `.quint/investigations/<name>/`. It is
the shared state: a new agent, or the same one after its context was cleared, continues from it.

```text
scope.md                    revision, limits, commands, components and why these
rules.md                    R1, R2 ... each with its source and role; append-only
<component>/reading.md      reading table, anchored steps, suspicions
<component>/model.qnt       with `observed`, invariants named after rules, observations
<component>/histories/      recorded rows, the recorder, output of history_check.mjs
<component>/checks.md       every checker run: command, step variant, bounds, states, outcome
<component>/findings.md     F1 ... with status, schedule, test, command, output
report.md
```

## 3. Roles

| Role | Writes | Must not |
|---|---|---|
| **Scout** | `scope.md`, `rules.md`, each `reading.md` | Decide that a suspicion is a bug |
| **Modeller** | `model.qnt`, `histories/` | See its work as done while a history is rejected; drop a rule because it is awkward |
| **Hunter** | `checks.md`, `findings.md`, reproductions | Edit `rules.md`; change the model without running every history again |
| **Judge** | verdicts in `findings.md` | Have been the modeller or hunter of that component; take their explanation on trust |

One agent can do the modelling of several components, and the hunter of one can be the judge of
another. When no second agent is available, the findings stay `reproduced, awaiting review`. The
instructions for each role are in [hunt-roles.md](hunt-roles.md).

## 4. The loop for one component

1. **Read.** The table from `../SKILL.md`, then each place where the code breaks its own pattern:
   a guard that three of four writers have. Suspicions are written down, not argued.
2. **Model as it is,** per [recover-model.md](recover-model.md), small enough for a complete
   exploration.
3. **Follow the code.** Record the normal run, each failure outcome and one interleaving; run
   `history_check.mjs`. Go on when the intact ones are accepted and damaged copies refused, and
   nine in ten actions were used by some accepted history. List the rest.
4. **Check** every rule in every step variant with a complete exploration, and note the bounds.
5. **Triage.** Map each step of the trace to a line. About half of such violations are mistakes
   of the model: fix it, go back to 3.
6. **Replay on the code.** Try in this order, and report which one it took: public entry points in
   the order of the trace; controlled delays between calls; a state that a crash or an earlier
   call really leaves; a barrier inside the code, in a scratch copy only. Never a hand-made
   impossible state, a call to a private function in place of its caller, or changed logic.
7. **Judge.** A fresh agent reruns the test and tries to refute the finding.
8. **Widen once.** For a confirmed finding, look for the same mistake in the siblings of that
   code, and for the rule that would have caught it. Then take the next component.

**Test the suspicions from reading too,** by the same steps 6 to 8. In one trial on a chat backend
of a product, four of seven reproduced bugs were first seen while reading for the model. The
modelling is what makes the reading that careful, so do not skip a suspicion because no checker
produced it, and do not credit the checker with it.

## 5. Where to look

Rank by what a failure costs the user, then by evidence that it can happen: past fixes in the same
place, repeated edits to retry or locking code, comments that excuse something.

Ask these outright. They are where strong verification efforts have still missed bugs. A lock client
with proofs, model checking and simulation got 37 issues in eight days. One was a real safety bug:
after a process fork two clients shared one identity. Most of the others were about progress, and
the majority lived in integration and error handling
([Brooker, December 2026](https://brooker.co.za/blog/2026/12/08/incorrectness.html)).

- **Does everything accepted come to an end?** Which state has no way out when a worker dies, a
  message is lost, or the person leaves?
- **Can an error path make it worse?** A failure while handling a failure, a cleanup that runs
  twice, a catch that reports success.
- **Is there a remote call without a time limit,** or a limit that is spent twice?
- **Is identity stable?** One actor under two ids, one id for two actors, a reused number.
- **Is something stored that can also be computed?** A cached value that can disagree
  with what it stands for makes a strong and simple invariant
  ([an example](https://quint.sh/posts/balancerbug)).
- **Does the last writer know that it is still the owner?**
- **What does an acknowledgement prove?** Received, stored, started and used are different facts.
  Look for a receipt of an early one that is read as a late one.
- **Do all the exits do the same closing work?** List every way a loop, a turn or a job can end and
  compare what each one does with work accepted and not finished. The normal end is usually right.

An invariant that fires on correct behaviour too is not a finding. Run it on a variant without the
suspected step, and expect it to hold there.

## 6. Statuses

| Status | Requires |
|---|---|
| `suspicion` | Seen by reading, or a counterexample not yet mapped to the code |
| `candidate` | Every step mapped to a line, and a rule with a source that forbids the result |
| `reproduced, awaiting review` | A test on the unmodified code shows the consequence, and a control run without the harmful order does not |
| `confirmed` | A fresh judge reran it and agrees that the rule is real and broken |
| `ruled out` | Evidence against the schedule or the rule, not a failure to reproduce |
| `not reproduced` | What the test could not control, by name |

## 7. Run it

**Claude Code,** when the user asked for a hunt and the Workflow tool is available. Fix the scope
with the caller first, then:

```text
Workflow({ scriptPath: "<this skill>/workflows/bug-hunt.js", args: {
  skill: "<absolute path of this skill>",
  repo: "<absolute path of the checkout>",
  out: "<absolute path of the hunt folder>",
  target: "what to investigate, in plain words, with directories",
  limits: "where models run, cores, minutes; which tests may run and how; what not to open",
  components: 2,   // how much is hunted: sets the cost
  parallel: 2,     // components at once, one agent each: sets the time, not the cost
  heavy: 1,        // checker and test commands at once on this machine
  agreed: true     // the user saw the warning at the top of this page and said yes to it
} })
```

The tool loads a script only from the working folder or a folder added to the session. When it refuses
this path, pass the text of `bug-hunt.js` as `script`, unchanged, with the same `args`.

Without `agreed: true` it does not start: it returns the warning with the figures for your settings. Show
that to the user, and set it only after their yes.

| Setting | Raise it when | Lower it when |
|---|---|---|
| `parallel` | More components than lanes, and the hours matter | The subscription's limits are close, or somebody else needs them: 1 runs one agent at a time |
| `heavy` | The checkers run on a machine with memory and cores to spare; a checker is a JVM of 1 to 4 GB | Others work on this machine. 0 when the project has its own queue: then describe it in `limits` |

The agents share the `heavy` slots through [slots.mjs](../scripts/slots.mjs). Inside one slot
`history_check.mjs` runs 3 checkers at once; `--jobs 1` makes it one.

It starts one scout, then a modeller, a hunter and a judge for each component, seven agents for two
components. It returns findings and what stayed open; the lead writes `report.md` from the files.

**Codex and any other agent.** The lead does the same by hand: start the scout with its section of
[hunt-roles.md](hunt-roles.md), then the three roles for each component one after another, each as
its own agent or session, with only the folder in common. Without subagents, do the roles in order
in one session and mark every finding `awaiting review`.

Without the workflow use `slots.mjs` by hand in the same way, one slot per machine unless the limits
allow more. Follow the project's own rules
for tests, servers and commits; they win over this page. Fixes are a separate request.

## 8. Report

`report.md`: what a user would notice, the shortest order of events, the rule and its source, the
file and symbol, how it was first seen (reading, modelling, checker), status, the command and its
output line. Then what was checked and held, with bounds; the actions no history used; rules that
nobody could source; components not reached; time and number of checker runs. Count causes, not
findings. If the hunt ran on an older revision, rerun the reproductions on the current one. If nothing was found,
say what that does and does not establish, by [evidence.md](evidence.md).
