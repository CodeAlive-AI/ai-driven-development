# Pragmatic Quint

**Formal models for application code, only where they beat a simpler check.**

[Quint](https://quint-lang.org) lets you write a small executable model of a protocol and ask a
checker whether some order of events can break a rule. That is powerful for a narrow class of
questions and a waste for everything else. This skill gives a coding agent the judgement around
the tool: when a model is worth writing, how to keep it faithful to the code that exists, what
its results do and do not prove, and how to turn a finding into an ordinary test.

It is the companion of [pragmatic-verification](../pragmatic-verification/), which decides
whether a model is needed at all and hands over only the questions that pass a threshold.

## Contents

[What a model adds](#what-a-model-adds-over-tests) ·
[How it works](#how-it-works) ·
[What it costs](#what-it-costs) ·
[Evidence](#evidence) ·
[What is inside](#what-is-inside) ·
[Install](#install) ·
[Limits](#limits)

## What a model adds over tests

| What direct checks leave open | What the model adds | Example |
|---|---|---|
| Orderings nobody thought to enumerate | Every interleaving of the modelled events within the bounds, and the shortest one that breaks the rule | A lease expires during a slow provider call, a second worker claims the row, the first worker's late write lands: eight steps, four kinds of events |
| "We never saw it" is not "it cannot happen" | A bounded exhaustive answer over every reachable state of a finite model | "At most one registered holder in grace" held over 554,196 states in 12 seconds |
| Which rule the mechanism really guarantees | The strongest property that actually holds, next to the one that was hoped for | An ownership check on the final write guarantees "a sent row stays sent", not "one delivery" |
| Several suspects for one failure | Attribution: the core holds, the core plus one environment behaviour does not | The queue alone holds the rule; a bypass flag breaks it |

## How it works

1. **Read first.** A table of actors, shared state, interruption points and failure outcomes.
   Most defects are found here, and most questions stop here.
2. **Pass a threshold.** "Need to find out whether property X can be violated under events Y.
   A separate model allows exploring Z, which the selected direct checks do not establish." No
   sentence, no model.
3. **Model the code as it is,** bugs included, in 100 to 250 lines. Fixes and assumptions go
   into separate step variants.
4. **Check, then replay.** Simulation for quick counterexamples, a model checker for "never".
   Each finding that matters is replayed against the real code as an ordinary test, and one
   run of the real code is checked to be a path of the model.
5. **Keep the least.** Usually the regression test stays and the model is deleted.

## What it costs

Measured on macOS with Quint 0.35.0: 5 seconds and 42 MB to install the CLI into scratch
space, about a minute for the first model-checker start, then seconds per run. A model of a
real 458-line program took an agent about 15 minutes to write. Nothing is installed into the
project.

Expect "no model needed" most of the time. In a survey of 23 repositories, 13
had nothing worth modelling and about a third had one real candidate: a lease, an outbox, a
job lifecycle or a quota.

## Evidence

What published work says about agents and formal models, read in full in December 2026. The
papers study consensus, storage and operating-system components. Only the last item is about
application code.

- **A model that parses and passes its own checks often does not describe the code.**
  [SysMoBench](https://arxiv.org/abs/2509.23130) (ICLR 2026) grades LLM-written models of 11
  real systems by replaying traces of the running code against them. The typical drift is
  toward the textbook protocol. A [follow-up case study](https://arxiv.org/abs/2607.13092)
  finds that this replay is the only phase that separates models, and that the shape a
  specification must fill, not the language it is written in, governs fidelity.
- **The loop with the running code is what finds bugs.**
  [Specula](https://arxiv.org/abs/2607.25333) (preprint, 2026): on five systems an agent with
  the model-checking tools alone found 3 bugs. With models corrected against traces of the
  code and each violation reproduced on the code, the same model found 62. Across 48 systems
  it reports 249 bugs, 68 confirmed by maintainers so far, at 19 to 168 US dollars per system.
  About half of the violations taken to the code turned out to be mistakes in the model.
- **A passing check can be empty.** In [TLA+-Bench](https://arxiv.org/abs/2607.23425)
  (preprint, 2026), of 30 generated specifications that passed the checker, 12 stated
  anything substantive.
- **On application code,** an engineering
  [field report](https://github.com/sequelcore/tesota/issues/539) (October 2026): an agent
  wrote Quint models in sessions of 12 to 25 minutes. TLC found every race, 26 to 57 steps
  deep, in seconds. The simulator missed several, and Apalache did not reach them. One defect
  the tests had missed was reproduced as a failing test.

The rules of the skill follow from this: model the code as it is, show that the model can
follow a real run, replay each finding through the code's own entry points, suspect the model
first. The evidence has limits. Specula's numbers are its authors' own. No study compares a
formal model with a strong agent simply reading application code, and none compares Quint
with TLA+ as a language for agents.

## What is inside

```text
SKILL.md                  the screen, the rules, what to read when
references/               recovering a model, evidence, bridge to code, toolchain,
                          codebase screen, a worked example with real output
assets/example/           the example model and its real-code replay
assets/checker-smoke.qnt  toolchain smoke check
upstream/                 the official Quint agent skills, pinned and unedited
scripts/sync_upstream.py  refresh or verify upstream/
```

The official [Quint agent skills](https://github.com/quint-co/quint/tree/main/skills)
(`quint-lang`, `quint-modeling`, `quint-verification`) are carried in `upstream/`, so nothing
else has to be installed: `SKILL.md` says which guide to open and when. They are copied
unchanged, apart from renaming each `SKILL.md` to `GUIDE.md` so that agents do not load them
as separate skills. They are Apache-2.0 and belong to the Quint authors; see
[upstream/UPSTREAM.md](upstream/UPSTREAM.md) for the pinned commit and
[upstream/LICENSE](upstream/LICENSE). To move to a newer release:

```bash
python3 scripts/sync_upstream.py --ref v0.35.0 --check   # exit 1 if upstream/ differs
python3 scripts/sync_upstream.py --ref <new tag>         # replace, then review the diff
```

## Install

```bash
npx skills add CodeAlive-AI/ai-driven-development --skill pragmatic-quint
```

Or copy this folder to `~/.claude/skills/` (Claude Code) or `~/.agents/skills/` (Codex). Quint
itself is installed on demand into scratch space; `references/toolchain.md` has the pinned
commands. It needs Node, and Java for the model checkers.

The skill is manual by default, so it takes no room in the agent's startup catalog: most work
never needs a model. Call it by name, `/pragmatic-quint` in Claude Code and Antigravity or
`$pragmatic-quint` in Codex, or let `pragmatic-verification` hand a question over. To make it
trigger on its own, remove `disable-model-invocation: true` from `SKILL.md` and set
`allow_implicit_invocation: true` in `agents/openai.yaml`.

## Limits

- A model result is about the model. It becomes a statement about the implementation only
  through a check on the real code.
- Bounded and finite exploration says nothing about larger populations than those modelled.
- The skill does not supply the product rule. When nobody can say what must hold, it can
  describe the behaviour and hand over the question.
- It is not for choosing ordinary tests, for design work, or for load, security and UI checks.
