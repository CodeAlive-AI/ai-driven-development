# Pragmatic Verification

**What could still be wrong if every test passed?**

This skill helps a coding agent choose the cheapest check that can expose a real defect.
The agent can adapt the examples or pursue a better idea. The standard for evidence stays
the same across languages and tools.

## What it gives the agent

1. **A decision map for choosing tests.** For each risk, the agent picks the cheapest check
   that still contains the mechanism of the possible defect: unit, integration, contract,
   component, browser, e2e or device. It decides what to mock and what must be real, which
   cases deserve a test at all, and which QA scenarios to walk through browser, computer or
   phone use.
2. **Ways to find cases worth running.** A boundary may need one table row. A rule over many
   inputs, actions or timings may benefit from [property-based testing](references/property-based-testing.md).
   The agent can challenge a proposed rule, see which cases actually ran and turn a discovery
   into a small, repeatable regression. Other options include controlled clocks, fault injection,
   exploratory sessions and bounded modelling with [pragmatic-quint](../pragmatic-quint/).
3. **An audit of a project's whole verification system:** tests, gates, CI, flaky and slow
   suites. Parallel workers on a cheaper model scan, the auditor verifies their claims and ranks
   concrete improvements. On an existing project this is a good place to start.
4. **Thanos mode: a purge of a bloated suite.** On the user's word the agent goes through every
   test case and proposes what to delete, what to merge and what to move to a cheaper level:
   e2e to integration, integration to unit. Tools measure and models judge. Coverage per test,
   seeded faults, clones and history aim the reading, veto a cut and prove that a batch of cuts
   lost nothing that was measured; a swarm of workers reads the tests and gives each case a
   verdict; a different strong model then hunts for over-cuts. A cut names the surviving test
   that turns red for the same defect, a test that checks nothing over a promise that matters is
   reported as a gap instead of a saving, and nothing is deleted before the owner agrees. Two
   bundled scripts keep the mechanical part out of the models' hands. `suite_overlap.py` does
   the set algebra for any stack: code only one test runs, tests with the same coverage,
   upper-level cases that ran the same code beyond what lower-level tests run, sole detectors
   of a seeded fault, what a whole cut list would lose without a re-run, and what a named
   witness does not run or detect. `thanos_gate.py` checks the workers' records: a verdict for
   every case, quotes that exist, witnesses that are not cut themselves.
5. **Faster checks that stay honest.** The agent finds where the wait goes, removes repeated work,
   splits the longest item, runs side by side and only then adds cores. It knows when a larger
   machine costs the same per run, and how to notice a quick green run that checked nothing.

## When to use it

- Planning or building a new feature.
- Fixing a bug: a regression test that is shown to fail on the old defect.
- Repairing failing, flaky or slow tests.
- Making a slow suite, gate or CI run faster, and choosing machines for it.
- Cutting a bloated suite down: say "Thanos" or ask to purge the project's tests.
- Reviewing tests someone (or some agent) wrote.
- Deciding whether the evidence is enough to call a task done.

## Deliberate, not ritual, TDD

Test-first done on autopilot does more harm than good: a test written first can still encode an
invented expectation, and an agent then writes code to satisfy its own guess. The skill keeps
TDD where it works, for a clear rule or a reproducible bug, and asks for what actually makes a
test worth having: an expected result from a source independent of the code, a test shown to
fail for the right reason, and a run of the real product when users touch the change.

## Contents

```text
pragmatic-verification/
├── SKILL.md                     the route, the decision map, traps, what to read when
├── references/
    ├── case-design.md           requirement → cases: boundaries, states, time, combinations
    ├── property-based-testing.md properties, generators, histories, shrinking and replay
    ├── levels-and-doubles.md    level choice, mocks vs real, databases, concurrency, migrations
    ├── test-quality.md          oracles, self-confirming and weak tests, TDD in its place
    ├── ui-automation.md         permanent component, browser and e2e tests
    ├── exploratory-qa.md        passes through the running product
    ├── flaky-and-brittle.md     intermittent and brittle tests, quarantine
    ├── faster-checks.md         speeding checks up: measuring, splitting, parallel runs, selection
    ├── verification-infrastructure.md machines and their price, queues, builds, caches
    ├── evidence-and-closeout.md when to stop, review findings, the final report
    ├── suite-audit.md           auditing a project's tests and gates
    ├── suite-audit-worker.md    the brief for audit workers
    ├── thanos.md                Thanos mode: the pass, the gate, the cut list, applying it
    ├── thanos-signals.md        what to measure, what each number proves, instrument checks
    ├── thanos-worker.md         the contract for Thanos workers: verdicts and classes
    ├── llm-features.md          products that call an LLM at runtime
    ├── sources.md               the authority behind the rules
    └── stack-*.md               Python, TypeScript, JVM, .NET, Go, mobile tooling
├── scripts/
│   ├── suite_overlap.py         set algebra over coverage per test and seeded faults (stdlib)
│   └── thanos_gate.py           receipts and the witness graph over worker records (stdlib)
└── tests/                       tests of the two scripts
```

The agent reads `SKILL.md` and opens references as needed.

## Install

```bash
npx skills add CodeAlive-AI/ai-driven-development --skill pragmatic-verification
```

Or copy this folder to `~/.claude/skills/` (Claude Code) or `~/.agents/skills/` (Codex).

## Not for

Tool syntax tutorials, load testing, security audits, or evals of LLM output quality.
