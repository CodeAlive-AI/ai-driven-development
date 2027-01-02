# Infrastructure under the checks

Read when the time or the trouble sits below the tests: machines and their price, queues, builds,
caches, disks, remote runs. Start with `faster-checks.md`: it says how to measure and what to fix
before adding hardware.

Numbers come from one large product repository unless a source is named, mostly from single runs.

## Contents

- [Many cores for the same money](#many-cores-for-the-same-money)
- [One large machine or many small ones](#one-large-machine-or-many-small-ones)
- [Check the cores you pay for](#check-the-cores-you-pay-for)
- [Queues and admission](#queues-and-admission)
- [Builds and shared artefacts](#builds-and-shared-artefacts)
- [Caches](#caches)
- [Images and cold start](#images-and-cold-start)
- [Remote runs that survive](#remote-runs-that-survive)
- [Disk and leftovers](#disk-and-leftovers)

## Many cores for the same money

Cloud prices per core are nearly flat within a machine family. So ten times the cores cost the same
if the run becomes ten times shorter. The cores must stay busy, and the parts that do not shrink (start,
checkout, installation, the tail) are now paid at ten times the rate.

```text
cost of a run  = price per minute × billed minutes, start to shutdown   (+ idle time of a warm machine)
core ratio k   = new cores ÷ old cores
cost ratio     = price ratio ÷ speed-up          (1 = same money, above 1 = dearer)
best case      = 1 + (k − 1) × f                 f = share of the old run that does not shrink
```

With f = 5%, ten times the cores give at best 6.9 times the speed for 1.45 times the money. With f = 1%
it is 9.2 times for 1.09. So shrink the serial part first. More cores cost the same or less when

- almost everything runs in parallel;
- one warm machine replaces many cold ones, prepares once and is kept busy or switched off;
- the small machine was short of memory or disk, or the large one is cheaper per core.

An example, one run each of a full check with builds and browser journeys. The cost assumes a flat
price per core and leaves out the start of the machine:

| Cores | Time | Speed-up | Cost against 4 cores |
|---|---|---|---|
| 4 | 28.2 min | 1 | 1 |
| 8 | 12.9 min | 2.2 | 0.9 |
| 16 | 9.4 min | 3.0 | 1.3 |

The 4 and 8 core runs were pinned on the 16-core machine and their containers were not. Real small
machines would be slower, so the step from 8 to 16 is worth more than it looks. Long lanes, chains and
worker limits that did not grow with the cores bent the curve. Measured alone on one 8-core machine, the
unit tests took 499, 251 and 149 s with 2, 4 and 8 workers.

How to get close to linear:

1. Plot the number of running jobs over time. A long stretch with one or two at the end is the
   first thing to fix, and usually needs no new hardware.
2. Compute the floor from recorded times (`faster-checks.md`, "Split what is longest"). Choose the
   core count at which total work divided by cores is still above the longest item and chain.
3. Raise worker counts and lane packing together with the cores. Limits tuned for a small machine
   keep a large one idle.
4. Measure the same revision at two or three sizes. Stop where the next size costs more than the
   saved waiting is worth. Dearer can still be right when people or a release wait.
5. Watch memory, disk and the single process that feeds the workers. A runner with one
   coordinating process can flatten long before the cores run out. Several runner processes, each
   with its own shard, may pass that point.

Short runs lose to overhead. Check how time is billed: virtual machines often by the second with a
minimum (60 s on [EC2 on demand](https://aws.amazon.com/ec2/pricing/on-demand/)), hosted CI runners often
by the started minute for every job. Some clouds bill a stopped machine until it is deallocated, and its
disks and addresses after that.

## One large machine or many small ones

| Prefer one large machine | Prefer many machines |
|---|---|
| Setup is long and would repeat on each | Setup is short or comes from a cache |
| Tests share a build, a browser or databases | Work is independent and already well cut |
| You can keep its cores busy | One machine has reached its bend |
| | Different systems or architectures are needed |

The payroll company Check [replaced 25 shards with one large
machine](https://www.checkhq.com/resources/blog/taking-pipelines-from-four-hours-to-eight-minutes)
from a small warm pool: 63,500 tests went from about 18 to 5 minutes at roughly the same compute
cost, by the company's own account. The shards had spent about six machine-hours per push on starting
up. Splitting the outlier files and fixing slow teardowns had already taken the run from 26 to 18 minutes.

Splitting can also add work: several shards on one machine repeat the setup and compete for it.
Separate machines help most when they take the longest lane off the critical path.

## Check the cores you pay for

- A virtual core is often half a physical one. Two threads of one core ran a job in 37 s, two
  physical cores in 27 s.
- Burstable machines slow down when their credit runs out: one gave about 1.6 of its 4 virtual cores,
  which shows as CPU steal. A quota on a group of processes throttles jobs while the processors look
  partly idle. Read steal, throttling and run-queue length before blaming tests.
- Compare processor generations. A newer one ran the same unit tests in 499 s against 898 s, though
  storage differed too.
- Containers started through a shared daemon live outside the job's process group. Pinning or
  limiting the job does not hold them, and its measured peak leaves them out. Count them separately.
- Evidence belongs to an architecture. A green x64 run says little about native code shipped on
  ARM. Some toolchains exist for one architecture only.

## Queues and admission

When short jobs wait for long ones, a better queue beats faster tests. In one day 746 jobs of under
a minute waited 17 hours for 4 hours of work.

- Replay recorded requests against a planned scheduler, transfer or warm pool before building it. In one
  replay an instant transfer would have left 41 of 46 long waits in place.
- Let a few short jobs run beside the exclusive one, each in its own checkout, within a fixed bound and
  never beside timing-sensitive tests. Decide "short" from the command's history,
  not from what the caller says. An overrun loses the slot, not its life. A command never seen
  before is not short.
- Reserve what the last runs really loaded. Callers ask for too many cores and minutes.
- Admit by memory as well as cores, from measured peaks. On Linux read `MemAvailable`, not free plus
  cached: the latter counts memory disks such as `/dev/shm` as free. Inside a container read the
  group's own limit. Reserve the peak of jobs that have just started. Name "ran out of memory" as
  the reason, or it will look like a failed test.
- Choose a host and admit the job by the same numbers. If one step compares the raw request and the other
  a reduced one, jobs wait beside free capacity. Look at reserved memory before blaming load.
- When no host can ever take a job, say so at once instead of polling until a deadline. Move a waiting
  job between queues under one lock, or it runs twice.
- Keep the order simple: first come, first served, where a job that fits may overtake for a limited
  time. Caps per client and priority rules starved jobs: one of 7 s waited 50 minutes.
- Lending out more cores than exist is an experiment. Write down in advance what ends it.
- Before renting more, look for idle machines that lack only a tool.
- When heavy work is banned from laptops or shared hosts, enforce it with a watchdog. A written rule
  is not enough.

## Builds and shared artefacts

- Build what several suites use as its own step, before them. A build hidden in a neighbouring lane
  works until the timing changes. A build hidden in a server start spends the start timeout: at high
  load it used all 300 s and no test ran.
- Share one build under a lock that the kernel releases when its holder dies. Mark it ready only
  after success, and do not rebuild under a running server.
- Name the missing artefact in the failure.
- Build for the platforms that production runs. An image nobody used took 19 of 30 delivery minutes.
- Keep native files of other platforms out of build folders.
- Run slow independent builds beside the tests only when memory allows both.

## Caches

A cache is worth it when restoring and saving cost less than it saves on real runs, not in a
best-case trial. Over 19 releases a compiler cache gave no reliable saving, and moving it took 1–4
minutes. A separate layer for system packages took a step from 312 to 13 s.

- Put every input in the key: sources, linked files outside the folder, tool versions, options,
  target. A missing input stops the build instead of hashing as empty.
- Inputs the key cannot see, such as security updates in a package repository, need an expiry.
- Give the slow layer that seldom changes its own stage, ahead of anything that depends on the
  revision.
- Let only the main branch write shared caches. Copies from every branch evict the useful ones.
- A stale cache is silent. Compare a cached build with a clean one from time to time.

## Images and cold start

- Test the finished image from the inside, as the production user with its restrictions: open one
  real file of every promised format, start every promised tool. A build that passed proves only
  that its steps ran.
- Trial and release images drift apart. Render both from one recipe and fail on a difference nobody
  listed. Rehearse that comparison before the release.
- Break a start into phases before optimising it. When most of it belongs to the platform, a smaller
  image may save little, and a machine kept warm may save nearly all. Replay real demand to price it.

## Remote runs that survive

- Start the run detached, with an id, a log and a result file. After a lost connection attach to it
  again. Never start a second copy.
- Save verdicts file by file, so that a dead machine loses only the unfinished ones.
- Falling back to a different environment gives false results. Use the same toolchain or answer
  "not judged".
- Cheap interruptible machines fit work that can resume. Tell an interruption apart from a failure.
- Ask the host whether it already has the commit before sending anything, send only what it lacks and
  reuse the connection. Hooks that walk history on every
  push can cost more than the transfer.
- A scheduled check that stops running is silent. Alert on a missing result as on a red one.

## Disk and leftovers

- Print free space at the start and on failure. A full disk or memory disk looks like red tests: 27
  failed and passed on the next run.
- Give each job its own temporary directory and remove it even after a kill. Leftover containers,
  browsers and ports break the next run.
- Let the cleaner survive the kill. A watchdog started by the job dies with it.
- Delete only what the job created, or what a lock shows is abandoned.
- A container used for one check needs an explicit entry point, a time limit and someone to stop it
  when its controller is gone. One held a builder for six and a half hours.
