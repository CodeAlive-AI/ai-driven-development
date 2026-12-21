# Test quality: tests that can fail for the right reason

Read when writing or reviewing test code, when a test looks weak or self-confirming, when a test
contradicts the task, or when a runner, fixture, skip or snapshot is being changed.

## Contents

- [Eight questions before adding a test](#eight-questions-before-adding-a-test)
- [Where expected comes from](#where-expected-comes-from)
- [Writing the test](#writing-the-test)
- [Weak shapes that pass while the code is wrong](#weak-shapes-that-pass-while-the-code-is-wrong)
- [Show that the test can fail](#show-that-the-test-can-fail)
- [Integrity of the check itself](#integrity-of-the-check-itself)
- [When a test contradicts the task](#when-a-test-contradicts-the-task)
- [Lifecycle: add, strengthen, merge, delete](#lifecycle-add-strengthen-merge-delete)
- [TDD and metrics in their place](#tdd-and-metrics-in-their-place)

## Eight questions before adding a test

1. Which promise of the system does the test protect?
2. Which realistic defect must turn it red?
3. Where is the correct value or invariant known from?
4. Why this level?
5. Which dependencies and failure mechanisms are excluded from its environment?
6. How does it differ from the checks that already exist?
7. Will it survive a change of implementation that keeps the behaviour?
8. Will the cause of a failure be clear from the name, the setup and the assertions?

Use the questions that help judge the test. A material requirement with no credible check
deserves attention whatever the test count.

## Where expected comes from

**Acceptable sources:** an agreed requirement, a small example computed by hand, a standard or an
external format, a confirmed fixture, a domain invariant, an independent reference implementation
whose reliability was assessed. A second model paraphrasing the implementation is not independent.

**Two passes:**

- **Intent first.** From requirements, contracts, public interfaces and domain examples, write the
  main scenarios, the forbidden effects and the real ambiguities before reading the new patch or
  its author's explanation.
- **Implementation second.** Read the diff and its dependencies to add specific boundaries,
  concurrency and error paths. A reviewer who never sees the code misses internal risks.

When an expected value was obtained only by reading the current code, say so. That test
characterizes existing behaviour. It does not show the behaviour is correct.

**The old version as the oracle.** When behaviour must not change (a migration, a rewrite, a
library swap, an optimization, a refactoring across many files), the previous version is the
cheapest honest oracle. Run both on the same inputs: generated ones, a sample of production
traffic or a real corpus, not only the few examples a person would write, and not only the
inputs used while making the new version pass. Normalize what does not matter, such as key
order, whitespace, timestamps and generated ids. Keep a list of approved differences, each with
its reason. Every other difference is a defect or an unannounced change of contract.

- Without normalization the comparison fails on noise and gets switched off.
- Without the approved list an intended change gets "fixed" back.
- Both versions must see the same environment: data, clock, configuration, dependency versions.
- Equal outputs prove sameness, not correctness: a defect the old version had is kept. Fixing
  one on the way is an approved difference, with its reason.
- The old behaviour is the requirement here, so cases come from the old version and its users
  first and from the new code second.
- When the old version is costly to run (another operating system, a frozen binary), record its
  outputs once, with the build and the inputs that produced them, and compare against the
  recording.
- Compare effects, not only answers: stored state, messages and events sent, files written,
  errors and their shape. Two versions can return the same response and write different rows.
- Aim inputs at what the old stack did without being asked: parsing and coercion of
  parameters, content negotiation, routing, error bodies, what is left on disk. The new code
  rarely states this behaviour, so tests written from the new code miss it.

**"Migrated" is a second claim.** Tests cannot show that a migration happened: the untouched
repository passes all of them, and so does a wrapper around the old implementation. Say what
must be gone and what must be in use, and check it mechanically: a repeatable search or
inventory of the old API with the agreed exceptions, the resolved dependency tree and the
built artefact rather than the declaration. Compare the list of tests and the number executed
before and after, so that a green run is not the result of tests that no longer run.

## Writing the test

- **One coherent scenario per test.** That is not "exactly one assert": creating an entity may
  need the identifier, the stored state and the absence of a duplicate. Do not join independent
  scenarios so that the first failure hides the rest.
- **Name and shape.** The name states the outcome. Arrange holds the conditions that matter, act
  is the client's action, assert checks the material consequences.
- **Visible data.** Helpers cut noise and keep data and expectations in sight. A shared fixture
  with implicit defaults makes a test hard to verify. Clarity beats removing repetition.
- **Exact where exactness is the contract:** amount, status, permissions, number of effects. Use
  semantic assertions for the rest. Comparing a whole HTML string or a large JSON pins details
  nobody promised.
- **Snapshots:** a small one is fine for a stable format when its changes are reviewed with
  attention.
- **Public boundary.** Test observable behaviour. Do not test private methods or internal state.

## Weak shapes that pass while the code is wrong

| Weak shape | Strengthen by |
|---|---|
| Only the happy branches of a guard are entered | One case per branch the guard can take, including loading, error and unknown values |
| The boundary is stepped over: 0 and 5 around `> 0` | Using the first value that crosses the line |
| The fixture uses an identity value: factor 1, empty list, one currency | Varying inputs so that different operators and branches give different results |
| An optional input is never absent | Supplying the missing value and asserting the safe outcome |
| The invariant and the implementation share one mistake | Asserting the predicate directly against the specification |
| The property accepts any exception, even on valid input | Requiring the promised success on valid inputs and checking specific refusals separately |
| The generated commands include a retry but no retry actually runs | Inspecting executed transitions after guards and constructing the lost-reply case directly |
| Required fields are removed never, or all at once | Removing one required field at a time |
| "Nothing happened" is asserted before the state is reached | Waiting for the observable next state, then asserting the absence |
| A rejected promise or a thrown handler is hidden by polling or a retry | Awaiting settlement, capturing unhandled errors and asserting there are none |
| The assertion is truthiness, a length or "a call was made" | Asserting the value, the stored state or the user-visible outcome |
| A loop or `all()` runs over a collection that may be empty | Asserting first that the collection is not empty |
| Canary data does not resemble the real thing, as in redaction checks | Using data shaped like real identifiers and free text |
| The mock agrees with the code and both disagree with production | Cross-checking against a specification, a recorded real payload or the production validator |

- A line is covered and its value unchecked: strengthen the existing assertion, do not add a test.
- A line is uncovered: ask whether a test there would catch a real bug. If not, do not write a
  hollow test for it.

## Show that the test can fail

If a generated check misses a plausible defect, supply a revealing input directly. Does the
assertion accept the wrong answer, or did the generator miss that input? See
[property-based testing](property-based-testing.md).

- **Bug fix:** see the regression test fail on the old defect, for the reason of the defect. An
  import error or an unavailable database demonstrates nothing about the assertion.
- **New material rule:** try one plausible break: `>=` to `>`, remove the ownership check, skip
  the write, repeat the external effect. The test must fail for that reason.
- **Scope:** a temporary experiment or a targeted mutation of the changed code. Not a mutation
  run over the whole repository for a percentage, and not after every cosmetic edit.
- **Survivors:** ask whether the survivor reveals wrong production code or only correct behaviour
  nobody checks. It may be equivalent. Do not invent a contract to kill it, and do not assert on
  log strings to kill it. Unreachable code is deleted, not tested.
- **Afterwards:** restore the code and re-run on the real state. Leave no temporary defect, no
  disabled assertion and no skipped test behind.

## Integrity of the check itself

For a significant change, look at three kinds of diff:

| Artefact | What to check when it changes |
|---|---|
| Accepted expectations | The reason an expected value, scenario, significant snapshot or invariant changed |
| Test code and data | Whether an important case disappeared, a generator or guard excluded a class, or a result was bent to fit the current implementation |
| The checking mechanism | Discovery, filters, skips, matchers, normalization, fixtures, real dependencies, the run command, the final exit status |

Expected values can stay the same while the test stops running or stops noticing the error. A
check that silently verifies nothing has this shape:

1. Its success path can be reached without doing the work: a skip branch, an early return, a zero
   denominator, an empty scope, an assertion that no execution reaches.
2. Absence is reported as health: "0 found, pass", "24 skipped" under a green total.
3. The change that disabled it looked unrelated.
4. Nothing tests the check itself.

- **A check must be able to say it is off.** An empty scope may pass. An unexecuted scope may not.
- **Read the summary line:** how many ran, how many were skipped, and whether the result was
  produced by this run or carried over from a cache. An exit status of 0 or the absence of the
  word "failed" is not a pass.
- **New or changed runner, gate or selector:** show once that a known wrong result is reported as
  a failure.
- **A change is not judged only by checks it changed.** When the same change edits the code and a
  test, fixture, snapshot, runner, lint or gate configuration that judges it, also run the new code
  against the base version of those checks. A red result there is the signal, not a failure of
  the method: it shows which behaviour changed, and the report must say why. If the base check
  passes, the edit to the check may be unnecessary. Report edits to checks separately from edits
  to code: what was weakened, what was strengthened, and why.
- **Workarounds are reported.** A workaround that disables anything is named in the report and in
  a comment at the disabling line, saying what it disables.

## When a test contradicts the task

Neither edit the test until it is green nor treat every old assertion as truth.

1. Reproduce the discrepancy.
2. Name the requirement it conflicts with.
3. Establish what has to change: the implementation, the specification or an outdated check.
4. Change that artefact and state the reason.

An unresolvable domain ambiguity goes to the owner of the requirement, not to a vote of models. A
test that starts failing after a confirmed bug fix may be guarding the old bug: check it against
the domain basis before rolling back a correct fix.

## Lifecycle: add, strengthen, merge, delete

When working in an area, the four actions are equal and each needs a reason, not a quota.

- **Delete** a test for an obsolete contract, a full duplicate or a broken setup, once the
  protection that matters is kept elsewhere.
- **Keep long-term** only a test whose protected behaviour, source of expectation and added
  protection are clear.
- **Duplicates:** when a cheaper, more stable test catches the same significant defect, the
  duplicate needs its own justification.

## TDD and metrics in their place

- TDD is a working technique for a clear rule or a reproducible bug. It is not a certificate of
  quality: a test written first can still encode an invented expectation.
- A red run is valuable when it shows the intended failure.
- For an exploratory integration, experiment with the real system first, then pin the confirmed
  behaviour.
- Coverage points to code nothing visits. A targeted mutation checks sensitivity. Neither replaces
  a correct expected value or a met user goal.
