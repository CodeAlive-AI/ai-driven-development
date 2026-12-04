# Recover a Quint model from code

Use this procedure to recover a selected component's current behavior and discover properties worth investigating. A recovered model is a versioned interpretation of the code, not an independent product contract or an adoption commitment. Missing requirements do not block descriptive extraction.

## Contents

1. Bound and label the extraction
2. Recover the operational semantics
3. Discover and classify properties
4. Challenge model fidelity and reachability
5. Investigate counterexamples
6. Return reusable evidence

## 1. Bound and label the extraction

Choose one behavior with an identifiable state owner and external effects. Reuse a supplied boundary; otherwise use a small component map to select one. Follow relevant calls across files and processes instead of assuming a directory is a state machine. Avoid translating an entire framework or repository.

Pin source revision and relevant working-tree changes. Read entry points, state representations, schemas/constraints, transactions, worker/queue configuration, error paths and tests. Consult docs or selected history to resolve a concrete uncertainty, not as prerequisites. Treat tests, assertions and comments as evidence whose authority and freshness must be established.

Label the recovered artifact **as-is**. Preserve an existing normative model and record differences separately; never overwrite its contract with current buggy behavior and call that synchronization. Create an **intended/to-be** variant only when the task calls for one, with its changed assumptions and transitions explicit.

Use the task's existing authorization for model files and local checks. Reuse project locations or an isolated analysis directory; do not register CI or modify production merely because extraction was requested. If execution is unavailable, return the actual model artifact as an unchecked draft with the missing check identified.

## 2. Recover the operational semantics

Build a compact correspondence table before writing actions:

| Model element | Source evidence to record |
| --- | --- |
| State/entity | Path and symbol, ownership, persistence, type/domain and initialization or migration assumptions. |
| Operation | Entry point, actor, input, guard, reads, writes, return/rejection and external effects. |
| Action boundary | Actual transaction/lock boundary, suspension point, effect acknowledgment and permitted concurrent actors. |
| Environment | Queue ordering/multiplicity, provider behavior, clock, failures and guarantees that constrain them. |
| Abstraction | What is collapsed or omitted, why it preserves the question, and which conclusions it cannot support. |

Distinguish directly observed code facts, inferred semantics and unknown environment behavior. Keep source anchors as revision + path + symbol; line numbers alone become stale. Trace guards and effects into helpers, constraints and adapters before declaring them absent. Mark missing implementations as unknown rather than inventing their guarantees.

Recover state variables and transitions from the implementation, including its missing checks. Preserve these distinctions where relevant:

- **Shared versus local state:** capture values read before an `await` in per-request/worker snapshots. Track a program counter or pending operation when a resumed continuation uses an old value; do not reread current state in the model unless the code does.
- **Atomicity:** split reads, durable writes and external effects at actual interruption points. A function call or an `async` function is not automatically atomic; neither is every source line independently interleavable. Justify the granularity from the runtime and storage semantics.
- **Messages and attempts:** use a sequence or multiset when order or duplicates matter. A set can silently eliminate duplicate deliveries. Preserve attempt IDs, logical IDs and generations when their distinction affects the property.
- **Failure outcomes:** distinguish failure before an effect, effect followed by a lost acknowledgment, retry, recovery and compensation. Retain exceptions and rejection paths that change state or leave work pending.
- **Initial states:** identify whether the model starts empty, from a constrained snapshot, or from reachable existing/migrated state. A fresh-start model can miss legacy or in-flight records.

Use the smallest finite domains that can express the target interaction; explain reductions and bounds. Preserve distinct entities that can collide, conflict or outlive one another. If an unknown guarantee changes reachability, model explicitly labeled alternatives or a conservative environment and retain the uncertainty for counterexample triage.

Write executable Quint actions and an initial/step relation. Use the toolchain reference and available authoring help for syntax and pinned-version behavior. Do not silently improve the algorithm while translating it. Keep proposed fixes in a separate variant or patch.

## 3. Discover and classify properties

Look for candidate relations in state transitions, constraints, guards, resource accounting, identity/version comparisons, terminal states, authorization boundaries, compensations and existing assertions. Ask what must be preserved across a sequence, not merely what each function returns. Add progress/reachability questions only with explicit scheduling and environment assumptions.

Keep property **role**, **authority** and **check status** separate:

| Role | Meaning and permitted use |
| --- | --- |
| `contract` | Intended behavior established by the current task, an applicable requirement/protocol, or another identified authority. It can support a product-correctness claim within the evidence scope. |
| `hypothesis` | A plausible expectation discovered during reading/modeling. Try to refute it; a violation may reveal a false expectation rather than a product bug. |
| `descriptive` | A relation claimed about current implementation behavior, including enforced constraints. Checking it helps characterize or challenge the recovered model; it does not establish that the behavior is desirable. |

For each property record its ID, precise statement, role, source/provenance, scope/assumptions, and a scenario that could falsify it. Separately record `not-run`, `violation`, `no-counterexample` within named bounds, or `inconclusive`, plus witnesses/reproducers. A passing check does not promote a hypothesis to an authorized contract.

When requirements are absent, continue with descriptive facts and a few explicit hypotheses. Test candidate invariants rather than declaring all extracted assertions true. Discard or refine a refuted hypothesis with a recorded reason; preserve conflicting requirements or ambiguous intent as an unresolved question. Use existing authority when available; do not require a new approval for every modeling choice.

### Small translation example

For fresh reservation IDs, suppose the code adds an ID when `active.size <= capacity`. Preserve that `<=` guard in the as-is model. The candidate property `size(active) <= capacity` may be a contract or a hypothesis, depending on its source. With capacity 1, reserving two distinct IDs exposes the disagreement. Replacing the guard with `<` during extraction would hide it. A corrected guard belongs in an explicitly labeled proposed variant.

Record whether this issue was noticed by reading code, writing the specification, running the checker, or replaying against the implementation. An obvious source-level defect is not automatically evidence of additional detection by Quint.

## 4. Challenge model fidelity and reachability

Use the smallest checks that resolve the extraction's uncertainties:

1. Typecheck the actual artifact with the available pinned tool. Record unavailable tooling as a limitation, not a successful check.
2. Show nonempty initialization and a meaningful successful operation. Exercise a relevant rejection/recovery path; a model that disables work can satisfy safety vacuously.
3. Walk one normal and one adverse scenario through both source and model, tracking snapshots, action guards and effects. State whether correspondence was inspected manually or executed against real code.
4. Check that the encoded property and transition relation were actually selected. Inspect outputs, bounds, witnesses and non-initial actions rather than trusting exit status alone.
5. Challenge a material abstraction or mapping with a small negative control when execution is authorized. A model of the current bug should preserve its feasible schedule; a proposed correction should remove it for the stated reason.

Keep **fidelity evidence** separate from **property results**. A plausible model can be wrong; a faithful model can violate a desired property. One matching trace establishes neither complete extraction nor refinement. Use the evaluation reference for a bounded experimental comparison and the conformance reference for executable adapters; do not manufacture real-code observations from model state.

## 5. Investigate counterexamples

Minimize a useful trace and map each action to a concrete caller, input, stored value, interleaving or external outcome. Check omitted constraints and actual concurrency before classifying it:

| Classification | Required next action |
| --- | --- |
| Model/abstraction error | Correct the descriptive extraction, retain the reason, and rerun affected checks. Do not present it as an implementation bug. |
| Environment uncertainty | Identify the missing guarantee or test alternative assumptions; keep the finding conditional. |
| Ambiguous intent / refuted hypothesis | Show the behavior and conflicting expectation; resolve only the business decision needed for classification. |
| Feasible implementation issue | Build the smallest real-code regression reproducer with the authoritative property and controlled schedule where necessary. |
| Harness/observation gap | Repair or identify the missing connection; report execution evidence as incomplete. |

Call a defect **reproduced** only when the real-code check actually observes its violation. A statically apparent issue can be reported as such without claiming a run; a model-only violation remains model evidence until its feasibility and intended contract are established. Retain the failing trace and, when a fix is authorized, show the reproducer failing before and passing after the fix without weakening the property.

## 6. Return reusable evidence

Return the actual model path, source correspondence, abstraction/initial-state limits, property ledger, performed checks, classified findings and remaining gaps. Use the optional model-recovery template when the caller has no suitable record. Reuse these artifacts in the benefit audit; do not re-extract the same boundary or require a second report.

Report whether extraction produced understanding, a resolved design question, a reproduced defect, or only hypotheses. Keep the decision to maintain a model separate: one-off discovery may justify retaining an ordinary regression test without a permanent formal setup.

## Public workflow references

- [Official from-code modeling guidance](https://github.com/quint-co/quint/blob/main/skills/quint-modeling/guidelines/from-code.md) and [model review guidance](https://github.com/quint-co/quint/blob/main/skills/quint-modeling/guidelines/review.md).
- [Quint Studio onboarding](https://quint.sh/studio/onboarding): public component-to-model workflow. These sources do not establish Studio's private ranking algorithm or automatically establish fidelity of a recovered model.
