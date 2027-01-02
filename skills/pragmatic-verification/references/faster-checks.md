# Making checks faster without making them lie

Read when a suite, a gate or a CI run is too slow, or when someone proposes more workers, shards,
caching or test selection. For machines, queues, builds and the price of cores, continue with
`verification-infrastructure.md`. For commands of one stack, see its `stack-*.md`.

Numbers below come from one large product repository unless a source is named, mostly from single
runs. They show what kind of gain to expect. Measure your own.

## Contents

- [Order of work](#order-of-work)
- [Measure honestly](#measure-honestly)
- [Do less work](#do-less-work)
- [Split what is longest](#split-what-is-longest)
- [Outliers: one check that takes minutes](#outliers-one-check-that-takes-minutes)
- [Run side by side](#run-side-by-side)
- [Run a smaller set first](#run-a-smaller-set-first)
- [Prove that a faster check still checks](#prove-that-a-faster-check-still-checks)
- [Time limits](#time-limits)
- [Keep the gain](#keep-the-gain)
- [What often does not pay](#what-often-does-not-pay)

## Order of work

1. **Find where the wait goes.** Split one request into waiting for a machine, transfer, setup,
   build, tests and the tail where one thing runs alone. Fix the largest part. Tuning tests is
   wasted when most of the wait is a queue or a transfer.
2. **Do less work.** Remove repeated setup and needless computation.
3. **Split the longest item** on the critical path.
4. **Run side by side,** after giving each worker its own state.
5. **Add cores or machines** once the cores you have stay busy.
6. **Guard the result** with a time budget and a check that everything ran.

Skip a step when the measurement says it holds nothing. Change one thing at a time.

For each heavy check choose one action: keep, simplify, move to a fitting level, replace, or
delete after checking the remaining risk. Duration alone is no reason to delete. A move down has
to be shown lossless: "Moving an existing test to a cheaper level" in `levels-and-doubles.md`.
To cut a whole suite the user turns on Thanos mode (`thanos.md`).

## Measure honestly

- Compare the same revision, the same test set, the same machine and the same neighbours. Say
  which of these differed. A shorter run that moved work elsewhere is not a speed-up.
- On a shared host the same tests can take 58 s and then 144 s. Reserve the machine, interleave
  the variants (A B B A), or count work that load cannot change: modules transformed, databases
  created, processes started. A null result from a noisy host is unproven too.
- Record seconds per test file, per lane and per stage of the request. They feed the split, the
  selection and the alarm later. Record them under a stated number of workers.
- Count the cores actually used. A step that keeps one core busy does not need fewer cores. It
  needs parallelism.
- Check that a setting took effect: read it back from the running process. A misspelled variable
  is ignored in silence and gives you a second baseline.

## Do less work

Usually the largest and safest gain.

- **Prepare once, copy many times.** Migrate one template database or snapshot per run and let
  each file copy it. In one unit tier 46 database files of about 1,300 took 78% of the time, and
  each of them applied every migration.
- **Clean only what was touched.** Deleting from non-empty tables instead of truncating all of them
  took an integration lane from 29 to 18 minutes with equal results. Find non-empty tables by
  looking, never from statistics, which lag. Keep the guarantees of the old cleanup: restarted
  sequences, lock order, a failure that names an open transaction.
- **Compute a costly pure input once** and hand out copies. Shrink the input to what the question
  needs, and keep one case on the real size.
- **Ask one prepared state several questions** when the checks only read it.
- **Suspect a test whose duration equals a timeout,** a grace period or a poll interval. Its fake
  may drive the product into the fallback path. Fixing the fake makes the test both fast and right.
- **Profile the product code the tests call.** A forced garbage collection or a full scan there
  is paid by every test, and by users.
- **Start a process only when the process is the subject.** Measure the share of start-up first. Where
  the work itself dominated, calling commands in-process saved only 10–20%.

After cutting work, seed a few defects and see the remaining cases fail.

## Split what is longest

A parallel run cannot be shorter than the largest of three numbers:

- total work divided by the workers that really run at once;
- the longest item that cannot be split;
- the longest chain of steps that wait for each other.

Compute all three from recorded times before buying anything. Then:

- Split the file, class or lane that dwarfs the rest. Keep its cases, seeds and shared-state rules.
- Start the longest first and give the next one to the least loaded worker. Balance shards by
  recorded seconds, including import time. Halves with equal test counts took 343 and 151 s.
- Give an item without a record a pessimistic weight and report it. An unrecorded lane that was
  assumed short started last, and for the last 4.5 minutes of a 13-minute run it ran alone.
- Stop speeding up a lane once another one is longer.

## Outliers: one check that takes minutes

Some checks are unlike the rest: the largest allowed file, a real expiry timer, a real corpus, a third
party. "Slow" is not a level. The level follows from what is real in the check, and such a check is
seldom a unit test. Decide separately **how often its answer can change**. Take outliers one by one:

1. **What does it alone prove?** Name the defect that only this check would show. If a cheaper check
   shows the same one, name it as the witness and propose deletion. "It has never failed" is a
   reason to look closer. It is not proof that the check is useless.
2. **Is it slow by nature or by accident?** Profile it first. A transfer of a 1 GiB file took 280 s
   because the test's storage server had too little memory and kept re-reading its disk. With more
   memory it took 55 s and proved the same, because the check was about the product's process and
   not about that server.
3. **Can a small version carry the routine part?** Make the limit a parameter and test the boundary
   with a small one, and check separately that production gets the real value. Show streaming on
   tens of megabytes by bounding memory. Advance a clock instead of waiting. Only what depends on
   real size, time or hardware stays in the large version.
4. **When does it have to run?** Choose by what can change the answer:

| The answer can change with | Run it |
|---|---|
| Almost any change, and the damage is high | In the routine set. Make it cheaper and keep it off the critical path |
| A few files, settings or versions | On those triggers, and before a release that contains them |
| The environment: provider, infrastructure, library or runtime version | On that change and on a schedule. Often together with the row above |
| Nothing that is still supported | Never. Delete it |

**Make triggers exact in both directions.** List the code, the limits it proves, its own fixture and
the versions and infrastructure settings it depends on. Then count how often each trigger fires and
why. One suite was triggered by a shared file of constants: 85 commits touched that file in a month,
and two of them touched a line about its subject. Move such a constant into a file of its own.
Triggers also miss things, so add a rare scheduled run, and fail when a trigger names a path that no
longer exists.

**Keep the evidence visible.** Record every run with its result, revision, date and duration.
Outliers are the one exception to "the release verdict comes from the whole set", and a narrow one.
A release needs a fresh pass when a trigger changed since the last passing revision, when the latest
run failed, or when the last pass is older than the age agreed for it. Otherwise report that age and
do not call it verified today. A missing prerequisite fails the check or leaves it not judged, and
never skips it in silence.

**Moving a check out of the routine set weakens a gate,** so the owner agrees to it first, by name.
Keep outliers in a named group that routine commands do not run but still compile or type-check.
Give a heavy one its own lane, memory and time limit, or it starves its neighbours. Group them by
what they need (capacity, real time, real third party, real data), give each an owner and a recorded
duration, and review the list when it grows.

## Run side by side

Workers isolate memory, not the outside world. Before raising their number, list what tests share:

| Shared thing | Give each worker or test |
|---|---|
| Database | Its own copy, schema or keys; count "my" rows, never the table |
| Limits counted by the server | Its own account and client address |
| Ports, temporary and output directories | Its own, assigned by the system or derived from the worker |
| User profile of a tool (office suite, browser, package manager) | Its own profile directory |
| Build output | One build made beforehand, or one cross-process lock for every builder |
| Global configuration | A lock for the few tests that change it |

- Time and memory at two or three worker counts on the machine that will run them, then stop at the
  bend. On 4 virtual cores (2 physical) 3, 5 and 8 workers took 1,196, 1,183 and 1,261 s while
  memory grew from 4.8 to 10.3 GiB.
- Count databases, browsers and native thread pools. They use the same cores. Limit the pools to
  one thread when workers already fill the machine.
- Judge the whole run. A faster lane that starves its neighbours into timeouts is slower.
- New neighbours expose old assumptions. Keep an occasional serial or shuffled run that can tell a
  product failure from tests disturbing each other.
- Turning off per-file isolation trades correctness for speed: module mocks and state from one
  file reach the next.

## Run a smaller set first

Separate the fast local loop, the required checks of a change and the rarer checks of a real
environment. When a change touches a risk, its check runs before acceptance, not at night.

- Reject cheap defects before anything queues: formatting, lint and types run first. Cancel runs that a
  newer change has replaced.
- Order by distance: edited tests, tests that import a changed file directly, then the rest up to
  a budget of recorded seconds. Do not drop direct importers in silence: a cap of 20 files
  out of 135 left out the one that failed. When there are too many, run the whole set or report the
  change as partly checked.
- Keep failed and deferred files selected until they pass. Otherwise the next change does not touch
  them, the selection forgets them, and the result turns green with the defect inside.
- Unknown duration is not zero. Counted as zero, it turned a plan of 24 s into a run of 265 s.
- An import graph misses files read at run time, generated code, built pages and separately bundled
  fixtures. List those links by path, and test that a new unlisted one fails.
- With missing or stale data run wider. Replay past failures against the selection to learn what it
  misses, before it decides anything.
- Report what was deferred as not verified. The release verdict comes from the whole set on the
  exact revision. Green lanes carried over from an earlier commit are evidence about that commit.
- **Cached results** need every input in the key: sources, data read at run time, toolchain,
  architecture, environment. Leave out tests that depend on the clock, an external service, timing or
  reads nobody can list. Watch in shadow first and count false hits. Then re-run a sample of hits
  without the cache, and bypass it for releases.

## Prove that a faster check still checks

- **Compare planned with executed.** A lost worker, an empty shard, a filter that matches nothing
  or a fixture that failed to load can all end with exit code 0. Fail when a planned file has no
  verdict.
- **Use three outcomes:** passed, failed and not judged. A dead machine, a full disk or a missing
  tool is "not judged". It never counts as green, and it does not accuse the change.
- **Check the union.** When two places split the work, each can assume that the other ran a lane.
  Compare the required set with the verified results on the same revision and architecture.
- **Know what a skipped job counts as** in the pipeline. Keep a list of allowed skips with
  reasons for each platform and fail on a new one, where the author will see it.
- **Test today's build.** "A build exists" can be last week's binary.
- **Keep exit codes.** A pipe to `tail` or a wrapper can turn a failure into success.
- **Protect the evidence.** Bind a reusable result to its revision, plan, toolchain and machine, and
  confirm it with the machine that ran it. A file anyone can write is not a verdict.
- Try the guard itself: kill a worker, plant a defect, empty a shard.

## Time limits

- A hang guard counts silence: stop when nothing has finished for N minutes, name what is still
  running and end its child processes too. A tight limit on the total refuses a large honest batch,
  so keep only a generous one behind it.
- Set generous per-test and async-wait limits once for the tier. They cost nothing while tests pass.
  Keep the wait shorter than the test limit, so that its message survives, and fail at once on a
  final error state. Put real deadlines of the product on a controlled clock.
- A performance assertion on a shared machine measures the neighbours. Count operations, or bound
  CPU time far from both the correct and the defective value. CPU time misses child processes, databases
  and waiting, so measure those separately and keep an outer limit.
- Look for a starved CPU, a full disk or a busy queue before raising any limit.

## Keep the gain

Speed decays: tests are added, machines change, changes land more often.

- Set a budget for the run people wait for, and show median and 90th percentile per day, waiting
  included.
- Alert on a sustained rise and name the lane that grew. Record the machine and the test count next
  to the time, or nobody can tell growth from regression.
- Re-measure after a change of hardware or runner version. Worker counts do not transfer.
- Give every trial an exit date and a removal rule. A second runner kept "in parallel for now" cost
  a full extra pass each night until it was removed.

## What often does not pay

Each of these was tried, measured and dropped or reverted. Your case may differ.

- More workers than physical cores for work that computes, or more workers in a lane that is off the
  critical path.
- Reordering the steps of a gate. Replay known defects through the new order first: it may show none of
  them earlier.
- A second test runner. It does not inherit setup files, time limits, guards or mocks.
- Bundling imports in advance, when import time is not what limits the run.
- A lighter browser engine, when the time goes to the server and to polling.
- Tuning the installer or test collection when it takes seconds of a run of many minutes.
- Raising a timeout in place of moving a build out of it.
