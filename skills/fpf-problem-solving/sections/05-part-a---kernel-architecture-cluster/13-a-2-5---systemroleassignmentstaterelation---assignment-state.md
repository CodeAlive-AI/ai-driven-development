## A.2.5 - SystemRoleAssignmentStateRelation - Assignment-State Recognition for Work Admission

> **Type:** Definitional (D)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### A.2.5:0 - Use This When

**Plain designations.** Say “this assignment to a system role satisfies this state condition” for the relation and “state condition for an assignment to a system role” for the predicate.

**Can an assignment remain in force while readiness lapses?** Establish what keeps the assignment in force and what makes the holder ready for this operation. A change in one can leave the other intact. For distinct episodes, trace uninterrupted periods of readiness under that assignment (§4.3). For a minimum share, a bound on coverage across compatible histories can suffice (§4.5). The terms may permit reserving work before its holder is named.

**When must the condition hold, and what decision is due now?** For a prospective arrangement, trace the receiving work to the action that depends on the assignment. Identify who could perform it and what state the assignment would have to be in at that time. State what can be arranged now and when the outstanding conditions must be secured or checked (§4.5). For a claim about an actual assignment, identify it and establish whether the specified `SystemRoleAssignmentStateRelation` obtains in the relevant window. An unresolved determination can identify the evidence still needed. Add an assertion and evidence-use relation when a later decision must rely on that result.

Typical working moments include these:

- a calibrated inspection robot is assigned to `InspectorSystemRole`, but inspection Work should start only while calibration, synchronization, and operating-envelope conditions hold;
- an incident commander remains on call, yet a conflict or fatigue condition may make that assignment non-admitting for one response window;
- a method description declares a state condition for an assignment to a system role, while the current assignment has not yet been tested against it;
- two assignments are incompatible only while both satisfy the conditions that make them work-admitting; and
- a model-use structure, `KindSignature`, reference scheme, or bridge changes the meaning of one predicate clause and must therefore be included in that predicate's semantic basis.

**Primary EntityOfConcern.** The EntityOfConcern is one obtaining occurrence of `SystemRoleAssignmentStateRelation`. This direct relation kind is admitted under `U.Relation`. The occurrence has two participants: one obtaining `U.SystemRoleAssignment` occurrence and one by-value `SystemRoleAssignmentStatePredicate`. Its maximal continuous temporal extent comes from uninterrupted predicate truth while that assignment obtains.

**Primary working reader.** The intended reader defines or checks the state conditions that the next operation requires of an assignment.

**What goes wrong if missed.** A system-role label is treated as current readiness. A dashboard value is substituted for the world-side state relation. Missing evidence is read as proof that the predicate is false. Capability is mistaken for Work admission. A state-machine diagram is used as both the ontology and the method order.

**What this buys.** The reader can identify repeated state episodes inside one continuing assignment, keep evidence and world-side obtaining distinct, combine simultaneous conditions, and pass the state claim to the direct pattern governing the next decision or Work use.

**Not this pattern when.** Use `A.2` and `C.3` for the local system-role kind, `A.2.1` for the assignment and its holder, `A.2.2` for capability and operating envelope, `A.2.7` for relations among system-role kinds, and `A.15.1` for Work that occurred. Use `A.2.4` or `A.10` when the current object is the evidence-use relation rather than the assignment-state relation. A displayed status, credential entry, gate decision, or organizational position keeps its own direct pattern.

### A.2.5:0.1 - Kind Settlement

`SystemRoleAssignmentStateRelation` is admitted as a direct relation kind under `U.Relation`.

`SystemRoleAssignmentStatePredicate` is a local ValueKind declared by this pattern, not another root U-kind. One predicate value is identified by:

1. the local system-role kind for whose assignments it is defined;
2. normalized truth-condition ClaimGraph clauses naming the governed qualities or relations tested;
3. its temporal reading;
4. its applicability conditions; and
5. the semantic basis whose edition changes meaning, including a `KindSignature`, reference scheme, bridge, or model-use structure only when the clauses depend on it.

A displayed name can designate the predicate. It cannot identify one by itself. To use one predicate across assignments, establish one declared domain covering them and the same clauses, temporal reading, applicability and semantic basis. For genuinely different role kinds, even identical tests can express separate predicates. With one common predicate and two qualifying assignments there are still two state relations ([§6.4](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2564---two-approval-predicates)).

A compatible semantic-basis edition preserves the predicate only through an explicit predicate-continuity decision showing that those identity-bearing facts continue. A changed system-role kind, truth clause, temporal reading, applicability condition, or meaning-bearing semantic basis yields another predicate.

A `SystemRoleAssignmentStateAssertion` is a `U.Episteme` whose EntityOfConcern is the exact assignment or an explicitly individuated state-relation occurrence, according to the claim. Its ClaimGraph names the predicate, direct claim family, and `assertionPolarity: affirmative | negative`. An affirmative claim may state a known actual extent only after A.2.5 independently establishes obtaining. A receiving evaluation may separately state its target window.

Supported, refuted, or unresolved reliance belongs to `A.10` or a separately constituted evaluation result or reliance assertion. Assertion, reliance posture, evidence episteme, evidence-use relation, and world-side occurrence remain different objects.

A representation episteme may describe predicates, possible configurations, and possible changes. A statechart or state-machine display is a mathematical or representational lens.

### A.2.5:1 - Problem Frame

An occurrence of a declared `U.SystemRoleAssignment` species assigns an admitted System to one local system-role kind and supplies any other values required by that species. It does not establish that the assignment satisfies a condition needed by a Method or Work claim in the evaluated interval.

`Robot-7` keeps `Robot7InspectionShiftAssignment-17` for eight hours. Its calibration expires at noon. The first episode of `InspectionReadyAt` ends then. Recalibration can start another under the same assignment. Was the robot ready throughout the required inspection interval ([§6.1](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2561---robot-inspection-after-recalibration))?

The same distinction appears in social and computational Work. An on-call person can remain assigned while conflicted or fatigued. A service can remain assigned to `ApproverSystemRole` while one predicate concerns fulfilment approval and another concerns payment authorization. A tool-using agent can expose a capability while a concrete action remains inadmissible for the current task and inputs.

The engineering problem is therefore to identify the assignment, predicate, and interval; distinguish affirmative or negative assertion polarity from reliance posture; recognize an occurrence only while the direct predicate is true; and connect an assertion to evidence only when a consequence-bearing use needs that support.

### A.2.5:2 - Problem

Without a direct assignment-state relation ontology, six recurring failures appear.

1. **Assignment becomes readiness.** Holding an assignment is treated as satisfying every state precondition of every method that names its system-role kind.
2. **State label hides the predicate.** `Ready`, `Approved`, or `Active` travels between domains although its truth conditions differ.
3. **Evidence becomes the state.** An evidence or display episteme is treated as the world-side relation.
4. **Missing evidence becomes falsehood.** An unrecovered or stale evidence path is taken as proof that the predicate does not obtain.
5. **Capability becomes admission.** A system's ability to perform an operation is overread as current admission of this concrete method or Work claim.
6. **State notation becomes method order.** A transition arrow is treated as the Work that changes the state, although Method, Work, transformation, and state-change claim have different ontics.

### A.2.5:3 - Forces

| Force | Tension |
|---|---|
| Lightweight assertion vs reusable identity | Ordinary Work needs a short state sentence; later admission, history, or comparison may need one individuated relation occurrence. |
| World-side obtaining vs evidence-backed reliance | A predicate can hold before anyone measures it, while consequence-bearing use needs a current assertion and evidence relation. |
| Simultaneous predicates vs single-state notation | `Calibrated`, `Synchronized`, and `InRange` may all hold together; a finite-state machine may still help with one narrower exclusive configuration. |
| Stable assignment vs changing state | One assignment can contain several state episodes without being recreated at each change. |
| Predicate identity vs permanent interpretation participants | Meaning-bearing signatures, schemes, bridges, or model-use structures may distinguish predicate values; irrelevant editions must not become participants of every assignment or state relation. |
| Capability vs action admission | Ability is a neighboring claim; current Work admission depends on the exact state predicate and the direct consumer's rule. |

### A.2.5:4 - Solution

What contribution is needed, under which assignment and when? For a reservation before the holder is named, start at [§4.5](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2545---work-admission-use). To devise a condition, trace what could prevent the contribution and compare ways of meeting the same terms (§4.2). For an actual assignment, test the required instants, interval or share under §4.5. Use §4.3 for gaps in the record or a question about distinct episodes. A recalibration can reveal the difference between duration and continuous readiness ([§6.1](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2561---robot-inspection-after-recalibration)).

When a receiving use needs reusable participant typing, use the declared `RelationSignature`. When it needs occurrence identity, apply the world-side identity rule in section 4.3.

#### A.2.5:4.1 - Direct Relation Declaration

This pattern defines the `RelationSignature` for `SystemRoleAssignmentStateRelation`:

| SlotKind | ValueKind | refMode | Meaning |
|---|---|---|---|
| `SystemRoleAssignmentSlot` | `U.SystemRoleAssignment` | `U.RelationRef` constrained to `U.SystemRoleAssignment` | The exact assignment occurrence being evaluated; its declared species remains recoverable. |
| `StatePredicateSlot` | `SystemRoleAssignmentStatePredicate` | `ByValue` | The exact predicate value identified under section 0.1. |

These are the only two generic participants. `SystemRoleAssignmentStateRelation` obtains exactly while the assignment obtains and the fixed by-value predicate is true under its temporal reading. Its actual extent is the maximal continuous interval of that obtaining.

An affirmative assertion or occurrence description may state the known extent as `systemRoleAssignmentStateExtent` only for an independently established occurrence; a receiving evaluation may state a separate `declaredSystemRoleAssignmentStateEvaluationWindow`. Neither temporal value, assertion polarity, reliance posture, taxonomy episteme, reference scheme, bridge, nor model-use structure is another relation participant.

A relied-on assertion uses a direct evidence-use relation. Another world-side occurrence affects predicate truth only when a truth-condition clause cites that occurrence through its subject pattern.

#### A.2.5:4.2 - Predicate Meaning and Semantic Basis

To propose a condition on an assignment, trace the operation to what its holder must be able to do at the time. Consider what would prevent that contribution, such as lack of equipment or access. Check any admission rule and the rules on authority, suspension and conflicts. Try meeting the same terms with a different arrangement of equipment, access or support. Keep independently required conditions. Check the proposed alternatives together, since dropping one precaution may make another necessary. One `SystemRoleAssignmentStatePredicate` value names:

- the local system-role kind for whose assignment species the predicate is defined;
- normalized truth-condition ClaimGraph clauses, each naming its governed quality or relation, actual participants, and subject pattern;
- the temporal reading, such as truth at an instant, throughout a receiving-use window, or for a declared tolerated portion of that window;
- applicability conditions; and
- only the semantic-basis references whose editions can change those clauses or their interpretation.

This content defines one predicate value. The direct qualities and relations keep their own kinds and subject patterns.

Several predicates can hold at once. If the receiving decision depends on their conjunction, check them at the times required together. For a fixed window, distinguish the episodes that meet the underlying condition from the verdict about the whole window. Losing the condition partway through can defeat that verdict for the entire window. Use an exclusive state configuration only when the subject model needs one ([§6.1](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2561---robot-inspection-after-recalibration), [6.4](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2564---two-approval-predicates)).

A shared label does not establish shared meaning. Cross-context reuse needs the same predicate identity or an explicit comparison or bridge stating which truth and admission effects are preserved. A bridge or scheme enters the predicate's semantic basis only when the predicate clauses depend on it.

#### A.2.5:4.3 - Occurrence Identity and Repeated Episodes

Do not replace the identity rule with a tuple key. One `SystemRoleAssignmentStateRelation` occurrence begins when one fixed assignment starts satisfying one fixed predicate. It continues while the assignment obtains and the predicate remains true without interruption. It ends when the assignment ceases, the predicate becomes false, or either participant changes. A later return to truth starts another occurrence.

An affirmative assertion or occurrence description may state the currently known `systemRoleAssignmentStateExtent`. Recording an end boundary for a previously open extent refines the description of the same occurrence when assignment obtaining and predicate truth were uninterrupted. A demonstrated predicate gap separates occurrences. Thus `true → false → true` produces two state occurrences inside one continuing assignment.

Check for at least one history consistent with the rules and observations. Resolve or report a conflict if none fits. Allow for gaps within the record and, for future claims, possible continuations. Does the condition hold in all the remaining histories, in none, or can you find both outcomes? In the last case, check what follows across those histories for the question at hand (§4.5). If it still matters which outcome holds, trace the disagreement to a time and condition where the histories differ. Look for records or other grounds that settle it before seeking a further observation. Silence rules out a violation only if it would have been detected and reported by then. A corrected assertion need not change the occurrence. A gap in evidence supplies no third assertion polarity.

#### A.2.5:4.4 - Assertion and Evidence Use

For a relied-on state claim, keep this order:

1. name the exact `U.SystemRoleAssignment`, by-value `SystemRoleAssignmentStatePredicate`, direct claim family, and affirmative or negative assertion polarity;
2. when A.2.5 independently establishes obtaining and the receiving use needs occurrence identity, individuate the occurrence under section 4.3;
3. state a `SystemRoleAssignmentStateAssertion : U.Episteme` whose ClaimGraph carries the predicate, direct claim-family reference, polarity, known `systemRoleAssignmentStateExtent` only for an affirmative claim about an established occurrence, and any separate `declaredSystemRoleAssignmentStateEvaluationWindow`;
4. include a meaning-bearing semantic-basis reference in the predicate identity, while a non-meaning-changing receiving-use selection stays with that use;
5. use `A.2.4` to state the evidence-use relation. When bounded reliance needs a judgement, obtain or reuse it under `A.10` or the directly governing evaluation pattern; add fuller source/provenance detail only when the use requires it.
6. let the direct consumer apply the supported assertion under its own subject pattern.

When the account makes a claim about a particular dated evaluation Work, recover the evaluator System through A.13 and let A.15.1 independently admit that evaluation `W_eval : U.Work`.

Add F.6 `performedUnderAssignment(W_eval, RA_eval)` through the same obtaining A.13 assignment only when this account or its receiving use expressly consumes precise assignment-bound attribution; F.6 identifies neither assignment nor performer, and missing or failed attribution alone leaves independently admitted evaluation Work intact. Recheck any admission premise invalidated by the same finding and its dependent conclusions under A.15.1.

A separately constituted evaluation result is a `C.2.1` episteme whose ClaimGraph states the judgment about the assignment or established occurrence. The evaluation and receiving use add no participants to the state relation: its participants remain the tested assignment and its predicate, and occurrence identity still follows §4.3.

The actual state extent, target evaluation window, and evidence-relevance interval answer different questions. When evidence no longer supports the receiving use, reconsider reliance without retroactively rewriting an earlier world-side occurrence.

#### A.2.5:4.5 - Work-Admission Use

Use [A.15.5 §4.2](../07-cluster-a-v---constitutional-principles-of-the-kernel/20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15542---readiness-criterion-and-full-kit-inputs) to establish what it takes to start the work. Here, settle the condition on the assignment that this decision uses.

Start from the decision or operation that uses the state. Separate the authority needed to reserve or assign work now from the condition a performer must satisfy when the operation takes place. A warranted conditional reservation can leave that later condition open.

1. Establish what assignment each operation requires and when it must obtain. For a future shift, the applicable rule can allow reservation now and selection of a qualified holder later. Establish who may arrange that coverage and the terms on which it can be assured or confirmed. Identify the exact holder and `U.SystemRoleAssignment` when the decision needs them. A rule can require a named holder in advance or the same holder at two distinct actions even when the intervening period is free.
2. Select the exact `SystemRoleAssignmentStatePredicate` and use its temporal reading. Does the rule require truth at one instant, at several actions, throughout an interval or for a stated portion of it? For a proportion, use the receiving rule's measure and interval.
3. For an account of actual performance, establish coverage from the extents of the relevant state occurrences. For a proposed assignment, establish what can be assured for the required times or make admission conditional on the outstanding state check. Each occurrence retains its own assignment, predicate and uninterrupted extent. For continuous service, cover the required interval. If service relies on a handover, establish who takes over, what must reach them and whether service is maintained across the transition. A permitted substitution can remain unused.
4. Use the evidence and currency required for the decision and establish the other admission conditions under their direct patterns. An adequate ground for a decision about future work can support admission on stated terms. A later claim that the predicate actually held at the required times needs grounds for those times.

**Whose state has to last?** The same holder, the same assignment and one uninterrupted episode are three different demands. Read the predicate first. Apply a condition on the window as a whole once. For a minimum share, establish whose qualifying episodes count. If succession is allowed, test continuity of the service across the handover separately from readiness on either side ([§6.1](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2561---robot-inspection-after-recalibration)).

Count only periods when the required combination holds. [Combine the intervals](../08-part-b---trans-disciplinary-reasoning-cluster/05-b-1-4---specify-order-sensitive-or-temporal-aggregation.md#b1421---two-aggregation-modes) without counting overlaps twice. Use the same measure for the covered part and the whole positive window. Compare the covered amount with the required share times the window measure. Test required instants separately. Full duration can miss an endpoint.

With incomplete records, establish that at least one history fits. If certain coverage suffices, the minimum holds. If even possible coverage falls short, it fails. Otherwise [test the threshold across the compatible histories](../09-part-c---kernel-extension-specifications/29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir44---test-what-is-resolved-for-the-receiving-question). Different histories can each cover enough without covering any common instant.

For service by successive holders, test the proposed handovers even when readiness never changes. If different courses are possible, [which transitions can actually be secured?](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions) Return the state claim for the times the decision uses. The governing rule for that use determines whether to admit, refuse, defer or leave the matter open.

**May this action proceed?** Check [who holds the permission](17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md#a28per42---use-the-closed-beneficiary-reference-family) and [which action, arguments, resource, time and conditions it covers](17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md#a28per44---declare-the-strong-granted-permission-relation). Compare the proposed use with those terms. For [actual exercise](17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md#a28per45---declare-actual-exercise), check what happened. For an agent acting on instructions, whose objective is authorized? Does this action serve it? Which inputs directed it, who could give those instructions and where may the data go? Apply the governing decision rule, including its treatment of missing information. A refusal can leave readiness unresolved. Use [A.21 §4.1](../07-cluster-a-v---constitutional-principles-of-the-kernel/49-a-21---gate-decisions-from-independent-check-results.md#a2141---the-decision-result) for a gate decision when one is required.

#### A.2.5:4.6 - System-Role-Kind Relation Use

When substitution, incompatibility, bundle, or residual qualification among exact local system-role kinds is selected with `A.2.7`, test state sensitivity through exact assignments, state predicates, and windows.

- Substitution supports one admission condition only when the candidate assignment's current predicate satisfies the selected receiving rule.
- Incompatibility uses the selected species' holder rule, actual-Work or proposed-action identity condition, temporal test over the relevant windows, and state-predicate conditions under which the conflict appears.
- A Work claim needing several system-role kinds uses the independently obtaining assignments and state occurrences needed by that claim. It does not require a Cartesian product of every possible state label.

A conjunction for one Work claim creates no composite system-role kind, assignment, or state predicate by form.

#### A.2.5:4.7 - State-Machine and Change Lenses

Use statecharts or state machines when mutually exclusive configurations, orthogonal regions, guarded changes, or event handling improve the subject-domain model. The notation describes possible configurations and changes; it does not replace the direct relation occurrence.

Check whether an arrow shows a possible transition or reports one that occurred. If it has a condition, trace the inputs to that test. Which actions, if any, does the transition trigger? What could they change? Resetting a display can clear a warning while leaving the calibration unchanged. To test for an actual reset, match the command and its effect to the same device and occasion. If the model runs, which transitions and actions actually ran? Establish what connects those actions or observations to the truth of the predicate. Recover the changed object or relation under its subject pattern. Any prescribed order of work belongs to the Method description.

When the model needs continuous coordinates rather than discrete labels, use `A.19` for the characteristic space and let the by-value state predicate select a region, band, ordering condition, or other condition. Measurement and evaluation stay with `C.16` and their direct patterns.

#### A.2.5:4.8 - Semantic Basis and Receiving-Use Qualification

Use directly governed truth-condition clauses when they suffice for the state claim.

When a `KindSignature`, reference scheme, bridge, or `BoundedModelUseStructure` changes the meaning of a predicate clause, include its edition in `SystemRoleAssignmentStatePredicate` semantic basis and therefore in predicate identity. When it changes only how a separate receiving assertion, comparison, or Work use presents or consumes an unchanged predicate, cite it in that receiving use instead. The generic relation signature remains the two-participant declaration in §4.1. See [§6.4](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2564---two-approval-predicates).

### A.2.5:5 - Working Guidance

1. For future work establish what may be reserved now, by whom and when the holder and state must be confirmed (§4.5). For actual work name the assignment and state condition. Specify the window if the receiving check uses one.
2. If you have to propose the predicate, use §4.2 to compare what could prevent the contribution with what the rule independently requires. Recover the predicate by value including its system-role kind, normalized truth-condition clauses, temporal reading, applicability, and only meaning-bearing semantic-basis editions.
3. Which conditions must hold together, for which assignment or permitted succession, and when? Test the required instants, interval or share. Respect any requirement for a single holder or episode (§4.5). Establish actual coverage or give the grounds and outstanding conditions for a prospective decision. For occurrence identity use §4.3.
4. Ask whether the receiving use needs occurrence identity and whether it relies on the state claim. If both answers are no, keep the readable assertion and stop.
5. For relied-on use, make the assertion episteme, polarity, direct claim-family reference, and required evidence-use relation explicit. Record supported, refuted, or unresolved reliance separately; absent evidence is neither negative polarity nor world-side non-obtaining.
6. Leave capability fit, Method selection, gate outcome, authority, assurance, and performed Work with their subject patterns.
7. Put a meaning-changing semantic basis in predicate identity and a merely use-qualifying selection in the receiving use, never in the generic relation signature.

### A.2.5:6 - Archetypal Grounding

#### A.2.5:6.1 - Robot Inspection After Recalibration

The robot can keep its inspection assignment while its readiness to inspect a bearing changes. Follow `Robot-7` across recalibration to see which of those claims the shift schedule settles.

On 10 August the shift controller has assigned `Robot-7` to inspect bearings until 17:00. This is a separate shift from [A.2.1 §5.1](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2151---robot-assigned-for-one-inspection-shift). The domain declares the species. The following description gives the two participants of the occurrence and its interval.

```text
InspectionShiftAssignment <: U.SystemRoleAssignment

Robot7InspectionShiftAssignment-17 : InspectionShiftAssignment
  HolderSystemSlot: Robot-7
  AssignedSystemRoleKindSlot: InspectorSystemRole
  assignmentInterval: [2026-08-10T09:00, 2026-08-10T17:00]
```

The bearing-inspection method requires `InspectionReady` throughout the declared inspection interval. The robot must have current calibration, stay within clock tolerance and its operating envelope, and be free of quarantine. Test the conjunction at each instant under `InspectionReadyAt`. The `InspectionReady` test for the full interval uses that coverage. The temporal readings distinguish these two predicates (§4.2). All but synchronization hold at 09:00. The clock first meets tolerance at 09:20. All four hold together from then until calibration expires at noon. This supports an affirmative assertion about the first episode of `InspectionReadyAt`.

```text
SystemRoleAssignmentStateAssertion:
  directClaimFamilyRef: A.2.5 SystemRoleAssignmentStateRelation
  SystemRoleAssignmentSlot: U.RelationRef(Robot7InspectionShiftAssignment-17)
  StatePredicateSlot:
    systemRoleKindRef: U.KindRef(InspectorSystemRole)
    NormalizedTruthConditionClaimGraph:
      CalibrationCurrent(Robot-7)
      and ClockSynchronizationWithinTolerance(Robot-7)
      and InspectionOperatingEnvelopeFit(Robot-7)
      and no ActiveQuarantineRelation(Robot-7)
    TemporalReading: conjunction at the instant tested
    Applicability: bearing inspection Work under InspectionShiftAssignment
    SemanticBasisRefs: omitted; these clauses use the direct subject predicates without another meaning-bearing edition
  assertionPolarity: affirmative
  systemRoleAssignmentStateExtent: [2026-08-10T09:20, 2026-08-10T12:00)
```

A calibration report can support this assertion through A.2.4. It cannot supply all four grounds. Consider the claim that the assignment satisfies `InspectionReady` **throughout** an inspection window from 09:20 to noon inclusive. The first episode covers all 160 minutes by duration but misses noon. The claim fails. The continuous test passes on `[09:20,12:00)`. At 12:30 recalibration can start a second episode under the same assignment and predicate if all the other conditions still hold ([§4.3](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2543---occurrence-identity-and-repeated-episodes)).

**Both inspectors were ready. Was the inspection covered?** Both assignments remain in force and ready for all 600 minutes. Coverage requires one inspector in charge. The first must open the inspection and the second must close it. The handover must begin at minute 300. The first relinquishes responsibility then. If the second takes charge immediately, the inspection is covered throughout. If the second takes charge at 310, only 590 minutes are covered, below the 594 required for 99%. The two readiness histories are identical in both cases ([§4.5](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2545---work-admission-use)).

**An incomplete log.** We know the required state held for exactly one half of a shift, either the first or the second, with the midpoint belonging only to the second half. These histories share no covered instant. Both histories satisfy a half-shift minimum ([§4.5](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2545---work-admission-use)).

#### A.2.5:6.2 - Drive Motor in a Pump Assembly

Take the equipment assignment in A.2.1 §5.3. `Motor-M1` is assigned as the drive for `PumpAssembly-A` under `DriveMotorSystemRole`. The current Work claim needs `DriveReady`, whose predicate names the exact supply relation, torque capability-fit relation, thermal band, and installed-connection relation.

The pump assembly grounds those direct claims; it is not a mandatory context slot. No scheme or `BoundedModelUseStructure` is required because the direct predicate clauses determine the state. Torque capability can remain while a missing supply relation makes `DriveReady` false. An affirmative `DriveReady` assertion states the assignment's condition; use A.15.1 for any claim that pumping Work occurred.

#### A.2.5:6.3 - Socially Constituted Credential State

A clinician holds one assignment whose local kind is `ProcedureOperatorSystemRole`. Predicate `CredentialCurrentForProcedure-X` depends on an accepted credential decision, its validity interval, and absence of a suspending decision.

The accepted decision relation helps constitute the predicate because the credential ontology says so. A certificate publication may evidence that decision but does not substitute for it. The state occurrence still has the assignment and predicate as participants; evidence and publication remain neighboring relations.

#### A.2.5:6.4 - Two Approval Predicates

`ApprovalService-2` holds an assignment to `ApproverSystemRole`. `FulfilmentApprovalReady` concerns fulfilment-state change; `PaymentApprovalReady` concerns payment authorization. Their truth clauses and applicability differ, so they are different `SystemRoleAssignmentStatePredicate` values even if one interface displays both as `Ready`. Both can hold at once. If the service is assigned again after a break, test the predicate on that new occurrence. The earlier finding alone is insufficient (§§4.2–4.3).

If an independently selected model-use structure changes the meaning of one predicate's clauses, its edition belongs in that predicate's semantic basis. If it only selects which already identified predicate a view presents, it remains a receiving-use qualification. Return to [§4.8](13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2548---semantic-basis-and-receiving-use-qualification).

#### A.2.5:6.5 - Approved Standard or Evidence Dataset Is a Different Relation

For an approved standard, use [the status-use relation](12-a-2-4---episteme-evidence-use-and-status-use-relations.md#a2442---status-use-relation-slots). For a dataset supporting a claim, use [the evidence-use relation](12-a-2-4---episteme-evidence-use-and-status-use-relations.md#a2441---evidence-use-relation-slots).

### A.2.5:7 - Archetypal Grounding and Bias Control

**Physical system.** Loss of calibration can end a ready episode without changing the assignment or the predicate (§6.1).

**Human or organizational system.** A conflict can arise and be resolved while the appointment and the rule excluding conflicts stay in force. Changing which conflicts matter changes the predicate.

**Computational system.** Keep the same assigned service, task and tool. Change only the destination of an export from one the task permits to one it forbids. The service can still be ready. The second action fails the destination check (§4.5).

**Episteme boundary.** A representation or evidence episteme can describe or support a state claim.

A familiar state label can obscure which condition the receiving work needs. For a planned operation, recover the predicate and when it must hold. To judge an actual assignment, identify its holder and predicate and check the times or share the decision requires (§4.5). Trace the extent of a particular episode when that is the question (§4.3). Add the assertion and evidence-use relation needed for the receiving decision.

### A.2.5:8 - Conformance Checklist

For a prospective arrangement, check which operation needs the assignment, which state must hold by when and what remains to be secured or verified. If a reservation or commitment is proposed now, establish whether its terms permit it. For a claim about an actual assignment, a state episode or a recorded assertion, apply the corresponding checks below to that claim.

| Check | Question |
|---|---|
| `CC-A2.5-01` | Does the claim concern whether the exact assignment satisfies the identified state predicate, with an occurrence named only when obtaining is established? |
| `CC-A2.5-02` | Does `SystemRoleAssignmentSlot` use a `U.RelationRef` constrained to `U.SystemRoleAssignment` and resolve to the exact assignment occurrence being evaluated, with its declared species, holder, and extent established under A.2.1? |
| `CC-A2.5-03` | Is `StatePredicateSlot` present by value with system-role-kind domain, normalized truth clauses, temporal reading, applicability, and only meaning-bearing semantic-basis refs? |
| `CC-A2.5-04` | Is each episode based on uninterrupted predicate truth while the assignment holds? Which conditions must hold together for the required assignment or permitted succession? Do they hold at the required times, with the required holder (§4.5)? |
| `CC-A2.5-05` | When occurrence identity is needed, does it use the fixed assignment, fixed predicate value, and maximal continuous truth interval rather than a representation key? |
| `CC-A2.5-06` | Are a demonstrated predicate gap and a mere evidence gap distinguished? |
| `CC-A2.5-07` | Does `SystemRoleAssignmentStateAssertion` keep polarity, predicate, direct claim-family ref, known actual extent, target window, reliance posture, and evidence relations distinct? |
| `CC-A2.5-08` | Are capability, Method selection, gate outcome, authority, assurance, and performed Work left with their direct patterns? |
| `CC-A2.5-09` | If several predicates matter to the receiving use, are their conditions retained, with any required conjunction explicit and exclusivity imposed only when the subject-domain model requires it? |
| `CC-A2.5-10` | Does cross-context reuse establish either the same full predicate identity or an explicit comparison or bridge showing which truth and admission effects are preserved? |
| `CC-A2.5-11` | Is a meaning-bearing signature, scheme, bridge, or model-use structure included in predicate identity only when the clauses depend on it, and otherwise kept with the receiving use? |
| `CC-A2.5-12` | If you use a statechart or graph, which combinations and possible transitions does it describe? For any change reported as actual, what establishes that it occurred and affected this assignment’s state (§4.7)? |

### A.2.5:9 - Common Failure Modes and Repairs

| Failure | Observable symptom | Repair |
|---|---|---|
| Assignment-as-readiness | A Work claim proceeds because a holder is assigned. | Name the state predicate and establish the corresponding relation for the Work window. |
| State-label transport | Two domains use `Ready` as if it were one predicate. | Compare full predicate identities; use an explicit bridge only when cross-context preservation is claimed. |
| Evidence-as-state | A certificate or dashboard display is entered as the state. | Keep the world-side relation separate and target its assertion with an evidence-use relation. |
| Evidence-gap-as-false | A missing report closes an episode. | Establish an end of the assignment, a participant change or failure of the state predicate as a whole (§4.3). Preserve conclusions independent of the gap. |
| Capability-as-admission | Tool exposure or measured ability admits a concrete action. | Keep capability in A.2.2 and evaluate current state and action-specific conditions separately. |
| Method-order drift | Transition arrows are used as the procedure. | Recover the represented change and its governing pattern; state any prescribed action order in the Method description. Identify particular Work or other occurrences only when the account claims they happened. |
| Product-state explosion | A multi-assignment Work claim enumerates every combination of labels. | Use separate state occurrences and only the conjunction needed by the current claim; create no compound system-role kind or assignment by form. |

### A.2.5:10 - Consequences

Benefits:

- one assignment can support several separately identifiable state episodes;
- simultaneous predicates remain expressible;
- predicate truth, assertion, evidence use, and Work admission can change independently and be repaired locally;
- Method and gate assertions cite an exact current relation instead of a status label; and
- physical, social, organizational, and computational cases use the same relation discipline.

Costs and limits:

- load-bearing predicates must be written by value, including temporal semantics and any meaning-bearing semantic basis;
- consequence-bearing reliance needs only the evidence currentness and direct consumer that its use requires;
- cross-context reuse may need a continuity or bridge decision rather than label matching; and
- A.2.5 does not define every subject-domain predicate, measurement method, authorization relation, or state-changing Method.

Reassess only the affected state assertion or receiving use when the assignment, predicate identity, actual state extent, receiving-use window, evidence relevance, direct consumer rule, or meaning-bearing semantic basis changes. Do not rewrite the system-role kind or assignment when only one state episode changes.

### A.2.5:11 - Rationale

The pattern starts from the world-side relation because state truth can matter before a record exists. A robot can cease to satisfy its inspection predicate before a dashboard refreshes. A credential decision can constitute an institutional condition before a certificate is published. A supported assertion is needed for some reliance uses.

Using uninterrupted predicate truth as the identity boundary distinguishes repeated episodes even when assignment and predicate stay the same. A description may refine an open interval's end without creating another occurrence; a gap in predicate truth creates a boundary.

Assignment state is neither capability nor Work. Capability says what operations a system can perform in an envelope. `SystemRoleAssignmentStateRelation` says whether one current assignment satisfies one predicate over an interval. A Work claim states what was performed. A Method, gate, or Work pattern may depend on all three. Infer one from another only where the governing conditions entail it, as when readiness includes a particular capability fit (§6.2).

### A.2.5:12 - SoTA-Echoing

| Current or mature line | What it contributes | Practical use in A.2.5 |
|---|---|---|
| [W3C SCXML §§3–4](https://www.w3.org/TR/scxml/), 2015 | Concurrent regions can be active together. A transition can run actions. | **Adapt** for executable models in §4.7. A single current label may hide simultaneous conditions. Recover the transition and its effects before inferring a change of readiness. For a static test use §4.2 directly. |
| Bauer, Leucker and Schallhart, [LTL₃ semantics, Def. 2.4](https://christian.schallhart.net/publications/2011--tosem--runtime-verification-for-ltl-and-tltl.pdf#page=11), and Esparza and Fischer, [§1](https://arxiv.org/html/2508.07963v1), 2025 | The former test continuations of a finite word. The latter give a binary verdict with confidence for an unknown finite Markov chain under stated transition assumptions. | **Adapt** the first comparison in §§4.3 and 4.5 to all histories consistent with observations, including gaps. **Reject** confidence alone as proof of uninterrupted truth. If the rule accepts a risk of error, check whether the stochastic assumptions and confidence suffice for that decision. |
| [Cedar authorization algorithm](https://docs.cedarpolicy.com/auth/authorization.html) | Evaluates the principal, action, resource and context. With no satisfied permit it denies. A policy with an evaluation error is skipped and the error reported. | **Adopt** the distinction in §4.5 between the decision and what was established about the assignment. Neither an error alone nor a role label determines every decision. Recheck how the consumer handles errors when the policy changes. |
| David Mellafe Zuvic, [*Capability Gates Are Not Authorization*, §III-A](https://arxiv.org/abs/2606.28679), 2026 preprint | The audit separates access to a tool from control over the values passed in a call. | **Adapt.** Keep capability in A.2.2. Apply §4.5 to the actual arguments before the effect. Check the deployed configuration when it differs from the audited versions. |
| Siu et al., [*A Framework for Formalizing LLM Agent Security*, §4.3](https://arxiv.org/html/2603.19469v1), 2026 preprint | Task alignment, action alignment, source authorization and data isolation are separate tests. The model assumes oracles. | **Adapt** the four questions in §4.5. For each material check establish what the agent or authorizer can actually determine in time. Reopen the decision on a change of source or recipient (§7). |
| `A.6.REL`, `A.2.1`, `A.19`, `A.2.4`, and `A.10` | FPF already separates relation obtaining, occurrence identity, assignment episodes, characteristic-space predicates, assertions, and evidence use. | Use §4.3 to distinguish state episodes; record an assertion and evidence use only when the receiving use requires them. |

These comparisons guide the choice of checks. A.10 governs reliance on the evidence. A.2.5 supplies the state claim, leaving authority, evaluation and any required assurance to their own rules.

### A.2.5:13 - Relations

| Related pattern | Relation |
|---|---|
| `A.2` and `C.3` | Govern context-local system-role kinds and their `KindSignature`s; assignment-state predicates may name those kinds and signatures without making them relation participants. |
| `A.2.1` | Use for the declared `U.SystemRoleAssignment` species and the obtaining occurrence referenced by every state relation. |
| `A.2.2` | Governs capability and operating-envelope claims that a state predicate may reference but does not replace. |
| `A.2.4` and `A.10` | A.2.4 governs first-use evidence classification; A.10 governs source/provenance recovery and bounded reliance. |
| `A.2.7` | Use for relations among system-role kinds that may consume current assignment-state results without merging kinds, assignments, or states. |
| `A.6.REL` | Governs progressive relation-occurrence individuation and occurrence-as-participant use. |
| `A.6.5` | Governs SlotKind, ValueKind, and reference-mode discipline for the direct declaration. |
| `A.19` and `C.16` | Govern characteristic spaces, predicates over measured coordinates, measurement, and comparability when used by a state predicate. |
| `A.15`, `A.15.1`, `A.15.2`, and `A.21` | Govern Method participation, performed or planned Work, and gate outcomes that consume state claims. |
| `A.1.1` | Use for any selected `BoundedModelUseStructure`; A.2.5 includes its edition in predicate identity only when meaning depends on it. |
| `C.27.TA`, `C.27`, `B.3.4` and `G.11` | State currentness for the use in question. Check the reach of that temporal claim, evidence decay and any refresh needed. |

### A.2.5:End
