## SYSE.19 - Revalidate Engineering Decisions When a Relied-on Source Changes

> **Status:** Stable

### SYSE.19:0 - Use This When

An engineer asks whether a decision still holds. A supplier corrected a limit, a trial challenged an assumption, or the work in service has changed. Which uses can continue, and on what grounds? The immediate result is a decision about the affected uses, including where a missing fact blocks the answer.

What did the decision rely on? If you have only an unexpected result, compare it with the predicted behaviour for that use and trace the difference back to the assumptions it challenges (§4.1). Find the uses of each disputed premise (§4.1.3). Substitute what you know now in each affected argument. If the decision can stand, identify what still supports it. If it cannot, see whether other evidence, a change or a restriction could let the work continue. If only the address or presentation changed, check that the meaning is intact, that everyone covered still has access and that any duties triggered by republication are met. Updating the reference may suffice (§5.4). Use SYSE.7 to reconcile the descriptions needed for one decision.

Use [SYSE.13](38-syse-13---establish-configuration-identity-variants-and-effe.md) to establish what is installed and [SYSE.14](39-syse-14---make-a-release-decision-for-named-engineering-work.md) to decide release. For an FPF pattern edition use E.15.

#### SYSE.19:0.1 - Terms and Distinctions

| Name in this pattern | What it denotes |
| --- | --- |
| engineering source | A claim-bearing episteme that an Agent uses while performing engineering Work. Record its publication, carrier, or access relation only when that relation changes the use. |
| source edition | An episteme related to an earlier episteme by the `C.2.1` edition-continuity predicate. A revision label or date is evidence to inspect, not the edition relation itself. |
| replacement source | A later episteme proposed for the predecessor's use when edition continuity is absent or unresolved. Its applicability is decided for that use. |
| publication or carrier change | A change to availability or presentation—for example, another URL, file, layout, form, or publication occurrence. Compare claim content before treating it as a semantic change. |
| material claim change | A change in meaning, applicability or evidential support that can change an engineering conclusion, its justification or the action taken. |
| direct reliance | A named engineering decision or Work result whose justification or content depends on a source claim as a premise under stated conditions. A citation or link is discovery evidence until the receiving content confirms that dependence. |
| affected reach | Decisions or Work results where a change transmitted through direct reliance can affect the conclusion, its grounds or the action. |
| revalidation Work | Work that rechecks an affected claim or decision under the current configuration, conditions, Method, evidence needs, and authority. |
| decision disposition | For the decision and use in question, select one of `preserve`, `narrow`, `reopen`, `supersede`, `withdraw reliance` or `blocked`. |

Who performed the check? What did they use and what evidence did they return? A system can perform the check. Establish separately who may act on its result.

### SYSE.19:1 - Problem Frame

A correction can invalidate the grounds for operating an unchanged system. A new edition can also leave those grounds intact. What could the deciding party establish then? What can the party responsible for the next operation rely on now?

### SYSE.19:2 - Problem

Rerunning everything delays work that could continue. Following only recorded references can miss the deciding assumption. Even when we reach the same conclusion again, the next correction may matter in a different place.

### SYSE.19:3 - Forces

- A model can depend on an uncited value. A procedure can require notice even if no value changes.
- The best evidence for this installation can come from an earlier edition. A correction may also invalidate an inference about earlier work.
- Repetition costs time and access to a specimen may end. A verdict sufficient today may leave tomorrow's question open.

### SYSE.19:4 - Solution

**What must still hold for the next operation?** Find how the disputed premise entered that judgement. Try to keep the result on the evidence that survives before ordering more work.

#### SYSE.19:4.1 - Perform the Move

From a decision, recover its grounds (§4.1.1). From an observation in service, compare what happened with the prediction for that use. Trace the difference back through the configuration, operation and measurement. Check which premise, if any, it challenges. From a change of source, compare claims, scope, assumptions, methods and evidence. Use C.2.1 to identify editions. If continuity is uncertain, examine the proposed replacement on its merits and state what you cannot establish. For each changed premise [find the decisions that used it](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19413---find-the-engineering-consequences-and-the-boundary-of-propagation).

**What does publication itself call for?** Check the terms in force. Who must notify whom, on what event and by when? Compare those entitled to receive the material with those who actually received it and can use it. Start from the agreements covering the parties in question: a mailing list can omit a whole site. Resolve missing access or report the gap. Finish any action due even if the technical comparison continues ([§5.4](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse1954---change-a-condition-without-discarding-the-valid-remainder)). If only the address or presentation changed and access and meaning are intact, a reference correction may finish the work.

##### SYSE.19:4.1.1 - Recover the reasoning that made the decision usable

Try to complete the argument: *Under these conditions this observation or bound supports this claim, which permits this engineering choice.* Which system had to do what? Recover the calculation, mechanism or agreement that connects them ([§5.1](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse1951---recover-the-claim-and-the-affected-use)). Check the configuration, units of measure, operating range, place and period. What would carry the result from the specimen tested to each unit for which you claim it? Which grounds were actually used, which available but unused and which obtained later?

Where did the limit come from? A predicted load guides a calculation. The parties can prescribe a test, agree what follows from the result or leave a choice. Recover the observed behaviour and what the parties did on receiving the result separately. Neither follows from approval alone.

If you cannot recover the original reason, can you establish the claim afresh for this use? That can support a decision now without explaining the earlier one. Where you need a specialist calculation, calibration or test, establish that you can obtain a qualified method for this use. A gap limits reliance. It does not establish a physical failure.

##### SYSE.19:4.1.2 - Substitute the changed premise before ordering new work

Substitute the new information in the argument, retaining the other premises only where still justified. What can you now conclude? A correction can change a margin, narrow a range or undermine the evidence without reversing the conclusion. Recalculate where possible. Look for independent support and check whether it shares the disputed basis.

**Did the use change?** Return to [the acceptance tests](23-syse-2---develop-linked-use-and-system-concepts.md#syse243---develop-the-use-claim-and-candidate-system-concept-together) at the scale where the work changed.
Which conditions or expected behaviour would you specify differently now? A change in demand can reopen [what the operation can deliver](02-syse-reference-1---choose-a-useful-result-and-combine-its-ne.md#sysereference12---one-capability-two-decisions) without changing what the equipment can do under the old load. Apply [SYSE.2 §4.6](23-syse-2---develop-linked-use-and-system-concepts.md#syse246---return-the-linked-concept-to-its-receiving-decision-and-reopen-from-failed-support) to find which earlier observations still answer the question. If the work cannot proceed even with the expected contribution, compare changes to the surrounding work and to the system ([SYSE.2 §4.4](23-syse-2---develop-linked-use-and-system-concepts.md#syse244---compare-changes-on-either-side-of-the-boundary)). If the work succeeds despite failing a test, determine what else that test protects. Which observation in service would resolve the remaining doubt?

**Did the rule change?** Recover how the parties set the limit for this service. Who could choose it under the existing terms? Who could authorize an exception or amend the terms? Establish which decision took effect for which units and dates. If every possible limit gives the same result, that comparison can stand before the choice is known.

**Did the means of obtaining evidence change?** A revised procedure may be mandatory or merely available. A correction to the [system that builds or tests the product](33-syse-3---plan-the-next-system-realization-action.md#syse34---solution) may leave the product’s acceptance tests unchanged. Check both the validity of earlier observations and the ability to make the next one. For a replacement instrument, [which departures could it miss](../../../sections/05-part-a---kernel-architecture-cluster/38-a-4---compare-a-system-s-intended-design-with-its-operating.md#a442---which-departures-from-the-design-could-a-replacement-instrument-miss)? Could its readings change the operation itself?

**What can we recover from a verdict?** Work backwards through the rule actually used. Which observations could have produced that verdict, allowing for every ground for acceptance or refusal? If none fit, check the rule and record first. For a different installation, establish how the relevant property carries over. Apply the new comparison to all remaining possibilities. If they agree, the verdict suffices. Otherwise find what the archived observations can still distinguish. With each reply, including no reply in time, which possibilities remain? To guarantee a factual verdict, each outcome of the inquiry must settle it on the information available then. For a choice, check instead whether one authorized action would serve all cases still possible after that outcome and leave a way to finish ([§5.4](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse1954---change-a-condition-without-discarding-the-valid-remainder)).

**Before access ends**, try each comparison the next engineer may have to make. If any permitted upper limit can be applied to either reading and equality passes, two possible readings need distinguishing if and only if an allowed limit is at least the lower reading and below the higher. Each such limit accepts only the lower. Limits outside that interval treat both alike. Keep the distinctions for all such comparisons, with the evidence needed to justify them. Reconsider what to retain if the later question itself is open.

A new edition may apply only to future products. An erratum can also undermine an earlier finding. Keep the original decision and its grounds as history while reconsidering the finding.

##### SYSE.19:4.1.3 - Find the engineering consequences and the boundary of propagation

Use [A.10.1 §§4.3–4.4](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/08-a-10-1---revalidate-affected-uses-when-a-relied-on-source-ch.md#a10143---bound-the-search-frame-and-make-coverage-reproducible) to search from the source and back from the work. Look for the old value, equivalent formula or operating condition in models, test programmes, assurance arguments and releases. Which inputs determined what was measured or selected? Revisit the earlier exclusions. Check actual reliance in the receiving work, including candidates a first search missed. Separate mere mentions and unresolved uses. Give the reason for excluding a group of irrelevant references once. Rule out an effect only for the decisions covered and checked. Identify inaccessible or unexamined ones.

**Where can the review stop?** Substitute the changed premises together (§4.1.2). Allow for common causes. Several reports can rest on the same experiment. Several corrections can use up the same margin. To affirm a conclusion that requires all the conditions, establish each one. One known violation can already rule it out.

At each use ask exactly what the next operation takes from the result. If it uses only a bound that still holds, the same argument still works there. Stop on that path. Continue wherever the change can affect a conclusion, its grounds, an obligation or an action. Check independent paths separately.

**What must we keep up to date?** Where you repeated the work, find the inputs you now rely on, including what selected the method, specimen and configuration. Where you reused a result, keep the dependencies that justify it. Even an unchanged answer may have a new basis. Try withdrawing each premise now in use. Would you find the affected installations in time ([§5.3](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse1953---follow-the-returns-through-the-engineering-decision))?

Try dropping an update. For each use still in prospect, including any still owed, what could change unnoticed before you could act? Include work already under way and [choices that could reopen](../../../sections/09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39435---tracking-structural-coordinates-in-reasoning). If no relevant decision can depend on the input again, stop updating it for those decisions. If it could matter again, you can wait only if you will detect the need and can obtain and apply the right evidence in time. Check that the trigger itself remains observable without the update. Keep any independent duties to notify or retain records.

**Which choices survive?** Test the combinations the decision permitted, not just the units. For each shared resource compare the simultaneous calls with capacity then, or the total over the applicable period with the quota, including other work. If possible, find the greatest demand the permitted choices and timing can impose on each resource. Can it exceed the limit? If only an estimate of the maximum exceeds it, check what can actually coincide (§4.1.4). Find the groups and schedules that meet all the limits together and identify the ones still in doubt. Evidence for one group can survive while the grounds for offering a free choice disappear ([§5.4](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse1954---change-a-condition-without-discarding-the-valid-remainder)).

##### SYSE.19:4.1.4 - Construct the missing revalidation from its required result

Start with the conclusion now needed and work backward to the missing support. Then follow a proposed way
forward: what input the engineer obtains, what operation transforms it, which result comes back, and why that
result would repair the specific inference. Keep a qualified available operation intact. Construct or obtain
only the operation or connection that is missing.

When a decision turns on a limit for the whole system, use the model that relates the contributions of the parts. Which contributions can you still bound? If the model adds upper bounds, subtract the bounds you can retain from the limit. The other bounds together must fit the remainder for this argument to work. Keep a strict inequality for a strict limit. If the revised bounds fail that test, find which contributions can occur together and use the model to calculate their combined effect. For signed contributions, retain their signs and any dependence between them. A sum of separate magnitudes need not be attainable. One attainable combination that violates the limit on the whole (including equality at a strict ceiling) defeats the guarantee for that use. To report that a particular unit exceeded the limit, establish what happened on that unit. When the correction affects several contributions, reconsider them together.

| What prevents the receiving conclusion | Candidate way to obtain the needed contribution |
| --- | --- |
| A parameter changed but the model and its use remain applicable | Recompute the affected output or sensitivity bound with the new parameter; compare it with the same required result. |
| Existing observations are valid but the old interpretation changed | Reanalyse the original observations under the current interpretation, if they contain the required quantities and conditions. A missing measurement cannot be supplied by reinterpretation. |
| Support is absent for a particular unit or operating range | Which differences could defeat a result from another unit or condition? Use a qualified transfer or bound where it settles the question. If needed or required, obtain a suitable calibration, experiment or trial on those units and conditions. Establish how its observations support the intended range and duration. |
| The relied-on Method or model is unsuitable | Use `SYSE.15` for a changed Method choice or `SYSE.7` for a changed decision-usable description. Obtain any missing professional Method-development result before relying on it, then qualify its evidence through `SYSE.10`. Repeating the old operation does not fix its failed premise. |
| Applicability, obligation or permission is unsettled | Obtain the relevant source or decision from its responsible holder. A successful engineering test supplies neither that interpretation nor that authority. |

Derive the discriminating observation from the failed inference. Use [SYSE.2 §4](23-syse-2---develop-linked-use-and-system-concepts.md#syse24---solution) for the test and [SYSE.10 §4.1.1](31-syse-10---assess-research-model-and-trial-results-for-an-eng.md#syse10411---explain-what-makes-the-results-sufficient) for what you can infer from it. Hold other influences constant where attribution requires it. Which result supports the claim, contradicts it or leaves it open? What warrants extending the observation to intervening conditions or other units? Obtain a suitable model or uncertainty bound, change the test or limit the claim to the observed cases. For the return from the required bound to the allowable reading see [§5.2](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse1952---construct-and-choose-the-revalidation).

##### SYSE.19:4.1.5 - Choose and perform an available continuation

Can the recipient still accomplish the work within the supported range? Who or what can enforce that limit? Who can accept any reduction in service? A narrower use can be worthwhile while a broader promise remains outstanding.

Keep prescribed checks. For discretionary work compare what each possible answer would change before the decision with the cost and delay of obtaining it ([C.11.DUA](../../../sections/09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua4---solution)). Include the alternatives of changing the solution ([SYSE.6](27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse64---solution)) or restricting use. From the accepted problem [establish which results the decision still needs](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/57-e-18-1---p2w-problem-to-work-carry-through.md#e1814---solution). Check [whether the work can be done together in time](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15542---readiness-criterion-and-full-kit-inputs), including preparation, shared equipment and specialists, interpretation, delivery and displaced work. If no supported use meets the need, defer or stop under the applicable authority.

For each selected check, decide how to obtain the evidence, on what configuration, under which conditions and when to stop. Check access, means and authority. Agree the division of work where necessary. Compare that proposal with the actual method, installation, instruments and observations before relying on the result. An instrument change need reopen only the inferences that depend on it.

##### SYSE.19:4.1.6 - Resolve each decision and carry the result into use

Rebuild the argument with the qualified results and retained premises. Check the joint conditions in §4.1.3. State what the evidence supports for the specified use and interval, and why. Where the decision requires authorisation, distinguish that finding from what the authorised party decides:

| Disposition | Engineering consequence |
| --- | --- |
| `preserve` | The same decision remains supported for its declared use, with the current basis identified. |
| `narrow` | Support remains only for a stated subset of units, combinations, conditions or time. Give the recipient that limit. |
| `reopen` | A premise requires a new decision; state what remains unresolved and what continuation is currently warranted. |
| `supersede` | A new qualified result or decision replaces the old one for the named use and effective conditions. |
| `withdraw reliance` | The old basis is no longer to be used for this claim; identify any separately supported continuation. |
| `blocked` | A named missing fact, capability, access or authority prevents deciding the affected use. |

Give the decision and its limits to whoever must act. For a restriction, verify how the operator or automatic control learns of it and enforces it. Who checks the result in operation? Establish [which installations it applies to](38-syse-13---establish-configuration-identity-variants-and-effe.md#syse134---solution). When release is at issue, give the [release authority](39-syse-14---make-a-release-decision-for-named-engineering-work.md#syse144---solution) the evidence and the limits on its use. A direct engineering answer can finish the inquiry without a release decision.

Can those responsible for design, operation and acceptance put the change into effect ([A.11.OP](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/10-a-11-op---decision-relevant-least-action-and-operational-par.md#a11op44---return-authority-and-claims-to-their-direct-owners))? If several parties must act, check [what they can agree and supply in time](36-syse-18---decide-whether-and-how-to-integrate-systems-govern.md#syse18412---compare-arrangements-that-could-actually-supply-the-use). What can they already do under the terms in force?

If the decision must wait, what might you lose by waiting? From the [times that still permit action](../../../sections/09-part-c---kernel-extension-specifications/55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta441---how-long-can-we-still-wait-for-a-report), work back to when the evidence must be obtained, interpreted and delivered. How will those responsible learn of the change during other work and still have time for both jobs? For a question that first arises later, return to §4.1.2.

If the evidence changes what can proceed together or when, revisit [the order of work](44-syse-20---reconcile-overlapping-engineering-work-and-require.md#syse20417---change-a-system-in-service-when-the-grounds-for-the-next-step-change). To preserve service and recovery during a planned or ongoing change, use [SYSE.55](41-syse-55---plan-a-change-to-a-system-in-service.md). A change to a known configuration may settle the technical problem sooner than identifying the old one. What finding, if any, is needed before the responsible party can authorize that change?

#### SYSE.19:4.2 - Record the Result

Keep the decision with the use, configuration, interval and evidence it covers. From what the next engineer will have, trace each decision to the premises now supporting it. Compare them with the earlier ones and identify the work still due. If the same record fits different changes, grounds or outstanding duties, keep the distinction that settles which applies ([§5.3](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse1953---follow-the-returns-through-the-engineering-decision)). Include search limits, reasons for excluding uses and duties on publication where relevant. Distinguish a proposed check from the work performed and the result it returned. Retain the previous sources and decisions for their original intervals. A corrected reference alone may suffice for a move to another address.

#### SYSE.19:4.3 - What Changes in Practice

A correction now leads to a particular decision and, if necessary, to the work that could restore its grounds. You can leave a dependent calculation alone yet change what you must watch for the next decision.

### SYSE.19:5 - Archetypal Grounding

**A Changed Sensor-Calibration MethodDescription.** Which units need new evidence and which decisions can stand? The numerical values and specialist qualifications belong to this example.

#### SYSE.19:5.1 - Recover the claim and the affected use

A project needs three pump controllers for operation from `-15 °C` to `40 °C`. For this decision the project has set an absolute
temperature error limit of `1.5 °C`. The project's qualified error model bounds total error by the sum of
sensor error and a separately supported `0.4 °C` contribution from the remaining controller path. The bounds
apply to the same condition and quantity; the project has not inferred independence or combined statistical
confidence levels by simple addition.

Supplier edition E2 supports sensor error at most `0.8 °C` for module `TS-2` from `-20 °C` to `50 °C`.
The old reasoning was therefore `0.8 + 0.4 = 1.2 °C`, below the `1.5 °C` limit. E3 is a confirmed
continuing edition. Its correction retains the `0.8 °C` bound only from `-10 °C` to `50 °C`: the earlier
calibration basis did not justify the lower temperatures. E3 offers Method C3 for obtaining unit-specific
low-temperature evidence. It does not state that every TS-2 has failed below `-10 °C`.

Substitute the changed premise as in [§4.1.2](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19412---substitute-the-changed-premise-before-ordering-new-work). The cold-start conclusion must reopen. The required `-15 °C` lies outside E3's
ordinary range, so the old `1.2 °C` bound cannot support that use. At `20 °C`, the same bound remains
applicable. Replacing `-20` with `-10` in a test's acceptance condition would not meet the project's
unchanged need to operate at `-15 °C`.

The impact engineer can classify reliance; release authority belongs to the release holder. In this controller
project, source identifiers and claim addresses lead to the thermal model, cold-start procedure and safety
argument. The engineer also checks equivalent temperature and error assumptions in the model inputs, unit
records, test repository and release basis. Those responsible for these sources confirm the search covers
the material controlled for this release question. The inaccessible supplier-internal model falls outside
that coverage and provides no additional assurance.

The thermal model uses the range to admit a cold-start parameter; the test procedure uses it to justify its
sensor reading; the safety argument relies on the resulting error bound. All three depend on the changed
premise. The interface description cites E2 only bibliographically and uses separate electrical-interface
evidence. Its interface decision remains supported. Room-temperature observations also remain observations
under unchanged valid conditions. The dependent cold-start release premise is the last action-changing
receiver in this question. The test in [§4.1.3](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19413---find-the-engineering-consequences-and-the-boundary-of-propagation) lets the engineer stop there. Had an uncited spreadsheet used E2’s cold bound to approve a different installation, the engineer would have to follow that use too.

#### SYSE.19:5.2 - Construct and choose the revalidation

Today's eight-hour preparation window serves tomorrow's decision on three cold-capable controllers running the changed package. That package requires IO-B. `S006`–`S008` have verified installations of that package. `S009` and `S010` also have IO-B and TS-2, but the database status alone leaves their installations unconfirmed. `S005` has IO-B but lacks current calibration evidence and is unavailable for this preparation window. `S001`–`S004` use IO-A and a different sensor with an independently qualified basis. They remain candidates for an order accepting their existing function. If the order lets the manufacturer select three cold-capable units without specifying the package, first check whether three of those existing installations could meet the order.

What would suffice for each installed TS-2? Apply [§4.1.4](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19414---construct-the-missing-revalidation-from-its-required-result). With the other contribution bounded by `0.4 °C`, a sensor bound of at most `1.5 − 0.4 = 1.1 °C` across the intended range would settle the error question by the project's addition rule. The engineer compares ways to obtain that evidence before tomorrow's decision.

| Continuation | What it can supply in this case |
| --- | --- |
| Reuse E2's cold-range claim | No supported cold bound after the correction; the old decision cannot be preserved on that basis. |
| Restrict the units to `-10 °C` and above | A possible supported warm use, but it does not supply the three cold-capable units the current project needs. |
| Obtain a new supplier batch qualification | A potentially useful basis, but the supplier's confirmed delivery is five days away. It cannot answer tomorrow's release question. |
| Apply available C3 and the receiving controller check to three units | An obtainable unit-specific answer within the current window, subject to the actual results below. |

C3's qualified profile supplies the temperature points, settling conditions, reference instrument,
calibration operation and an interval allowance. The engineer obtains that profile and confirms its fit to
the installed configuration. C3 returns a conservative sensor bound as the largest observed absolute
residual plus `0.1 °C` reference uncertainty and a justified `0.2 °C` allowance for the covered intervals and
use period. The qualified profile supplies those last two premises. For the sum of bounds to qualify a unit, its largest absolute residual can be at most `1.1 − 0.1 − 0.2 = 0.8 °C`. Above that value the sum would exceed the limit. The interval allowance is what lets the engineer use observations at selected points for the intervening temperatures.

The whole selected programme comprises one hour to update the model inputs and receiving check, three hours
for preparation and C3 calibration of `S006`–`S008`, two hours for the configured chamber check, and one hour
to interpret and return the result. The seven hours include setup and the shared specialist's work in sequence. The units are on site, the chamber is reserved and qualified staff and suitable instruments are available. The project accepts seven hours out of the eight available for these three units. Planning for five would also involve confirming the two other installations and obtaining time for their checks.

What behaviour does the calibration help us test? The cold-start programme includes these two trials. With all other interlocks clear, issue a start request from rest. At `-15 °C` the controller must withhold the start signal and report a cold inhibit. At `-10 °C` it must issue the start signal. The chamber team establishes each condition independently of TS-2 and checks the outputs of the installed package. Checking the readout alone would miss an error in the control logic.

The model now uses the bound from C3. Repeating the two trials without C3 would leave the measurement claim over the interval open. The engineer could have reanalysed old readings had they met C3's conditions. They lack a required reference reading.

#### SYSE.19:5.3 - Follow the returns through the engineering decision

The C3 reports identify the operations, units, instruments and conditions. The largest absolute residuals are `0.5`, `0.6` and `0.5 °C` respectively. Thus the sensor bounds are `0.8`, `0.9` and `0.8 °C`. Adding `0.4 °C` gives total bounds of `1.2`, `1.3` and `1.2 °C`, each within `1.5 °C`. In the chamber all three controllers withheld the start signal and reported the inhibit at `-15 °C`, then issued the signal on a fresh request from rest at `-10 °C`. The two trials establish those responses. The [service decision](39-syse-14---make-a-release-decision-for-named-engineering-work.md#syse145---worked-case-cold-start-protection-for-ten-pump-controllers) assumes wider coverage by the chamber programme. C3 supplies the sensor bounds for the interval and use period.

The independent interface and warm-use conclusions stand. For `S006`–`S008` the new bounds replace the old cold-range model input and test justification. All three meet the error limit for that range. For `S005`, `S009` and `S010` the team still needs current calibration evidence and confirmation of the installed configuration before it can establish eligibility for this cold use. The earlier results for `S001`–`S004` remain usable on their different basis.

For S006 and S008 even the numerical bound is unchanged. The engineer need no longer track E2 for this cold bound. Keep it to explain the earlier decision. Now a correction to C3 could affect all three units, expiry of S006’s calibration just one. The engineer links each decision to the applicable E3 procedure, unit report, installation and chamber run, and arranges to learn of changes and expiry before the next affected use ([§4.1.3](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19413---find-the-engineering-consequences-and-the-boundary-of-propagation), [§4.2](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse1942---record-the-result)). The [release board](39-syse-14---make-a-release-decision-for-named-engineering-work.md#syse145---worked-case-cold-start-protection-for-ten-pump-controllers) uses these results with the permission for monitored service.

#### SYSE.19:5.4 - Change a condition without discarding the valid remainder

In a separate variation, suppose that before release a correction raises the other controller-path error bound from `0.4` to `0.7 °C`
for the same configuration. The sensor observations and C3 qualifications remain valid. Recompute the whole
bound: for `S006` and `S008` it is `1.5 °C`. For `S007` it is `1.6 °C`, which no longer establishes compliance with the `1.5 °C`
limit. This outer bound leaves `S007`'s compliance open. For `S006` and `S008` the bounds still support cold operation with the installed package. A finding that three cannot be supplied by tomorrow would also have to exclude timely substitution or qualification under the actual order. Recalibrating all sensors would target the wrong changed premise. If the two signed errors always opposed each other, the absolute total error could not exceed the larger magnitude. For `S007` that would give `0.9 °C`. The sum would still be an upper bound, but a looser one. Neither the absolute residuals nor the revised bound justifies that assumption about the signs.

The engineer reports that the available bound does not qualify a third unit. Possible responses include qualifying the unit with
adequate existing or new evidence, obtaining a qualified alternative unit, repairing and qualifying the controller contribution,
or asking the parties entitled to do so to agree a narrower order. If the deadline arrives without grounds for a third unit, the board cannot justify releasing the batch of three. If separate release is allowed and the operator can use two, the board can consider those two under the applicable permissions. Where the parties agreed to delivery as a batch of three, obtain their agreement before substituting a smaller delivery. Preserve the sensor results and the two adequate unit bounds.

**Example of a narrower question to put to the archive.** In the same variation, suppose the engineer first sees only a reliable “pass” for each unit on the old sum of bounds. For this example the mark records exactly that comparison, and the C3 qualifications still hold. Before the correction a sensor bound up to `1.5 − 0.4 = 1.1 °C` earned a pass. After the correction only a sensor bound up to `1.5 − 0.7 = 0.8 °C` suffices. Both `0.8` and `0.9 °C` earned the old pass. The mark alone leaves the new comparison open. In the opposite direction, every pass on the corrected sum would also have passed the old comparison, with the same sensor bound. A refusal for missing paperwork would not support the inverse calculation in [§4.1.2](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19412---substitute-the-changed-premise-before-ordering-new-work).

The engineer now knows what to ask. For each unit, did C3 establish a sensor bound of at most `0.8 °C`? Even a qualified record that the largest absolute residual was at most `0.5 °C` would suffice for a positive answer, given the unchanged allowances totalling `0.3 °C`. The records in §5.3 settle that question for all three. The engineer can identify which unit still needs support without repeating the measurements.

For a separate sensor comparison, suppose the board can choose either `0.8` or `0.9 °C` as the sensor limit. Keep the comparisons at both limits. A no at `0.8` alone would not distinguish `0.9` from `1.0`, both compatible with the original pass. Passing at `0.9 °C` alone would not justify the corrected whole-controller bound. If the board may choose any limit in the original range, keep the C3 bound itself or the means to recover it ([§4.1.2](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19412---substitute-the-changed-premise-before-ordering-new-work)).

**Example of a restriction on combinations.** Return to the pair selection in `SYSE.14:5`, with the original controller results from §5.3, before the change from 0.4 to 0.7 °C. The operator can choose any two of S006, S007 and S008 for a shift. They need five, four and three recorder inputs respectively. Before selection, the recorder provider corrects the specification. A reference signal occupies one of the nine inputs throughout the shift. Only eight are free. The recorder is unchanged. Which part of the release needs review?

S006 and S007 together need nine inputs. S006 and S008 need eight, S007 and S008 seven. The engineer can still support a choice of two if one is S008. All three units remain candidates. Removing any one unit from the list would lose at least one usable pair. Keeping the list alone would still let the operator pick the pair that cannot be monitored.

Suppose either remaining pair serves the operation. The board can narrow the release before the shift and the existing permission covers the two pairs. The board stipulates that S008 must be in the pair. If a scheduler assigns units, give it the restriction. Try all three requests before startup: does it refuse just S006 with S007 and enforce that decision when issuing commands? If the provider promised to support any pair, it still owes that service. It can supply the missing capacity or agree new terms with the operator. Return to [§4.1.3](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19413---find-the-engineering-consequences-and-the-boundary-of-propagation) for other calls on the inputs.

Now apply both corrections together. Of the two pairs that fit the recorder, only S006 with S008 still has both temperature bounds established. A rule that merely insists on S008 would let the operator use S007 without adequate grounds. Can the operator use the one supported pair? Who can authorise that restriction?

**Example of a change in publication alone.** The supplier republishes E3 at another address in a new layout. Its calibration claims still apply. The project needs to know what to do at both sites. The distribution list names only the first site. Its engineers can reach the new address and their procedure calls only for current references. Updating the link finishes their task. The service agreement also covers a second site. On each republication the supplier has agreed to send that site the new address and the site has agreed to confirm access. The supplier sends the address and receives confirmation from the second site. Both sites can retain their calibration results. Checking only the distribution list would have missed the work due under the agreement.

**Unlike case: a withdrawn research result.** A design comparison cites two reviews based on the same withdrawn
experiment. Counting them as independent support does not preserve the decision. Determine what the
remaining premises support. If they leave a decision-relevant gap, identify an observation that could distinguish
the alternatives. Return a specific limitation if neither a qualified model nor a feasible experiment
can supply it. The controller calibration programme does not provide a research-replication Method.

**World-change boundary.** Replacing an actual TS-2 sensor changes the engineered configuration. Use
`SYSE.13` and `SYSE.14` for that change, and retain only the evidence applicable to the replacement.

### SYSE.19:6 - Bias Annotation

A newer official source deserves inspection because its claims or authority may matter. Official status,
publication volume, and academic attention describe the source and discourse. Project use and effectiveness need
evidence about performed engineering Work and outcomes.

Search, dependency graphs, and AI summaries can find candidate uses. Actual reliance still depends on the receiving
claim or decision, and authority remains with the Agent who holds it.

### SYSE.19:7 - Conformance Checklist

- [ ] Identify independent evidence and the premise it bears on, or name both sources for a comparison.
- [ ] For a source comparison, apply `C.2.1` when they are editions of the same episteme, identify a replacement when supported, or state the identity gap.
- [ ] The comparison distinguishes changes in claims from changes in publication or access. For the parties covered by the question, identify any action due on publication, even where the engineering conclusion stands. State where coverage is uncertain.
- [ ] For changes to claims, applicability or access, each affected engineering use names the challenged premise, receiving decision or Work result, and direct-reliance relation.
- [ ] A searched frame distinguishes dependent, irrelevant and unresolved uses; equivalent irrelevant mentions can
      be grouped. Actual-use support and coverage justify any no-impact claim. Stop tracing a branch once the changed premise can no longer change a conclusion, its grounds or an action.
- [ ] Any prescribed revalidation is accounted for. Further discretionary Work warrants its complete burden for this use. Its plan identifies the performer, Method, configuration, conditions, evidence
      needed, authority, expected contribution and stop. If Work has been performed, identify the result returned.
- [ ] Where a material claim change affects an engineering argument, its consequences have been examined in that argument. If revalidation is proposed,
      the chosen work can supply the required contribution for its range and whole-use conditions.
- [ ] Surviving observations, revised interpretations and replacement decisions remain distinct; coupled changes
      are considered together when their combined effect can alter the receiving decision. Check which combinations the revised evidence still supports and how the recipient can respect any narrower limit.
- [ ] The impact decision has its own grounds. Keep any claims about performed Work, evidence, permission, assurance and a release decision distinct, and identify the grounds for each claim the
      receiver relies on.
- [ ] Keep the grounds of the earlier decision recoverable. Can those responsible detect a change in the grounds now in use and act before it matters?
- [ ] The receiver gets the sufficient branch result and its material limits. A harmless reference repair or direct
      engineering answer closes without a duplicate record; next Work is included only when selected.

### SYSE.19:8 - Common Failures and Repairs

| Recurring failure | Repair |
| --- | --- |
| A new version triggers a full rerun | Check for any rerun prescribed by the applicable terms. For the technical decision trace changed claims to the uses they can affect. |
| A small text diff is assumed harmless | Substitute the revised premise in a calculation or instruction that used it. Check a case near the limit and the grounds for the result even if the answer stands (§4.1.2). |
| A new file is treated as a new source meaning | Compare the claims, conditions and evidence in the two copies. Check which edition each carries and who can still use it. A new address alone can trigger notice (§4.1). |
| A trace link is treated as reliance | Inspect the receiving content and state the direct-reliance relation. |
| No physical change is treated as no impact | Put the corrected claim into the argument for using the same equipment. Which uses, combinations and limits still have support, and what must you now keep up to date (§§4.1.2–4.1.3)? |
| A passing test is treated as the decision | Ground evidence-producing Work, evidence use, decision Work, and authority separately. |
| The latest official source wins automatically | Compare applicability and evidence for the named use. |
| `Pending review` hides the blocker | Name the missing source, claim content, applicability fact, evidence, capability, or authority. |

### SYSE.19:9 - Consequences

You can avoid repeating a test at the cost of knowing when its result applies and what would invalidate it. When that cannot be established, report the affected use and keep the independently supported decisions available.

### SYSE.19:10 - Rationale

Finding which decisions used a premise ([A.10.1](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/08-a-10-1---revalidate-affected-uses-when-a-relied-on-source-ch.md#a1014---solution)) leaves a question for the engineer. With the revised premise, how much of the old argument still works on this installation? That determines which part of the [engineering justification](31-syse-10---assess-research-model-and-trial-results-for-an-eng.md#syse10411---explain-what-makes-the-results-sufficient) to rebuild, and how good a replacement must be. If the next operation uses only what still holds, redoing it adds no support. Updating the basis of the decision can still matter: otherwise we may miss the next correction.

A change in the information need not entail a change to the system. If it does, take the result into the design, supply and implementation work. A named gap can warrant stopping even when no means of resolving it is available.

### SYSE.19:11 - SoTA and Source Use

**What do we have to repeat?** [Bazel’s Skyframe](https://bazel.build/reference/skyframe) (Evaluation and Incrementality) stops propagating a change when recomputation yields the old value. [Rust’s compiler](https://rustc-dev-guide.rust-lang.org/queries/incremental-compilation-in-detail.html) tracks dependencies during execution and carries forward the earlier ones for queries it can reuse. Adopt this economy for deterministic calculations with all inputs accounted for. An unrecorded input or a relevant side effect can defeat it. In §4.1.3 we adapt the argument to the particular bound, permission or choice the recipient uses. That takes more work than comparing values but can save a trial without losing the reason to reconsider.

**Where else might the change matter?** Adapt the version and conflict search across models in [Wu et al. 2025](https://doi.org/10.1016/j.aei.2025.103490) (§5, landing gear) and the connections between supply constraints, design alternatives and validation in [Bantwal and Fatahi Valilai 2026](https://doi.org/10.1007/s00170-025-17175-2) (§§3–4, brake caliper). Both help find candidates for §4.1.3. A weight for propagation between parts does not establish how strongly the evidence supports a particular claim.

For large collections, [2026 ProReFiCIA revision by Etezadi et al.](https://arxiv.org/html/2511.00262v6) (Table 5) shows the value of revisiting omissions. Refinement recovered relevant items and filtering reduced false positives. The final selection still missed relevant items. Adopt the second look. Reject absence from the results as grounds for excluding a use.

**What can reopen the decision?** [Waymo’s deployment account](https://waymo.com/blog/2025/06/safe-to-deploy/) includes software, operating area and vehicle platform changes, and compares performance in service with predictions. Adopt the return from operations to the applicable test in §4.1.2. The selective reuse argument here is ours.

Three studies of requirements work inform that investigation. Use operational feedback ([Hernández, Moros, and Nicolás 2023](https://doi.org/10.1007/s00766-023-00396-w)) to find challenged assumptions. Keep the checks on sources and consistency for machine-generated suggestions ([Norheim et al. 2024](https://doi.org/10.1017/dsj.2024.8), §§3–5). Check who can interpret an obligation in §4.1.4: [Kosenkov et al. 2025](https://doi.org/10.1016/j.infsof.2024.107622) report limited joint participation by engineers and legal experts in the studies they mapped. None prescribes how to design the behaviour or authorizes a release.

Reconsider the search or check when a missed use comes to light, the current method no longer covers this installation or another method can settle the question in time at lower cost.

### SYSE.19:12 - Relations

- `C.2.1` governs source-episteme identity and edition continuity. `E.17` and `E.24.PUB` govern publication forms,
  carriers, audiences, and availability.
- `A.10` governs claim-bound evidence, `B.3` assurance, and `C.11` the later choice. `A.10.1` supplies needed multi-use
  discovery and branch-scoped completion. `C.11.DUA` selects further inquiry by attainable contribution and full
  burden. This pattern retains the engineering subject judgment and its direct receiving use.
- `E.15` applies when an FPF pattern edition changes. `G.11` supplies only its declared Part-G refresh results.
- A compatible `SYSE.7` result can supply a MethodDescription or representation use for the named claim. A
  compatible `SYSE.10` result can supply evidence for the same engineering claim, configuration, decision, and
  evidence interval.
- `SYSE.19` supplies the source-change judgement to `SYSE.14` when a release decision depends on it. The Agent with release authority decides whether, and for
  which use and conditions, to release or withhold the change.
- `SYSE.13` and `SYSE.14` govern configuration and world-side engineering change. An episteme edition relation is
  used only as source-change input.
- Application profiles may specialize this Method for domains such as software supply chains, electrical parts,
  regulated products, medical devices, ships, or buildings. A specialization adds an action-changing source or
  revalidation distinction.

### SYSE.19:End
