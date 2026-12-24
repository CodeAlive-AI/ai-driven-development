# What a result proves, and what to keep

Use this when stating results, attributing a finding, comparing a model with a cheaper check,
or deciding whether anything outlives the task.

## What each method permits

| What ran | Permitted conclusion |
|---|---|
| Typecheck, `quint test` | The model is well formed and the written scenarios behave as expected |
| Random simulation, `quint run` | No violation in the recorded samples and step bound. Never "holds" |
| Bounded check, Apalache with `--max-steps` | No violation within that depth, for the modelled domains and assumptions |
| Complete exploration of a finite model, TLC | The property holds in every reachable state of that model. Larger domains and the code remain open |
| Checked inductive invariant | The invariant holds for the encoded transition system, if initiation and preservation both succeeded |
| Replay on the real code | The implementation showed that behaviour on the executed schedule. Not refinement |

An explicit violated property is a violation. A timeout, a solver "unknown", an unsupported
construct, an unreached observation, an empty batch of traces or a harness error is
**inconclusive**. None of them is a pass.

Every reported result names its subject (model, implementation or observed history), the
command, the revision of the code the model was read from, bounds, assumptions and tool
versions.

A model that parses, typechecks and passes its own checks has shown nothing about the code
yet. Two runs of the real code connect it: one the model can follow, and a counterexample the
code reproduces. In the largest study of agents modelling real systems (Specula, version of
December 2026, six systems), an agent given ready-made TLA+ skills found 29 bugs and the bare
agent 46. The full loop, with the model corrected against recorded runs and each violation
reproduced on the code, found 194. The same loop without a formal model found 106, and without
the recorded runs 166: the loop matters more than the checker.

Two models that keep the same invariants are not shown to behave alike. For "the new version
behaves as the old one", compare the two implementations on the same inputs
(`pragmatic-verification`). A model answers a narrower question there: whether the switch-over
itself, with dual writes, a backfill or old and new workers side by side, can break a rule.

## What a finding is

| Evidence in hand | It supports |
|---|---|
| Reading the source | A concrete observation or a risk hypothesis |
| Writing the model, or sharpening a property | An explicit behaviour, assumption or design question |
| A checker counterexample | A violation inside the model's semantics, assumptions and bounds |
| The schedule mapped onto guards, transactions and provider guarantees | A credible hypothesis about the implementation |
| A real-code run that violates a contract | An implementation defect, within the reproduced scope |

**Attribute each finding to where it was first seen:** reading, modelling, checker, or runtime
and history. A bug noticed while reading or while writing the model is not a model-checker
discovery, even if the checker later confirms it. Modelling can still have been what made it
visible; say that instead. Count one failure mechanism once, however many properties it breaks.

## Comparing with a cheaper check

When the claim is that the model found something a cheaper check would not:

- Fix the cheaper check first, in its strongest plausible form, before looking at the
  counterexample. A weak happy-path test is not a baseline.
- Compare on the same property and the same events.
- A regression test written from the counterexample is *counterexample-informed*. Its passing
  later does not show that the baseline could have found the schedule. Record it as
  "found by the model, kept as a test".
- A baseline that missed the bug in one experiment is not shown to be incapable of finding it.
- States explored, traces generated and mutation percentages are not a reliability gain.

## What a blind trial of the hunt showed

December 2026, one fixed revision of a chat backend, seven agents with the roles of
[bug-hunt.md](bug-hunt.md). Another agent had searched the same revision with
[Specular](https://github.com/specular-org/Specular) Lite (TLA+), with the same model family at a higher
effort setting. Neither saw the other's result. One system, one run each: this is no ranking of tools.

| | This hunt | Specular Lite |
|---|---|---|
| Defects reproduced, counted by cause | 12, of which a fresh judge confirmed 9 | 7, no judge |
| Found by both | 2 | 2 |
| Agents, wall time to the last check | 7 agents, 174 min | 1 agent, 77 min |
| Output tokens | 493 thousand | 207 thousand |
| Model compared with recorded runs | 71 of 71 accepted, 282 of 283 damaged copies refused | not done |

- **The two overlap little, so one does not replace the other.** Each missed most of what the other found.
- **Its costliest miss came from the recorder.** The recorder played the other process and reported back
  in a form that the schema allows and the real process never sends. The receiver treats the two forms
  differently, and the lost message was exactly there. Model and histories agreed with each other, not with
  the system. Specular's agent had run the real process with a scripted partner and saw it.
- **Most findings were first seen by reading or modelling,** a few by the checker, as in the other trial.
- **The judge earned its cost:** it refuted one reproduced finding that a substitute in the test had
  made look real, and corrected the schedule of another.

## Keep or drop

Decide separately for each use, because they have different costs.

| Use | Worth adopting when |
|---|---|
| Design: a model consulted while deciding | It resolved a real question, exposed an assumption or separated two designs, within budget |
| Conformance: a model connected to the code by tests | Independent properties exist, the adapter has been shown to catch a real violation, and the signal beats what ordinary tests give for the same upkeep |
| Observed history: a model checked against logs | A telemetry contract exists: identities, order, completeness |

Record `adopt`, `skip` or `defer` per use, and for an adopted use whether it is `one-off` or
`maintained`. Splitting is normal: adopt a one-off design model, defer conformance until the
code has the seams for it.

**One-off is the default.** A maintained model has to be earned by a real change: take one
recent or coming change to the modelled area and see which properties, actions and mappings it
would have touched, and what the model would have told the author. If that exercise shows
nothing, keep the regression test and delete the model. Do not make an unrelated edit to
manufacture a measurement.

Deciding to adopt is not a claim that the product is verified. A critical property that stays
unresolved stays visible in the record whatever is decided about the model.

## When to stop

- The cheaper check answers the question.
- The one planned experiment has answered it.
- The budget is spent. An exhausted budget leaves the claim *not established*; it does not turn
  it into a pass.
- Intent is unknown and only the owner can supply it. Hand over the behaviour and the question.
- Adapter or upkeep work would dominate the likely benefit.

Do not widen the scope to justify effort already spent. "No added value shown here" is a
statement about this experiment, not about Quint.
