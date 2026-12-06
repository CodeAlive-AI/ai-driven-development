# Thanos mode: signals, the measured half

Read when preparing or reading the measurements of a Thanos pass: what to compute, what each
number proves, how to check the instrument, how to run `scripts/suite_overlap.py`.

## Contents

- [What a signal may do](#what-a-signal-may-do)
- [Tiers of measurement](#tiers-of-measurement)
- [The signals](#the-signals)
- [Check the instrument first](#check-the-instrument-first)
- [suite_overlap.py](#suite_overlappy)
- [When a signal and a verdict disagree](#when-a-signal-and-a-verdict-disagree)
- [Worked example: three rows, one signature](#worked-example-three-rows-one-signature)
- [Without the tools](#without-the-tools)

## What a signal may do

| Job | Meaning | Example |
|---|---|---|
| Aim | Rank the reading, gather what to compare, nominate a candidate | The slowest files first; the tests nearest to this one by executed code; a row with the signature of its neighbour |
| Veto | Hold a proposed cut until the coordinator settles it | The only test that runs a branch; the only one that detects a seeded fault; a test that once went red before a fix in the product |
| Prove | Show that a batch of cuts loses nothing that was measured | No unit and no detected fault loses its last test; a seeded defect still turns the witness red |

**A signal never authorizes a cut.** Overlap says two tests ran the same code. It does not say
they check the same promise: in one published study coverage called 54 of 82 tests redundant and
inspection confirmed 11. **A proof covers what was measured:** the units recorded, the faults
seeded, the environments run. Suites reduced so that every killed mutant stayed killed have still
missed about a tenth of the real failing builds the full suite caught (`sources.md`).

## Tiers of measurement

The owner chooses the tier. Each one adds to the tiers below it.

| Tier | Needs | Adds | The most a cut can claim |
|---|---|---|---|
| 0 Static | Reading only | Case manifest by parsing, static shape, clones, subjects by imports and calls, guard marks, version-control history | Read: what the test's text and the code show. Witnesses are read, not measured. Guarded cuts wait for a probe |
| 1 Suite runs | The owner's yes to run the suite | Executed and skipped cases, durations, setup share, real dependencies touched. In an isolated copy, a second run without the cut: the suite's total coverage before and after | No measured code is left unexecuted by the batch |
| 2 Coverage per case | A recorder that keeps coverage per test | Unique units, signatures, subsumption, neighbours; the loss of any cut list predicted without a re-run | The same, per case, with vetoes by unique code before the list is final |
| 3 Seeded faults | A mutation tool or hand-seeded defects, in an isolated copy, scoped | Which test detects which fault; the survival diff of the batch | No seeded fault loses its last detector |

Report the tier, and for each class of cut the claim it reached. A lower tier is not a failed
pass: it is a list with more "not verified" in it.

## The signals

| Signal | Tier | Proves | Does not prove | Job |
|---|---|---|---|---|
| Case manifest: every case and table row with a stable identity | 0 or 1 | What exists; later, that the cut removed exactly the listed cases | | Receipts |
| Static shape: no assertion, an assertion that is not awaited or not reached, skip markers, doubles for everything, type suppressions | 0 | The shape is in the text | That nothing is protected: a test with no assertion still fails when the code throws | Aim |
| Clones: test bodies equal once literals and names are normalized | 0 | The same text | The same fixture or the same class of input: 4096 and 4097 are clones | Aim |
| Subject and direct entry: the production symbols a test calls itself | 0 | Which tests address a symbol; its last direct test | What is checked about it | Aim; veto for the last direct test of a non-trivial symbol |
| Guard marks: area, mechanism, history, document, position (`thanos.md`) | 0 | A reason for care | That the test is good | Veto until a witness is verified |
| History: the case or its row arrived with a fix, or a red run was followed by a fix in the product. Take the commit per row (`git log -S` on the row's text) and read its whole message | 0 or 1 | The test caught a real defect | A quiet history proves nothing: most tests never fail in a pipeline, and failures before a push are not recorded | Veto. Churn and flake records only rank |
| Duration and setup share | 1 | Where the time goes | Value | Aim: reading order, move candidates |
| Real dependencies touched per test: statements, requests, files, processes | 1 | Zero in an integration harness: nothing real runs there | That a touched dependency matters to the claim | Aim for moves; veto: a mocked witness does not replace a real run |
| Coverage per case: unique units, signature, subsumption, neighbours | 2 | A unit has one runner; two cases ran different code | That equal code run means an equal promise checked | Veto: a unique unit, or a different signature against "redundant row". Aim: neighbours, equal signatures |
| Detected faults per test | 3 | This test detects this fault; it is the only one | Anything about faults nobody seeded: races, file-system and wire semantics, configuration | Veto: sole detector. Aim: detects nothing. Prove: survival diff |
| Gate selection: the jobs, platforms and tags that run a test | 0 | A witness runs in a blocking gate; a test off here runs elsewhere | | Veto |

Skip checked coverage by dynamic slicing: few stacks have a tool, and an assertion on "not null"
slices the whole computation.

## Check the instrument first

A wrong matrix is worse than none: it becomes confident vetoes and nominations. Before reading
any fact from it:

1. **The matrix holds the executed tests and nothing else.** Give the runner's own list to
   `--tests`. An executed test with no record comes back as `not-in-cover`: unknown, unless it
   is known to run no measured code. A record with no executed test is `not-in-run`: a
   whole-suite profile left among the per-test ones, or a stale file. It would stand as a test
   that survives every cut, so `delta` and `witness` drop it and exit 1.
2. **Two cases that must run the same line both list it.** Take two rows of one table. A recorder
   that credits a line to the first test that reaches it makes every unit look unique and later
   tests look empty. coverage.py does this under its `sysmon` core, the default on recent
   Python: see `stack-python.md`. `facts` warns when nearly every unit has one runner.
   The stack files name the recorder and its trap for each stack.
3. **The union of the per-case sets equals the suite's ordinary coverage** from the same run.
4. **Import and shared setup are set aside.** Lines that run at import or in a suite-level
   fixture land on whichever test came first, or on none. Do not read them as unique.
5. **A list of killing tests says whether it is complete.** Mutation tools stop a mutant's run
   at the first failing test unless told otherwise. Then the listed test is a detector and the
   unlisted ones are unknown. "Detects nothing" and "sole detector" need the run that reports
   every failing test. Pass `--all-killers` only for such a run.
6. **Rows have their own identity.** When the rows of a table share one id, their sets merge.
7. **The matrix repeats.** Two runs give the same sets. A case whose set changes between runs is
   non-deterministic: mark it and do not compare it.
8. **Missing, crashed, timed-out and flaky outcomes are unknown for a test.** Never "detected",
   never "not detected". A timed-out mutant counts as detected by the suite and for or against
   no single test. A kills line with neither killers nor a status is unknown too.

## suite_overlap.py

`scripts/suite_overlap.py` does the set algebra: standard library only, any stack, because it
reads a normalized form. It measures and never decides. Run it with `--help` for the options.

```bash
# to the normalized form
suite_overlap.py import coverage-py .coverage --relative > cover.jsonl   # coverage.py contexts
suite_overlap.py import lcov-dir lcov/ > cover.jsonl          # one tracefile per test or test file
suite_overlap.py import go-cover-dir profiles/ > cover.jsonl  # one Go cover profile per test
suite_overlap.py import mutation-report mutation.json > kills.jsonl   # Stryker-family JSON report

# Tier 2: facts per case, for the evidence cards. At tier 3 add --kills kills.jsonl to each
# command below, and --all-killers when the run reported every failing test.
suite_overlap.py facts --cover cover.jsonl --tests executed.txt > facts.jsonl

# What removing these cases would lose; exit status 1 on a loss or on anything unmeasured.
suite_overlap.py delta --cut removed.txt --cover cover.jsonl --tests executed.txt --accept accepted.txt

# Per deletion and merge: what its named witness does not run and does not detect.
suite_overlap.py witness --pairs records/*.jsonl --cover cover.jsonl --tests executed.txt
```

Normalized input, one JSON object per line. Any other tool's output converts to it in a few
lines:

```json
{"test": "tests/test_fee.py::test_free[100]", "units": ["pkg/fee.py:2", "pkg/fee.py:4"]}
{"mutant": "pkg/fee.py:4:>=:17", "status": "Killed", "covered_by": ["…"], "killed_by": ["…"]}
```

- A unit is whatever was recorded: a line, a branch, a function. Branches separate cases that
  lines merge. For a suite beyond a few thousand tests, use functions as units or run package by
  package.
- An empty `units` list is a fact: the test ran no measured code. An absent test is unknown.
- A set is as fine as its recording. One tracefile per test file gives sets per file: compare
  files with them, never cases or rows. A mutation tool's "covered by" is coverage of mutants,
  not of code: it feeds `kills`, not `cover`.
- A kills line with killers and no status is killed. For a fault that every test let through,
  write `"status": "Survived"`: with neither, the outcome is unknown.
- Test ids must be the same strings in every file. Rename them when two tools name tests
  differently.

`facts` gives, per case:

| Field or flag | Meaning | What to do with it |
|---|---|---|
| `unique_units`, `unique-unit` | Units only this case runs | A cut leaves them unexecuted. The verdict names that code: trivial, dead, or a reason to keep |
| `same_as`, `same-signature` | Cases with exactly the same units | Compare inputs with the conditions in the code. One class, or a boundary and an interior value |
| `subsumed_by`, `subsumed` | Cases whose units strictly include this one's | A candidate witness. Check what each asserts |
| `near` | Nearest cases by executed code, ubiquitous units ignored | Put them on the card: the worker opens them as twin candidates, also across shards |
| `no-measured-code` | The case ran nothing that was measured | Only doubles or only test code ran, or the measured scope is too narrow. Check which |
| `not-in-cover` | Executed, but the recorder has no entry | Unknown. Fix the recording |
| `not-in-run` | The recorder has an entry and the runner has no such test, with `--tests` | Not a test. Remove the file and record again |
| `sole_kills`, `sole-killer` | Faults only this case detects, with `--all-killers` | Keep, unless the coordinator reads the mutant as trivial |
| `kills-nothing` | Covers seeded faults and detects none, with `--all-killers` | Strong for a unit test of logic: its checks do not bind. Weak for a test whose value is wiring |

The counts are complete and the lists are samples: `unique_sample`, `sole_kill_sample`,
`same_as`, `subsumed_by` and `near` show a few (`--sample`, `--near`), with `same_as_n` and
`subsumed_by_n` for the totals.

`delta` answers for a whole list at once, from the baseline matrices and without a re-run. Give
it deletions, merges and moves together. It names the units that lose every runner
(`lost_units`, by file), the faults that lose every detector (`lost_kills`), the ones to run
again because the kill list was first-killer-only (`recheck_kills`), and the cut tests that
hold each loss (`holders`). It also exits 1 on what it could not measure: a cut test that is
not in the matrix (`cut_unknown`), a detected fault with no test attributed
(`kills_unattributed`), a record the runner has no test for (`cover_not_in_run`). `checked`
says which matrices the answer rests on. Loss the coordinator judged trivial or dead goes into
the `--accept` file, and so does a cut test known not to run here, each with its reason beside
it in the cut list. The list is ready when `delta` exits 0.

`witness` answers per deletion and merge, for the witnesses its verdict names: the code the
case runs and no named witness runs, and the seeded faults it detects and no named witness
detects. It reads the workers' records as they are. A pair that passes shows that the witness
runs the code and catches the seeded faults. It does not show that the witness checks the same
promise. A pair is `unknown`, never clean, when a test is missing from the matrix, when the
case is its own witness, or when nothing was measured for the case: it ran no measured code
and no seeded fault names it. `--verdicts delete,merge,move` adds the moves. A move's
`witness` lists the upper cases that stay and the lower tests that exist, and the code they
do not run together is what the new lower test must cover or what has to stay above.

## When a signal and a verdict disagree

| Verdict | Signal | Then |
|---|---|---|
| `delete` as `redundant-row` or `twin` | The case runs code that its witness does not (`witness`) | Not redundant: they ran different code. Keep |
| `delete` with a witness | The case detects a seeded fault that its witness does not (`witness`) | Not a witness for that defect. Keep, or name the case that detects it |
| `delete` | The case is the sole detector of a seeded fault | Keep, unless the coordinator reads the mutant as trivial |
| `delete` as `redundant-row`, equal code run | A condition in the code names the row's value, or the row arrived with a fix | A boundary or a regression row. Keep. The probe is that condition written wrong, or the old bug put back |
| `delete` | The case has unique units | The coordinator reads that code: trivial or dead, accept it by name; otherwise keep |
| `delete` as `no-oracle` or `mock-mirror` | Unique units in code that is not trivial | The only runner of that code. A `gap`, not a cut |
| `delete` | The test caught a real defect before | Keep until a probe shows the witness red on that defect |
| `delete` | It is the last direct test of a symbol that is not trivial | The coordinator decides: a named witness through a caller, or a `gap` |
| `delete` with a witness | The witness touches fewer real dependencies, or enters below the wrapper the case runs | Not a witness. A `move`, with what stays above |
| `no-oracle` | The case detects seeded faults | The model misread it. Judge again |
| `keep` | Subsumed, detects nothing, no guard mark | Second look by the coordinator: a missed `no-oracle` or twin |
| `keep` in an integration harness | No real dependency touched | A `fake-height` candidate |
| `move` | A real dependency the claim is about is touched | Not a move |
| `dead-subject` | Coverage shows the code is run by product routes, or it reads stored or legacy data | Not dead |

Settle a conflict by reading the test, the witness and the code, then by the smallest probe that
is allowed. Never by a vote of models, and never by keeping whichever side is cheaper to believe.
A conflict that stays open is `unsure`, and `unsure` is not cut.

## Worked example: three rows, one signature

`shipping_fee` is free from 100. The table has rows 100, 120 and 500, and other tests cover 99,
express and the empty order.

- **Signal.** With coverage per case, the three rows have one signature. Lines cannot tell 100
  from 500.
- **Reading.** 100 is the first value across `>= 100`. 120 and 500 are one class.
- **Probe.** `>=` changed to `>`: row 100 turns red, alone.
- **Verdict.** One of 120 and 500 goes as `redundant-row`, witnessed by the other and by 100.
  Row 100 stays, and so does one interior row: with 100 alone, `== 100` passes. A cut by
  signature alone would have kept any one of the three.

## Without the tools

- **No coverage per case.** Nominate neighbours by imports, called symbols and clones. Then
  measure only what was proposed: run a case and its claimed witness under coverage, two small
  runs, and compare. For the batch, compare the suite's total coverage before and after the cut
  in an isolated copy.
- **No mutation tool.** For each guarded cut, seed its defect by hand in an isolated copy: flip
  the boundary, drop the guard, fail the write. The original case must go red, and so must the
  witness. A handful per pass, chosen by cost of being wrong. Run the whole suite once per
  seeded defect and write one kills line with every failing test, less the tests that fail in
  the untouched copy too. A defect that no test caught gets `"status": "Survived"`. That is a
  complete matrix, and `delta` and `witness` answer from it with `--all-killers`.
- **No permission to run.** Tier 0. List the exact commands that would lift each "not verified",
  with their duration and side effects.
