# Recover a model from code

A recovered model is a small, dated interpretation of what the code does now. It is not the
product's contract and not a commitment to keep a model. For Quint syntax and model shape use
the official guides in `../upstream/`; this file says where application code needs something
different and what makes a recovered model trustworthy.

## Contents

1. Bound it
2. From the reading table to the model
3. Where to depart from the official defaults
4. Fidelity rules
5. Properties
6. Step variants
7. Before trusting a result
8. Counterexample triage
9. Quint pitfalls met in practice

## 1. Bound it

Take one behaviour with an identifiable state owner and an external effect. Follow the calls
across files and processes; a directory is not a state machine. Record the source revision and
any uncommitted changes. Read entry points, schema and constraints, transaction boundaries,
worker and queue configuration, error paths and tests. Tests and comments are evidence about
intent whose freshness has to be judged, not ground truth.

A model of 100 to 250 lines is the normal size, not counting lines that only say a variable
stays the same (section 9). If it grows past that, the question is too wide.

## 2. From the reading table to the model

| In the table | In the model | Record beside it |
|---|---|---|
| Shared state | `var`, one per durable value | Path and symbol; who writes it |
| Actor | An element of a small set, plus its local snapshot | What it read and when |
| Operation | One action per uninterruptible piece | The transaction or lock that makes it atomic |
| Interruption point | The boundary between two actions | Why another actor can run there |
| Failure outcome | An environment action, or a branch | The guarantee that allows or forbids it |
| Property | `invariant` over state, with a history variable when it speaks of the past; a guess meant to be refuted stays a `val` | Role and source |
| "This can happen" | `observation`, one per kind of work the model must be able to do | The action that should reach it |

Anchor each element to revision, path and symbol. Line numbers go stale. Separate what the code
shows, what is inferred, and what the environment is assumed to do.

## 3. Where to depart from the official defaults

The official guides are written with distributed protocols in mind, where hiding plumbing is
right. In application backends the plumbing is often the question.

| Official default | For application code | Because |
|---|---|---|
| Abstract time to a round counter | Model the retry, the lease expiry and the lost answer as actions | "Processed twice" and "written by a stale worker" live exactly there |
| Failed operation is a guarded action that does not fire | Distinguish *failed before the effect* from *effect happened, answer lost* | They need different handling and only one is harmless |
| The spec is the persistent source of truth; update it first | The model is one-off by default; the code and its tests stay primary | Upkeep must be earned by a real change, see evidence.md |
| Review with `quint run` only | Use a complete finite exploration when the question is "can it ever happen" | A sample cannot answer "never" |
| Propose scope and wait for approval of each type sketch | Proceed inside the caller's authorization; ask only what changes the model | The caller already bounded the task |

Everything else in the official guides applies as written: state shape, pure functions, guarded
actions, observations before invariants, sum types over strings. Since December 2026 they also
ask to split steps at awaits, lock boundaries and transactions, and to keep repeated messages
when the property depends on them, so those are no longer departures.

## 4. Fidelity rules

- **Stale snapshots.** A value read before an interruption point lives in the actor's local
  record, and the later write uses that record, not the current shared value, unless the code
  rereads. This is how lost updates and stale-owner writes become visible.
- **Atomicity from evidence.** A function is not atomic because it is one function, and source
  lines are not separately interleavable because they are separate lines. Take the grain from
  the transaction, the lock and the runtime.
- **The shape of the data.** A map overwritten per key is not a set that grows, and a queue
  that redelivers is not a set. The wrong shape gives the model states the code never reaches
  and hides the ones it does.
- **The pull of the textbook.** When the code resembles a known pattern, such as an outbox, a
  saga or a leader lease, a model drifts toward the textbook version: its atomic steps, its
  invariants. The result is well formed, passes its checks and does not describe the code.
  Check each action and each property against the source, not against the pattern.
- **Identity.** Keep attempt numbers, generations and logical ids apart when the property
  depends on telling them apart.
- **Effects are their own state.** Count what the provider really did separately from what the
  row says. A matching status can hide a duplicate effect.
- **Initial states.** Starting empty can miss rows that were in flight during a deploy or left
  by an older version. Say which start is modelled.
- **Bounds.** Use the smallest domains that can express the interaction: two workers, one row,
  three attempts. State each bound and whether it is a product rule or only an exploration
  limit. Two actors exposing a race says nothing about what holds for every population.
- **Unknown guarantees.** When reachability depends on something unverified, such as "the
  provider deduplicates", model both alternatives as step variants and keep the finding
  conditional.
- **Progress.** "Eventually delivered" needs fairness and environment assumptions, and backend
  support for the temporal formula. Prefer safety properties and reachability witnesses unless
  progress is the question.

## 5. Properties

Look for candidates in constraints, guards, counters, version comparisons, terminal states,
ownership checks and existing assertions. Ask what must be preserved across a sequence, not
what one call returns.

| Role | Meaning | Supports |
|---|---|---|
| contract | A requirement, protocol or accepted decision says so | "Defect", once a real-code check violates it |
| hypothesis | A plausible expectation found while reading | A question to the owner; its failure may be legitimate behaviour |
| descriptive | A relation the current code maintains | Understanding; not that the behaviour is wanted |

A passing check does not promote a hypothesis to a contract. When no requirement exists,
continue with descriptive properties and a few hypotheses, and leave the verdict open.

A property about the past needs a history variable, because an invariant sees one state:

```quint
var leftSent: bool   // history: the row moved out of Sent
// in the action that writes the row:
leftSent' = (leftSent or (status == Sent and written != Sent)),
invariant sentIsFinal = not(leftSent)
```

When a contract fails, look for the strongest property that does hold and name both. "One
delivery" may fail while "a sent row stays sent" holds; the second is what the mechanism really
guarantees, and the gap between them is the finding.

## 6. Step variants

Write one step relation per variant and choose with `--step`. A violation that appears only in
one variant names its cause.

```quint
action stepWith(guarded: bool, idempotent: bool): bool = {
  nondet w = WORKERS.oneOf()
  any { claim(w), leaseRunsOut, providerAccepts(w, idempotent), providerRefuses(w), record(w, guarded) }
}
action step = stepWith(false, false)                 // as-is
action stepGuarded = stepWith(true, false)           // proposed fix
action stepGuardedIdempotent = stepWith(true, true)  // fix plus an assumption about the provider
```

The same shape isolates environment behaviours: a `stepCore` without crashes or bypasses, then
`any { stepCore, crash }` and so on. Check the property on the core first.

## 7. Before trusting a result

1. **It typechecks and the tests run.** Write one `run` for the normal path and one for an
   adverse path, with `.expect(...)` on the states that matter.
2. **A real run is a path of the model.** Take one sequence the code is known to make, from an
   existing integration test or the log of one request, and write it as a `run` with the
   observed states. If the model cannot take a step the code took, it is narrower than the
   code, and "holds" means nothing.
   When the code can be run at all, do this for whole recorded runs instead of one written by
   hand: [follow-the-code.md](follow-the-code.md).
3. **Observations are reached.** Declare an `observation` for "delivered", "retried", "two in
   flight" and count them with `quint run`. A model in which nothing can happen satisfies every
   invariant.
   Check them again under each step variant a claim rests on: a guard added as a fix can leave
   nothing reachable.
4. **The model can fail.** The as-is variant violating the property, or one deliberately broken
   guard, shows that the check is sensitive. Restore the model afterwards.
5. **The command selected what is claimed.** Reread the `--step` and the properties in the
   command that ran, not only the exit status. The output will not say it: TLC reports any
   violated property as `Invariant q_inv is violated`. Check one property per run when it
   matters which one failed.
6. **The bounds do not exclude the failure.** Reread section 4 against the counterexample that
   was expected. Depth is a bound too: schedules in fine-grained models have needed 26 to 57
   steps, more than the simulator's default of 20 per trace and far more than a bounded check
   at 8 or 10.

One matching scenario shows neither a complete extraction nor refinement. Keep "the model is
faithful" and "the property holds" as separate claims with separate evidence. After "holds",
what stays open is whatever the model left out and whatever no property states: a model checks
the properties it was given, not the ones nobody wrote down.

## 8. Counterexample triage

Shorten the trace, then map every step to a concrete caller, input, stored value and
interleaving in the code. Check the constraints and guards that the model left out. Suspect
the model first: in a study of 48 systems with a strong agent in the loop, about half of the
violations taken to the real code reproduced as bugs, and about half turned out to be mistakes
in the model or its invariants.

| It turns out to be | Then |
|---|---|
| A model or abstraction mistake | Fix the model, note why, rerun. Not a finding about the code |
| An unverified environment guarantee | Keep the finding conditional; name the guarantee to verify |
| A refuted hypothesis or unclear intent | Show the behaviour and ask the one product question that decides it |
| A feasible schedule against a contract | Replay it on the real code, see bridge-to-code.md |
| A harness or tooling failure | Report the run as inconclusive |

Say **reproduced** only when a run of the real code showed the violation. Something visible in
the source can be reported as seen by reading, without claiming a run.

## 9. Quint pitfalls met in practice

- `x' = a or b` parses as `(x' = a) or b`. Parenthesize the right-hand side: `x' = (a or b)`.
- Built-in names cannot be reused for definitions: `next`, `size`, `head`, `always` and the
  like. The error is `QNT101: Built-in name ... is redefined`.
- Every branch of `any` must assign the same variables, so each action assigns every `var`,
  including the ones it leaves alone (`x' = x`). Otherwise typechecking fails with an effect
  error that points at the `any`, not at the action that forgot the assignment. When actions
  touch one or two of many variables, these lines outnumber the logic. Keep the state in one
  record-valued `var` and write `s' = { ...s, status: Sent }`: one assignment per action.
- `nondet` binds only inside an action and must be followed by an action.
- With `--backend tlc` the counterexample is printed in TLA+ notation and each state is
  labelled with the action and its arguments, which makes it the easiest trace to read.
- `quint verify` writes `_apalache-out/` into the current directory. Run it from scratch space.

More in `../upstream/quint/guidelines/language/constraints.md`.
