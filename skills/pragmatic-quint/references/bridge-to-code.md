# From the model back to the code

A counterexample is a hypothesis about the implementation until the real code shows it. This
file covers the cheap default (one replay as an ordinary test), the expensive option (maintained
conformance), and changes to an area that already has a model. The opposite direction, whether
the model can take a path that the code took, is [follow-the-code.md](follow-the-code.md).

## Contents

1. Check the seams first
2. Default: replay one counterexample as an ordinary test
3. Maintained conformance
4. A change to an area that has a model
5. Stack notes

## Check the seams first

A schedule can be replayed only where the code lets a test control it. Before promising a
replay, look for:

| Needed to replay | Seam in the code |
|---|---|
| Time passing, a lease or timeout expiring | A clock or a `now` argument, not a call to the system clock inside the function |
| Another actor running "in between" | The steps are callable separately: claim, deliver, record. Or a barrier or failpoint between them |
| A provider that fails, accepts, or accepts and loses the answer | An injectable client at the adapter |
| A crash between commit and effect | A way to stop after the commit: separate calls, or a failpoint |
| Storage rules: uniqueness, conditional update, isolation | The production-compatible engine, not an in-memory fake |

If a seam is missing, say which one, and report the finding as model only. Adding the seam is
often the most useful by-product of the exercise, but it is a change to the code and needs the
caller's consent.

## Default: replay one counterexample as an ordinary test

1. Take the shortest trace; with TLC it is already the shortest.
2. Map each model action to a real call, and each environment action to a controlled input:
   advancing `now`, a refused provider call, a second claim.
3. Call them in the order of the trace. No threads are needed when the steps are separately
   callable; the test is deterministic.
4. Assert the durable state and the external effect the property speaks about, not a return
   value.
5. See it fail on the current code for that reason. After the fix see it pass, unchanged.

Reach every state through the code's own entry points. A row written by hand into the bad
state shows that the state is bad, not that the code can get there, and it is the known way to
"reproduce" a finding that is false. A shortcut is acceptable only for a prefix that another
test already shows reachable, and the report says so.

Time is the exception that is not a shortcut. When the code reads the clock itself, moving a
stored deadline such as `lease_until` into the past stands for time passing: an environment
action, as long as the test touches nothing else in the row and the report names it.

When the engine the replay needs cannot run where the task runs, because the project keeps
its database on another host or forbids starting one, the finding stays model only. Hand over
the replay ready to run there: the calls in order, the state to assert, and the command.

The test belongs to the project's normal suite and names the property it protects. It does not
depend on Quint, so nothing has to be installed or maintained. A complete small instance is in
`../assets/example/test_outbox_replay.py`.

A replay that passes on code the model says is broken means the model, the mapping or the test
is wrong. Find out which before reporting anything.

The opposite direction is as cheap and guards the opposite mistake: a run the real code makes
must be a path of the model ([follow-the-code.md](follow-the-code.md)). The replay shows that a model
finding is real; the real run shows that a silent model was able to follow the code at all.

## Maintained conformance

Connect the model to the code by generated traces only when evidence.md says it is earned.
Before writing an adapter, map each claimed property:

| Element | What is needed |
|---|---|
| Action | The real entry point, its actor, input and precondition |
| Projection | How persisted state and visible effects become model values |
| Checkpoint | Where comparing is meaningful: after commit, at quiescence, after the acknowledgment |
| Environment | Which isolation, delivery, clock and provider behaviours are really controlled |
| Isolation | Fresh state per run, reproducible ids and time, no leakage between runs |

Rules that keep the connection honest:

- Observe what the implementation produced. Never compute the expected state and return it as
  observed, and never replace the real service with a copy of the model.
- Start with one short successful trace and one forbidden case before generating many. Check
  that initialization, every action name, every chosen value and the final observation survive
  the trace format. Decode ITF integers, sets, maps and tagged values without loss.
- Try what the model forbids: a stale worker writing, a cancelled job completing, a repeated
  effect. A generator limited to legal actions cannot show the extra transitions the code
  accepts.
- Show that the adapter can fail: a known regression, or one small semantic fault in the real
  code, must turn it red for the right reason. A crash or a syntax error is not detection.
- A sequential replay of a concurrent model covers only the schedules that were replayed.
- Trace generation is `quint run --mbt --n-traces=<n> --out-itf=<path>`. The official connector
  is for Rust; the Quint docs list
  [community ports](https://quint.sh/docs/model-based-testing/other-languages) for a dozen other
  languages. Before adopting one, check who maintains it and which Quint its CI runs. A small
  explicit ITF driver is often less work, and it can also replay a trace you saved. Inspect a real
  emitted trace before writing the driver.
- Generated traces follow the model's random choices, so rare orders stay rare. Declare an
  `observation` for each order that matters and generate traces that reach it
  (`--observation <name>`), then keep the shortest of them as named tests.
- `../upstream/quint/guidelines/model-based-testing/` has the official guides to drivers, trace
  generation and judging a suite.

New checks start as informative. They become blocking only by the project's own decision, once
their runtime, stability and failure meaning are known.

## A change to an area that has a model

1. Read the diff against the model's properties and assumptions. Did it add an actor, an
   effect, an interruption point or a failure outcome?
2. If the contract is unchanged, keep the properties and update only the affected actions and
   mappings. A freshly recovered as-is model may show drift from an accepted specification:
   report the difference, do not overwrite the specification with the current behaviour.
3. If the contract changes on purpose, record who decided, then update properties and checks
   together. Do not derive the new contract from the patch under review.
4. Rerun the affected checks on the final model and code, with observations and one negative
   control when the model or adapter changed.

Never weaken a property, remove a forbidden case, shrink bounds or change the projection to get
green. Reopen the keep-or-drop decision when the area gains a new protocol or actor, when an
incident escapes the model's scope, or when upkeep keeps exceeding what the model returns. When
retiring a model, keep its counterexamples as ordinary tests.

## Stack notes

**Python with SQLite or Postgres.** Interruption points are the commit and every call outside
the transaction; with `asyncio`, every `await` as well. Pass `now` in. In SQLite,
`BEGIN IMMEDIATE` takes the write lock at once, so a read-then-write claim is one action; a
plain `BEGIN` takes it at the first write and can fail there with `SQLITE_BUSY`, which is a
failure outcome to model. Stateful generated tests (`hypothesis.stateful.RuleBasedStateMachine`) are the
cheaper baseline for a single-process state machine.

**TypeScript and Node.** One process does not serialize work: every `await` is an interruption
point, and several instances or workers run at once. For an in-memory state machine,
fast-check commands are the cheaper baseline. Its scheduler orders promise *resolution* only:
the scheduled call itself starts immediately, so it does not control when a side effect begins.
Use the real database for conditional writes, uniqueness and isolation.

For maintained conformance there is a community connector, `@firfi/quint-connect`. Checked on
2026-12-24: version 4.0.0 with Quint 0.35.1 replayed 50 generated traces of a toy model in about a
second under Vitest 5 on Node 24, Vitest on Bun 1.5 and plain `bun test`, and a planted fault failed
at the right step. It generates the traces itself and does not read saved ones, it brings the
Effect library in, and it has one main author whose CI pins an older Quint. State comparison is
optional there, and a replay without it is only a smoke test. A new dependency is the caller's
decision.

**Any stack.** A status field that matches is not the effect. Assert what the provider
received, what was charged, what was published.
