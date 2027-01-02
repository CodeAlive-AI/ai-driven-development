## B.1.4 - Specify Order-Sensitive or Temporal Aggregation (Γ_ctx, Γ_time)

> **Type:** B-family aggregation pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Use this when.** Which result depends on the order, timing or coverage of the inputs? Specify the rule or use it to combine ordered steps, arguments, asset histories, phases, rolling windows or time-sliced evidence. For instance, could a replacement arrive too late even if issued before its predecessor expires (§2.1)?

**Not this pattern when.** For ordinary parts and collections use B.1, A.14 and C.13. For episteme identity or edition continuity start with C.2.1. For a method, its description, a plan, dated Work or a Work temporal part or episode use A.3.1, A.3.2, A.15.2 or A.15.1 respectively. B.1.6 covers work-resource accounting and C.27 temporal adequacy of a claim. For changed identity use the subject pattern. For whole reidentification test the existing whole under B.2. Use B.2.P first only when emergence wording hides the claim kind.

**What goes wrong if missed.** A reader may mistake an ordering for parthood, a planned sequence for performed work, a phase for a new whole, or temporal coverage for evidence currentness.

**What this buys.** Determine what the order already settles and which timing differences matter. Can one additional precedence ensure that a usable alternative is available when needed? Can whoever must choose identify a usable alternative in time (§2.1)? Use the same intervals to distinguish covered time from elapsed span.

### B.1.4:1 - Problem Frame

Many useful aggregates are not simple unordered wholes. A manufacturing sequence changes meaning when steps are swapped. An argument chain depends on which premise is used before which lemma. A turbine or another enduring individual with a stated identity rule may be considered across proper temporal restrictions. An unchanged paper or dataset episteme may also be restricted to a proper interval only while its complete C.2.1 identity triple remains fixed; changed claim content, EntityOfConcern, or effective ReferenceScheme identifies another episteme, with edition continuity tested separately. To define the operation, establish which relations enter and how order or temporal coverage affects the answer. To apply it to a history, establish the relevant relations in that history.

Order, temporal reference, window, coverage and overlap matter insofar as they affect the result for this use.

### B.1.4:1.1 - Problem

A `SerialStepOf` relation read as ordinary parthood can hide the effect of swapping steps. A phase label can suggest a change of composition scale or a new whole, or hide a real change of identity. A single timeline can mix the plan, possible method order, actual Work and evidence windows. A mathematical expression can conceal a missing correspondence with the subject.

Which bearer and positions does the aggregate cover, which relation orders them, and which gaps or overlaps change the answer?

### B.1.4:1.2 - Forces

| Force | Tension |
| --- | --- |
| Order sensitivity vs. ordinary parthood | Ordered positions must remain reviewable without recasting them as parts of one physical whole. |
| Temporal coverage vs. carrier identity | A phase aggregate needs useful time windows, but it must not hide that the carrier changed identity. |
| Design-time relation vs. run-time history | Method order, work plan, and performed work often share labels, but they are different claims. |
| Compact notation vs. ontology | `Gamma_ctx`, `Gamma_time`, graph, or algebra notation can make a relation easy to use, but cannot create a holon, method, work occurrence, or transformation. |
| Local aggregation vs. related claims | The aggregation account should remain compact while retaining links to the independent grounds for resource, evidence-currentness, transformation, and MHT claims. |

### B.1.4:2 - Solution

Start with the receiving question and the result it needs. An already adequate aggregation rule and ordinary explanation can be used directly.

1. **Identify what enters the aggregate.** When designing a rule, specify which positions, values, intervals or phases will qualify, how to identify their bearers and what establishes inclusion. For a temporal rule, start from the period the answer must cover. Locate its endpoints by the stated dates or the events that define them. When using records, check what triggers each entry and which time it reports, allowing for any lag. Specify the time reference and how the window will be set. When applying the rule, recover the inputs for this use and ground their identity and relations in the relevant facts. Use a justified conversion when relating different time references.
2. **Choose the combining rule and result.** What should the operation return? Distinguish the ordering of inputs from their combined value and the union of intervals from their elapsed span. When the rule is yours to design, change a possible history while holding the proposed summary fixed. Can two histories with that summary give different answers to the receiving question? If so, the summary alone cannot answer it. Use the events, intervals or joint conditions that distinguish the answers the recipient needs. Supply the order, join, independence, coverage and overlap conditions that this operation uses. If the rule needed by the question is missing, retain that gap rather than naming an unsupported aggregate.
3. **Obtain the requested result.** A specification can suffice. For a computed result apply the operation under the stated conditions. Distinguish the order itself from what the operations produce. For a prediction, follow their effects in the permitted orders. To infer the order from an observed result, find which orders could have produced it (§2.1, illustrated in §5).
4. **Bound the use and stop.** Name any uncertainty or failure that changes the answer. Narrow or withhold the affected conclusion. Follow §2.2 when a distinct claim matters.

When the receiving use needs an inspectable account, reuse an adequate account or materialize a `ContextTemporalAggregation@Context` record. It can state the input conditions and result specification for a proposed rule, or the independently established inputs and result of an application; it does not establish their subject facts:

```text
ContextTemporalAggregation@Context:
  aggregationConcernRef
  aggregatedEntityOfConcernRef
  aggregationMode: contextualOrder | temporalAggregation
  combiningRuleOrOperator
  resultOrResultSpecification
  includedPositionRefs?
  includedIntervalRefs?
  includedPhaseRefs?
  claimScopeRef?: U.ClaimScope
  orderedRelationRefs?
  temporalRelationRefs?
  phaseRelationRefs?
  orderSpecRef?
  temporalReference?
  timeWindowRef?
  carrierIdentityRefs?
  independenceOrJoinConditionRefs?
  coverageAndOverlapPolicyRefs?
  boundaryCrossingRelationRefs?
  relatedMethodRefs?
  relatedMethodDescriptionRefs?
  relatedWorkOccurrenceRefs?
  relatedWorkResourceAggregationRefs?
  relatedTransformationRefs?
  relatedWholeReidentificationRefs?
  evidenceOrSourceRefs?
  admissibleUse
  stopOrReturnCondition?
  nonAdmissibleOverread?
  strongerSourceReturnCondition?
```

The aggregation concern is the receiving question; the EntityOfConcern is the independently identified subject of the aggregation claim. Included inputs retain their bearers and identities. Add each optional value when it changes that claim or its use. Facts and evidence needed to warrant the result remain necessary whether or not a reference field is written.

`stopOrReturnCondition?` states an action-changing limit; `strongerSourceReturnCondition?` is used only for a distinct stronger claim that the receiving work needs. Include `nonAdmissibleOverread?` only when it passes F.19's plausible-reader test; `groundedNonAdmissibleOverread?` is an alias for that same optional value.

#### B.1.4:2.1 - Two Aggregation Modes

| Mode | Object | Required relation discipline | Typical use |
| --- | --- | --- | --- |
| Contextual order aggregation | Positions and relation facts whose order, partial order or join structure matters to the stated use. | Specify how inputs and their relations qualify, the combining rule, required result, `OrderSpec`, applicable join or independence conditions and ClaimScope. For an actual aggregate, identify the inputs and relations used. | Ordered method relation, order-bound argument chain, staged construction description, controlled sequence. |
| Temporal aggregation | Interval or time-indexed facts about named bearers or occurrences. | Specify which bearers and intervals qualify, how to place them on a common time reference and select the `TimeWindow`, and how to combine them with coverage and overlap accounted for. A claim about an occurrence identifies the actual inputs and their temporal relations. The proper-phase profile additionally requires one continuing carrier and the phase relation. | Work-interval union or elapsed span, asset phases, observation windows, or chronology over episteme identities. For proper phases of one episteme, its complete C.2.1 identity triple stays fixed; distinct editions require their identities and any claimed edition relation. |

When a use combines order and temporal claims, distinguish what each contributes and state the correspondence on which the joint result relies; one sufficient account may contain both. A Method may have an ordered relation structure. Work that enacts it may have A.15.1 temporal parts, episodes, operational parts or separate occurrences, while C.27.TA supplies any independently declared overlap or other interval relation. Aggregate those inputs under the chosen rule. Use `PhaseOf` only for the proper-phase profile of one enduring carrier, not as a substitute for Work or temporal relations.

**Which time does the recipient need?** For finitely many intervals in a bounded window, clip them to the window and keep the nonempty results. Merge overlaps and add the durations of the disjoint stretches for covered time. Each instant covered contributes once. If any stretch remains, the elapsed span runs from the earliest start to the latest end, including intervening gaps. Repeating an input changes neither result. If the question is whether several contributions were available **together**, intersect their times of availability. A long union can hide an empty intersection. Preserve endpoint conventions when even a single decision instant matters (A.15.1 §9.1). Compare coverage and elapsed time in §5.

**What does the order tell us?** From each admissible initial state follow the possible orders, carrying forward the effects of each operation on the next. Keep an intermediate result if a decision can depend on it. To infer the order from an observation, rule out only histories incompatible with that observation. A final value identifies the order exactly when at least one history fits and every fitting history has that order. For a prediction, a bound can suffice even if several final values remain possible (§4). See the order-dependent calculation in §5.

**Will any alternative still work at the decision?** A replacement may be ready at the source before the old result expires. Will the recipient have a usable result when the choice has to be made? Identify one result the recipient needs at that decision. For each alternative, list the events that must all have happened before decision D. Include receipt and clearance wherever needed. Assume these suffice unless one specified event, such as withdrawal, has already ended its use. An alternative may have no such end.

Take a finite set of distinct events, including D, with a strict partial order of required precedence. Each prerequisite and end is distinct from D. Suppose the possible histories are exactly the sequences that contain each event once and respect that order, without ties. To see whether **one particular alternative could work**, add a precedence from each prerequisite to D and from D to its end, if any. This is possible exactly when adding those precedences leaves no cycle. Then repeatedly taking an event with no outstanding predecessor gives such a history.

**Could all alternatives fail together?** Return to the original order. Use B.1.1 §4.4 to mark what would have to come **before D** in any such failure.

1. Mark the required predecessors of D. For every marked event, mark its required predecessors too.
2. Whenever all prerequisites for one alternative are marked, even if it needs none, mark its end. Without an end the alternative would work, so the assumed failure is impossible. Repeat both rules until no mark can be added or failure proves impossible.
3. Marking D itself would put D before D. This too rules out failure. Otherwise put all marked events first, then D, then the rest, respecting precedence within each group. Every predecessor needed in the first group is there, as is every predecessor of D. At D each alternative lacks a prerequisite or has already ended. This constructs a permitted sequence with a gap.

**Which extra precedence could close the gap?** Try adding just X before Y, keeping the events and conditions of use fixed. Reject changes that create a cycle. If Y is neither D nor marked, the same first group still works. Y can go after D, and if X is also in the last group it can go before Y there. If Y is D or marked, any gap now requires X before D. Mark X and continue. The change closes the gap exactly when this rules out failure. If the marks settle without contradiction, the new first group gives a gap as before.

When a gap is possible and you have many proposals, let S be the final set of marks in the original gap test. Let T consist of those events X for which marking X as well and applying the same rules leads to a contradiction. For feasible single changes,

`X before Y closes every gap  ⇔  X ∈ T and Y ∈ S ∪ {D}.`

Compute the answer just once per proposed X. Retest a combination as a whole. Two changes that do nothing separately could complete the prerequisites together.

**Can the participant choose a usable alternative?** Suppose the participant must name one at D. Take what they can tell about the order by then. If this adds only known precedences, add them and check that a history still exists. A particular alternative is assured exactly when the resulting order forces every prerequisite before D and D before any end of its use. Look for a chain in the required direction for each comparison. If a chain is missing, imposing the reverse order creates no cycle and gives a history in which this alternative fails. Repeat for each distinguishable state of information, including what the participant could learn from silence. A different state can permit a different choice. Where several orders still fit the same information, one choice must work across them all (C.27.RTA §§4.3–4.4).

**What could we order in advance to make one alternative dependable?** Suppose we have to name it now and may require one more event to precede another. Use only the order we can already enforce or count on at that choice. For each alternative list the missing chains just identified. To supply a missing chain from P to Q, work back from using the added link X before Y. X must be P or already follow P. Y must be Q or already precede Q. Every new chain must cross the added link. Try a common X and a common Y for all the missing chains of that alternative. Check that the added precedence can be enforced and creates no cycle. Then joining the old chains with that link supplies every missing comparison. No addition is needed if none is missing.

When could we guarantee that some alternative works and still be unable to name one? See the change of reports in §5.

**Back to the work.** For several required points with independently usable evidence, apply the test to each group in B.1.3 §4.5. A gap in any one defeats the promise. If durations, shared resources or other constraints exclude some sequences, a guarantee over the larger set still holds for the feasible ones. Check feasibility before promising delivery or using a proposed gap to refute it (A.22.CGUS). For missing events, ties or several possible ways to end use, establish the applicable cases first.

**Can we prevent the gap while planning?** From a possible gap at D, work back to the earlier choice that could still change the order. Try bringing a missing receipt or clearance forward, delaying a withdrawal or moving the decision itself if the deadline permits. Test the proposed change against every order it would still allow (§2.1). Trace the proposed change to whoever can enforce that order. Allow time for the forecast to reach them and for the revision to take effect. Apply the same availability test at this earlier decision with the grounds for the forecast. After a revision, recover the order again, including work set in motion by the proposal (C.43 §4.1.1). To establish who actually used a report, follow the work (A.22 §4.5).

**What if the decision follows the first k reports?** The count now constrains the order. Take n reports received one at a time. As above, allow exactly the orders respecting required precedence. List the reports that must be in the first k as I and those that must still be outstanding as O. Can the first k reports in one permitted order include all of I and none of O?

* Mark I and all their predecessors as needed early (L). Mark O and all their successors as needed late (U). Count each report once in each set.
* A suitable order exists exactly when `L ∩ U = ∅` and `|L| ≤ k ≤ n − |U|`. The marks are necessary. For sufficiency list L first, then the unmarked reports, then U, respecting precedence within each group. No required predecessor of an early report lies outside L. No required successor of a late one lies outside U.

For a particular report, putting only its required predecessors before it gives its earliest position. Leaving only its required successors after it gives its latest. Thus a report with p predecessors and s successors can first arrive at position `p + 1` and must arrive by `n − s`. Count all indirect dependencies too. Use these bounds to decide when to select a parent ([B.1.5.RS §4.3](08-b-1-5-rs---evaluate-a-method-replacement-in-its-encompassing.md#b15rs43---compare-the-contribution-under-those-conditions)). For two claims about the same stream see [B.1.5.RS §5.5](08-b-1-5-rs---evaluate-a-method-replacement-in-its-encompassing.md#b15rs55---which-parent-can-we-keep-when-the-reports-arrive-in-a-different-order).

**Do several such accounts fit one order?** Start each report with possible positions 1 through n. Each claim “among the first k” caps its latest position at k. Each “still missing after k” raises its earliest to at least k + 1. Along each required precedence, raise the later report’s earliest position to at least one past the earlier report’s, working forwards. Working backwards, lower the earlier report’s latest position to at most one before the later report’s. An empty interval rules out the account.

Fill positions in turn. Among remaining reports whose earliest position has been reached, take one with the smallest latest position. The account is impossible if none is available or an unplaced report is overdue. To see why, temporarily set precedence aside. In any list that fits the adjusted intervals and agrees with the choices so far, exchange the chosen report with the one in the current position. Both can go here. The displaced report can go at least as late as the chosen one, so both still fit. Thus the procedure fills all positions if the intervals permit it. It also respects precedence. Any predecessor still missing when we choose a report would have reached its earliest position already and would have a strictly earlier limit. We would have taken it or another report with an earlier limit first.

Use this test for joint claims about one fixed stream. These positions count receipts. A deadline in clock time needs a separate calculation. As in the gap test, check that any order used as a counterexample is feasible. If the first decision changes which reports can arrive, follow its consequences before setting bounds on later choices.

#### B.1.4:2.2 - Where Stronger Claims Go

| Claim | Pattern to use |
| --- | --- |
| Method as semantic way of doing | `A.3.1` |
| Method-description membership or a description-use question | `A.3.2` defines membership and description boundaries. For SOPs, code or simulator configurations, use A.3.2 when the question is whether the identified episteme has an admitted Method as its exact EntityOfConcern and makes a substantive claim about it as a way of doing; representation form alone does not select the branch. Use the applicable subject or publication pattern for another claim. |
| Work plan | `A.15.2` |
| Dated work occurrence, performed episode, or evidence that work happened | `A.15.1` |
| Work-resource roll-up, spent resource, cost, effort, energy, material, or comparable ledger | `B.1.6` |
| Episteme identity and historical continuity between distinct epistemes | `C.2.1`; aggregate only identities and an already obtaining `EpistemeEditionRelation` when the bounded use needs their chronology |
| Proper `PhaseOf`, portion, membership, or other parthood relation for a non-Work carrier | `A.14`, `B.1`, and `C.13` as appropriate; Work temporal and part relations remain with `A.15.1` |
| Holon delimitation or boundary-crossing relation | `A.1`, `B.1`, `A.12`, `A.3.4`, or the pattern that defines the relation |
| Bounded change under conditions | `A.3.4` |
| Whole reidentification, emergence-family wording, MHT, MET, MFT, synergy, or metric-mirage wording | Use `B.2.P` when emergence-family wording hides the claim kind. If a whole-reidentification question remains, including one raised by an autonomy or capability change, use `B.2`; `B.2.2` and `B.2.3` handle System and Episteme result recognition, and `B.2.4` is the capability/functioning decision bridge. Use `B.2.5` separately for a two-sided supervisor-subholon feedback claim, whether or not whole reidentification is current. |
| Architecture structural view or selected structure | `C.30.ASV`, `A.22`, or the pattern that defines or tests the architecture claim |
| Mathematical order, graph, algebraic notation, graph path or morphism used as expression | Use the applicable mathematical or subject rule directly when it supplies the result. Use `C.29` for a separate unresolved representation-choice, transfer or reliance question. Use `E.18` when its selected transformation-flow structure is the subject, and `E.18.2` for a mathematical description of that TFS or a selected TFS network. |

### B.1.4:3 - Optional Operator Notation

`Gamma_ctx` and `Gamma_time` are optional notation for a selected aggregation operation and its result. A specification may state such an application without claiming that its result has already been computed.

```text
Gamma_ctx(selectedInputs, combiningRule, orderSpec, joinOrIndependenceConditions?)
  -> contextual aggregation result

Gamma_time(selectedTemporalInputs, combiningRule, temporalReference, timeWindow, coverageAndOverlapPolicy)
  -> temporal aggregation result
```

The notation expresses the selected operation; it supplies no default combining rule. Temporal inputs retain the values and temporal facts consumed by that rule. An optional account can provide the argument values and describe the result. Establish the represented objects and relations under their patterns, and check the operation's conditions before relying on that result.

Keep an ordinary statement about who prepared the aggregation ordinary. If the use asserts one dated sequencing, combining, measuring or auditing Work, recover the performer's A.13 core and admit the Work independently under A.15.1. Use A.3.4 for a separate transformation claim, B.1.6 for resource aggregation, and A.10 to recover provenance and bounded reliance on independently established results. Writing the record does not identify its writer as the transformer of the EntityOfConcern.

### B.1.4:4 - Admissible Checks

For a contextual order rule, specify how a user will select the positions and their relations. For a claim about a particular aggregate, apply that rule to the corresponding values:

- the ordering relations are specified and, for a particular aggregate, the relations used are identified by value;
- the `OrderSpec` is declared as total order, partial order, or another named relation;
- independence, branch, or join conditions are named when parallel factors are used;
- the claim identifies its included inputs, combining rule, result or result specification, ClaimScope when needed, and admissible use; any holon-boundary crossing it uses has its relation basis;
- method, method-description, work, transformation, and resource claims use the patterns that define or test them.

For a temporal rule, establish how its user can determine the bearers, intervals and relevant window. To assess an actual aggregate, apply the rule to the available evidence:

- the rule states which intervals and bearers or occurrences qualify, or a particular application identifies them; a proper-phase claim additionally preserves one carrier's identity under its rule;
- a reference and any conversion make the times comparable, and the rule for selecting the window or its actual bounds are available as the claim requires;
- the selected combining rule and coverage/overlap policy hold; handle allowed overlaps and gaps as that rule requires, or narrow the use;
- a changed identity is represented as a distinct input when appropriate, rather than hidden as another phase of the same carrier;
- work-resource claims use `B.1.6`; positive temporal-aspect claims use `C.27.TA`, while a separate temporal-claim adequacy question uses `C.27`. For continued use of earlier evidence see `B.3.4`. Use `G.11` for refresh of a shipped pack or related result and `A.10` for provenance and reliance.

**B.1 invariant carry-through.** Apply an algebraic law only when the recovered relation and operator justify it. A unique prediction needs one value across all admitted orders, joins and choices or a further condition selecting it. Otherwise retain the supported alternatives. A bound can still settle a question across them (§2.1). An order structure can itself be the requested result.

Before promising execution, establish feasibility. A delivery guarantee also requires timely completion under the covered choices and a feasible rule for any choices entrusted to the performer. To refute the guarantee with an adverse order, establish that it can occur (§2.1).

Temporal aggregation follows its selected rule, temporal reference, coverage and overlap policy; one-carrier continuity is additionally required by the proper-phase profile.

A repeated designation creates no additional occurrence or relation by itself; retain distinct occurrences and ordered positions when the claim distinguishes them. State any singleton or idempotence law for the operator.

Weakest-link and monotonicity claims name the characteristic and model being bounded or improved; an aggregation record alone establishes no performance, safety or assurance result.

#### B.1.4:4.1 - Aggregation obligations

| Obligation | What must be named | Why it matters |
| --- | --- | --- |
| Independence and joins | Specify how to establish the relations and joins that allow branches to be combined. For an actual aggregate, identify those used. | Prevents an ordered aggregate from treating dependent branches as independent evidence or work. |
| Order specification | Total order, partial order, precedence relation, or another named relation over the selected positions. | Keeps order-sensitive claims from being read as unordered collection claims. |
| Decisive dependency relation | For a weakest-link claim, name the relation that makes one position, delay or missing step decisive for the aggregate use. | Keeps that claim dependent on its model and relation. |
| Bearer identity and phase continuity | State how the rule identifies a temporal input's bearer. For an actual aggregate identify the bearers included. For the proper-phase profile, state which carrier remains the same and under which identity rule. | Keeps separate occurrences distinguishable and prevents a phase account from hiding identity change. |
| Temporal coverage | State how to choose a common reference and window, identify intervals or phases, and combine them for coverage and overlap. Use the values for the period concerned when reporting its coverage. | Distinguishes covered time from elapsed span and exposes how gaps and overlaps affect the result. |
| Chronological discipline | State whether the claim uses chronological, logical, publication or performed-work order, and the correspondence needed when more than one is used. | Keeps a document sequence, argument sequence and work occurrence sequence from substituting for one another. |
| Monotone characteristic | For a monotonicity claim, name the characteristic, comparison and model under which adding inputs preserves or improves the result. | Blocks generic monotonicity claims over an unspecified aggregate. |

### B.1.4:5 - Archetypal Grounding (Worked Slices)

**Manufacturing sequence.** A frame is prepared, welded, inspected, painted and packed. For a planning or comparison question, specify the selected steps, precedence, any joins used and the required result. That order specification can be the sufficient B.1.4 result. Shop-floor Work occurrences use `A.15.1`; energy and material roll-ups use `B.1.6`; a changed frame state uses `A.3.4`.

**Paper edition history.** When draft, reviewed and camera-ready texts change claim content, EntityOfConcern or effective ReferenceScheme, C.2.1 identifies distinct epistemes and tests each claimed `EpistemeEditionRelation` independently. B.1.4 can return a bounded chronology over those identities, obtaining relations and relevant applicability or publication windows. The editions retain their distinct identities. If one unchanged episteme is needed over a proper interval, A.14 `PhaseOf` states that restriction. For continued use of evidence, provenance, refresh of related results and publication, see `B.3.4`, `A.10`, `G.11` and `E.17` respectively. Chronology establishes none of these.

**Cross-regime evidence window.** A dashboard combines observations from two operating regimes. Identify the observation sets, their subject populations or carriers, temporal reference and aggregation window. Choose the operation and the claim it is meant to support. Under `C.16`, establish the measurement meanings, specification, scale and unit semantics, model/calibration conditions and population or time basis needed for direct comparability.

Any cross-basis conversion or comparison retains its operation rule and loss or uncertainty conditions. Use `C.29` when a separate mathematical correspondence or reliance question remains. If the required compatibility is unestablished, retain separate results or narrow the claim rather than pool them as one supported aggregate.

**Order-dependent calculation.** Under §2.1, start with `x = 1` and combine `f(x) = x + 1` and `g(x) = 2x` by sequential application. Applying f then g gives `g(f(1)) = 4`. Applying g then f gives `f(g(1)) = 3`. An OrderSpec permitting both orders suffices to predict at least 3. Neither one answer nor independence follows. Here an exact reading of the result identifies the order. Now let `g(x) = x + 2`. Both orders give 4. The same reading leaves open which intermediate value occurred.

**Work-interval aggregate.** In this constructed case, independently admitted Work occurrences W1 and W2 occupy `[0,2)` and `[3,5)` hours under one declared clock reference, within window `[0,5)`. For covered time, take the union `[0,2) ∪ [3,5)`: its duration is 4 hours. For elapsed span from first start to last end, take the convex hull `[0,5)`: its duration is 5 hours, including the gap. These are different warranted answers to different questions, following the A.15.1:9.1 Work-interval profile.

The overlap rule in §2.1 would still count each covered instant once if the intervals overlapped. W1 and W2 keep their separate identities. Computing their span needs no common Work or `PhaseOf` relation. If W2 moves to `[4,6)` and the window includes both occurrences in full, coverage remains four hours. The work now ends too late for a deadline at hour five. Only the second schedule misses it if completion at five counts.

**Can we use a report through a change of supplier?** One report is usable from the start until withdrawal W. The team needs a report at release decision D. A new supplier’s report on the same test is issued before W. It becomes usable on receipt R and stays usable. Receipt follows issue. Apply the gap test in §2.1. With just these constraints, failure forces W and hence issue before D. Receipt can still follow D. Even requiring issue before D leaves this gap. Securing receipt before W closes it. Now a gap would force R before D and the new report would work. Yet D could precede R, leaving only the old report, or follow W, leaving only the new one. A reviewer who must name one report at D and cannot distinguish these cases can still be wrong. Knowing whether receipt has occurred suffices here. If it has, cite the new report. Otherwise the old one still holds.

### B.1.4:5.1 - Bias-Annotation

| Bias risk | Failure | Mitigation |
| --- | --- | --- |
| Notation becomes ontology | `Gamma_ctx`, `Gamma_time`, graph, or algebra wording is treated as the in-life object or relation. | Recover the ordered or temporal relation first, then treat notation as a selected expression. |
| Sequence becomes work | A method order, plan order, document order, or performed-work history is treated as the same thing. | Name the claim and use the applicable method, description, work-plan, dated-Work, or evidence pattern. |
| Phase becomes level | A phase label is used as a change of System composition or the appearance of a new whole. | Recover the subject first: C.2.1 identity/edition law for an episteme, A.15.1 for Work, or the carrier's identity rule and proper `PhaseOf` for another enduring individual. Open whole reidentification only when that question remains current. |
| Coverage becomes authority | A complete-looking timeline is treated as sufficient evidence or currentness. | Use the applicable evidence, source-currentness, and temporal-adequacy patterns when those claims are current. |

### B.1.4:6 - Conformance Checklist

| ID | Requirement | Purpose |
| --- | --- | --- |
| CC-B1.4-1 | The specification identifies its subject, inclusion and combining rules, required result, aggregation mode and admissible use, with ClaimScope and temporal reference or window where relevant. A result computed under it identifies the inputs and relations used. | Makes the aggregation usable without requiring a separate record when an ordinary answer suffices. |
| CC-B1.4-2 | An order rule specifies the relation and OrderSpec. A temporal rule specifies which intervals and bearers qualify and how to apply the temporal reference and TimeWindow. An application grounds the particular relations or intervals it uses. An actual proper-phase claim also establishes one-carrier identity and the phase relations. | Keeps order, temporal aggregation and proper-phase claims distinguishable. |
| CC-B1.4-3 | Independence, join, coverage, and overlap-policy conditions are present when the claim uses them. | Keeps local composition reviewable. |
| CC-B1.4-4 | Method, method-description, work-plan, work-occurrence, work-resource, transformation, and whole-reidentification claims use the patterns that define or test them. | Prevents B.1.4 from absorbing neighboring objects. |
| CC-B1.4-5 | Mathematical notation is treated as a selected lens or expression, not as the in-life object or relation. | Keeps `Gamma_ctx`, `Gamma_time`, graph, and algebra language bounded. |
| CC-B1.4-6 | Use stays within the established operation, identity and coverage conditions. For an execution claim, establish the feasibility it requires. A guarantee of delivery also covers timely completion under the promised conditions. When a condition remains open, give any requested conclusion warranted across the admitted cases. Narrow or withhold the part that depends on the missing distinction; use the subject pattern for a distinct identity, change or whole-reidentification question. | Preserves stops without requiring a stronger claim merely to finish an ordinary aggregate. |

### B.1.4:7 - Common Anti-Patterns and How to Avoid Them

| Overread | Repair |
| --- | --- |
| A sequence is treated as physical parthood. | Recover ordered relation refs and use contextual aggregation; use part-whole patterns only for part-whole claims. |
| A phase label is treated as a change in the scale of System composition. | Recover the carrier identity and phase relation. If a clear whole-reidentification question remains, use `B.2` directly; use `B.2.P` first only when emergence-family wording hides the claim kind. |
| A planning order is treated as performed work. | Use `A.15.2` for work plan and `A.15.1` for dated work occurrence. |
| A resource total is inferred from temporal coverage without its resource-accounting rule. | Establish the resource claim under `B.1.6`. One account may state both the independently supported temporal and resource results. |
| A diagram or table substitutes for the independently represented object or relation. | Establish that subject and the representation correspondence. A diagram or table may present or return the aggregate result; its form alone establishes neither the represented facts nor their identity. |

### B.1.4:8 - Consequences

The practitioner obtains the aggregation specification or result needed by the receiving use, with its rule and conditions recoverable in a sufficient ordinary explanation or an inspectable account. `Gamma_ctx` and `Gamma_time` remain optional expressions. Recovering the inputs and conditions takes work, but makes the result distinguishable from claims about performed Work, resources, transformation and whole reidentification.

### B.1.4:8.1 - Rationale

One continuing carrier can supply proper phases (A.14). Separate Work occurrences (A.15.1) or observations can supply intervals without a common carrier. Episteme histories depend on C.2.1 identity and edition relations. Each temporal aggregate needs the corresponding temporal facts (C.27.TA).

An order structure can be the result or an input to a further calculation. When design-time order and run-time history both matter, establish the correspondence between them. Keep one or several accounts as the use requires.

### B.1.4:8.2 - SoTA-Echoing

For Work intervals, A.15.1:9.1 distinguishes union for coverage from convex hull for elapsed span. C.27.TA:0 and :4.2 supply the bearer, time reference and interval. With the same total duration of covered time, a longer gap can delay completion past a deadline (§§2.1 and 5). Likewise a partial order may answer one question while leaving the numerical result of applying the operations open.

The gap test in §2.1 uses two established results. A history up to a decision contains every predecessor of each event it includes, the **consistent cut** condition of [Mittal et al., §2](https://users.ece.utexas.edu/~garg/dist/ipdps04.pdf#page=5). The implications can be applied by forward chaining as in [Dowling and Gallier](https://www.sciencedirect.com/science/article/pii/0743106684900141). The extra implication from all prerequisites to withdrawal follows here from **assuming failure**. It would be wrong as a claim about normal operation.

For a fixed count, the proof of [Amarilli et al., Lemma 21](https://pierre.senellart.com/publications/amarilli2019computing.pdf#page=12) uses the same property of prefixes closed under predecessors. The two sets of marks suffice for one count. For several counts, §2.1 adapts [precedence constraints and earliest deadlines](https://people.cs.pitt.edu/~melhem/courses/3530/L1.pdf#page=5) to one position per report. The exchange argument establishes feasibility for these position intervals.

Revisit the rule when the question, input identities, time reference, relations or law of combination change. The derivations give conditional results. The examples show how to identify the events, orders and windows. Empirical comparisons of notations require their own evidence.

### B.1.4:9 - Relations

- Builds on `B.1`, `A.14`, and `C.13` for part-whole, phase, and constructive grounding discipline.
- Coordinates with `C.2.1` for episteme identities and independently obtaining edition relations; with `A.3.1`, `A.3.2`, `A.15.2`, and `A.15.1` for method, method description, work plan, dated work occurrence, and Work-temporal relations.
- Coordinates with `B.1.6` for work-resource aggregation.
- Coordinates with `A.3.4` for transformation. Use `B.2` directly for a clear whole-reidentification question; use `B.2.P` first only when emergence-family wording hides the claim kind. The relevant subject pattern defines or constrains the recovered claim.
- Coordinates with `C.27.TA` for positive temporal-aspect facts and `C.27` for a separate temporal-claim adequacy question. Use `C.29` when mathematical representation-choice, transfer or reliance remains unresolved. `E.18` governs a selected transformation-flow structure; `E.18.2` governs its mathematical description or that of a selected TFS network.

### B.1.4:End
