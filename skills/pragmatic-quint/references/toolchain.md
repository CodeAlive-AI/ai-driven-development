# Quint toolchain and evidence boundaries

Reference check: 2026-12-02. Read this before choosing or changing executable checks. Match primary documentation to the project's pinned versions; this reference does not establish that any tool ran in the target project.

## Start with the smallest toolchain

Reuse existing project commands and dependencies. For a new pilot, start with Quint typechecking and a small reproducible simulation to check that the model expresses the scenario. Add a checker only when its exploration answers the pilot's question. Assessment alone needs no installation. During authorized implementation, add only required, pinned tools; do not install the whole ecosystem or silently upgrade existing tooling.

| Component | Use |
| --- | --- |
| Quint language and CLI | Express and execute the model; select properties, tests, traces and checker mode. |
| Apalache | Symbolic bounded checking; separately supported inductive obligations. |
| TLC | Explicit exploration when the model's reachable state space is finite and tractable. |
| Official Quint skills | Optional language/modeling guidance, including source-code intake and model review. Reuse authoring help without delegating adoption decisions to it. |
| Quint Studio | Optional component discovery, model/check/reproduce workflow, transition-coverage evidence and stale-model review. The standalone skill does not require Studio. |
| Official Quint Connect | Rust model-based testing. It is not a drop-in TypeScript driver. |
| Community TypeScript connector | Optional trace generation/replay infrastructure; validate compatibility and real state/effect assertions in the pilot. |

Other editors or workflow helpers are optional. Introduce one only to remove an observed obstacle in this boundary.

## Reuse Studio and authoring guidance selectively

Studio publicly documents component selection, code-derived models, property checking, code-grounded counterexample reproduction, and change-aware maintenance. Use that workflow as a reference; do not claim to reproduce its undisclosed ranking algorithm or internal procedures. Reuse available Studio artifacts only with their source revision, assumptions and actual results; component recommendations and inferred properties still need the audit's evidence review. Do not install Studio just to reverse-engineer a model.

The current official `quint-modeling` skill has code-intake and review guides in the Quint repository. Apply their modeling techniques while retaining this task's authorization, property provenance and evidence limits. An extracted specification does not automatically become an accepted requirement. Existing LLM Kit tooling can remain useful when already compatible with the project.

## Inspect commands before running them

1. Resolve the project's pinned executable and inspect `--version`, `run --help` and `verify --help`. Read current official documentation for an unfamiliar option; the CLI manual includes prospective features.
2. Select the model module, initialization, transition relation and exact properties. Record domain/depth limits, seed/sample count, simulator/checker backend, timeout and tool versions. Check that a wrapper does not disable the intended properties.
3. Run the smallest useful check, inspect diagnostics and actual property/witness outcomes, fix modeling or harness errors, then repeat within the pilot budget. A zero exit code alone does not establish non-vacuity: some observation searches warn when the target is unreachable.
4. Retain the command, model revision, result and reproducer. Keep infrastructure errors separate from property violations.

## Optional clean-environment smoke check

Use an existing project pin when available. For an isolated pilot without pins, this example was exercised with Node 24.22, Quint 0.35.0 and Java 21 with Apalache 0.62.4. It uses a writable scratch directory and keeps tooling outside the target project. Set `PRAGMATIC_QUINT_DIR` to the skill directory first.

```bash
quint_pilot=$(mktemp -d)
export QUINT_HOME="$quint_pilot/quint-cache"
npm install --prefix "$quint_pilot" --cache "$quint_pilot/npm-cache" \
  --no-audit --no-fund --ignore-scripts --save-exact @informalsystems/quint@0.35.0
quint_cli="$quint_pilot/node_modules/.bin/quint"
smoke_model="$PRAGMATIC_QUINT_DIR/assets/checker-smoke.qnt"
"$quint_cli" --version
"$quint_cli" typecheck "$smoke_model"
"$quint_cli" test "$smoke_model" --backend typescript
"$quint_cli" run "$smoke_model" --backend typescript --seed 0x1234 --max-steps 2 --invariant staysAtZero
```

The final command intentionally exits 1 and should show `phase` changing from 0 to 1 with `Invariant violated`. A download error, parse error or different failure does not count. The test command should report one passing witness. For a finite-state pilot that needs TLC with this Quint version, prepare its pinned Apalache distribution first. From the scratch directory run the following commands in order:

```bash
cd "$quint_pilot"
"$quint_cli" verify "$smoke_model" --backend apalache --apalache-version 0.62.4 \
  --max-steps 2 --invariant phaseIsKnown
"$quint_cli" verify "$smoke_model" --backend tlc --apalache-version 0.62.4 \
  --invariant phaseIsKnown --verbosity 4
```

The Apalache command checks the two-step bound and downloads the distribution containing TLC. Expect TLC to finish with two distinct states and an empty queue. On a managed Node 24 machine where HTTPS works with the system client but Node reports `fetch failed`, confirm the approved proxy and CA are configured. Apply `NODE_OPTIONS='--use-env-proxy --use-system-ca'` to the Quint download invocation and retain TLS verification. Serialize cold verifier starts that use the same Apalache endpoint. If the port is occupied, choose a free local `--server-endpoint` for the current run. Use simulation alone when it answers the question or the verifier is unavailable, and report the weaker coverage.

The official MBT page illustrates `quint run <model.qnt> --mbt --n-traces=<n> --out-itf=<path>`. Its older Rust walkthrough is deprecated in favor of Quint Connect. Treat this as a trace-generation pattern, not a current recipe for every language or version. Inspect the installed tool's output before implementing a driver: initialization, at least one meaningful non-initial action, and nondeterministic choices must decode as intended. Nested action selection and simulator versions can affect trace metadata.

Distinguish the simulator's `typescript`/`rust` backend from verification backends such as `apalache`/`tlc` and from the application's implementation language. Decode ITF integers, sets, maps and tagged values losslessly; JavaScript `number` cannot represent every modeled integer.

## Name the evidence precisely

| Method | Permitted conclusion when completed successfully |
| --- | --- |
| Random simulation | No violation was found in the recorded samples and bounds. |
| Bounded checking | No violation exists within the checked depth and modeled domains/assumptions. |
| Completed finite-state exploration | The selected properties hold over the explored finite model, subject to the checker configuration. Larger domains and source-code conformance remain separate. |
| Checked inductive obligations | The invariant holds for the encoded transition system when initiation, preservation and any implication obligation all succeed under the stated assumptions. This is not ordinary bounded checking. |
| Implementation trace replay | The observed implementation matched the selected model observations on the executed traces. This is not a complete refinement proof. |

Verify temporal-property support for the exact backend and formula; explicit fairness assumptions and finite successful traces are different evidence. Treat timeouts, solver unknown, unsupported expressions, malformed/empty trace batches and harness failures as **inconclusive** for the intended claim. An explicit failed property is a violation. Do not narrow domains, disable assertions or fall back to an unpinned executable to turn a failure into a pass.

## Primary sources

- [Quint repository](https://github.com/quint-co/quint), [CLI](https://quint.sh/docs/quint), [properties and witnesses](https://quint.sh/docs/checking-properties), [model checkers](https://quint.sh/docs/model-checkers).
- [Model-based testing and trace validation](https://quint.sh/docs/model-based-testing), [ITF format](https://apalache-mc.org/docs/adr/015adr-trace.html).
- [Official modeling skill](https://github.com/quint-co/quint/blob/main/skills/quint-modeling/SKILL.md), [code intake](https://github.com/quint-co/quint/blob/main/skills/quint-modeling/guidelines/from-code.md), [model review](https://github.com/quint-co/quint/blob/main/skills/quint-modeling/guidelines/review.md).
- [Studio workflow and onboarding](https://quint.sh/studio/onboarding), [Studio overview](https://quint.sh/), [LLM Kit](https://github.com/quint-co/quint-llm-kit).
- [Official Rust connector](https://github.com/quint-co/quint-connect), [community TypeScript connector](https://github.com/dearlordylord/quint-connect-ts).
- [fast-check command models](https://fast-check.dev/docs/advanced/model-based-testing/), [controlled scheduling](https://fast-check.dev/docs/advanced/race-conditions/).
- [Next.js data/security boundaries](https://nextjs.org/docs/app/guides/data-security), [Git log semantics](https://git-scm.com/docs/git-log), [mutation equivalence](https://stryker-mutator.io/docs/mutation-testing-elements/equivalent-mutants/).

Recheck version-sensitive claims when implementation depends on them. Vendor case-study speedups are not an estimate of this project's return.
