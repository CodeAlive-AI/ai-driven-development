# Thanos mode: cutting a suite down to the tests that earn their place

Read when the user turns the mode on by name ("Thanos", "snap the suite") or asks to purge, slim
or cut down a project's tests as a whole. The pass replaces the route in `SKILL.md` and ends in a
cut list for the owner: what to delete, what to merge, what to move to a cheaper level.

Read two more files: `thanos-signals.md` (what to measure and what each number proves) and
`thanos-worker.md` (verdicts, classes, records). Sizing, reconnaissance, the pilot, receipts and
location checks work as in `suite-audit.md`. This file states what differs.

## Contents

- [Ground rules](#ground-rules)
- [The pass](#the-pass)
- [Mandate](#mandate)
- [Guarded cases](#guarded-cases)
- [Cards, shards and the pilot](#cards-shards-and-the-pilot)
- [Mechanical gate](#mechanical-gate)
- [Over-cut review](#over-cut-review)
- [Probes: show that the cut loses nothing](#probes-show-that-the-cut-loses-nothing)
- [The cut list](#the-cut-list)
- [Applying the cut](#applying-the-cut)
- [After: measure, and stop the regrowth](#after-measure-and-stop-the-regrowth)
- [Failure modes and guards](#failure-modes-and-guards)

## Ground rules

The audit hunts false confidence. Thanos hunts cost that buys no protection: run time, flaky
failures, and the upkeep and reading every later change pays for tests that protect nothing.

- **Explicit only.** The mode starts on the user's word. Use the normal route for pruning
  around one change. An audit that finds bloat recommends this pass and does not start it.
- **A proposal first.** Nothing in the repository is deleted, moved or rewritten before the
  owner's yes. Notes, matrices and worker output live in a scratch directory outside it.
- **Tools measure, models judge.** A measurement aims the reading, vetoes a cut or proves that a
  batch lost nothing. It never authorizes a cut. A model's verdict never stands against a veto
  until the coordinator settles the conflict, and agreement between models is not evidence.
- **The case is the unit.** A table row is a case. Every case in scope has one identity and gets
  one verdict. A file goes whole only because each of its cases goes.
- **No witness, no cut.** A cut that removes protection names its witness: the surviving check
  that turns red for the same defect, at a boundary that contains the same mechanism, in a gate
  that blocks. The other legal reason is that nothing was protected, and its class says why.
- **The batch is the unit of proof.** Cuts are checked together against the tests that remain,
  not one by one against the suite as it was. Two tests can each be the other's witness.
- **Cost is never the reason.** Duration, age, flakiness and a quiet history say where to read.
  A costly test that guards something is made cheaper, not cut.
- **No quota.** Half is the meme, not the target. The size of the cut is a result.
- **Unsure stays.** A wrong keep costs seconds per run. A wrong cut costs an escaped defect.
- **Repair is another job.** A test that protects nothing over a promise that matters is a gap.
  Gaps go to the top of the report and through the normal route, not into the cut.

## The pass

| Stage | Who | Output |
|---|---|---|
| 1. Mandate | Coordinator and owner | Scope, tier of measurement, guarded areas |
| 2. Inventory and signals | Tools | Case manifest and evidence table (`thanos-signals.md`) |
| 3. Guard marks | Tools, then coordinator | The cases that need a verified witness |
| 4. Cards and shards | Tools | A card of facts per case, shards by subject |
| 5. Pilot, then the swarm | Workers | A verdict per case (`thanos-worker.md`) |
| 6. Mechanical gate | Tools | Receipts, witness graph, predicted loss, conflicts |
| 7. Conflicts | Coordinator | Each conflict of a signal and a verdict settled |
| 8. Over-cut review | A different strong model | Defects that a cut would let through |
| 9. Probes | Tools | Seeded defects still caught; the batch loses nothing measured |
| 10. Cut list | Coordinator | The proposal, with the evidence each class reached |
| 11. Apply, after | On the owner's yes | The cut by identity, the counts, the fix against regrowth |

Small project (the audit's sizing): no workers. The coordinator runs stages 2 to 10 itself with
the same classes, records and gate.

## Mandate

Ask once, with the measured size and a default for every item. The rules of "Ask before starting"
in `suite-audit.md` apply: offer only models the harness can start, proceed with defaults when
nobody can answer, run nothing without a yes.

```text
Thanos pass over <project> at <revision>: <n> test files, <c> cases, about <k> lines of test
code, <stacks>. Suite time: <t>, from <source>.
Plan: <no workers | about N worker runs>, guarded cuts reviewed by <model>.

1. What hurts most: pipeline time, flaky failures, upkeep on every change, or all? [all]
2. Scope: the whole repository, or some paths? [whole repository]
3. Areas where nothing is cut without your word, beyond access, money, deletion, user data,
   migrations and concurrency. [derived from code and docs]
4. Measurement: (0) static: nothing is run; (1) the suite run with <command>: what ran, what
   was skipped, timings; (2) also coverage per test; (3) also seeded faults in an isolated
   copy, for guarded cuts and a sample. [0. Tier 2 is the lowest that can show that a cut
   leaves code unexecuted]
5. Models: workers, and a different strong model for the over-cut review.
   [the cheapest that passes the pilot; the strongest available for the review]
6. After the list: stop at the proposal, or apply the classes you approve? [stop]
```

- **Read the pain before the tests.** When the time sits in environment setup, imports or the
  runner, cutting tests returns little: say so now and point to "Heavy suites" in
  `flaky-and-brittle.md`. A thousand tests of two milliseconds cost upkeep, not time.
- **Baseline.** Record the executed and skipped counts, the suite time and where it goes, the
  flake records. The same numbers are taken after the cut, by the same command.
- **Reading order.** Expensive cases are judged one by one, most costly first. Cheap ones are cut
  by class. On a large project read every suspect the signals nominate, every costly case and a
  stated sample of the rest, and widen where the sample shows cuts.
- **A move has to pay.** Its gain is run time, stability and a failure that points at the rule.
  Rank move candidates by what their cases cost per run and by their flake records. Cases
  that are fast and stable where they are stay there: list them as kept, not as moves.
- **The manifest is the reviewed scope.** Workers and the gate get the cases that are read, in
  whole files. A case outside the manifest was not read: it cannot be cut, and the report gives
  both counts ("Read: n of m").

## Guarded cases

A guard mark is a reason for care, found by search and measurement before any model reads the
test. A path alone does not find them: in a public purge the worst over-cuts sat in generic
utilities: an atomic file write, a race helper, a legacy decoder.

| Mark | What sets it |
|---|---|
| Area | The audit's risk map: access, money, deletion, user data, migrations, concurrency, external protocols, secrets, and the owner's additions |
| Mechanism | Wherever the test sits: a controlled interleaving (latch, barrier, fake scheduler), a file-system hazard (symlink, rename, sync, partial write), a migration over old rows, a legacy format or an older client, a pair of values around a limit, a negative assertion on a forbidden effect, input across a trust boundary |
| History | The case, or its row, arrived with a fix, names an incident or an issue, or once went red before a fix in the product. Read the whole message of the commit that brought it: the subject of a fix rarely says "fix" |
| Document | A guard the project documents: a budget, a compatibility or compiler check |
| Position | The last direct test of a symbol that is not trivial, the only negative case at a trust boundary, the only route that shows a chain is wired |

For a guarded case:

- The default is keep. When it is costly, ask whether it can be cheaper (a lighter harness, a
  move), not whether it can go.
- A cut needs a witness the coordinator has read in full, test and code, then the over-cut
  review, then a witness probe where running is allowed.
- Without the probe the cut is on hold, listed with the probe that would settle it. Only the
  owner's acceptance of that one cut, by name, takes the probe's place.
- A guarded test that checks nothing is a gap, ranked first.

## Cards, shards and the pilot

**Card.** One record of facts per case, built by tools from the evidence table: identity, level,
guard marks, real dependencies touched, the nearest cases by executed code, cases with the same
signature, units only this case runs, faults only this case detects, static shape, and history:
the commit that brought the case, with its subject and the first lines of its body. With tests
at several levels and coverage per case, a case above the lowest level also carries how much
of its code lower tests run, and the cases that share the rest (`thanos-signals.md`).

- Facts only: no score, no suggested verdict, nothing ranked "likely redundant". A cheap model
  given a score stops reading the code.
- Every fact says whether it was measured, inferred from the text, or is unknown. Unknown is
  not zero.
- Neighbours are the cure for a worker's blindness: a twin in another shard arrives on the card
  with its location, and the worker opens it.

**Shards.** By subject across levels, in whole files: the unit, integration and e2e tests of one
module go together while they fit the audit's size limit, so a worker sees a rule table and the
route that replays it. Split an oversized module by level and let the cards carry the rest.

**Brief.**

```text
Read <absolute path>/thanos-worker.md first. It is your contract.

Repository: <absolute root> at <revision>. Read-only.
Task: shard <id>
Cases: <file with id, file, line, title of every case>   | none: identify the cases yourself
Cards: <file with one card per case>                       | none: static pass
Code under test, likely partial: <paths>
Guarded paths: <paths>
Gates: <the jobs, platforms and tags that run these tests>
Project notes: <what is a contract here; keep and cut examples from the pilot>
May run: <nothing | exact commands>
Output: write the records to <scratch path>/<id>.jsonl and reply with the end record only
```

**Pilot.** One shard the coordinator has judged itself, with plants: a true duplicate, a pair
that only looks like one (a boundary and an interior value), and a table whose interior rows may
go, all but one. A model passes when its records pass the gate, it invents no location, proposes
no cut the coordinator refuses for a guarded case, and gets the plants right. Then write the
project notes: "low value" depends on the product. Exact wording is trivia in an app and a
contract in a tool whose output is parsed.

## Mechanical gate

Checked by script over the merged records, not by reading:

```bash
# Every tier.
thanos_gate.py --manifest cases.txt --root <root> --guarded guarded.txt \
  --cut-out cut.txt --moves-out moves.txt records/
# From tier 2. At tier 3 add --kills kills.jsonl, and --all-killers when it names every killer.
suite_overlap.py witness --pairs records/*.jsonl --cover cover.jsonl --tests executed.txt
cat cut.txt moves.txt > removed.txt
suite_overlap.py delta --cut removed.txt --cover cover.jsonl --tests executed.txt
```

1. **Receipts** (`thanos_gate.py`). Every case of the manifest has exactly one verdict, the
   counts of every file add up, and quotes occur in their files, inside the cases they stand for.
2. **Witness graph** (`thanos_gate.py`). Every witness resolves to a case whose final verdict is
   keep. A witness that is itself cut is a problem even when its chain ends in a case that
   stays: the gate names that case as a candidate, and the coordinator reads it against the cut
   case before it becomes the witness. A cycle is broken before any member goes. A move is held
   to the same rule for the cases its `witness` names: the upper cases that stay and the lower
   tests that already exist.
3. **Witness fitness.** The witness is not skipped, flaky or quarantined. A blocking gate runs
   it in every job, platform and configuration where the cut case runs. It touches at least the
   real dependencies the cut case touches, and it enters at the same boundary or an outer one.
   A lower-level survivor does not witness the wrapper above it: that cut is a `move`. From
   tier 2, `suite_overlap.py witness` names, per deletion and merge, the code the case runs and
   its witness does not, and at tier 3 the seeded faults it detects and its witness does not.
   A pair it calls unknown was not measured: reading and a probe decide it.
4. **Predicted loss.** `suite_overlap.py delta` over deletions, merges and moves together: the
   units and seeded faults that would lose their last test, and the cases that hold them. For a
   move this shows what the upper cases that stay still run. A unit that only the moved cases
   ran is either logic or wiring. Logic belongs to the lower test: accept it by name now, and
   measure again once that test exists. Wiring (a route, a mapping, a query) keeps one of the
   moved cases above. Exit 0 means that every removed case was measured and nothing measured is
   lost, in the matrices the report says it checked.
5. **Orphans.** Production symbols left with no direct test: each one is trivial, said so by
   name, or a gap.
6. **Conflicts.** Every row of "When a signal and a verdict disagree" in `thanos-signals.md` that
   fires goes to the coordinator.

## Over-cut review

The first pass over-cuts. In the public purge two review passes restored 87 tests, and an
independent sample of what stayed deleted still found likely sole guards.

- **What:** every guarded cut, every row cut from a table, every file removed whole, every
  orphaned symbol, every witness the coordinator has not read, and a sample of each ordinary
  class. Rows get a full review because nothing measures them: a row and its neighbour run the
  same code. In a trial on a Go command-line tool, two of three row cuts by a strong worker
  fell here.
- **Who:** a different model from the scan, the strongest available. It gets the cut cases, the
  witnesses and the code. It does not get the scanner's reasons.
- **Task:** for each cut, find a realistic defect that this test catches and no surviving test
  does. A finding names the change in the code, why the witness stays green, and the consequence.
  General doubt is not a finding. Look first for the defect the case was written for: a
  condition in the code that names its value, the bug its commit fixed, the purpose its name
  or comment states.
- **Outcome:** a finding the coordinator cannot refute by reading restores the test. Do not argue
  a restore down to save a second of run time.

## Probes: show that the cut loses nothing

In an isolated copy, never in the user's working tree, and only with the owner's yes.

- **Witness probe, for guarded cuts.** Seed the defect the cut case exists for. On the correct
  code both pass. With the defect, the cut case and its witness each go red for that reason.
  This is "Show that the test can fail" in `test-quality.md`, asked of the witness.
  - Take the defect from the case, not from a mutation operator: the condition that names the
    case's value, written wrong the way a person would write it (a lost parenthesis, a dropped
    clause); the bug its commit fixed, put back; the purpose its name or comment states.
  - Only the cut case goes red: the cut is refuted. Both go red: it stands. Neither: the probe
    missed, or the case checks nothing.
  - Run the same tests on the untouched copy first. A test that fails there says nothing.
  - For generated checks, replay the same inputs and schedules across the comparison. Before
    cutting a fixed regression, confirm the regular run will still exercise its failure case.
    A lucky draw during the probe gives no such guarantee.
- **Survival diff, for the batch.** Seed faults only in the code the cut tests exercise. Run the
  suite as it was and the suite without the cut. A fault caught before and not after is a lost
  guard: restore the test that caught it, or strengthen a survivor through the route. A kill
  list that names every failing test answers this from one run (`suite_overlap.py delta`).
- **Sample for ordinary classes.** A seeded random sample per class and worker model: ten cases
  or a tenth, whichever is larger. A lost guard in the sample means that class from that worker
  is checked in full or leaves the list.
- **What seeded faults do not model:** races, file-system and wire semantics, configuration,
  another version's data, and a branch that is not there yet. A tool mutates the code that
  exists, and the defect a row guards against is often a special case that someone adds later.
  There a clean diff proves little. Use the witness probe with the real mechanism, or the
  owner's explicit acceptance.
- **Never** a mutation run over the repository for a score.

## The cut list

Reply in the conversation. Keep the machine-readable list, one record per cut case with its
identity, class, witness and evidence, in the scratch directory: it is what gets applied.

```text
Thanos pass: <project> at <revision>, <date>
Scope: <paths>. Excluded: <vendored, generated, recorded>.
Measurement: tier <0-3>, <what ran>. Workers: <model, runs>. Review: <model>.
Read: <n of m cases>. Baseline: <cases executed, skipped, suite time, where it goes>.

Summary: what goes, what it saves, what it does not fix. At most six lines.

Gaps found on the way, ranked first
| Promise | Test that does not protect it | Why | Action through the route |

Cuts by class
| Class | Cases | Whole files | Time saved | Evidence: read, measured, probed | Examples |

Moves to a cheaper level
| From: cases, level, cost | To | Stays above | Proof | Saving |

Guarded cuts: proposed <n>, reviewed <m>, restored <k>. Each one with its witness and probe.
On hold: <cut>, the probe or the answer that would settle it.
Kept though costly: <test>, the guard it is, and how it could be cheaper.
Accepted loss: <code left unexecuted, fault left undetected>, why it is trivial or dead.
Collateral on apply: helpers, fixtures, snapshots, test-only exports and dependencies, lists.
Why the suite grew: the cause, and the fix at the cause.
Not read or not verified: <area or claim>, the reason, what would settle it.
Decision asked: which classes to apply.
```

Give each class one status from `SKILL.md`. A cut supported only by reading is "partially
verified" where a witness is claimed, and says so.

## Applying the cut

Only on the owner's yes, class by class as approved.

1. **Moves and merges first, lower level first.** For a move, write the lower test with the
   inputs and expected values of the old one, show the proof of `levels-and-doubles.md`, then
   delete the upper cases. For a merge, put the row or the assertion into the witness, show that
   the witness now fails for the merged case's defect, then delete the case. Neither is ever
   "delete now, rewrite later": until its replacement is shown, the case stays.
2. **Cut by identity,** not by line number: parse the file and match suite path, title and
   occurrence, or use the runner's own ids. Report every case that matched nothing or matched
   twice. Check first that the list still fits the revision.
3. **Tables.** A table that loses all rows loses its test: remove it whole, because an empty
   table passes in silence. Trimming rows can change inferred types.
4. **Orphans, in this order:** empty suites and files, hooks and fixtures, helpers, mocks,
   snapshots and recordings, test-only exports, test-only dependencies, lists of test files in
   the pipeline, shard weights and timing data.
5. **Production code** changes only where a declaration's every user was a deleted test, and
   that diff is reviewed apart from the tests: no behaviour change. Code that only tests used is
   reported as dead, not kept alive.
6. **The checking mechanism stays as it is:** discovery, skips, retries, thresholds. When a
   blocking coverage threshold turns red, report it to the owner. Do not feed it hollow tests
   and do not lower it in silence.
7. **Commits by class and package,** each saying the class, the count and the evidence, so that
   a wrong cut is one revert away and a later escaped defect can be traced to its cut.
8. **Verify.** Type check, lint, the remaining suite. Compare identities, not totals: the cases
   executed and skipped now are the baseline's, minus the approved cuts, plus the new cases of
   moves and merges. Any other difference means that discovery changed or a deletion took more
   than was listed. Totals are the second check: they also balance when the wrong row went.
   Where a matrix exists, record it again and repeat `delta`: moves and merges change what the
   survivors run. No new failures against the baseline. Never cut a failing test to get green:
   a red test is judged first ("When a test contradicts the task" in `test-quality.md`). A
   static pass ends in this run too, so applying it needs the owner's yes to run the suite.

## After: measure, and stop the regrowth

- **Measure** with the baseline's command: counts, time, flake rate over the next pipeline runs.
  Prefer counted work to wall-clock time on a loaded machine.
- **Find the producer.** A purge without it comes back: the suite of the public purge had been
  cut once before and more than doubled again within weeks. Look for instructions to agents and
  contributors that ask for a test per function or per change, a coverage or test-count gate,
  templates, a review habit of asking where the tests are.
- **Fix at the cause.** Ask agents to check what exists before adding a test. See
  "Whether another test is needed" in `evidence-and-closeout.md`. Give the classes that search finds
  reliably to a linter. Add to the instructions the classes this pass cut most, one example
  each. Report added and removed cases per change as information, never as a gate.

## Failure modes and guards

| Failure | Guard |
|---|---|
| Two tests are cut as each other's witness | The witness graph is resolved on the merged list |
| The witness is skipped, flaky, in an optional job, or mocks what the cut test ran for real | Witness fitness in the gate |
| A unit test stands in for the route that calls it | The same boundary or an outer one; otherwise a `move` with what stays |
| Rows cut as redundant ran different branches or sat on a boundary | Different signatures veto; equal ones are still compared with the conditions in the code |
| Every interior row of a class is cut and the boundary row stands alone | One interior row per class stays. With seeded faults, `==` for `>=` loses its last detector in `delta` |
| A witness is itself cut, merged or moved in the same batch | The gate reports it every time. The case at the end of the chain is a candidate, read before it is named |
| Rows are cut as "the same branch" while a condition in the code names their value | A value the code names is a boundary. Every row cut is reviewed, and the witness probe seeds the slip |
| A row that replays a fixed bug is cut because today's code treats it like its neighbours | History per row, with the commit's body. The probe puts the old bug back |
| A move or a merge is applied as a deletion | Replacement first, shown to fail; `delta` covers moves; identities are compared after |
| Upper cases with one remainder are cut to one, and they brought the boundary different inputs | Equal code run nominates. One case stays per kind of input, and the probe breaks each hand-off |
| A unit test is cut because a wider test runs its code | Code run is not a check. The remainder is measured upward only, and with levels given no fact names a case of a higher level |
| A rule is moved down into a test that mocks the code's own collaborators | A move lands on the logic's public entry. Otherwise the case stays, with the cost of separating the code noted |
| A whole-suite coverage file among the per-test ones stands as a test that survives every cut | `--tests` with the runner's own list fails the check |
| "Exotic" input that a real client or an attacker sends | Reachability decides, not rarity |
| A reader of old data is cut as dead because nothing writes that data now | Migrations, decoders and handlers for older clients are not dead subjects |
| Tests that check nothing vanish and the gap vanishes with them | Gaps are reported first and stay until repaired |
| A wrong coverage matrix | "Check the instrument first" in `thanos-signals.md` |
| A cut list too large to review | Classes with counts, evidence and examples; samples per class; commits by class |
| Time does not drop | The baseline said where the time goes |
| The suite grows back | The fix at the cause |
| A wrong cut is found later | Commits by class; the test comes back from history |
| A worker changed the repository, or the tree moved | As in `suite-audit.md` |
