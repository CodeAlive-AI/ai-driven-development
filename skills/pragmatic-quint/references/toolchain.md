# Toolchain

Checked on 2026-12-24 with Quint 0.35.1, Node 24, Java 21, Apalache 0.62.4 on macOS. Versions
move: match the project's pins, and read `--help` of the installed tool before relying on a
flag. Every command and flag is documented in
`../upstream/quint/guidelines/language/cli.md`.

## Contents

1. What it costs
2. Install and smoke-check
3. Which command answers which question
4. What changed since 0.33
5. Practical notes
6. Primary sources

## What it costs

| Step | Measured |
|---|---|
| Install the CLI into scratch space with npm | 5 s, 42 MB |
| First `quint test` or `quint run` | Downloads the Rust evaluator once, a few seconds |
| First `quint verify` | Downloads Apalache, 188 MB; 64 s cold |
| Simulation, 5,000 samples of a 110-line model | 0.3 s |
| TLC, 10^2 to 10^6 states | 4 to 12 s wall, of which the JVM start is about 3 s |
| Writing a 100 to 200 line model from read code | 15 to 30 minutes for an agent |

Screening and reading need no installation. Reuse the project's own Quint when it has one.
Otherwise install into scratch space, pinned, and leave the project untouched.

## Install and smoke-check

```bash
quint_pilot=$(mktemp -d)
export QUINT_HOME="$quint_pilot/quint-cache"
npm install --prefix "$quint_pilot" --cache "$quint_pilot/npm-cache" \
  --no-audit --no-fund --ignore-scripts --save-exact @informalsystems/quint@0.35.1
quint_cli="$quint_pilot/node_modules/.bin/quint"
smoke_model="$PRAGMATIC_QUINT_DIR/assets/checker-smoke.qnt"   # this skill's directory
"$quint_cli" --version
"$quint_cli" typecheck "$smoke_model"
"$quint_cli" test "$smoke_model" --backend typescript
"$quint_cli" run "$smoke_model" --backend typescript --seed 0x1234 --max-steps 2 --invariant staysAtZero
```

`staysAtZero` is a plain `val`, so only the last command asks for it.

The last command must exit 1 with `Invariant violated` and `phase` going from 0 to 1. A
download error, a parse error or any other failure does not count as the expected red. For the
checkers, from the scratch directory:

```bash
cd "$quint_pilot"
"$quint_cli" verify "$smoke_model" --backend apalache --apalache-version 0.62.4 \
  --max-steps 2 --invariant phaseIsKnown
"$quint_cli" verify "$smoke_model" --backend tlc --apalache-version 0.62.4 \
  --invariant phaseIsKnown --verbosity 4
```

The first downloads the distribution that also contains TLC. Expect TLC to end with two
distinct states and an empty queue.

## Which command answers which question

| Question | Command | Read the answer as |
|---|---|---|
| Is the model well formed? | `quint typecheck m.qnt` | Syntax and types only |
| Do my scenarios behave? | `quint test m.qnt` | Each `run ...Test` passed or failed |
| Can the model do real work? | `quint run m.qnt --no-invariant` | Each declared `observation` seen in N of M traces; 0 leaves it open, not impossible |
| How does it get there? | `quint run m.qnt --observation delivered --no-invariant` | The first trace that reaches it; exit 1 when none did |
| Does the model take the path the code took? | `node scripts/history_check.mjs ...` | Accepted, or the first row that does not fit: [follow-the-code.md](follow-the-code.md) |
| Is there a quick counterexample? | `quint run m.qnt --step stepGuarded --invariants p1 p2 --max-samples 5000 --max-steps 20` | A trace, or "no violation in these samples" |
| Can it ever happen, in this finite model? | `quint verify m.qnt --backend tlc --step stepGuarded --invariant p1,p2 --verbosity 4` | A shortest trace, or the count of distinct states with an empty queue |
| Can it happen within k steps, with large or symbolic domains? | `quint verify m.qnt --backend apalache --max-steps k --invariant p1` | A trace, or no violation up to depth k |
| Does it hold for every size? | Inductive invariants, or `--backend veil` | `../upstream/quint/guidelines/verification/index.md` |

The usual order is typecheck, test, observations, simulation, then TLC. Simulation finds shallow
violations in milliseconds, but its silence means little: the default is 20 steps per trace,
and real interleavings have needed 26 to 57. When the model is finite, run TLC before
concluding anything in either direction. It takes seconds and returns the shortest trace.

## What changed since 0.33

- **`invariant` and `observation` are definitions** (0.34). `quint run` and `quint verify` check
  every `invariant` of the main module without a flag, and `quint run` counts the traces that
  reach every `observation`. `--invariant` and `--invariants` replace the declared ones, and
  `--no-invariant` turns them off. A run stops at the first violation, so count observations of
  an as-is model that is expected to fail with `--no-invariant`.
- **`--witnesses` is deprecated** for `quint run`. It still works and prints a warning. `quint
  verify --search-observations` searches for every observation once the invariants hold.
- **A declared property is checked by default, so a hypothesis needs care.** Keep a guess that is
  meant to be refuted as a `val` and pass it by name, or every default run goes red on it.
- **`quint test` fails when no test matches** (0.34); earlier versions reported success.
- **`--backend veil`** (0.35) adds a compiled complete checker, induction for every value of the
  constants, and Lean proofs. The first use downloads and builds Lean, so keep TLC for a
  one-off model. In the authors' benchmark TLC was faster on a check of 1.1 million states and
  Veil on the ones above 10 million.
- **0.35.1** fixes names that became the same TLA+ identifier and built-ins that Apalache lacks.
  A model that failed in TLC or Apalache for no visible reason is worth one retry on it.

## Practical notes

- **Run checkers from scratch space.** `quint verify` writes `_apalache-out/` into the current
  directory.
- **TLC needs a finite model.** Bound every domain and counter. The line to look for is
  `N distinct states found, 0 states left on queue`, shown at `--verbosity 4`.
- **Apalache's bounded check is slow on interleavings.** In a field report on application
  code it did not reach the races at 8 steps in one to two minutes and gave no answer at 14 to
  40 steps in several minutes, where TLC found each one in 12 to 16 s. Keep it for large or
  symbolic domains.
- **TLC prints the trace in TLA+ notation,** each state labelled with the action that led to
  it and its arguments. Simulation prints Quint states without action names; add `--mbt` to
  get `mbt::actionTaken` and the nondeterministic picks in every state.
- **Reproduce a simulation** with the seed it prints: `--seed=0x4e --backend=rust`.
- **`--invariants a b` and `--invariant a,b`** both select several properties. TLC joins them
  into one and reports a failure as `Invariant q_inv is violated`, without the Quint name.
  When one fails, rerun each alone to see which hold.
- **`quint test` repeats a `run` that has a nondeterministic step** up to 10,000 times
  (`--max-samples`) and runs a deterministic one once. `passed 10000 test(s)` is one scenario
  sampled, not that many scenarios. A `run` meant as one fixed path fixes its choices.
- **Simulator backend** (`typescript` or `rust`) is unrelated to the verification backend
  (`apalache`, `tlc`, `veil`) and to the language of the application.
- **Do not run cold verifier starts in parallel** on one machine; they share a server port. If
  the port is taken, pass a free `--server-endpoint` from below 32768: a higher one can be given to an
  outgoing connection of another program before the server starts.
- **Behind a proxy,** if Node reports `fetch failed` while the system client works, set
  `NODE_OPTIONS='--use-env-proxy --use-system-ca'` for the download. Keep TLS verification on.
- **Never fall back to an unpinned `npx quint`** to get past a failure.

## Primary sources

- [Quint repository](https://github.com/quint-co/quint) and its
  [changelog](https://github.com/quint-co/quint/blob/main/CHANGELOG.md),
  [CLI manual](https://quint.sh/docs/quint),
  [checking properties](https://quint.sh/docs/checking-properties),
  [model checkers](https://quint.sh/docs/model-checkers)
- [Model-based testing and trace validation](https://quint.sh/docs/model-based-testing),
  [connectors by language](https://quint.sh/docs/model-based-testing/other-languages),
  [ITF trace format](https://apalache-mc.org/docs/adr/015adr-trace.html)
- [Specify with Quint, prove with Lean](https://quint.sh/posts/quint-and-lean), November 2026:
  what each method claims, and TLC, Apalache and Veil timings
- [Rewriting Quint with Quint](https://quint.sh/posts/rewriting-quint-with-quint), December 2026:
  the Quint team checks recorded runs of its evaluator against a specification
- `quint-llm-kit` is archived in favour of the official skill that `../upstream/` carries.
- [Field report: Quint and TLC on application code](https://github.com/sequelcore/tesota/issues/539),
  October 2026: checker timings, trace lengths, and what the model missed.
