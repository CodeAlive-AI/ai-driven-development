---
name: pragmatic-quint
description: "Bounded formal modelling with Quint for application code. Use when a rule depends on combinations of retries, redeliveries, leases, crashes or concurrent actors that tests cannot enumerate, when asked to model or reverse-engineer a protocol, queue or state machine in Quint, to check that a model follows recorded runs of the code, to hunt for unknown concurrency bugs with models, or when pragmatic-verification hands over such a question. Not for choosing ordinary tests, choosing a design, or one known race."
disable-model-invocation: true
---

# Pragmatic Quint

An executable model answers one kind of question that tests answer badly: *can this property be
violated by some order of these events?* It pays when the answer depends on combinations nobody
would enumerate by hand, and it costs a second artifact that can be wrong in its own way. Most
questions never need a model, and "no model" is a valid result.

**Core rule:** model only a question that direct checks cannot answer, model the code as it is,
and claim only what was explored. A model result is about the model until a check on the real
code says otherwise.

`pragmatic-verification` decides whether a model is needed at all. The official Quint guides
in `upstream/` own how to write and check Quint.

A request to hunt for unknown bugs in a whole component is a different job with its own budget and
separate roles: go to [bug-hunt.md](references/bug-hunt.md). **It is expensive** (one trial: 7 agents,
3 hours, half a million output tokens). Never start it, nor any agent of it, before the user has seen
that warning with the figures for their scope and said yes to it.

## First: is there a question for a model?

Before any tool, read the code and fill this table for the one behaviour in question.

| Column | Write down |
|---|---|
| Actors | Everything that acts on its own: workers, requests, cron, webhooks, a second tab, a provider's retry |
| Shared state | Each durable value they read or write, and its owner |
| Interruption points | Every place another actor can run in between: an `await`, the end of a transaction, an external call, a process death |
| Failure outcomes | For each external effect: failed before it, happened but the answer was lost, timed out, repeated |
| Property | What must hold across any sequence, and the source that says so |

Then write the threshold sentence. If it cannot be written, there is nothing to model.

> Need to find out whether property X can be violated under events Y. A separate model allows
> exploring Z, which the selected direct checks do not establish.

Stop here, and say so, when:

- **The table already shows the defect.** Report it as a reading finding, fix it, keep an
  ordinary regression test.
- **One actor, or nothing can run between the read and the write.**
- **One known schedule.** A test with controlled order reproduces it.
- **The unknown is inputs, not orderings.** Use generated inputs.
- **A constraint, a transaction or an idempotency key would make X hold by construction.**
  Adding it is cheaper than modelling its absence.
- **The unknown is what a dependency does:** when it writes, whether it deduplicates. A model
  can only assume it. Read its source or documentation, or test against it.

Screen each part of a question on its own: one part can end at reading while another goes on.

Go on when three or more kinds of independent events meet around an effect that is costly to get
wrong, such as money, messages, deletion or access. Reading reliably finds violations two or
three steps long. A checker earns its cost on the longer ones, on a bounded "no, it cannot
happen", and on telling which of several suspects is the cause.

## Routes

| Request | Do | Stop at |
|---|---|---|
| A question handed over, or "is a model worth it here?" | The screen above | Skip with the reason, or the threshold sentence |
| Model this component; what can go wrong in this protocol | Recover an as-is model, check it, triage | Findings with their replay status and what to keep |
| Where would models pay in this codebase | Screen behaviours; three finalists and one pilot at most | A ranked shortlist with the cheaper alternative beside each |
| Find unknown bugs in this component or subsystem | The hunt in bug-hunt.md: fix the scope, warn about the cost, start only after an explicit yes | Findings confirmed by an agent that did not write them, and what stayed open |
| Does this model describe our code? | Record histories from the running code and check them, follow-the-code.md | Accepted with damaged copies refused, or the first step the model cannot explain |
| A counterexample or a model already exists | Replay it on the real code, or check the change against the model | A test that fails for that reason, or a named gap |

Reuse the caller's boundary, property names, evidence and budget, and return the result into
its record. Use scratch space for tools and models unless the project already keeps them.

## Rules of the work

1. **Model the code as it is.** Keep the missing guard, the stale snapshot and the
   unconditional write. A fix goes into a separate step variant, never into the as-is model.
2. **Split actions at every real interruption point.** One transaction is one action; a
   transaction followed by an external call is two.
3. **Model what the question is about.** Duplicates, retries and lost answers stay in when they
   are the question, even where the official guides hide them by default.
4. **Give every property a role:** *contract* (a source says so), *hypothesis* (a guess to
   refute) or *descriptive* (what the code does). Only a contract supports the word "defect".
5. **Use one step relation per variant,** so that a violation points at its cause: the core
   alone, the core plus one environment behaviour, the code with the proposed fix.
6. **Show that the model follows the code and can fail** before trusting silence: a run recorded
   from the real code is a path of the model, a damaged copy of it is not, observations are
   reached, a known bad variant is caught.
7. **When a property fails, look for the strongest one that holds.** It is usually the real
   guarantee of the mechanism.
8. **Name each result by what ran:** sampled simulation, bounded check, or complete exploration
   of a finite model, with bounds and assumptions.
9. **Replay each finding that matters on the real code,** through its own entry points and
   never from an injected state, or report it as model only.
10. **Keep the least.** The lasting artifact is usually an ordinary regression test; the model
    is deleted unless a real change earns its upkeep.

## Never

- Tune the model until the property passes.
- Turn a hypothesis into a guard or an environment assumption so that it holds.
- Call something seen while reading or writing the model a model-checker discovery.
- Report "holds" from a simulation, a timeout, an unreached observation or an empty run.
- Weaken a property, shrink bounds or drop a negative case to get green.
- Install tools into the project, add a CI gate or leave a maintained model behind without
  being asked.

## What to read when

| Read | When |
|---|---|
| [recover-model.md](references/recover-model.md) | Writing a model from code: what to preserve, where to depart from the official defaults, properties, counterexample triage, Quint pitfalls |
| [worked-example.md](references/worked-example.md) | The first model, or the whole loop with real commands and output |
| [toolchain.md](references/toolchain.md) | Installing or running Quint, choosing a checker, costs |
| [evidence.md](references/evidence.md) | Stating what a result proves, attributing a finding, comparing with a baseline, keeping or dropping |
| [follow-the-code.md](references/follow-the-code.md) | Checking a model against recorded runs of the code with `scripts/history_check.mjs` |
| [bridge-to-code.md](references/bridge-to-code.md) | Replaying a counterexample, conformance, a change to a modelled area |
| [bug-hunt.md](references/bug-hunt.md), [hunt-roles.md](references/hunt-roles.md) | A hunt for unknown bugs: roles, loop, statuses, the workflow for Claude Code and the same by hand elsewhere |
| [screen-codebase.md](references/screen-codebase.md) | The whole-codebase route |
| [upstream/quint/guidelines/language/](upstream/quint/guidelines/language/index.md) | Quint syntax, types, operators, a parse or type error. `cli.md` for every flag, `constraints.md` for the hard limits of the language, `simulations.md` for reading run output |
| [upstream/quint/guidelines/modeling/](upstream/quint/guidelines/modeling/index.md) | Shaping state, actions and invariants; `from-code.md` and `review.md`; full specs in `upstream/quint/examples/`. Apply with the departures in recover-model.md |
| [upstream/quint/guidelines/verification/](upstream/quint/guidelines/verification/index.md) | Planning Apalache, TLC or Veil runs, inductive invariants, Lean proofs |
| [upstream/quint/guidelines/model-based-testing/](upstream/quint/guidelines/model-based-testing/index.md) | A maintained suite of generated traces: drivers, trace generation, judging the suite |

`upstream/` is a pinned, unedited copy of the official Quint agent skill
([UPSTREAM.md](upstream/UPSTREAM.md)). Its rule to put files under `.quint/` applies only to a hunt or
to work the project keeps. Where it and this skill disagree about application
code, this skill decides.

## Result

Append this to the verification record, or to the reply when there is none.

```text
Question: property X under events Y; what direct checks leave open
Code read: revision, entry points
Model: path, what is abstracted away, bounds; or "none" and the stop reason
Properties: name · contract | hypothesis | descriptive · source
Ran: command · simulation | bounded | complete · outcome · samples or states
Findings: first seen by reading | modelling | checker · schedule · real-code replay or "not run"
Kept: regression test, model (one-off | maintained) or nothing, and why
Not established:
```
