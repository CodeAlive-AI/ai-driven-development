# Pragmatic Verification

**Gives a coding agent the right way of thinking about tests.**

In agent-driven development tests are a necessity and a trap at the same time. The agent needs
them to know its work is done. But badly chosen tests do more than miss what matters: they
become technical debt, slow every later change, make the project harder for the next agent to
work on and, in the end, make results worse. Typical LLM output is a pile of redundant cases,
tests that confirm the code with itself, mocks that only test mocks, brittle UI tests and
flaky waits.

This skill is about deliberate testing and verification: the right checks, at the right level,
in the right amount. Language-agnostic; stack tooling lives in separate references.

## What it gives the agent

1. **A decision map for choosing tests.** For each risk, the agent picks the cheapest check
   that still contains the mechanism of the possible defect: unit, integration, contract,
   component, browser, e2e or device. It decides what to mock and what must be real, which
   cases deserve a test at all, and which QA scenarios to walk through browser, computer or
   phone use.
2. **A catalogue of testing techniques** the agent can bring into a project when they fit:
   boundary and state models, property-based and metamorphic tests, contract tests, real-engine
   database tests, controlled clocks and failure injection, exploratory passes. The goal is a
   balance of test kinds that suits the project, not more tests. For a rule that depends on
   combinations of retries, failures and recovery it hands a bounded question to
   [pragmatic-quint](../pragmatic-quint/).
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

## When to use it

- Planning or building a new feature.
- Fixing a bug: a regression test that is shown to fail on the old defect.
- Repairing failing, flaky or slow tests.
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
├── SKILL.md                     the route, the decision map, prohibitions, what to read when
├── references/
    ├── case-design.md           requirement → cases: boundaries, states, time, combinations
    ├── levels-and-doubles.md    level choice, mocks vs real, databases, concurrency, migrations
    ├── test-quality.md          oracles, self-confirming and weak tests, TDD in its place
    ├── ui-automation.md         permanent component, browser and e2e tests
    ├── exploratory-qa.md        passes through the running product
    ├── flaky-and-brittle.md     intermittent tests, quarantine, slow suites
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

The agent reads `SKILL.md` and opens a reference only when its trigger applies.

## Install

```bash
npx skills add CodeAlive-AI/ai-driven-development --skill pragmatic-verification
```

Or copy this folder to `~/.claude/skills/` (Claude Code) or `~/.agents/skills/` (Codex).

## Not for

Tool syntax tutorials, load testing, security audits, or evals of LLM output quality.
