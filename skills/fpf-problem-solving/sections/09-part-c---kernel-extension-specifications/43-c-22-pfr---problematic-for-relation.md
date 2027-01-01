## C.22.PFR - Problematic-For Relation

> **Type:** Conceptual (C)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain name.** Actual problem.

### C.22.PFR:1 - Problem frame

**Use this when.** Use this pattern when an actual condition may be adverse for one entity and use, and a receiving claim needs to distinguish the actual Problem from a signal, criterion description, evaluation, assessment claim, ProblemCard, or claim that no suitable method is currently known.

**First useful move.** Start with the situation at issue, even if nobody has complained. Identify who or what could be worse off and in which activity. Trace how the situation could hinder that activity. Check what the activity depended on at the time and which rules, undertakings or prohibitions applied. Trace what actually happened. To state the relation precisely, name the actual condition and the test that classifies it as adverse or otherwise (the predicate). Identify the affected entity, the scope of the test and the time it applied. If you have only a signal or a proposed criterion, use C.22.2 §2.1. If the condition falls on the adverse side of that applicable predicate, say plainly: "This condition is a problem for this entity in this scope." Expose a PFR occurrence only when another claim needs that Problem identity.

**What goes wrong if missed.** A card or evaluation result is allowed to create a Problem; the same criterion is applied to the wrong entity or scope; a new description edition creates a false new Problem; or one continuously adverse episode is split every time evidence is sampled. Conversely, two adverse episodes separated by actual non-adverse behavior collapse into one occurrence.

**What this buys.** Actual Problems can exist before discovery, can be referenced while still ongoing, and can be distinguished across repeated adverse episodes. One applicability relation supplies the predicate, problem-for entity, claim scope, and declared criterion-applicability window used by PFR; its actual occurrence extent is separately derived from uninterrupted obtaining. Measurements, evaluations, evidence, claims, cards, and method search remain available without becoming Problem identity.

**When the work succeeded, what was missing?** A customer may have received the right result while the team lacked a required way to check it independently. Ask separately what was delivered, what had to be possible for whom at the relevant choice, and what the available evidence can establish. To claim a loss, establish earlier availability under comparable conditions. To claim a loss of skill, account for changes in access, authority and assistance ([A.2.2:2.1](../05-part-a---kernel-architecture-cluster/10-a-2-2---system-capability-conditions-measures-and-fit.md#a2221---method-relative-capability-the-structure-the-holder-can-use)). If the team needs to be ready now, check what it can do with the information, means and authority available today. A gap in that ability can already matter before any order fails. A forecast of a future failure has different grounds (§4.6).

**Battery example.** A technician needs to know whether a vehicle may be released for its intended start. Recover the release rule, its battery and load conditions, and what the available reading establishes under those conditions. A bound wholly below the permitted voltage can settle that decision. A different question arises if a service history must identify the particular low-voltage episode. That use needs an actual voltage-state relation with defined participants, conditions of occurrence and temporal identity. The reading, alarm and report can support the claim about the battery. The formal PFR occurrence remains unresolved while those grounds are missing.

Once such a governor exists, the applicability relation can connect its selected voltage predicate to the vehicle, intended-start `U.ClaimScope`, and declared criterion-applicability window. Finding a way to recharge the battery leaves its voltage unchanged.

**Use another pattern when.** Use `C.22.2` when the current object is a problem-side card, signal, hypothesis, forecast, scenario, anticipated-condition claim, or reviewable formulation rather than an actual PFR.

Use `C.27` when a rate, rhythm, recovery, or regime claim matters to an explanation or a choice, `C.28` when causal support is at issue, or the direct forecast, scenario, counterfactual, or anticipated-condition governor when that claim is current.

Use the selected A.19 comparison, `G.4` acceptance, state, gate, or measurement pattern when the current question is how to evaluate or support the adverse predicate.

Use `E.18.1`, `E.23`, and the direct NQD or OEE patterns for repeated problematization, search, work, evaluation, and continuation.

### C.22.PFR:2 - Problem

An actual Problem depends on an actual condition and on a criterion that applies to one entity, scope, and interval. It is neither a record nor a free-standing quality label. The relation obtains when the condition is on the adverse side of that applicable predicate.

FPF needs one identity for this dependent evaluative relation without copying values defined by `ProblemCriterionApplicabilityRelation` into additional writable PFR slots. It also needs to distinguish continuous adverse episodes from repeated episodes without inferring a recovery from missing observations or evidence.

### C.22.PFR:3 - Forces

| Force | Tension |
|---|---|
| Actuality vs discoverability | A Problem can obtain before anyone evaluates, notices, describes, or publishes it. |
| Readable problem talk vs typed dependence | Practitioners need a direct sentence, while load-bearing use needs exact condition and applicability occurrences. |
| One applicability relation vs duplicated participants | Predicate, problem-for entity, claim scope, and declared criterion-applicability window are useful independently of PFR but must not be writable both as applicability-relation participants and as PFR participants; the applicability occurrence extent remains derived. |
| Continuous identity vs repeated episodes | One adverse episode may receive many assessments; the same participants may also stand in later adverse episodes after a real recovery. |
| Open episode use vs final interval | Current work needs to reference a Problem before the adverse episode has ended. |
| Predicate truth vs epistemic support | Evaluation and evidence support claims about adverse truth but do not make the world-side dependent relation obtain. |
| Solvability vs Problem actuality | What had to be available? Obtaining a usable method can itself make the performer ready. The fault the performer can now repair may still be present. |
| Anticipated-condition claim vs actual occurrence | A useful forecast, scenario, or hazard card can describe a possible condition before any actual-condition relation obtains. |

### C.22.PFR:4 - Solution

Model an actual Problem as one obtaining `ProblematicForRelation`, a dependent evaluative `U.Relation` between exactly two relation occurrences: the actual condition and the applicability of a characteristic-space predicate.

#### C.22.PFR:4.1 - Use one criterion-applicability relation

`CharacteristicSpacePredicate` is a by-value predicate used by an A.19 comparison, acceptance, state, gate, or other direct consumer. It is not a new U-kind, publication record, description edition, or comparison result. Its meaning is recoverable from the declared characteristic-space coordinates, scales, normalization or bridge values, operator, cut or band, polarity, and the selected direct consumer's governed comparator, admissibility, and predicate-use semantics.

A performed evaluation remains `U.Work`; its result episteme and evidential-support relations remain separately governed, and none of these constitutes predicate meaning.

Before testing adversity, identify the characteristic the predicate compares, how the actual condition supplies its value and why it bears on this entity and use. The predicate carries one `ConditionToPredicateInputRule` as part of its semantics:

- **Direct input:** the actual-condition participant is already a governed characteristic-assignment or state relation whose subject pattern exposes the exact characteristic-space coordinate, scale, and value used by the predicate.
- **Projected input:** when that relation does not itself expose the needed point, the rule cites one exact governed projection or bridge, its source relation kind and participant positions, target characteristic space, coordinate and scale, and the direct relation or predicate connecting that input to the problem-for entity and receiving use.

Establish which input the rule takes from the actual condition and how it relates to the affected entity. A reference to the condition alone leaves that connection open. The evidence may bound the input closely enough to decide the comparison (§4.3). When two projections are plausible, the rule names the selected one; identify the nearest inadmissible alternative only when one fails the declared input or problem-for-link conditions. `ConditionToPredicateInputRule` is a pattern-local by-value rule inside `CharacteristicSpacePredicate`; it is not a U-kind, relation occurrence, evaluation result, or copied PFR field.

The F.18 NameCard identifies the applicability relation kind.

```text
NameCard:
  NameCardId: NC-PROBLEM-CRITERION-APPLICABILITY-RELATION
  GovernedValueRef: ProblemCriterionApplicabilityRelation under C.22.PFR
  SubjectPatternLocator: C.22.PFR
  ReferenceScheme: FPFCoreReferenceScheme
  LocalSenseRef: obtaining relation saying that one characteristic-space predicate currently governs one exact problem-for entity and claim scope under one declared criterion-applicability window, independently of whether an actual condition presently satisfies the adverse predicate; repeated occurrences with the same four participants are distinguished by maximal continuous actual applicability
  TechLabel: ProblemCriterionApplicabilityRelation
  PlainLabel: problem-criterion applicability
  CandidateSet: ProblemCriterionApplicabilityRelation; CriterionApplicabilityRelation; ProblemCriterionUseRelation; ApplicableProblemCriterion
  RejectedCandidates: CriterionApplicabilityRelation overclaims a universal criterion ontology; ProblemCriterionUseRelation hides obtaining applicability behind use wording; ApplicableProblemCriterion turns a relation into an adjective-headed value
  SelectionRationale: preserve distinct applicability occurrences for different exact entities, scopes, or declared windows and after actual loss and restoration of applicability, without making a predicate-description edition identity-bearing
  PublicRowStatus: pending
  LineageEntries: replaces description-edition and generic criterion-use identity proposals
  RefreshCondition: reopen if the four fixed participants plus maximal continuous actual applicability cannot distinguish applicability occurrences, or if the direct rule no longer separates criterion governance from adverse-condition satisfaction
```

Use one individuable dependent `U.Relation` for applicability:

```text
ProblemCriterionApplicabilityRelation:
  ProblemCriterionPredicateSlot: CharacteristicSpacePredicate, byValue
  ProblemForEntitySlot: U.Entity, byRef with an exact local ValueKind
  PredicateClaimScopeSlot: U.ClaimScope, byValue
  DeclaredCriterionApplicabilityWindowSlot: DeclaredCriterionApplicabilityWindow, byValue; use an explicit unbounded value when no finite bound is intended
```

This relation states that one exact predicate currently governs one exact entity and claim scope under one declared criterion-applicability window. Its direct applicability predicate is satisfied while that criterion remains selected and governing for that entity, scope, and window; it does not ask whether any actual condition is presently on the adverse side. The applicability occurrence can therefore continue across adverse, non-adverse, and later adverse condition intervals.

It ceases when the criterion is withdrawn or replaced for that use, the entity or claim scope changes, the declared window no longer covers the use, or another direct applicability condition fails. One occurrence is identified by the four fixed participants plus the maximal continuous period of actual applicability. Changing a participant yields another occurrence; actual loss and later restoration of applicability yields distinct occurrences even when all four participants stay fixed.

A new description or medium leaves the occurrence intact if the same predicate still applies. Two predicates may agree on all current assignments and differ on a permitted reassignment. Assessment windows, evidence-relevance intervals, description editions, claim-currentness windows, and adverse-truth intervals remain with their own claims and relations.

A semantic predicate change selects a different predicate participant; it is not an edition-only repair. If the new predicate replaces the old predicate for the same use and the old applicability therefore ceases, the old applicability occurrence ends and a new occurrence begins only if the new predicate applies. Any PFR still obtaining under the old criterion ends when its applicability ceases, and another PFR can begin under the new occurrence when adverse truth obtains.

If both predicates remain applicable, two applicability occurrences may coexist; a new criterion description alone does not prove replacement or cessation.

#### C.22.PFR:4.2 - Keep the PFR signature reduced to two participants

The F.18 NameCard identifies the dependent evaluative relation kind.

```text
NameCard:
  NameCardId: NC-PROBLEMATIC-FOR-RELATION
  GovernedValueRef: ProblematicForRelation under C.22.PFR
  SubjectPatternLocator: C.22.PFR
  ReferenceScheme: FPFCoreReferenceScheme
  LocalSenseRef: actual dependent evaluative relation with one actual-condition relation occurrence and one problem-criterion-applicability relation occurrence as its only non-derived participants, individuated by those participants plus the actual inception of each maximal continuous adverse episode
  TechLabel: ProblematicForRelation
  PlainLabel: actual problem
  CandidateSet: ProblematicForRelation; AdverseCriterionAssessmentRelation; ProblemUseRelation; ProblemRelation; ProblemSituationRelation
  RejectedCandidates: AdverseCriterionAssessmentRelation omits the problem-for relation; ProblemUseRelation hides the actual adverse condition; ProblemRelation hides criterion applicability; ProblemSituationRelation falsely requires situation
  SelectionRationale: make ordinary Problem recoverable without copying applicability participants and distinguish repeated adverse episodes without requiring a universal adverse-evaluation relation occurrence
  PublicRowStatus: pending
  LineageEntries: situation-first, card-as-world, bearer-duplicating, and description-edition identity proposals retired
  RefreshCondition: reopen if participant references plus actual adverse inception cannot keep one stable occurrence reference through closure or distinguish later adverse episodes, or if the predicate's condition-to-input rule no longer yields one unambiguous characteristic point and problem-for link
```

The obtaining `ProblematicForRelation` occurrence is the actual Problem. A `ProblemCard`, criterion description, assessment claim or local Plain label may describe or designate it without supplying a second world-side problem identity.

The complete non-derived participant set is:

```text
ProblematicForRelation:
  ActualConditionRelationSlot: U.Relation, byRef
  ProblemCriterionApplicabilityRelationSlot: U.Relation, byRef
```

The first reference resolves to the exact obtaining relation that constitutes the actual condition under its direct pattern. The second resolves to the exact obtaining applicability relation from C.22.PFR:4.1.

PFR has no separately writable condition-bearer, predicate, problem-for-entity, claim-scope, applicability-window, assessment-window, or description-edition slot. The actual-condition relation fixes its condition participants, and the applicability relation fixes the predicate, problem-for entity, claim scope, and declared applicability window. Assessment windows and description editions remain with their own claims. A readable claim projects the applicability values from that participant:

```text
PFR.problemCriterionPredicate
  := PFR.problemCriterionApplicabilityRelation.problemCriterionPredicate
PFR.problemForEntity
  := PFR.problemCriterionApplicabilityRelation.problemForEntity
PFR.predicateClaimScope
  := PFR.problemCriterionApplicabilityRelation.predicateClaimScope
PFR.declaredCriterionApplicabilityWindow
  := PFR.problemCriterionApplicabilityRelation.declaredCriterionApplicabilityWindow
PFR.problemCriterionApplicabilityExtent
  := maximal continuous obtaining extent of PFR.problemCriterionApplicabilityRelation
```

This is a derivation from one participant, not a consistency check between copies.

#### C.22.PFR:4.3 - Use predicate truth as the obtaining condition

`ProblematicForRelation` obtains exactly when all three conditions hold:

1. The exact `ActualConditionRelation` obtains under its direct pattern.
2. The exact `ProblemCriterionApplicabilityRelation` obtains because its criterion remains governing for the exact entity and claim scope under the declared criterion-applicability window, independently of whether the actual condition is adverse.
3. For the actual-condition participant, the predicate's exact `ConditionToPredicateInputRule` must yield the declared characteristic-space point or value and the direct link to the problem-for entity and use; that point falls on the adverse side under the selected scale, comparator, cut or band, polarity, and admissibility semantics.

The selected direct consumer identifies the input through the declared assignment or projection and supplies the comparator and admissibility rules. The actual value determines which side of the criterion obtains. An evaluation supplies grounds for a claim about that value or about the comparison.

To establish the side of the criterion from incomplete evidence, first establish the condition, the applicability of the criterion to this entity and use at the time in question, and at least one input value compatible with the evidence. If all compatible values fall on the adverse side, the evidence establishes adversity at that time. If all fall outside it, the evidence rules it out there. One feasible value on each side leaves the comparison open. A bound wholly on one side can settle the question. A bound extending to both sides may include unattainable values. When no value fits the evidence, revisit the observations and their interpretation (C.16.IR:4.4). The time at which adversity is established can lie inside an episode whose start or end is still unknown. The two obtaining relations in §4.2 remain the PFR participants. Measurements and evaluation outcomes can support assertions about them and about adversity.

A Problem can therefore obtain unnoticed. Later detection can involve work, evidence, and claims about the already obtaining relation; it does not create retroactive actuality.

When an account asserts a particular dated evaluation `U.Work`, recover its actual performer `U.System` through A.13, independently admit the Work under A.15.1, and name the `U.Method` actually followed. Name any declared A.6.1 operation application separately when its returned-value binding is claimed.

Add F.6 only when the evaluation account or a receiving use expressly consumes precise assignment-bound attribution through the same obtaining A.13 assignment; missing or failed F.6 attribution alone leaves the evaluation Work intact while its independent A.13/A.15.1 grounds still hold. A short PFR explanation may omit an assignment identifier that no later claim uses.

That Work may return the separate evaluation result `true`, `false`, or `unknown` defined by the selected evaluation pattern; a C.2.1 assertion may state the result.

Establish support for reliance under the assertion's direct subject rule; use A.10 when the evidence, provenance or bounded reliance needs a replayable account. B.3 governs any named assurance claim, and G.11 may qualify the assertion's current edition. The practitioner may rely on the assertion for the receiving Work, decline or defer that reliance, or reopen its basis. `unknown` is an evaluation result, never a world-side PFR value; test PFR obtaining through the three conditions in §4.3.


#### C.22.PFR:4.4 - Identify repeated adverse episodes from world-side continuity

The direct occurrence rule is ontic. With the two participant occurrences fixed, one PFR occurrence is the maximal continuous episode during which both participants obtain and the selected condition point is actually on the adverse side. Actual cessation of either participant or actual movement to the non-adverse side ends that occurrence. Later renewed adverse truth starts a later PFR occurrence. Discovering an episode or reporting an assessment does not itself set its boundaries. Did the check change the condition or its governing terms? For example, opening the reference file for a test may grant a team the very access being checked. Count any such grant or subsequent loss in §4.5.1. Establish the state before and after the change separately.

Use this world-side identity basis:

```text
<actualConditionRelationRef,
 problemCriterionApplicabilityRelationRef,
 adverseEpisodeStart>
```

`adverseEpisodeStart` identifies the actual onset under the declared temporal reference. Observation may come later. The bounds here name the limits of an episode. Determine membership at either limit from the occurrence and applicability conditions and the adverse predicate. A strict inequality excludes equality.

When admitted time grain cannot distinguish co-inceptions, or when a receiving history must keep one reference while a claim about inception remains revisable, individuate the occurrence under A.6.REL and assign a stable `pfrOccurrenceId` that designates it. The resolution record may carry the current boundary claim, but neither its asserted start nor its asserted end becomes a mutable identifier field.

The PFR's `actualAdverseExtent` is derived from the world-side episode: its end becomes fixed when the episode actually ceases, and a later claim may recover or correct that boundary. The recovered end and completed extent describe the occurrence; they do not replace it or change its assigned reference. This applies A.6.REL's participant-plus-episode rule without making a currently known boundary constitutive.

Participant references alone remain insufficient because the same participants can enter adverse, non-adverse, and later adverse episodes. A universal evaluation reference is also insufficient because an unnoticed PFR can obtain and several assessments can support one occurrence.

#### C.22.PFR:4.5 - Keep world-side occurrence and current boundary claim separate

Use `[adverseEpisodeStart, open]` only in a current claim whose evidence supports that this same PFR occurrence still obtains at the claim's stated reference time. `open` is a claim-side endpoint sentinel, not the clock time, an identity field, or a substitute for missing evidence. The stable occurrence reference remains unchanged when a later claim records the recovered actual end.

A report can settle current adversity and still leave continuity open. Distinguish these questions.

- **Current adversity.** Report adversity at the reference time when the observations and criterion establish it. Publish `[adverseEpisodeStart, open]` when the start and continuity of this occurrence through the reference time are also supported.
- **Established cessation.** Report cessation and whatever bounds the evidence establishes for its time. If the condition was adverse at 09:00 and non-adverse at 11:00 while the criterion continued to apply, the 09:00 episode had ended by 11:00. Publish `[adverseEpisodeStart, adverseEpisodeEnd]` when both endpoints are established for that occurrence and specify which bounds it includes (§4.4).
- **Unresolved continuity.** If continuity and cessation both remain possible, retain the known reference and supported segments. If adversity is observed again, check whether it could have ceased and restarted.

Later evidence may revise the assertion, including its claimed start, end, or continuity, without creating or changing the world-side episode. If it supports an earlier actual cessation, complete the extent of the earlier occurrence at that boundary. If it also supports later renewed adverse truth, identify the later occurrence from its own actual inception. Until that distinction is supported, do not attach the later adverse segment to either the old or a new occurrence by default.

With the same two participants throughout, a non-adverse interval B between adverse intervals A and C separates their Problems. If these three intervals cover the history in question and A and C are complete episodes, there are exactly two. The first starts at `A.start` and ends at `A.end`. The second starts at `C.start` with its own reference. Establish B or rule it out. A missing or stale assessment, or adjacent or overlapping assessment windows, settle neither alternative by themselves. Return `continuity unresolved` if both remain possible.

##### C.22.PFR:4.5.1 - Could the problem have ended between checks?

First check whether the same condition and applicability occurrences continued (§4.4). While they do, take the criterion for adversity and ask which intermediate states would make it false. From the earlier observation, could one reach such a state and still reach the later observation with the time, changes and resources left? Check both parts of the same history. Also try to keep the difficulty present throughout. A change of holder or a lapse of the criterion can separate episodes even with the same adverse readings. For a finite model small enough to explore, start with all supported initial states. Follow every permitted sequence through each gap, retaining only histories compatible with the observations. Keep track of whether the episode ended, even if adversity returned. If the surviving histories disagree, report the boundary as unresolved. If none survive, check the model and evidence. The access calculation below gives a shorter test under independent changes.

**A calculation for access.** A team must always be able to repeat a check independently. Did the inability to do so persist? Identifying a particular Problem also requires the two occurrences in §4.2. Which [kits of items](../08-part-b---trans-disciplinary-reasoning-cluster/02-b-1-1---dependency-structure-and-relation-grounding.md#b1144---what-can-we-still-produce-conditions-for-graph-tests-and-replacement) would enable the check? Access suffices exactly when all items of at least one accepted kit are accessible. Account for substitutes. Use the rule defining the kits directly when listing them would be too costly. For an exact count threshold use the shortcut below. With no acceptable kit, access cannot suffice. Otherwise take two inspections with exact sets of accessible items. Neither set sufficed. Could access have sufficed in between?

Count a grant or loss of access to one item as one change. Suppose each item can change independently in either direction, one at a time. Every intermediate state counts. The only restriction on those sequences is an upper limit on the number of changes. Idle time is allowed.

* Count the items that differ between the two sets. Call that number `d`. Fewer than `d` changes cannot even connect the observations.
* Starting with the union of the two sets, how many items must we add at minimum to complete one kit? Call this minimum `q`. Given a complete, usable list of kits, count how many items each lacks in the union and take the smallest count. Reaching a complete kit on the way to the observed final set takes at least **`d + 2q`** changes.

Each difference costs one change or more. Each required item absent at both ends must appear and disappear. Add everything due to appear in the final set, then the `q` extras for a kit attaining the minimum. That kit is complete. Remove the extras and everything due to disappear. This attains the bound. Given explicit lists and direct membership tests, the calculation takes one comparison of the sets and one scan of the lists.

**Shortcut without listing kits.** Use it when access suffices **if and only if** at least `k` of the `n` items are accessible (`1 ≤ k ≤ n`). Take `q` to be the shortfall from `k` in the union of the sets, or zero if there is none. Conversely, suppose access sufficed at both checks. Could it have lapsed? Count **unavailable** items instead with threshold `n − k + 1`. For example, suppose A alone or B and C together suffice. Any two suffice, yet A also suffices alone. Use the two alternative kits here.

**For example,** repeating a test requires the input A, program B and reference result C together. Only A was accessible at first, only B at the end. If at most three changes could occur, access stayed insufficient. Allow up to four and both histories fit. Add B and C, then lose A and C. Or lose A first, add and lose C, then add B. The same four changes can leave different histories of access. If those four changes are known, compare the later grant with the earlier loss. Access was complete only if both grants came first. Whether anyone ran the test is a separate question.

**Back to the episode.** If the limit is at least `d` but below `d + 2q`, access stayed insufficient throughout **every** compatible history. With a limit of `d + 2q` or more, recovery is possible. Continued insufficiency is possible too. Remove the departing items before adding the arriving ones. Every intermediate set is then a subset of an insufficient endpoint. If the order is constrained, one change can enable several items, or some items cannot coexist, check the joint history again. One log entry can cover several changes. Count individual effects and check that the intermediate states can occur. For a finite model small enough to use, [carry the possibilities forward](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39435---tracking-structural-coordinates-in-reasoning) with the information needed for the next change and whether there has been a break. Test what can happen **within** each gap. If finding `q` is too costly, even a lower bound on it can rule out recovery. For example, if every kit needs at least six distinct items and the union contains four, at least two more must come and go. To show ambiguity, exhibit two permitted histories that disagree. Keep both answers if both survive. When no history fits, recheck the model and observations.

#### C.22.PFR:4.6 - Keep assertions, reliance, anticipated conditions, solvability, and cards separate

An assertion about the PFR obtaining predicate has affirmative or negative claim polarity. An affirmative assertion may designate an independently established occurrence; a negative assertion denies predicate satisfaction for the named participants and qualification but does not erase or reidentify an earlier occurrence. Judge support for that assertion under the PFR obtaining predicate and the applicable subject rule.

Use A.2.4 for a question about an episteme's evidence-use or status-use relation, and A.10 when evidence, provenance or bounded reliance needs a replayable account; B.3 applies only when a named assurance claim is current. Assertion polarity, support, and reliance therefore answer different questions.

A possible or anticipated problem remains a forecast, scenario, counterfactual, or anticipated-condition claim in `ProblemCard` or another episteme until an actual-condition relation, an applicability relation, and adverse predicate truth all obtain. `C.2.1` governs its assertion identity and polarity. Use `C.27` when a rate, rhythm, recovery, or regime claim matters to an explanation or a choice and `C.28` when causal support is at issue. The direct claim pattern defines or constrains assumptions, horizon, and non-actual semantics. None of those claim-side facts establishes a current PFR.

A `ProblemCard` is one C.2.1 episteme with one exact ClaimGraph, one independently identified `EntityOfConcern`, and one effective reference scheme. It may carry claims designating several PFR occurrences only when those claims are jointly about that one EntityOfConcern under the direct pattern that identifies it. When two PFR references lack such a joint concern, split the ClaimGraph and card.

Conversely, several cards may designate the same PFR through different ClaimGraphs, schemes, viewpoints, or receiving uses. Card count, merge or split, currentness, assessment window, publication, carrier, and edition change neither PFR actuality nor identity.

C.22.2:20.1b illustrates all three branches:

- Several adverse episodes can be described together when the claims concern one independently identified entity under one scheme, as with the two episodes for `Robot-7`.
- Split the accounts when no such joint subject can be established, as for Robot-7 and Robot-8 in that comparison.
- Different accounts can designate the same episode, here `PFR-InspectionAssignment-17`.

**What can already be wrong at planning time?** Find what the work or an undertaking calls for, who depends on it and when. Distinguish an outcome sought later from the ability to act that may be needed now. For a future outcome, bring the forecast back to the choice while it can still change ([C.43 §4.1.1](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality)). To assess a present obligation to guarantee a response, ask what the holder could do with the information, means and authority available at each decision. Work back from the required outcome through the allowed contingencies. Where the holder could not yet distinguish them, one available move must leave a way to finish in each ([C.43 §4.3](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions)). If no permitted first move, including waiting, preserves a workable response throughout, the promised capability is already missing even before a request fails. An unresolved search leaves that claim open.

Apply the same criterion after a proposed repair. Finding a method can itself restore readiness if the holder can now use it as required. To establish a change in the delivered result, follow the work through to its effect. To attribute cessation to it, establish what the work changed and why that made the difference ([C.28](56-c-28---causaluse-cal-causal-use-questions-identification-and.md)). Check also whether the criterion ceased to apply to that entity or use (§4.4). The episode can end that way even when the underlying state persists.

Repeated problematization, method search, work, evaluation, and continuation occur in work and transformation flows governed by `E.18.1` and `E.23`. A claim or plan may carry a reference to the same PFR while work and transformation occurrences participate in a selected transformation-flow structure. Neither that reference use nor any flow-structure relation enters PFR identity. A later PFR is a later occurrence because a participant changes or because actual adverse truth begins again after actual cessation, not because another card, assessment, or flow visit exists.

#### C.22.PFR:4.7 - Preserve the lightweight path

For a first use, name only what decides the case:

1. the actual condition, when it is established, and what the evidence shows about the input from that condition;
2. the criterion that makes that point adverse, including the selected input path and cut or band;
3. the entity for which it is a Problem, the use or claim scope, and the applicability window.

When the evidence establishes adversity (§4.3), a short statement can suffice. If the evidence rules it out, say so. If it leaves both answers possible, state what is still unknown. For an established Problem write, for instance:

> At `<time or supported interval>`, `<condition>` falls on the adverse side of `<criterion>` for `<entity and use>`. This criterion applies during `<applicability window>`.

Stop there when the next work only needs to recognize the Problem. Cite the direct condition and criterion patterns, but do not fill a PFR record, repeat either relation signature, or assign a PFR identifier. The NameCards and signatures above define reusable semantics; they are not a mandatory user form.

Add explicit identity only when another claim must compare, qualify, change, nest, plan from, or refer back to this particular Problem occurrence. That receiving claim then names the exact actual-condition occurrence, exact applicability occurrence, actual adverse inception or stable PFR identifier when needed, claimed extent, and any evidence or assessment claim on which its reliance depends. The evidence remains separate from the world-side Problem.

### C.22.PFR:5 - Archetypal Grounding

**Worked first use — an assignment that violates a release criterion.** `InspectionReleaseAssignment` is a declared `U.SystemRoleAssignment` species defined under A.2.1. It defines the holder and assigned-kind participant meanings, assignment predicate, applicability, and occurrence identity. Occurrence `InspectionAssignment-17` has admitted System `Robot-7` as holder and local kind `InspectorSystemRole` as assigned-kind value. It obtains without interruption during `[2026-07-13T09:00, 2026-07-13T17:00]`.

`MaintenanceRoles-2026`, `Maintenance-Scheme-A`, and the interval description may interpret or describe the assertion; they are not extra world-side participants. A roster row and `InspectionAssignmentAssertion-17` may describe the assignment and interval; neither makes the relation obtain.

A.2.1 identifies `InspectionAssignment-17` through the complete real participant set and the maximal uninterrupted period in which the direct species predicate obtains. Demonstrated non-assignment after the stated 17:00 boundary ends it. If the same participant set again satisfies the predicate on the next day after that actual gap, `InspectionAssignment-18` is a later occurrence; an evidence gap by itself neither ends nor splits the first occurrence. The subject pattern therefore supplies the participant meanings, obtaining rule, temporal extent, recurrence, and same-versus-new-occurrence rule required of `ActualConditionRelationSlot`.

The by-value predicate `NoInspectorSystemRoleBeforeValidation-v2` uses one direct `ConditionToPredicateInputRule`: from `InspectionAssignment-17` it reads the assigned-kind participant as coordinate `assignedSystemRoleKind = InspectorSystemRole` on a nominal system-role-kind scale and the holder participant as the direct link to problem-for entity `Robot-7`. Its adverse region is the declared set of system-role kinds prohibited for that System's autonomous-inspection release before validation, which contains `InspectorSystemRole`. The same kind assigned to another System is the nearest inadmissible input because its holder participant does not link the condition to `Robot-7`; a roster row is inadmissible because it is not the obtaining assignment occurrence.

`Robot7ReleaseCriterionApplicability-4` is the separate applicability occurrence. Its four participants are that predicate, `Robot-7`, `autonomous inspection release before validation` as the exact `U.ClaimScope`, and declared window `[2026-07-13T08:30, 2026-07-15T18:00]`. Robot-7 remains unvalidated throughout the assignment. The prohibition applies for that whole time. Thus `PFR-InspectionAssignment-17` obtains on `[2026-07-13T09:00, 2026-07-13T17:00]`. The ordinary first-use sentence is:

> Robot-7 is assigned as inspector through `InspectionAssignment-17`, while `InspectorSystemRole` is prohibited for this System's autonomous-inspection release before validation during the declared 13–15 July window. This assignment is an actual Problem for Robot-7's release during its 13 July 09:00–17:00 assignment episode.

**Evaluation and reliance remain separate.** Admitted `SafetyReviewSystem-2 : U.System` performs independently admitted, dated `InspectionReleaseCheckWork-21` under independently obtaining `SafetyReviewAssignment-9 : SafetyReviewWorkAssignment <: U.SystemRoleAssignment`; F.6 uses the assignment's holder projection, and the Work enacts `InspectionReleaseCheckMethod-3`. The evaluation result is `true` for the adverse predicate. `InspectionReleaseCheckAssertion-21` states that result; its evidence path and assurance tuple can warrant one release decision, G.11 can qualify the assertion edition, and the release decision-maker can rely on the assertion or decline that reliance. None is a third PFR participant.

A `ProblemCard` may later designate `PFR-InspectionAssignment-17`; creating, revising, splitting, or publishing that card changes neither PFR participant nor actuality.

If evaluation never occurs, the PFR still obtains. If the assertion is stale, the basis for that reliance may become unresolved, but the world-side relation is not thereby created, ended, or split.

**Actuality and recurrence.** Selecting another staffing Method and writing a Work order do not end the PFR. Only actual cessation of the A.2.1 assignment predicate at the stated 17:00 boundary ends it. When the same direct species predicate resumes on the next day as `InspectionAssignment-18` before validation and under the same continuing prohibition, A.2.1 identifies that later system-role-assignment occurrence and its later adverse inception grounds `PFR-InspectionAssignment-18`. An evidence gap alone establishes neither continuous assignment nor withdrawal and reassignment.

**Where identification stops.** In each case below, a decision may be possible while identifying an actual Problem remains unsupported. For the condition, require a direct pattern defining the participants, when the relation obtains, its extent, recurrence and same-versus-new occurrence rule (A.6.REL:5.2). Check criterion applicability to the affected entity separately. None of the records below can fill `ActualConditionRelationSlot`.

* **Installed component.** A parts list may name `Fuse-R17` and `Panel-7` as Systems. A.14, inspection notes and removal or reinstallation reports do not define the installed-part relation here. Do not assert `ComponentOf-FuseR17-Panel7` as an occurrence.
* **Battery voltage.** A.18 and C.16 cover the characteristic, scale, measurement work, result, uncertainty and assertion. The release decision in §1 can stand. Neither `MeterReport-88`, an alarm nor a maintenance card establishes the identity or inception of `TerminalVoltageState-12`. A.6.RCD must settle which pattern governs that state.
* **Proof gap.** Distinguish proof epistemes, obligations, evidence and relying decisions. Both the relation for an unresolved consequence and the exact proof use or acceptance object with its applicability rule remain to be settled. Neither `UnresolvedConsequence-17` nor `ProofUseEntity` follows from the label.
* **Clinical condition.** A diagnosis, assessment, measurement report or patient label supplies neither occurrence nor patient identity by itself. For a work classification recover the System and local system-role kind. For an assignment recover its holder, assigned kind, occurrence and `U.SystemRoleAssignment` species. The clinical condition still needs its own rule.
* **Missed transfer.** Separate transfer Work, delivery, commitment or acceptance and the package or record episteme. An E.18 connection position refers to a selected relation. What constitutes a missed transfer? Does “receiving work” mean an intended `U.WorkPlan`, dated `U.Work` or another entity? Both questions remain open.
* **Hot surface.** A temperature reading leaves the condition relation unidentified. Suppose one such occurrence were established. Different affected entities (for example a `U.Work` and a `U.System`), scopes, declared windows or breaks in applicability require distinct applicability occurrences. If adverse in both uses, the two PFRs would share only the condition reference.

**Repair outcomes.** Keep four outcomes distinct:

1. A repair method is selected;
2. Repair work is planned;
3. Dated repair work occurs without a demonstrated condition change; or
4. Dated repair work is connected through its direct change/result governors to actual cessation or non-adversity of the condition.

Here the prohibition on assigning Robot-7 as inspector before validation continued to apply after the assignment ended. To credit a staffing change, establish what ended the assignment (§4.6).

### C.22.PFR:6 - Bias-Annotation

This pattern has an actuality bias: Plain **problem** names an obtaining dependent relation. Forecasts, scenarios, counterfactuals, hazards, and problem formulations remain useful epistemes under their claim governors without backdating actuality.

It has a predicate-centered bias because adverse truth is load-bearing. The applicability relation prevents a criterion from becoming globally adverse by label; exact entity, scope, and interval stay explicit.

It also has a continuous-time bias for occurrence identity. Discrete-state and event-based domains can supply equivalent actual episode boundaries under their temporal reference. An unresolved gap in the evidence needed to decide continuity leaves that assertion open in either representation; it does not decide the world-side boundary.

### C.22.PFR:7 - Conformance Checklist

1. The actual condition is an explicitly individuated obtaining `U.Relation` under its direct pattern.
2. `CharacteristicSpacePredicate` is given by value and includes one exact `ConditionToPredicateInputRule`: either a direct governed characteristic assignment/state relation or a named governed projection/bridge to the exact coordinate, scale, and problem-for link. A criterion-description identifier, arbitrary relation reference, or plausible alternative projection is insufficient.
3. `ProblemCriterionApplicabilityRelation` has the predicate, exact problem-for entity, claim scope, and declared criterion-applicability window as its four participants. It obtains while that criterion governs those participants, independently of adverse-condition satisfaction; its occurrence extent is the maximal continuous period of actual applicability.
4. PFR has exactly two non-derived participant slots: actual condition and criterion applicability.
5. Predicate, entity, scope, declared criterion-applicability window, and actual applicability-occurrence extent are projected from applicability rather than copied into PFR.
6. The selected direct consumer identifies the input from the actual condition, its link to the entity and use, and the applicable comparison. Evidence supporting the adverse side at a stated time may establish an exact value or constrain the input sufficiently to settle the comparison under §4.3.
7. Evaluation work, outcomes, measurements, evidence, assessment claims, descriptions, and cards do not create or identify PFR by default.
8. Repeated PFR occurrences use the two participant references plus actual adverse inception. Add a stable occurrence identifier only for co-inceptions or a receiving history that must survive revision of the claimed inception boundary; the currently asserted start, derived end, and completed extent are not mutable key fields.
9. `[adverseEpisodeStart, open]` is used only by a claim that supports current continuous obtaining; a later supported end completes the claimed extent on the same stable occurrence reference.
10. Actual non-adverse B between actual adverse A and C proves that A and C belong to distinct PFR occurrences. To count exactly two, rule out further episodes in the period being counted. Evidence can support, refute, or leave that boundary unresolved; a gap alone proves neither one occurrence nor two.
11. Method availability and solvability claims remain separate from PFR actuality and identity.
12. Possible conditions remain forecast, scenario, counterfactual, or anticipated-condition claims under their direct governors until both participant relations and adverse predicate truth obtain; assertion polarity and reliance posture do not substitute for those obtaining conditions.
13. Ordinary readable use can stop before explicit PFR materialization when no receiving claim needs Problem identity.
14. To identify a particular Problem, find the rules that establish the actual condition and criterion applicability, including how to distinguish their occurrences (§§4.1–4.4). If either rule is missing, use A.6.RCD and leave the identification open. The six cases in §5 show why naming an item or citing a measurement, diagnosis, record, card or position in a flow cannot supply the missing relation.

### C.22.PFR:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure | Repair |
|---|---|---|
| Card-created Problem | Creating or accepting a ProblemCard is treated as Problem actuality. | Test actual-condition obtaining, applicability obtaining, and adverse predicate truth; keep the card as an episteme about zero or more occurrences. |
| Duplicated applicability | Predicate, entity, scope, or interval is writable in both applicability and PFR. | Keep those values only in `ProblemCriterionApplicabilityRelation` and derive PFR projections. |
| Applicability conditioned on adversity | Criterion applicability is ended whenever the actual condition becomes non-adverse, so PFR tests the same predicate twice and cannot replay A-B-C with one applicability occurrence. | Let applicability state which criterion governs the entity and scope under the declared window; test adverse-condition satisfaction only in PFR §4.3. |
| Relation-as-coordinate | An arbitrary condition relation is said to be adverse without naming the characteristic point, projection, or link to the problem-for entity. | Use the predicate's direct-input or governed-projection rule. Reject a proposed projection if it fails that rule. |
| Assessment-constituted PFR | Evaluation work or an assessment result becomes a universal PFR participant or is treated as starting or ending the world-side episode. | Let evaluation and evidence support a boundary claim; keep PFR participants, actual inception, and actual cessation world-side. |
| Evidence-window splitting | Each measurement or assessment window creates a new Problem occurrence. | Use actual adverse inception and cessation for occurrence identity; keep support windows with the claims they warrant. |
| Unknown-as-recovery or continuity | Missing evidence is treated as proof of recovery or as permission to bridge the gap. | Check what the surviving evidence and constraints allow (§4.5.1). Leave continuity unresolved if both histories remain possible. |
| Open-interval churn | Every observation changes the identity key, or `open` is used for an unsupported evidence gap. | Keep participants plus actual adverse inception as the stable reference; use `open` only for supported current obtaining and add the recovered end to the claimed extent on closure. |
| Method-selected resolution | The method is found, so the condition is assumed to have changed. | Check separately whether the performer can now act as needed and whether the underlying problem still calls for repair (§4.6). |
| Criterion-edition identity | Rewording or republishing the same criterion creates a new Problem. | Recover the by-value predicate; create another applicability occurrence only when a fixed participant changes or when actual applicability ceases and later obtains again. |

### C.22.PFR:9 - Consequences

**Benefits.** PFR gives actual Problems stable identity without turning cards or evaluations into world-side constituents. Two entities or scopes can use one predicate without collision, repeated adverse episodes remain distinguishable, and ongoing episodes can be referenced before closure. Claims state what the evidence leaves unresolved.

**Costs.** A load-bearing use must recover a by-value predicate, its exact condition-to-input rule and problem-for link, and one exact applicability relation. Direct consumer patterns must state how the selected point is obtained and how adverse truth is evaluated, including comparator and polarity semantics. To distinguish episodes, establish an actual break in adversity or in either participant relation (§4.4). Assessment times alone cannot establish that break.

**Limits.** C.22.PFR does not define domain criteria, measurement methods, comparator semantics, acceptance policy, evidence sufficiency, method search, repair work, or problem-card publication. It governs only actual Problem obtaining, dependence, projection, and occurrence identity.

### C.22.PFR:10 - Rationale

Applicability is independently useful: it states which predicate applies to which entity and use under which declared criterion-applicability window even when no adverse condition currently exists. Keeping those four participants canonical there prevents disagreements between duplicated fields, while maximal continuous actual obtaining distinguishes repeated applicability occurrences without adding a fifth participant. PFR adds the missing fact: the named actual condition is adverse for that applicability occurrence.

The maximal continuous adverse episode resolves an identity collision, but its completed interval value is not a stable reference key. Participant references plus actual adverse inception retain one occurrence reference before and after closure; the derived end completes its extent. Actual non-adverse behavior ends the occurrence and later renewed adverse truth starts another. Assessments can support, refute or leave those boundary claims unresolved. If conducting the assessment changed the actual condition or the applicability of the criterion, account for that effect separately (§4.4).

### C.22.PFR:11 - SoTA-Echoing

| Basis | What it contributes | FPF use |
|---|---|---|
| FPF `A.19`, `A.19.CPM`, `G.4`, and direct state and gate patterns | These patterns separate characteristic-space predicate, comparison semantics, typed acceptance use and supported outcome. | **Adopt directly.** Put the by-value predicate in applicability and leave comparison, acceptance, evaluation, and support with the selected consumer rather than duplicating them in PFR. |
| FPF `A.6.REL` relation-occurrence discipline | Relation occurrences can be explicit participants, and separate episodes with the same participants need a subject pattern-supplied boundary discriminator. | **Adapt.** Use the two relation participants plus actual adverse inception as the stable reference for one maximal continuous adverse episode; keep its recovered end as derived extent rather than a changing key field. |
| FPF `A.15.1` and `C.27.TA` temporal conventions | Temporal statements name bearer, reference, and interval, while later evidence can revise a claim about an occurrence without changing what occurred. | **Adapt.** Use `[adverseEpisodeStart, open]` only for supported current obtaining, publish a recovered end on the same stable occurrence reference, and keep unresolved continuity explicit rather than inferring a world-side boundary from evidence availability. |
| Operator seminar practice on development work, selected slides (2026) | Practical explanation separates problematization, characteristics and criteria, method search, performed work, working results, and repeated improvement while keeping them in one understandable progression. | **Adapt the practical distinctions.** Keep actual PFR identity with the adverse condition and criterion applicability; keep method search, Work, results, and repetition as separate assertions under their own predicates, using `E.18.1`/`E.23` only for the applicable carry-through or improvement questions instead of making them PFR participants. |
| Almeida, Guizzardi, Sales, and Fonseca, [gUFO](https://arxiv.org/abs/2603.20948), 2026 preprint | The cited relation and situation comparison addresses dependent relations, reification and occurrence identity. | **Use as a comparator.** Retain a dependent relation with explicit participants and identity while avoiding a universal situation object or imported category hierarchy. |
| [TypeDB relation instances](https://typedb.com/docs/core-concepts/typeql/entities-relations-attributes/) | Relation instances can participate in other relation instances in an implementable model. | **Adapt as implementation evidence.** Permit actual-condition and applicability occurrences as PFR participants without treating the database model as the source of PFR truth. |
| [A language-based diagnosis framework for permanent and intermittent faults](https://www.sciencedirect.com/science/article/abs/pii/S0005109823002364) | Recognizing a fault before it clears and discovering a past fault are different demands. | **Adapt.** Test the intervening changes that an observer could miss. The access calculation in §4.5.1 uses its own assumptions about those changes. |

**External-source qualification and reopen.** The seminar, gUFO and TypeDB comparisons are qualified to the cited 2026 material and the current FPF direct relation and temporal interfaces used here.

The selected seminar material is only a practice-pressure comparator for separating problematization, criteria, method search, performed work, and results; it supplies no ontology or occurrence law.

The cited 2026 gUFO preprint is only a research comparator for dependent relations, reification, and occurrence identity; its category hierarchy is not imported.

The TypeDB Core Concepts documentation is only implementation evidence that relation instances can participate in relations; database semantics do not establish FPF truth or identity.

Reopen only the affected row if later seminar material changes the separation being tested, a later gUFO edition changes the relevant relation or occurrence treatment, TypeDB changes the cited relation-participation semantics, the diagnosis comparison changes the test for a missed recovery, or a current FPF subject pattern changes so that the comparison no longer tests this Solution. A carrier, hyperlink, or layout change with unchanged source content does not reopen the decision.

### C.22.PFR:12 - Relations

- `A.6.REL` governs explicit individuation of both PFR participants and PFR itself when a receiving use needs identity.
- `A.6.RCD` governs each missing direct-condition or applicability relation decision; C.22.PFR keeps the affected case non-conforming until an existing direct predicate closes it or a separately admitted direct subject pattern supplies obtaining, recurrence, and occurrence identity.
- `A.6.5` governs the two PFR participant SlotSpecs and the four applicability SlotSpecs.
- `A.19` governs the characteristic space used by `CharacteristicSpacePredicate`; the selected direct consumer governs its condition-to-input rule and comparator semantics, `A.19.CPM` governs comparison when that is the consumer, and `G.4` governs typed acceptance clauses when acceptance is the consumer.
- `C.16`, `A.18`, and direct condition or measurement patterns define or constrain characteristics, scales, actual characteristic assignments or state relations, and measurements. F.9 governs any semantic Bridge named by the input rule; none of these adds a PFR participant.
- `C.22` governs selector-facing task typing and TaskSignature assignment after a problem-side episteme is usable.
- `C.22.2` governs ProblemCard claims, signals, forecasts, scenarios, anticipated-condition cues, descriptions, next use, and publication without creating PFR; the direct claim pattern defines or constrains each claim carried there.
- `A.15.1` and `A.3.4` govern repair work and changes to the actual-condition relation.
- `E.18.1`, `E.23`, and direct NQD and OEE patterns define or constrain repeated problematization, method search, work, evaluation, and continuation; relations locating or ordering those occurrences in a transformation-flow structure do not enter PFR identity.
- `C.27.TA` governs temporal aspect statements when interval publication or temporal adequacy is current.
- `A.2.4` governs an episteme's evidence-use or status-use relation; `A.10` supplies a replayable evidence, provenance or bounded-reliance account when needed. `B.3` governs a named assurance claim, and `G.11` source or claim currentness.

### C.22.PFR:End
