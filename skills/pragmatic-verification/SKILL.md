---
name: pragmatic-verification
description: "Choose and assess evidence for software changes. Use when planning or building features, fixing bugs, writing, reviewing or pruning tests, diagnosing flaky checks, speeding up slow suites and CI, auditing tests and gates, or deciding whether a task is done. Covers examples, property-based testing (PBT), metamorphic relations, stateful tests and races at unit, integration, contract and e2e levels, when to mock, and exploratory QA by browser, computer or phone. Includes Thanos mode for reducing a whole suite and moving checks to cheaper levels. Excludes tool syntax, load testing, security audits and LLM output evals."
---

# Pragmatic Verification

For each risk that matters, choose the cheapest check that can reproduce the defect and reveal
its consequences. Add a check only for confidence the existing ones cannot give.
Test counts, coverage and mutation scores are guides, not goals.

Adapt, combine or skip what follows, and let surprising results change your plan. Respect the
project's required checks and approval boundaries.

What makes a green check convincing?

1. **The product is right.** Observed behaviour, including side effects, matches the requirement.
2. **The expectation is right.** The expected result comes from a source independent of the code
   under test.
3. **The check really ran.** It ran on the final revision, in a suitable environment, and its
   failure would have changed the reported status.

Decide separately what to verify now and what deserves permanent regression coverage.

## Size the effort first

| Change | What to do |
|---|---|
| Local copy, spacing or rename | Existing checks and a look at the spot often suffice. |
| A rule, state change, API or UI flow | Focus on the failure mechanism and its observable effect. |
| Costly mistakes involving access, money, deletion, user data, migrations or concurrency | Look for forbidden effects at the real boundary. Consider negative cases and independent review. State residual risk. |

A one-line change can expose another user's data.

## The route

**What should happen, and how do you know?** Identify observable promises and forbidden
effects. Ground expected results in a requirement, an agreed example, a standard, an invariant
or a hand-computed case. Resolve material unknowns before asserting them. Label observations of
current behaviour as characterisation. For a change that must preserve behaviour, the previous
version can serve as the oracle.

**What realistic defect could still pass?** Strengthen, combine or prune
existing checks where that helps. One table row may settle the question. For a broader rule, ask
what must hold across inputs, histories or timings, and generate cases when that helps break it.
Did they actually reach the risk?

**Where would the defect show up?** Choose the smallest boundary that contains the mechanism
and exposes the result. Account for the behaviour lost to substitutes. For a changed user path,
use the running product and observe the end effect.

**Would the check catch it?** For a bug fix, watch the regression test fail on the old defect
for the right reason. For an important rule, a temporary, isolated change such as replacing
`>=` with `>` can show whether the check detects the mistake. Restore and verify the final revision.

## Where each defect is caught

| Possible defect | Check | What must be real |
|---|---|---|
| Formula, rule, state transition | Unit with examples, properties or generated commands | The logic itself |
| SQL, constraints, transactions, migrations | Integration | A production-compatible engine and the real schema |
| HTTP contract, routing, validation, serialization | Integration through the public boundary | Router, validator, serializer |
| Access to another user's data | Integration through the server with two users | Authorization and ownership |
| Reaction to a failing dependency | Injected failure at the adapter | The reaction code; verify the adapter separately |
| A specific race, retry or duplicate delivery | Control the disputed order | The operations that can race, including storage when relevant |
| Many possible orders of retries, failures and recovery | Generate histories or explore a bounded model with `pragmatic-quint` | Exercise the implementation, replaying any model counterexample against it |
| Form logic, handlers, error display | Component test driven by user events | The UI tree; the network may be stubbed |
| Layout, focus, navigation, cookies, files | Real browser | The browser mechanism in question |
| Wiring of the whole chain | A few e2e routes ending in a meaningful observation | Everything on the route |
| Camera, push, background, device speed | Platform test on a suitable device | The OS or hardware feature |

Repeat a rule at another level only when the new boundary exposes a different failure. Do not
replay a whole unit table through the UI.

## Avoid these traps

- Computing `expected` with the code under test, a copy of its algorithm or an unchecked snapshot.
- Checking accessors, framework behaviour or a string in source when the promise concerns a
  product outcome.
- Exercising only mocks, or pinning internal calls nobody promised.
- Trusting a loop or `all(…)` when an empty result would bypass the assertion. Check that a
  required event or result actually occurred.
- Using fixed sleeps, retrying until green, forcing clicks or reporting a bypassed path as passed.
- Getting faster by running less without noticing. Compare what was planned with what ran.
- Getting green by weakening an expectation, fixture, matcher, discovery or run command. Trace
  the failure to its cause, including possible errors in the test, environment or specification.

## Thanos mode: purge a bloated suite

Explicit only: the user names it ("Thanos", "snap the suite") or asks to cut a project's tests
down as a whole. It replaces the route and ends in a cut list: delete, merge, move to a cheaper
level. Read [thanos.md](references/thanos.md) first. Nothing is deleted before the owner agrees.
A cut names the surviving check that catches the same defect, or shows that nothing was protected.
Cost alone is never the reason.

## What to read when

| Read | When |
|---|---|
| [case-design.md](references/case-design.md) | Deriving cases, boundaries, states, combinations; pruning a matrix |
| [property-based-testing.md](references/property-based-testing.md) | Finding a property, generating data, histories or schedules, shrinking and replaying |
| [levels-and-doubles.md](references/levels-and-doubles.md) | Choosing a level, mock or real; databases, concurrency, migrations; moving a test to a cheaper level |
| [test-quality.md](references/test-quality.md) | Writing or reviewing test code; a weak test; a changed runner, fixture, skip or snapshot; a rewrite that must keep behaviour |
| [ui-automation.md](references/ui-automation.md) | A permanent component, browser or e2e test |
| [exploratory-qa.md](references/exploratory-qa.md) | A pass through the running product |
| [flaky-and-brittle.md](references/flaky-and-brittle.md) | A test is intermittent or breaks on refactoring |
| [faster-checks.md](references/faster-checks.md) | A slow suite, gate or CI run; one test that takes minutes; workers, shards, selection, caching |
| [verification-infrastructure.md](references/verification-infrastructure.md) | Machines and cost per run, queues, builds, caches, remote runs |
| [evidence-and-closeout.md](references/evidence-and-closeout.md) | Deciding whether to stop; review findings; a failure that looks pre-existing; the final report |
| [suite-audit.md](references/suite-audit.md), [suite-audit-worker.md](references/suite-audit-worker.md) | Auditing a project's tests and gates, not one change |
| [thanos-signals.md](references/thanos-signals.md), [thanos-worker.md](references/thanos-worker.md) | Inside Thanos mode, when `thanos.md` sends you there |
| [llm-features.md](references/llm-features.md) | The product calls an LLM at runtime |
| [sources.md](references/sources.md) | The authority behind a rule is needed |

**Stack tooling,** only the file for the stack at hand:
[Python](references/stack-python.md) ·
[TypeScript/JS](references/stack-typescript.md) ·
[JVM](references/stack-jvm.md) ·
[.NET](references/stack-dotnet.md) ·
[Go](references/stack-go.md) ·
[Mobile](references/stack-mobile.md)

## Report

Make clear which claims are **verified**, **partially verified**, **not verified** or **blocked**.
Say what ran on which revision. Writing a test, running it and showing it can fail are three
different facts. Never invent a confidence percentage.
