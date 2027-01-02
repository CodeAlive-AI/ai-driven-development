## SYSE.31 - Keep Software Feedback and Continuous Integration Fast and Trustworthy

> **Status:** Stable

> **Normativity:** Guidance within the stated software-engineering use; examples are illustrative.

### SYSE.31:1 - Problem frame

Use this pattern when developers wait too long to learn whether a change works, rerun failures until they disappear, or receive green checks that do not answer the current engineering question. Start with one change and the decision its feedback must support. Identify what each check can establish, on which source or artifact, under which conditions, and who can act on failure.

The first result is a usable feedback arrangement: maintained checks, interpretable outcomes and a bounded response to a failed or missing result. The application team supplies the expected behavior; a software platform can make the feedback available without inventing that behavior or owning the release decision.

If adequate build and tests already exist and only integration of a small change is missing, go directly to the DORA continuous-integration Method in section 4.5. If the build inputs themselves cannot be recovered, use SYSE.30; if the conditions cannot be reconstructed, use SYSE.33.

### SYSE.31:2 - Problem

A slow result arrives after the developer has changed context or several changes have accumulated. An unreliable result makes repetition cheaper than understanding. A fast but irrelevant result is equally dangerous: the suite can pass on one branch, one fixture or one old artifact while the integrated application fails.

The aim is to distinguish a usable change from a product regression, a broken test or environment, or a case that still lacks evidence, early enough to act on the result.

### SYSE.31:3 - Forces

| Force | Practical tension |
| --- | --- |
| Speed and reach | Small checks give early feedback; some behavior needs a running application, real integration or human exploration. |
| Stable tests and real variation | Controlled fixtures aid diagnosis; removing genuine concurrency or environment variation can remove the defect being sought. |
| Local ownership and cooperation | Developers need to repair feedback quickly while testers and domain specialists contribute different acceptance knowledge. |
| Availability and maintenance | Keeping every test forever increases burden; dropping a test can remove the only evidence for an important claim. |

### SYSE.31:4 - Solution

#### SYSE.31:4.1 - Connect a check to the decision

Identify who needs the answer. Follow the proposed change to a step in the user’s task. Vary what reaches the user there and trace what the user can still do. Use the task description and records of use. Ask practitioners about steps or effects those sources leave open. Follow the change beyond the caller to anyone who relies on the result or could be affected by it. State the improvement sought, if any. What must each user or affected party still be able to do, and what must remain protected for them? Vary the timing, load or other circumstances that can put that outcome at risk. Describe what you would observe if the changed system supported the intended use in each case. Check separately what the parties have agreed to accept. When the changed version is available, compare its behaviour with that prediction. If all agreed checks can pass while a promised option disappears, compare the promised options with those that satisfy all the restrictions together. For an improvement that depends on what users actually do, look for comparable attempts. Consider a trial where further evidence about that behaviour could change the decision. A test that repeats the implementation's mistaken assumption is not an independent answer to the user question.

Bind each result to the source or artifact actually exercised, relevant configuration, test input and conditions. Distinguish a test description from a completed run. A missing run, lost observation or wrong artifact cannot be reported as a pass.

To choose a check before you know what will fail, ask what someone must still be able to do after the change. Which changes can take effect together? For each use apply all their restrictions together. If the user needs one working option, look for a choice they can make in time on the information available to them. A different option for each pair of restrictions might leave none for the whole set. If the user may choose later, check that the same preparation leaves each promised option available until then (SYSE.53 §4.5). An alternative may keep the service operating while leaving a promise unfulfilled.

Begin with the checks that distinguish the failures that matter for this decision. When the team still has to settle what behavior to support, establish who has the authority to decide it and seek their decision. Earlier tests can show what previous versions did.

#### SYSE.31:4.2 - Put feedback where it can change the next action

Use fast focused tests for failures they can detect. Retain integration, acceptance, performance and exploratory work where their distinct results affect reliance. Choose the execution arrangement from those dependencies, not from a fixed proportion of test types.

Run relevant checks close enough to a change that the result remains actionable. Recover the actual waiting, execution and diagnosis time before choosing an improvement: a faster test does not repair a long queue or an unintelligible failure report. Parallel execution is useful only when isolation and capacity preserve the test's meaning.

A slower test can remain necessary. Make its unresolved result visible to the decision that needs it instead of presenting early fast checks as full acceptance.

#### SYSE.31:4.3 - Make a failure reproducible and interpretable

Retain the tested revision/artifact, inputs, relevant environment and failure observation. Compare a suspected regression with the previous qualified behavior under matching conditions when that comparison can distinguish the cause.

Investigate variable outcomes. Shared mutable fixtures, uncontrolled clocks, order dependence and unavailable services can corrupt feedback. A nondeterministic product race is still a product defect; calling a test “flaky” does not settle which object failed.

Control a suspected source of interference and repeat a discriminating case. Change only what the comparison can account for. Before treating the change as a test repair, check that the test can still expose the product failure. Preserve interactions that belong to the test (SYSE.33 §4.4). A rerun may help diagnosis, but a later pass does not erase an earlier failure under supported conditions.

#### SYSE.31:4.4 - Decide who repairs which failure

| Observed problem | Immediate response |
| --- | --- |
| The tested product violates the agreed behavior. | Return the failing case to the application team and withhold the reliance that required it. |
| The test asserts an obsolete or incorrect expectation. | Resolve the expectation with its owner, repair the test and re-exercise the behavior. |
| The environment or provider failed before the behavior could be observed. | Restore the environment or service and obtain the missing observation of the product. |
| The result cannot be attributed to the candidate or conditions. | Recover attribution or rerun the right case; do not transfer the old pass. |

Route the failure to whoever can establish or repair the missing result under the required authority. Platform operators can repair provision; they do not acquire authority to change application behavior, withdraw a source change or approve release merely because they operate the test service.

If a test must be quarantined, identify the claim whose evidence was lost, its current consequence and a usable temporary replacement or stop. Name the repair responsibility and the condition for restoring the check. Quarantine is not an unlimited exemption or a way to improve the displayed pass rate.


#### SYSE.31:4.5 - Construct a stream of small integrations into the current mainline

Continuous integration is a way of keeping separately developing changes usable together. A server that builds isolated branches supplies feedback but does not create that combined result. The [DORA CI Method](https://dora.dev/capabilities/continuous-integration/) is a directly usable starting treatment; the construction here explains its joins with the artifact, environment and recovery Methods in this framework.

Trace one supported operation through the components it uses. Try updating one end of each exchange first. Include components that must change together. Also try the updates in combination. Trace which options remain available to the caller and whether they still work in time. Include components whose changes together could defeat the operation, violate a condition of use or take away a promised option, even if each change passes alone (§4.1). Name the shared mainline and the components whose combination must work. One repository can contain independently deployable components, and several repositories can still contain a tightly coupled application. Choose checks for the behavior, interfaces and conditions those components must preserve together. A repository boundary is not evidence that two changes can be released independently.

Find the earliest operation a partial change would break. Try supplying its new prerequisite alongside the old one before changing the operation, or move the interdependent changes together. Use these trials to split a large change into increments that leave the mainline usable under its existing supported behavior. A preparatory increment may add an unused adapter; a later increment may switch one caller to it; removal waits until no supported caller needs the old route. Check what each increment lets users do and whether it preserves the agreed behavior. Before relying on a change to that agreement, establish who can approve it and obtain the necessary consent. A feature flag can separate installation from activation only if the disabled state really preserves the required behavior and the enabled path can be qualified. A dormant flag does not make an incompatible schema change harmless.

For one increment, take a current mainline base, construct the intended combined change, and run the relevant fast feedback against that combination. Resolve any incompatibilities in that combination before integration. When another change advances the mainline, update the candidate combination and re-establish the affected feedback. A merge queue is one possible implementation: it serializes or rebuilds candidate combinations against the current mainline state they are intended to join.

After integration, establish the build and feedback results for the resulting shared revision through the authoritative path. Reuse qualified evidence for that same combination and run the missing checks. Associate its produced artifact with that combined revision and its own results. An earlier artifact from the branch can be reused only when it is the same qualified subject under the needed conditions. Those who rely on the mainline must be able to find its current result and unresolved checks without reconstructing several private branch histories.

When the integration breaks, protect other development from treating the broken state as a usable base. Make restoration the immediate shared task. If a narrow repair can promptly restore the intended combination, integrate and check it. Otherwise whoever is authorized to withdraw the offending change can do so and verify the resulting mainline. Withdrawing source changes does not undo an already executed external effect or data migration; those returns have their own state boundary. Keep the failed observation and unresolved business conflict so that a later attempt does not repeat it.

Choose integration frequency and feedback latency together. If a team accumulates several days of interacting changes because every run takes hours, asking for more merges alone creates a queue of unresolved combinations. First find the constraining feedback and improve its execution, split a genuinely independent check, or redesign the change so that each smaller increment remains useful. Slow necessary evidence can run separately while its affected release claim stays open. The sought gain is a short interval to a trustworthy combined result, not a mandated merge count.

When separate changes implement incompatible terms correctly, take the conflict back to those who set the terms before combining the changes.

#### SYSE.31:4.6 - Keep the complete feedback path usable as changes accumulate

Arrange checks by what they need, what they must establish and which decisions rely on them. Include any checks the parties agreed to perform. A source-level invariant may run before packaging. A binary compatibility check consumes the produced package. An interaction with a real database needs a qualified running environment. A user-interface task can need browser behavior and human interpretation that a backend check cannot supply. Among independent checks consider when each can reveal a consequential fault and how soon someone can use the diagnosis. At equal benefit prefer the cheaper check. An early pass leaves later questions open.

Use a small representative change to build this path before multiplying its variants. Give each stage a way to identify the candidate, obtain its actual inputs and return an actionable failure. When the first stage passes and a later stage is waiting, the current result is partly qualified. Do not let a single green label erase the pending contribution. Nor should every slow stage unnecessarily block unrelated editing or an independently qualified artifact.

Derive test selection from affected behavior and dependency reach. If a shared schema generator changes, all consumers of its changed output may be affected even if their hand-written files are untouched. If a test-selection mechanism cannot recover that reach, include a wider check or leave the conclusion narrower. Inspect escaped regressions for missing reach as well as missing assertions. Reducing test time by assuming unproven independence simply moves detection to a later, more expensive use.

Measure the interval to an actionable result across all the checks the change needs. Include time waiting for shared resources and for diagnosis. Speeding up an early check can delay another if the two compete for the same worker.


#### SYSE.31:4.7 - Verify that the arrangement improves useful feedback

Use evidence from a known passing case, a meaningful failing change and a failure of the feedback mechanism. Trace the identity of the tested subject and the feedback each responsible participant or system receives. If a product failure and a broken check can give the same report, find what else lets the recipient tell them apart in time. Exercise cases still needed to establish actual behaviour or required by the test programme. Inspect late-discovered defects: did the arrangement omit a needed question, use the wrong conditions, or fail to deliver its result in time?

Return the checks, the questions and conditions they cover, any missing evidence and how each failure will be handled, including who can act and which use must wait. Compare when the old and proposed checks expose and help repair comparable faults, including faults first seen in use. Follow changes that received no answer in time too. If the mix of changes or repair resources also changed, separate their effects or limit the claim about the new checks.

### SYSE.31:5 - Archetypal Grounding

This example illustrates how to distinguish interference between tests from a defect in the application. At ParcelWorks two address-service tests share the same fixture row. One test removes it during cleanup while another still reads it. The second test sometimes fails on unchanged application bytes; rerunning the suite merely changes the timing.

The developer first preserves the failing order and row identity. The fixture is then made independent for each attempt, with cleanup limited to that attempt's data. Repeating the conflicting order no longer destroys another test's input. A deliberately broken address transformation still fails its assertion. The repaired feedback therefore removed fixture interference without deleting the behavior check. This repair fits tests that need independent data. If users share a row in ordinary use and the question concerns concurrent updates to it, preserve that sharing within the test.

The next example illustrates how to choose a test of the combined change. The service must still offer customers at least one parcel weight. It accepts any whole number of kilograms between two inclusive positive integer limits. Both changes concern the same service and period. If the minimum is at most the maximum, a parcel at the minimum qualifies. The team can therefore test minimum <= maximum. Mainline M0 accepts 1 through 10 kg. Change A raises the minimum to 8 kg. Change B, developed from M0, lowers the maximum to 5 kg.

| Tested state | Range | Feedback and consequence |
| --- | --- | --- |
| M0 | 1..10 | The invariant passes. |
| A on M0 | 8..10 | A's branch passes. |
| B on M0 | 1..5 | B's branch passes. |
| B combined with already integrated A | 8..5 | The invariant fails despite no textual merge conflict. |
| Withdraw B while retaining A | 8..10 | The rebuilt integrated result passes the invariant again. |

Testing B against the current mainline would stop B before integration. If the team used stale branch results, the post-integration check finds the empty range and blocks qualification of the combined result. In this example the application team has authority to withdraw B and verifies the restored range. The restored revision again admits weights from 8 through 10 kg. Before trying a new combination, compare that range with the weights the service terms entitle customers to send. Take any gap or conflict in those terms to the parties entitled to settle it.

Change the offer. Suppose the service carries only standard packs of 2, 5 and 10 kg. Limits of 6 and 9 kg pass the comparison, but none of those packs fits. Check the list against both limits. If customers were promised the 5 kg pack, the restored range of 8 through 10 kg would also fail that promise. In that case test the 5 kg pack explicitly and recover a range that includes it. Derive the check from the choices the service is meant to preserve.

A disabled new address form with a lossless adapter can be integrated once the team has established that the old behaviour and storage contract still hold. What would support activation? Try splitting and rejoining the address at the limits, exercise the writer and trigger on the supported database, then display the address and save an edit in the browser. Both earlier checks can pass while the form hides a non-empty line. Inspect the display in a case that would expose the omission.

Compare what the test exercised with the behavior in question. That comparison directs the team to repair a fixture, reconsider the combined change or obtain a missing observation. Carry each result forward with the revision or package it concerns.

### SYSE.31:6 - Bias-Annotation

Teams can optimize the measured feedback time by excluding slow but necessary questions, or optimize pass rate by suppressing real failures. Developers may also assume that a familiar fixture represents all supported use. Inspect escaped defects and missing observations, including the perspective of application users and testers.

### SYSE.31:7 - Conformance Checklist

- Each relied-on check has a concrete question, subject and applicable conditions.
- The arrangement retains distinct slow or human evidence where the decision needs it.
- Product, test, environment and missing-observation failures receive different responses.
- Quarantine exposes the lost assurance and a replacement or stop.
- Integration feedback covers the current combined mainline and checks what users can still do after the changes take effect together.
- Repair work has an assigned maintainer; source withdrawal and release require the applicable authorization.

### SYSE.31:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Rerun until green. | Keep the failure and its conditions. For varying outcomes, compare inputs, order, timing and shared state. Where a difference could explain the failure, try varying it under otherwise comparable conditions (§4.3). Explain what the evidence establishes and what remains open. |
| Delete the slowest test to meet a time target. | Find what the test establishes and who depends on it. Keep any agreed check unless the agreement changes. Where evidence is missing, leave the affected conclusion open (§4.6). |
| Two green branches imply a green mainline. | Check the current combination. Reuse qualified results for that combination and run the missing checks. If integration fails, restore a usable mainline and verify it (§4.5). |
| Infrastructure failure is reported as product success because no assertion failed. | Mark the product observation missing and repair the feedback mechanism. |

### SYSE.31:9 - Consequences

Useful feedback can shorten the interval between a change and an informed response. It requires continuing test and environment maintenance and can expose missing acceptance knowledge. A clearer failure report or a smaller integrated change can shorten the wait for a useful answer.

### SYSE.31:10 - Rationale

Feedback is useful only when it helps answer the current question and arrives where someone can act on it. Subject attribution, credible failure meaning and repair ownership protect that connection. Mainline integration supplies an additional result that branch-local build and tests cannot establish.

### SYSE.31:11 - SoTA-Echoing

For prompt feedback and a usable combined mainline, **adopt and adapt** [DORA Test automation](https://dora.dev/capabilities/test-automation/) and [Continuous integration](https://dora.dev/capabilities/continuous-integration/). Those methods combine small integrations, maintained tests and rapid restoration. The [Continuous Delivery deployment pipeline](https://continuousdelivery.com/implementing/patterns/) arranges successive evidence across an integrated delivery path.

Sections 4.5–4.7 construct those joins for the shared base, artifact and environment. Compatible preparatory increments compete with a longer branch; fast scoped tests compete with broader slower checks. Select from interaction risk, feedback delay and recoverability, retaining a pending release question where necessary. Include the wait for the combined result when comparing feedback time.

Reopen test selection or integration structure when architecture, generated dependencies or supported behavior changes, regressions escape, or restoration no longer fits the working cadence.

### SYSE.31:12 - Relations

SYSE.30 supplies recoverable build inputs and SYSE.33 supplies development and test conditions. For small-change integration, see the DORA method in §4.5. SYSE.32 uses artifact-specific evidence, SYSE.41 explains deployment, and SYSE.36 distinguishes observations of platform tasks from application tasks. SYSE.4 addresses reliance on evidence and SYSE.14 release decisions.

### SYSE.31:End
