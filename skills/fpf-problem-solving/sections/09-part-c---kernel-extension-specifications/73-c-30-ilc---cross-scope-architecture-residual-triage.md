## C.30.ILC - Cross-Scope Architecture Residual Triage

> **Type:** Architectural subpattern under C.30
> **Status:** Stable
> **Normativity:** Normative for FPF pattern, companion-text, and project-description use that claims architecture-specific residuals across declared scopes.

### C.30.ILC:1 - Problem frame

Use this pattern to decide **where to intervene when a local improvement impairs another result**. Does the loss follow from the way contributions fit together? Can a different local choice recover both results within the present architecture? Or is there a particular connection to reconsider?

**Follow the effect.** For a proposed or observed change, start with the result it could affect. With only a report of a loss, trace how the report was made. Compare the reported outcome with what the recipient needed and check what actually reached them. Work back from the shortfall or suspected shortfall to what each step needed and where it came from. Compare with a successful attempt, the design or the conditions for accepting the result. A difference suggests a connection to investigate. Where the outcome depends on composition, trace how the contribution of a constituent reaches the whole. Where a contribution, resource or piece of information has several uses, ask what each use draws on and under what conditions. Follow whichever dependencies can change the answer. A constituent can serve several wholes. A single use can draw on several constituents. The resulting account can cross both scales of a holon and the boundaries of particular uses.

These questions often arise when practitioners say things like:

```text
"Optimization at the component scope breaks the wider holon."
"We added modularity, but integration exceptions grew."
"Local agent autonomy conflicts with the control or policy scope."
"At one scale window the architecture is stable; at the next, bespoke bridges appear."
"The team optimizes latency, but the evidence or assurance scope becomes unrepairable."
"We may need to add, split, or mediate a constituent or encompassing whole, a declared scope, a control layer, interface grammar, work scope, or evidence scope, but it is not clear which architecture move is admissible."
```

Follow each result back to the choices that could affect it. Look for a choice common to both or a step that uses what the other supplies or consumes (§4). [See how to separate a design limit, the cause of an incident and a change in the evidence available to a second user](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc51---which-failure-does-the-exchange-explain).

Name the affected composition scales or scopes and the dependency that links the results. Explain which choice remains possible within the present arrangement. If the arrangement prevents the combination, identify what would have to change and why. An ordinary explanation can finish the work. Use `CrossScopeArchitectureResidualTriageRecord@Context` when a comparable record would help the recipient.

The primary `EntityOfConcern` is the remaining loss across scales of a holon or across other declared scopes in the described holon or holon family for a named architecture concern and intended use. The described holon may be an admitted system, organization-as-system, episteme, method, work occurrence, discipline, or another admitted holon kind. Publication-family material uses the episteme and publication patterns. A MethodDescription is an episteme; a Method uses `A.3.1` and the relations claimed for it.

A phrase in a description, a diagram label, or a mathematical-lens output may make the residual visible, but it is not the residual itself and does not become the center of this pattern.

**What is in conflict?** A `CrossScopeArchitectureConflict@Context` concerns an arrangement of one holon or family in which improving one result impairs another across scales of composition or across the scopes in which those results matter. It can also concern a combination of results that the arrangement rules out. Trace the dependence through the actual structure. It might concern what can pass through an interface, how a resource is allocated, the timing of an action or what evidence is accessible. The grounds can differ. A physical limit constrains what can happen. An acceptance rule identifies what a recipient will take. A hypothesis about what the recipient needs is open to correction.

**Composition** tells you which parts constitute a whole and, with the way they interact, what their contributions can achieve together. **Scope** tells you where a claim holds or a condition applies. Determine both wherever the inference needs them. For a contribution to several wholes, find out whether they can use it on the same terms. Even at a single scale, two uses may compete for one resource. Different purposes can also be served together.

For each use find which contribution has to be shared. Could a change to who sees it, or to what each person receives, let both uses continue? [Try this where the same information serves different purposes](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc51---which-failure-does-the-exchange-explain).

Keep a conflict confined to one scale and scope with its subject method. Where the connection across scopes is still a conjecture, state what observation or design fact would settle it.

Use `FrustrationResidual` for a loss that persists as one result improves at another’s expense. State which local changes have been tried and what remains, or give a reason why changes of that kind cannot suffice. [Why can changing the shared export still leave one use unsupported?](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc51---which-failure-does-the-exchange-explain)

`ComplexityGrowthPressure` is admitted only as conditional architecture pressure: resolving a persistent conflict may require adding, splitting, mediating, or stabilizing a constituent at an identified composition scale, declared scope, aggregation scope, interface grammar, control loop, evidence scope, work-method scope, abstraction scope, source-return scope, or System constituent when System composition is at issue. It is not a claim that complexity is good or that complexity necessarily grows.

**Where to begin.** Start with a result at risk and the proposed or observed change. If the connection is still unknown, use §4 to look for it. For a completed diagnosis identify

- the affected parts and wholes or the scopes in which each result matters,
- the feature of the arrangement that couples those results,
- whether a local choice can secure the results together and, if a loss persists, what prevents a local correction, and
- the first change worth considering and its grounds, or why the architecture can stay as it is (`noArchitectureMove`).

If no connection across scales or scopes emerges, take the question back to its subject method. An unresolved question can remain in ordinary problem framing or `ProblemCard@Context` until the grounds for a `CrossScopeArchitectureResidualTriageRecord@Context` are available.

What goes wrong if C.30.ILC is missed: a local improvement, control layer, scale label, interface grammar, or evidence reuse is treated as whole-holon architecture adequacy while the residual moves to another composition scale or declared scope.

The practitioner can now say what connects the results, which local choices are sufficient or where a persistent loss gives grounds for changing the architecture. A sufficient local choice can warrant `noArchitectureMove`.

When a source calls the difficulty an *interlevel conflict* or *frustration*, recover the affected outcomes and the structure that couples them. Which change helps one use, what does it cost another, and where does that loss remain?

Locate the loss. Follow a change through the affected parts and wholes, uses, working conditions and limits on evidence. It may change how people can group observations, divide resources, coordinate controls or exchange results. If the loss concerns a publication, find the passage the reader uses and what would require going back to the source. For a composition scale, identify the kind of whole, its constituents and the relation the residual depends on. A system, a body of knowledge or an occurrence of Work can each have relevant constituents. Comparing a service model with a less detailed model of the same service raises a different question. Which relevant distinctions does the second model still carry? Use B.5.MR if the comparison is one of refinement.

Use the subject pattern when the issue under repair is only ethical value framing, ethical conflict structure, ethical mediation or decision use, measurement, scale relation, coarse-graining relation, mathematical-lens validation, candidate generation, residual-reducing candidate-set work, final selection, causal outcome, evidence, or assurance. Return to C.30.ILC when a dependence across composition scales or scopes raises a question about the arrangement itself.

### C.30.ILC:2 - Problem

A local comparison answers which variant improves the chosen property of a part. An architect also needs to know what the change permits the whole to achieve, which other uses it affects and whether a different arrangement is worth considering. The answer depends on how the contributions interact and on which choices are still open.

A loss can arise because the parts no longer work together, because one use precludes another, or because a model hides a combination that would work. Locate the dependence before choosing what to change.

When relating scales in a calculation, match the variables and operations at each scale to the parts, uses or intervals under study and to what happens there. If the calculation groups contributions, trace how each group was formed. Record the rule and the assumptions that let you draw the intended conclusion about them. Use `C.29` to establish or check a mapping or other unresolved mathematical step. For an architecture preference across a stated scale window use `C.31.ASAP`.

Use `C.32.MLAO` and `C.32` for residual-reducing candidate work, and use `G.5` only to declare a selected-set result. If that result is made available to an audience, use `E.17` for a source-backed publication face and return to source and `E.24.PUB` for the publication occurrence, form, carrier, audience, bounded use, and availability.

A conflict across composition scales or ranges of scales may suggest a renormalization group (RG) or frustration model. To use one, identify how its variables and operations represent the arrangements and their interaction, what you can still infer from them and which differences they hide (§4). Check the assumptions of the chosen treatment. A conflict alone supplies none of these grounds. The first C.30.ILC output is the grounded residual account and first warranted move.

Without a pattern, teams either discuss the residual as vague `complexity`, treat it as an ordinary negotiation problem, jump into measurement, use mathematical frustration language as proof, or jump to candidate generation too early. `C.30.ILC` keeps the first move small: identify whether the residual is architecture-shaping and name the first admissible architecture move or subject-pattern application.

Trace the loss to the first point where meeting one demand could interfere with the other. Locate that connection in the parts and wholes or the uses it affects. Identify the kind of structure, constraint, characteristic or bundle of qualities that matters there. If only the evidence for a claim is missing, work back to what the original source can establish before proposing a change to the arrangement.

### C.30.ILC:3 - Forces

* Local optimization can be real and still be harmful at another declared composition scale or declared scope.
* `Level`, `layer`, `scope`, `scale`, `abstraction`, `organization`, `system`, and `environment` labels can sound precise while naming different project-side entities, relations, scopes, or claim kinds.
* Frustration language can be useful because it points to incompatible constraints or fitness contributions, but it can also implicitly introduce a physics, biology, psychology, or global-optimizer ontology into architecture prose.
* Measurement is tempting because the residual feels numeric, but a measure before declared-scope and structure-kind recovery can hide the conflict.
* Ethical conflict or mediation may be present, but not every cross-scope residual is an ethical conflict or mediation problem.
* Architecture synthesis may be needed, but a small triage output often identifies a narrower move: split scope, add mediator, add interface grammar, change allocation, expose coupling, add evidence scope, use an applicable exception, propose one for decision, or return to source.
* The pattern is not a prescribed sequence of moves; architecture work is often case-managed through loops, checks, and dead ends.

### C.30.ILC:4 - Solution

**Locate the remaining loss and choose the first move.**

1. **Recover the use and the scope of the decision.** What would each participant be able to do, with what result and under what conditions? Establish which results are sought together, which are alternatives and which situations the answer has to cover. Follow each result into the work it serves. Where possible, have the people affected compare the possible outcomes, including differences that the same acceptance check would allow. Distinguish what each prefers, what an applicable rule or agreement makes a condition of acceptance and what the designer expects to work. If a proposed test misses what matters in use, reconsider it with the recipient.
2. **Find what connects the results.** For each change follow the contribution that changes, through its interactions, to every affected use relevant to the decision. Ask in the other direction what each use depends on. Where the dependencies meet, identify the choice, limit or relation they share. In a composition, explain how the parts jointly produce the result at the scale of the whole. For a shared resource establish who can use how much of it and when. If the accounts only meet in a description, check how they relate in the proposed or operating arrangement itself.
3. **Work out what the arrangement permits.** Hold the relevant conditions fixed and compare the available choices. To show a trade-off, establish what improves and what deteriorates for the change in question. To show feasibility, give a way to obtain the whole combination. To rule it out, explain what blocks every way still open within the stated boundary. Test the full combination when several contributions depend on a common limit. Each pair can fit while their total exceeds it. If the choice can be revised as conditions vary, establish what the decision maker can learn in time. The ability to choose a different arrangement in each situation helps only when that choice is available.
4. **Locate what would have to change.** Which choices can be varied locally while the same arrangement of parts, interfaces and responsibilities remains in force? If one works, give its conditions. If a shared relation prevents the needed combination throughout that range, identify that relation and what a different arrangement would have to make possible. If a loss remains acceptable, give the grounds for retaining the arrangement. When evidence is incomplete, identify what could change the choice and the best warranted action in the meantime.

**Which decision deserves investigation?** Start with the uses whose failure matters most. For each, specify what happens, in which conditions, how the system should respond and how well. Follow one response back to the part, transfer or resource it requires. Look in the design for who could change that contribution, when and by what decision. Vary it over feasible alternatives while keeping the other conditions comparable. Which change in the response follows, through which parts and interactions? If two important responses are sensitive to the same architectural property, examine them together. In ATAM a *tradeoff point* involves sensitivity of at least two different quality attributes to that property. Two scenarios for one attribute also warrant joint examination when the same choice affects both (§5.1). A qualitative argument may suffice to direct the investigation. If the choice is still open, identify what would make it consequential. For a claim about the effect of a particular change, establish the direction and extent of each effect. The responses can even improve together.

**Can both uses succeed together?** For each use, trace how a proposed decision would affect the response. Check which effects are indispensable and which limits govern acceptance. Rule out decisions that cannot deliver those effects within those limits. Keep a less attractive response in the comparison when it is still acceptable. If you start with a limit on the response, trace it back through the calculation or operation that produces it to a limit on the setting. When a setting must be chosen once for all uses, keep only the choices that work for every use. This is the intersection of the sets of choices for the individual uses. A choice you have yet to rule out can still need a feasibility check. If the choices are settings on one scale and each use admits an interval, take the largest lower endpoint and the smallest upper endpoint. Check that the resulting range contains an available setting and respect every exclusion at its ends. When differences on this scale are meaningful, subtract the lower limit from the setting and the setting from the upper limit. Compare the margins for each use before and after the change. On an ordinal scale, check which settings still serve each use. If the limits themselves depend on the design, derive them again. To find how far you can move a setting, trace where either use first loses the effect it needs or crosses a limit. Where the effects change direction, retain all the admissible ranges.

Use the complete choice in this comparison. Two uses may admit the same setting only with incompatible decisions elsewhere. Keep those decisions with the setting until you know which can be made separately. Where a choice can wait, group the situations the decision maker will still be unable to distinguish then. Keep a choice that works throughout each group and check that the decision maker can recognise the group and carry out that choice in time. For a sequence of choices, work back to which earlier actions leave such a continuation after every outcome the guarantee covers. A common feasible choice supplies a way to meet the demands. An empty intersection rules out the alternatives covered by the argument. To rule out even an adaptive choice, look for cases that can still [look alike at the last opportunity to act](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca43---construct-the-information-that-makes-the-decision-possible) yet admit no common action. Could another permitted observation or earlier choice prevent that difficulty? What else could the participants change ([§5.1](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc51---which-failure-does-the-exchange-explain))?

**Why start at that connection?** A particular choice can cause a loss even when the architecture permits a better choice. Suppose several results depend on one decision. Work back from each result. Which options would make that result impossible under the conditions of use? If this rules out every available option, identify what in the arrangement makes the decision common to all those uses or limits the options. If an option remains, work forward again. Can the contributors actually obtain all the results together with that choice and the means they share? Removing a single obstruction may only expose another one. Follow the proposed change back through the dependent uses before treating it as sufficient. If the obstruction was an assumption about use, resolve that question with the affected participants before redesigning the parts. If the connection is fixed but an intended result can change, show the conflict to those affected and find out which alternatives would still serve their purposes. For a binding limit, establish who, if anyone, can authorise a change and take the conflict to them if a revision is possible.

**Which conditions would have to change?** From the uses above, identify which conditions to test together and what each is meant to secure. They can specify which actions are allowed, which effects to obtain or which limits to respect. If you try treating a preference or a design assumption as a fixed limit, check whether any conflict you find persists without that assumption. For a finite list, establish that at least one course of action fits the background alone. Include shared resources and the need for one choice across cases participants cannot distinguish in time. Keep that background fixed. If nothing works with all these conditions in force, set one aside in the calculation. If the rest still rule out every course of action, leave it out. Otherwise put it back. Repeat for each condition. Dropping a condition leaves every previously feasible option available, so each condition you restored remains essential to this conflict. You now have a set in which the conditions cannot all be met, but dropping any one lets you meet the rest. This calculation leaves agreements in force.

Every repair that keeps the background must relax at least one condition in that set. It may have to resolve other conflicts too. If all the conditions must stand, which relation in the background could give the participants a choice they lack? After any proposed change, test the whole combination again. Restore the conditions you set aside to locate the conflict, allowing for any changes the parties have authorised. If you know only that one attempt failed, find what would show whether another is possible before relying on that argument ([§5.1](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc51---which-failure-does-the-exchange-explain), [§5.3](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc53---who-can-remove-the-constraint)).

The result can be an explanation, a local correction, a justified decision to leave the architecture alone or a specific question for redesign. Use `CrossScopeArchitectureResidualTriageRecord@Context` when the receiving work calls for a comparable record. A standing rule may already cover a local exception. If the decision is reserved, the architect can propose the exception and explain its scope. Giving it effect calls for the person, service or joint body entrusted with the decision. Where no exception is permitted, seek a design within the constraint.

```text
CrossScopeArchitectureResidualTriageRecord@Context ::= {
  describedHolonRef,
  architectureConcernCue,
  intendedArchitectureUse,
  claimScopeRef?: U.ClaimScope,
  qualificationWindowRef?,
  boundedModelUseStructureRef?,

  declaredHolonScaleRefs?: FinSet(DeclaredHolonScaleRef),
  declaredScopeRefs: FinSet(AggregationScopeRef | DeclaredSystemHolonScaleRef |
                            ControlLayerRef | WorkEvidenceScopeRef |
                            OrganizationScopeRef | SystemEnvironmentScopeRef |
                            RateBandRef | ScaleWindowRef |
                            PublicationSectionRef | OtherDeclaredScopeRef),
  structureKindRefs: FinSet(ArchitectureStructureKindRef),

  crossScopeConflictDescription?,
  conflictCarrierRefs?:
    FinSet(ConstraintRef | ObjectiveRef | AdmissibilityConditionRef |
           TempoRef | ResourceAllocationRef | InformationTransferRelationRef |
           AssuranceConditionRef | OtherDeclaredConflictCarrierRef),
  localScopeOptimizationClaim?,
  widerScopeOptimizationClaim?,
  conflictingConstraintRefs?,
  conflictingCharacteristicRefs?,
  conflictingQBundleRefs?,

  symptom,
  crossScopeResidualDescription,
  crossScopeResidualLocusKind:
    hiddenCoupling | interfaceException | controlRateConflict |
    scaleWindowLoss | evidenceReuseFailure | regulatoryBespokeResidue |
    workMethodException | dataSemanticDrift |
    placementJurisdictionConflict | securityTrustBoundaryBreak |
    otherDeclared,
  frustrationResidualBefore?,
  complexityGrowthPressure?,
  localRepairAttempted?,
  whyLocalRepairInsufficient?,

  firstAdmissibleArchitectureMove:
    splitDeclaredHolonScale | mergeDeclaredHolonScale |
    splitDeclaredScope | mergeDeclaredScope |
    splitDeclaredSystemHolonScale | mergeDeclaredSystemHolonScale |
    addMediator | addInterfaceGrammar | addControlLayer |
    addEvidenceScope | addWorkMethodScope | changeAllocation |
    exposeHiddenCoupling | proposeBoundedException | applyBoundedException |
    applyD3D4 | applyC28 | otherDeclared | noArchitectureMove,

  triggeredPatternLocators?,
  admissibleNextMove,
  stopCondition,
  sourceReturnCondition?
}
```

**Layer, level, tier, stack, and declared-scope labels.** Use `declaredHolonScaleRefs` for the named parts and wholes. State the kind of holon and what each constituent belongs to. Use `declaredScopeRefs` to say where each condition applies. Which relation matters here, the composition of the whole or the assignment of a decision? Establish both where the choice turns on their interaction. For control functions, ranges of operation and other scopes see C.30.STRAT:4.2.

For Work, check which actions actually contributed as constituents of that occurrence ([B.1.5.EW](../08-part-b---trans-disciplinary-reasoning-cluster/07-b-1-5-ew---recover-how-constituent-actions-enact-encompassin.md#b15ew4---solution)). Establish separately whether the actions compete for resources. Work outside the occurrence can constrain it.

**Does the Method itself preclude the result?** Follow the required inputs back through the rules that select or produce them. Can any permitted execution supply the contribution? If the rules exclude every way to obtain it, improving the execution within them cannot help. Find which rule would have to admit a different contribution, then check whether the performer can obtain and use it. Distinguish a change to the Method, a revision of its description and what the performer actually did ([§5.2](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc52---what-belongs-to-the-whole-and-what-limits-it)).

**Reading existing architecture records.** Read the previous field `declaredCompositionScaleRefs` as `declaredHolonScaleRefs`. The individual reference and type `declaredCompositionScaleRef` and `DeclaredCompositionScaleRef` correspond to `declaredHolonScaleRef` and `DeclaredHolonScaleRef`. The System-specific forms `declaredSystemCompositionScaleRef` and `DeclaredSystemCompositionScaleRef` correspond to `declaredSystemHolonScaleRef` and `DeclaredSystemHolonScaleRef`. The old actions `splitDeclaredCompositionScale` / `mergeDeclaredCompositionScale` and `splitDeclaredSystemCompositionScale` / `mergeDeclaredSystemCompositionScale` have the same meanings as `splitDeclaredHolonScale` / `mergeDeclaredHolonScale` and `splitDeclaredSystemHolonScale` / `mergeDeclaredSystemHolonScale`, respectively. A saved record with these fields keeps its references to the same parts or wholes. In a saved record, check the scope and source behind an earlier `AssuranceRequirementRef` before using it as an `AssuranceConditionRef`. For an older `acceptBoundedException` entry, consult the decision or standing rule to learn whether the exception took effect. Keep its status open if that basis is missing.

For a source label such as layer, level, tier or stack, identify the scopes involved and where their conditions conflict. A control-layer reference can name the decisions sharing a responsibility. A holon-scale reference locates a constituent or a whole. Use the applicable declared scopes, including `OtherDeclaredScopeRef` for a functional grouping when needed. If the loss concerns access to a description, check whether the missing content is available in another view. A change to the thing described needs its own grounds in the uses it could affect ([§5.2](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc52---what-belongs-to-the-whole-and-what-limits-it)).

A move such as `splitDeclaredHolonScale`, `splitDeclaredScope`, or, when System composition is at issue, `splitDeclaredSystemHolonScale` is admissible only when the affected composition scale, scope, selected structure, System constituent or encompassing System, aggregation scope, control layer, organization scope, work scope, evidence scope, system scope, environment scope, rate band, scale window, publication section, or source-return condition is named.

To interpret a proposed split, identify what the source would separate, such as parts, operations, records or rates. Find the rule that would place each on one side or the other. Try it on a case near the boundary or one that could be assigned either way. Check what the split would let the participants do differently.

**When does the remaining loss call for an architectural change?** A conflict is architecture-shaping only when the account identifies the declared composition scales or declared scopes, the selected structure or structure kind that carries them, and the conflict carrier: constraint, objective, admissibility condition, tempo, resource allocation, information-transfer relation, or condition for relying on the result. A failed repair can locate a loss worth investigating. To show that the recipient cannot achieve the intended result without changing the arrangement, identify what blocks every eligible local choice (§4). A change may still be preferable on cost or other grounds when a local repair works. Complexity-growth pressure is only a candidate reason to add, split, mediate, or stabilize structure when that change is expected to reduce the residual enough to justify the new cost and its own residue.

Identify the constraints whose combination matters, their connections and what their sources establish. When different models group the arrangements differently, check whether the apparently conflicting conditions can occur together in the use under inquiry. For separate summaries, look for common jobs, dates or configurations in the underlying records. Check that each match refers to the same occasion. If you cannot recover the pairs, try other pairings consistent with the totals and what is known about the work. Check that at least one pairing is possible. If none fits, resolve the discrepancy in the records or assumptions first. Infer incompatibility from the summaries only if every admissible pairing rules out the required combination. The loss of that relation can itself answer a question about the descriptions.

For a necessary exchange, compare the earliest possible completion with the latest acceptable completion under the same conditions. If even a lower bound on the first exceeds an upper bound on the second, the exchange cannot finish in time. At equality check whether the endpoint is attainable and accepted. When the bounds leave room, look for one realizable course meeting both conditions. To explain an actual failure, establish which events occurred and how they prevented the required result. To attribute a change in frequency to the proposed cause, compare the outcomes under the relevant conditions ([C.28](56-c-28---causaluse-cal-causal-use-questions-identification-and.md#c284---solution), [§5.1](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc51---which-failure-does-the-exchange-explain)).

**Multilevel optimization boundary.** Identify what improves for one part or use and what could get worse for another or for the whole. Compare the effects under the same operating conditions. You can discover a conflict before you know which design to prefer or whether one objective will serve all the participants. Trace how the model relates the scales or uses (§2). Check what you can establish for one from results for the other and what remains open. If you group detailed states in a model, compare states in the same group. Vary what the grouping leaves open, keeping to possible combinations. Could the parts still meet their limits together? If the answer differs, look for the missing fact in the arrangement itself. For example, two drives can draw the same total charge over a day whether or not their peak currents coincide. To judge a limit on the common supply, check what currents can occur together (§5.3). If the answer is the same throughout each group, explain why and show how to obtain it from the grouped data (C.29.1 §4.4). Retain an adequate domain treatment directly. Use C.29 when formulation, transfer or reliance remains unresolved; its `MLU.Description@MultilevelLearningFrustration` form is optional unless the receiving interface requires it.

**Does an earlier constraint still matter?** A choice at one scale can affect which arrangements another part of the system can reach later. Identify what was constrained, when and where the effect could persist. Compare courses with and without that early constraint, starting from comparable conditions. After lifting it, give both the same subsequent opportunities. Compare the later differences with the variation seen when repeating the same treatment. If the paths still differ, find what carries the effect forward and whether the participants can change it. Distinguish a difference that lasts over the observed period from loss of every route to the required result. The latter calls for the argument in [§4](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc4---solution) over all the permitted continuations ([§5.1](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc51---which-failure-does-the-exchange-explain)).

To represent a conflict in a multilevel model, locate each structure in the work. Specify which part or whole, scope of use, range of scales or step in grouping it concerns. Show how the interaction there enters the terms that connect levels of the mathematical model. Use `C.31.ASAP` when arguing from this analysis that one architecture is preferable at a given scale or over a range of scales. The argument might hinge on the range of scales, an RG or coarse-graining relation, what you can still infer after grouping or what the grouping hides, or the rate at which a loss changes with scale. Use C.29 for any remaining mathematical formulation, transfer or reliance question.

If the practitioner needs to generate residual-reducing candidate architecture moves, apply `C.32.MLAO` for ways to reduce the loss across the affected scopes and `C.32` for the candidate palette. Use `A.19.CPM` for comparison under a declared comparator, `G.5` only when selected-set result declaration is current, and `C.11` when final local choice is current. For audience publication, use `E.17` for a source-backed face and return to source and `E.24.PUB` for the publication occurrence and audience availability. Use `C.32.PAD` when a project architecture decision is current.

Stop the C.30.ILC use at the residual and first admissible move. If the case is only a conflict between two selected structures with no recoverable assignment to different declared composition scales or scopes, keep it in `C.30`, `C.30.ASV`, `D.3`, `D.4`, `C.28`, evidence, assurance, or decision patterns as applicable.

**Stop condition.** Stop when the account names the residual and the first warranted move, including a supported conclusion that no architecture move is needed. The triage does not measure scale preference, generate candidate architectures, mediate ethical conflict, or select a decision. Apply a subject pattern only when making a claim of its kind:

| Claim kind being made | Subject pattern to apply |
|---|---|
| measurement or characteristic claim | `C.16` or the characteristic pattern that defines or constrains the characteristic under evaluation |
| range of scales, RG or coarse-graining relation, what can still be determined after grouping, what remains open, or slope of the remaining loss against scale | `C.31.ASAP` for an architecture scale-preference claim; `C.29` for a remaining mathematical formulation, transfer or reliance question. |
| multilevel learning or frustration mathematical treatment with recoverable level or scale mapping | Retain an adequate domain result; use `C.29` for an unresolved formulation, transfer or reliance question, with its MLU form when needed. |
| candidate generation or residual-reducing candidate architecture moves | `C.32.MLAO` for alternatives that reduce the loss across the affected scopes; `C.32` for the candidate palette; `G.5` when selected-set result declaration is current; `E.17` for a source-backed publication face and source return and `E.24.PUB` for the publication occurrence and audience availability when publication is current; `C.11` when final local choice is current; `C.32.PAD` when a project architecture decision is current |
| final local choice | `C.11` |
| causal outcome claim | `C.28` |
| evidence or assurance | `A.10` for source recovery and bounded reliance; `G.6` for addressable provenance paths; `B.3` when a named assurance claim is current |
| ethical conflict description, mediation, or decision use | `D.3` for the ethical conflict description; `D.4` for mediation and decision use of that description |

**D.3 and D.4 boundary.** D.3 connects each ethical claim to the affected entity, relevant part–whole relation or other declared scope, value premise and any frame edition used, expected consequence, horizon, and evidence use or uncertainty when current, then states the tension among the sides. Identify the conflict-description episteme when the receiving use needs to cite or revise it. A D.4 use takes that description into mediation, refusal, evidence demand, causal return, assurance return, architecture return, accepted residual, or bounded decision use.

`C.30.ILC` handles architecture-specific recognition: whether the conflict or residual is borne by declared composition scales or declared scopes within a selected structure. Such a residual may concern allocation, interfaces, control rates, work reuse, evidence reuse, scale windows, or coarse-graining loss. Structural views may help describe the selected structure and locate the residual. `C.30.ILC` is a triage and architecture-move pattern, not an ethical mediation pattern.

**Which change does the conflict suggest?** Match the connection that limits the result to the first intervention worth investigating ([§5.3](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc53---who-can-remove-the-constraint)).

| Cue | Admissible architecture move | Non-admissible overread |
|---|---|---|
| Component optimization breaks integration | expose hidden coupling; add interface grammar; change allocation | Treat local performance as whole-holon adequacy. |
| Modularity reduces local work and increases exceptions | Use a covered exception, seek a decision about a proposed one, or revise the module boundary, work scope or evidence scope. | Treat a proposal as permission, or hide exceptions in an average with no declared scope, comparator and measurement basis. |
| Local autonomy conflicts with control scope | Check what the local agent can observe and affect before it must act. Consider changing control or allocation if the required coordination is missing (`C.30.LCA`). | Treat autonomy label as causal or safety proof. |
| Evidence reuse hides source loss | Recover what the new use needs or narrow reliance. For a subsequent use state when to return to the source. Use `A.10` for source recovery and bounded reliance, and `G.6` when the provenance path must remain addressable | Treat reused evidence as automatically valid in the wider scope. |
| A scale window changes the residual | Use `C.31.ASAP` to compare architectures over that range. Use `C.29` for a remaining formulation, transfer or reliance question. | Treat two observations as a universal scale law. |
| A frustration lens with recoverable level mapping or scale mapping makes candidate moves comparable | Resolve a remaining question of lens adequacy through `C.29`. Use `C.32.MLAO` and `C.32` when a residual-reducing candidate palette is current; use `G.5` only when selected-set result declaration is current | Treat an unassigned or same-scope structure conflict as RG mathematics or frustration mathematics, or treat a conflict across scales or scopes without a recoverable mapping as a global optimizer, proof, or selected architecture. |

For a multilevel-learning or frustration model, specify how each variable and interaction corresponds to the parts, their uses and the ranges of scales at issue. At each transfer between scales or uses, including any change of grouping, establish what the recipient can still decide or infer and which differences could escape observation. Use C.29 for a remaining formulation, transfer or reliance question; an adequate domain result can finish without its record form.

### C.30.ILC:5 - Archetypal Grounding

#### C.30.ILC:5.1 - Which failure does the exchange explain?

**Where to look first.** In an assembly cell, the motion of each arm contributes to the cell’s cycle. The controller also supplies records for an audit. An assembly team retunes the arm controllers. Individual arms finish faster, yet the team reports more cell stoppages and more audit exceptions. Which effect, if any, follows from the change?

- For the stoppages, compare the time the arm controller takes to acknowledge a request with the interval the cell controller allows. Use the active configuration and the recorded reason for a stop to distinguish a timeout from a shortage of material. To explain an increase across jobs, also check which jobs and operating conditions were compared.
- For the audit exceptions, compare the records the retuned controllers supply with the information the auditor needs to settle the question under review. Changed audit criteria can produce more exceptions even if the controllers supply the same records.

If an exchange can return an acknowledgement no earlier than 10 seconds after a request and the receiver accepts it only within 5 seconds of that same request, the design cannot complete that exchange as specified. The two bounds already settle the design decision. To attribute a particular cell stop to this conflict, establish which request was outstanding at the deadline, whether a reply had arrived by then and which rule actually stopped the cell. A competing explanation matters when it changes the causal account or the action the recipient needs. Apply C.28 when attributing a change in the rate of stops across jobs to the retuning.

Where the cell can continue after a timeout, check the result of that alternative. If a particular stop prompted the inquiry, establish what triggered it. Counts of stops and exceptions tell the team where to investigate. The result of the investigation determines whether to change the exchange, the control functions, the evidence supplied for the audit or something else. Use C.30.ASV when a structural view helps establish that result.

**Should the team replace the interface?** On another job the cell must accept every valid acknowledgement, which can take up to six seconds, and report a missing reply within eight. The only setting is how long to wait. At the limit the cell processes an arriving reply before declaring it missing. Reporting takes no further time. Every wait from six through eight seconds works. For a wait of *w* seconds, the margins are *w* − 6 for accepting a reply and 8 − *w* for reporting silence (§4). Increasing the wait from six to seven changes the margins from (0, 2) to (1, 1). The two margins depend on the same setting and move in opposite directions. Every valid reply still arrives within either waiting period. A report of silence goes out one second later. If reporting instead takes two seconds after waiting, the latest permissible start of reporting is six seconds. Only a six-second wait now works.

Return to immediate reporting. Now a reply at nine seconds must also be accepted. A report that a reply is missing must be correct when issued. Up to and including second eight the late reply and a missing reply can leave exactly the same observations. No rule using only those observations can report the missing reply in time and avoid reporting the late one as missing. Could the sender supply evidence by second eight that distinguishes these outcomes? Return to [§4](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc4---solution) with the new exchange and its own failure possibilities.

**What remains after the restriction ends?** In a test rig, only one arm may train at a time during start-up. Afterwards both may operate together. Compare repeated trials with and without the start-up restriction, using the same initial controllers, matched jobs and the same later operating rules. Suppose the controllers keep their learned settings. If the cycle times still differ beyond ordinary variation between trials, repeat the comparison after restoring the same settings on both sides. If that removes the difference, investigate the settings as a way the early restriction could affect later performance. Before ruling out the target cycle time, check whether the team can change those settings in operation or reach the target by another permitted route (§4).

An auditor wants to reconstruct who acted. A public reader wants to compare counts. Those purposes are compatible. Ask whether both recipients need the same view of the controller log. Suppose the auditor can identify the operator only from a name in the export, and the publication rule excludes names. A single identical export cannot serve both uses under these conditions. Giving the auditor access to a separate view would let the publisher omit names from the public one. If instead the auditor can already consult the internal log, the proposed extra export may be unnecessary. Return to [§4](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc4---solution). With a single export, including the name for the audit conflicts with omitting it from the publication. If both formats are available, each use is possible alone. With separate views the auditor can identify the operator and the public can compare counts without seeing names.

#### C.30.ILC:5.2 - What belongs to the whole and what limits it?

A practitioner’s “system level” can refer to the cell as a whole or to a decision entrusted to the cell operator. Grinding and packing can compete for the same power supply even when neither controls the other. An inspection may belong to a delivery even when it finished before packing began. An inspection for another order can compete for the same inspector during packing. If hiding a drawing layer concealed an annotation needed to read the design, restore its visibility for that use. To change the equipment itself, identify what that change would make possible in use, maintenance or another affected activity.

**An application to method design.** The evidence available to a method depends on what its evidence selection submethod admits. Take a method for reconstructing how a community chose among variants of a practice. One of its submethods selects the evidence. Suppose it admits only the inventor’s account. In a community that chose by comparing results after the inventor left, only the groups’ records preserve the reasons for the choice. Improving the transcription of the inventor’s account leaves the decisive evidence out. Change the selection rule to admit records of the comparison and check which variants the groups actually considered. Revising the rule in a handbook changes the description. The investigation gains access to the evidence when the investigator applies the rule and obtains the records. If neither group kept its records and no other evidence can establish the reasons, [changing the rule](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc4---solution) still leaves the past choice unexplained. For a future comparison, arrange for the groups to record which alternatives they considered and why they chose as they did.

#### C.30.ILC:5.3 - Who can remove the constraint?

**Does the new layout change the flow?** A team redraws its module boundaries and reports more order-to-cash exceptions. For the proposed layout, trace one eligible order through the required handoffs and identify any new transfer the design imposes. For the current workflow, compare the handoffs actually used for comparable orders before and after the change. The redrawn boundaries may simply expose transfers that already occurred. A new transfer can justify inspecting its interface. Attributing the rise in exceptions to that transfer requires comparing its effects under the relevant conditions. Use C.30.TFS-REL for the flow and C.16 for the exception measure. Suppose an order specification permits an alternate handoff for returns under a stated amount. A qualifying return can use it under that rule. If another order requires the customer’s agreement to the change, the team can explain the delay and request the exception. The original handoff stays due until the agreement takes effect.

**Could the agent have acted differently?** An agent pursuing a local objective enters a mode the supervisor has prohibited. Could a local rule have prevented the violation? Use the information available to the agent before it acts. If it can exclude that mode and still do the required work, check that repair. Suppose two situations call for incompatible actions. If the agent still cannot tell them apart when it must act, even after all the local checks it can make, no local rule can secure both outcomes. Investigate an earlier signal or a change to who chooses. If the job itself could change, take that proposal to whoever can authorise it. Keep the prohibition in force unless it is lawfully changed (§4). [Which observations would suffice](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca43---construct-the-information-that-makes-the-decision-possible)? Use `C.30.LCA` to check what the view shows. Establish safety, causality and gate decisions separately.

**Can the evidence be reused?** A reusable certification evidence set removes repeated evidence work for several product variants, but one variant has a hidden environment difference. Follow the test result to the operating conditions on which it depended. Compare those with the conditions for each variant. Where they differ, establish whether the original test covers the new range. If the summary cannot tell you, return to the test conditions in the source. Name the work and the evidence this affects. The practitioner uses `A.10` for source recovery and bounded reliance, and `G.6` when the provenance path must remain addressable. Check what the applicable certification rule accepts as evidence for that variant.

**When do we need other arrangements?** Several decompositions reduce local module work but each creates a different integration, control-rate, or evidence-reuse residual in another declared scope. `C.30.ILC` records the residuals and first architecture moves. If the team needs a residual-reducing candidate palette, stop the C.30.ILC use and apply `C.32.MLAO` for the residual-reducing frame and `C.32` for the candidate palette. Use `G.5` only when the palette or retained set must be declared as a selected-set result for downstream use. Return to [§4](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc4---solution) to distinguish an incompatibility from a failure of the options tried so far.

| Archetype | Without C.30.ILC | With C.30.ILC |
|---|---|---|
| Composition scales and scopes | A residual across component, system, episteme, publication-use, control, environment, or product-line scopes is called generic complexity. | The affected declared composition scales or declared scopes, the structure carrying the affected parts or scopes, the residual, and the first architecture move are named. Two drives each drawing 6 A meet their separate 8 A limits. If both currents are drawn from the same 10 A DC supply line, their total of 12 A exceeds its limit. If 6 A is sustained, staggering the starts still leaves 12 A once both are running. If 6 A occurs only at startup, the engineer can test a staggered schedule using the startup and running currents and the supply limit throughout. |
| Episteme as described holon | A diagram, measurement note, or conflict memo has its own structure, but a second description about it is interpreted as if it selected a repair. | The episteme can be the described holon; the description of that episteme remains separate from decision, evidence, measurement, selection, or mediation and is governed by the subject pattern when those claims are being made. |

### C.30.ILC:6 - Bias-Annotation

* **Local-success bias.** A local improvement is treated as whole-architecture improvement. Trace the change through the parts to what the whole can deliver. Check the other uses of the same contribution. Identify the larger whole or wider use and what still falls short.
* **Pseudo-level bias.** `Level`, `layer`, or `scope` sounds precise but no declared composition scale or declared scope exists. Find which part belongs to which whole or where each claim applies. Use `declaredHolonScaleRefs` or `declaredScopeRefs` for those findings (§4).
* **Generic-structure-conflict bias.** Before treating a conflict as architectural under this pattern, identify the affected parts, wholes or uses and how the structure couples their outcomes. Different uses of one system can conflict at a single scale. Use `C.30`, `C.30.ASV` or the subject pattern while the link remains unknown.
* **Frustration-ontology bias.** A useful conflict or frustration entry label becomes a new first-order architecture kind, physics ontology, biology ontology, or psychology claim. Repair by recovering declared composition scales or declared scopes, the structure carrying the affected parts or scopes, conflict carriers, residual-bearing locus, and the subject pattern for any lens, proof, evidence, mediation, or synthesis claim.
* **Global-optimizer bias.** To claim that the arrangement is optimal for the whole, justify the objective for the whole or make the conclusion conditional on that objective. Establish feasibility and show why no permitted alternative does better. Trace how local choices affect that objective, including shared resources and interactions. Use `C.29` for any remaining mathematical question and the relevant candidate or decision pattern for synthesis or selection.
* **Measurement-first bias.** A number is used as a cross-scope residual without identifying its characteristic, bearer or comparison basis. Use `C.16` or the applicable characteristic rule to establish that measurement; it may help discover the residual before architecture triage is complete. The architecture conclusion still needs the affected scopes and structural relation.
* **Mediation-default bias.** Every conflict is treated as ethical mediation or negotiation. Repair by checking whether the use under repair is architecture structure, allocation, interface grammar, control, work or evidence scope, source-return, or another architectural relation linking the affected scopes.
* **Synthesis-jump bias.** A local residual immediately triggers candidate generation. Repair by identifying the first admissible architecture move before applying `C.32.MLAO` and `C.32`; use `G.5` only when selected-set result declaration is current.

The conformance checklist below verifies the preceding guidance after the practitioner has chosen the repair action; it is not a required project control form and not a substitute for the card, note, view, relation, or repair guidance above.

### C.30.ILC:7 - Conformance Checklist

| ID | Check | Why it matters |
|---|---|---|
| CC-ILC-1 | A conforming use names `describedHolonRef`, the architecture concern, intended use, ClaimScope or qualification window when each changes the result, and any independently selected bounded model-use structure relied on. | Keeps the triage grounded without narrowing architecture to systems or making a generic context field supply locality. |
| CC-ILC-2 | A conforming use names declared composition scales or declared scopes, not only `level`, `layer`, `scope`, or `scale` prose. | Prevents pseudo-level and pseudo-scope reasoning. |
| CC-ILC-3 | A conforming use names the selected structure or structure kind that carries, separates, or relates the declared composition scales or scopes affected by the residual. | Distinguishes a residual across scales or scopes from a conflict confined to the same composition scale and scope or one whose relevant assignment is unknown. |
| CC-ILC-4 | A conforming use identifies the conflict carriers. What remains after any repair tried, or what rules out a local remedy? For a necessary change to the arrangement, show why the loss persists across eligible local choices. | Prevents premature synthesis and repeated local fixes. |
| CC-ILC-5 | Show how the dependence you found supports the proposed first move. Which choice could recover the result, or what justifies `noArchitectureMove`? Use `proposeBoundedException` for a proposal. For `applyBoundedException`, identify the rule or authorized act in force and show that it covers the case. | Makes the output action-guiding without candidate generation. |
| CC-ILC-6 | Evidence, assurance, measurement, causal, ethical, selection, scale, RG, coarse-graining, mathematical-lens, and residual-reducing candidate-set claim kinds use their subject patterns. | Prevents triage from becoming proof, lens adequacy, mediation, synthesis, or selection. |
| CC-ILC-7 | If a source-return condition is needed, the record states what hidden or lost distinction triggers return to the source. | Protects compressed and extracted views. |
| CC-ILC-8 | The stop condition is visible. | Prevents the triage pattern from expanding into a hidden prescribed sequence. |
| CC-ILC-9 | The mathematical account identifies what represents what, its assumptions and which conclusions the representation can and cannot support in the work (§4). C.29 is selected for unresolved formulation, transfer or reliance, not merely because mathematics is present. Candidate synthesis, selected-set declaration and publication retain the applicable C.32.MLAO/C.32, G.5, E.17 and E.24.PUB conditions. | Preserves the multilevel treatment and the ordinary sufficient result without importing ontology, proof or selection from the triage record. |

### C.30.ILC:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
|---|---|---|
| Generic complexity bucket | Everything becomes `complexity` or `interlevel conflict`. | Name declared composition scales or declared scopes, structure carrying the affected parts or scopes, residual, and first architecture move. |
| Assuming that two structures occupy different scales | Two structures are in tension, but the relevant declared composition scales or scopes and their relation are unrecovered. | Use `C.30`, `C.30.ASV`, `D.3`, `D.4`, `C.28`, evidence, assurance, or decision patterns as applicable; use C.30.ILC only when the conflict is across declared composition scales or scopes. |
| Frustration-as-ontology | `Frustration` is treated as a new FPF kind, psychological state, physics kind, biology kind, assurance score, or proof. | Keep frustration as an entry label; recover `FrustrationResidual`, conflict carriers, residual-bearing locus, and subject patterns for `C.29`, evidence, assurance, causal, mediation, or synthesis claims when those claim kinds are being made. |
| Optimization-as-global-proof | A local optimization claim is treated as proof that the whole architecture optimizes one global objective. | Test the claim for the whole (§6, Global-optimizer bias). Retain the relevant level or scale mapping and apply the mathematical, comparison and selection rules in §4 where needed. |
| Measurement-first conflict | An unspecified measurement is treated as the architectural conflict. | Recover the measured characteristic, bearer and comparison under `C.16` or its domain rule, then establish which declared scopes and relations make any observed loss architectural. Useful measurements need not wait for completed ILC triage. |
| Risk color as cross-scope decision | A red, yellow, or green risk cell, risk matrix, or maturity score decides the cross-scope architecture move or resource-allocation priority. | Recover the affected scopes, structure, residual and the loss or threat and measurement basis used. Establish an allocation or gate conclusion under its own applicable rule. A color alone supplies neither that rule nor its supporting facts. |
| Mediation-only conflict | A structural residual is treated as ethical mediation with no architecture move. | Use `D.3` only when an ethical conflict needs a description and `D.4` only when that description is being mediated or used in a decision. |
| Hidden candidate generation | The residual immediately spawns many designs. | State the first admissible move; apply `C.32.MLAO` and `C.32` only when residual-reducing candidate work is being claimed, and apply `G.5` only when selected-set result declaration is current. |
| Scope word without recoverable scope | The text relies on `level`, `layer`, `scale`, or `scope` without making its meaning recoverable. | Name the part and whole, scope or mapping in ordinary wording or the record. Keep an already clear local term; word shape alone establishes no scope relation. |

### C.30.ILC:9 - Consequences

The gain is an early architecture move that is small and precise. The practitioner can preserve useful problem language such as conflict, frustration, level, layer, or local optimization while making the affected scopes, relations and remaining loss inspectable.

C.30.ILC supplies the residual account and first warranted move, which can complete the receiving question. A further construction or evaluation uses the applicable subject pattern. Measurement, scale relation, RG relation, coarse-graining relation, mathematical lens use, ethical mediation, candidate generation, evidence, assurance, and final choice remain outside until those claims are being made.

Use `C.30.ILC` to identify the residual that makes optimization relevant. Use `C.29` for a remaining mathematical formulation, transfer or reliance question, retaining the applicable level or scale mapping and preservation/loss boundary; an adequate domain result can be used directly. `C.32.MLAO` and `C.32` supply residual-reducing candidate frames and palettes, `G.5` supplies selected-set result declaration, and `C.32.PAD` governs a project architecture decision when those results are needed. For publication, use `E.17` for a source-backed face and source return and `E.24.PUB` for the publication occurrence and audience availability.

### C.30.ILC:10 - Rationale

A constituent contributes to the whole through its actual connections. Change one connection and the same local performance can yield a different result for the whole. A claim about that result also has a scope. It may hold for just one use or for all uses under consideration. Keeping these questions distinct lets the architect find both a change that works for one use at the expense of another and a combination that works for them together.

A local improvement can settle the architectural question when the dependence is understood and the other outcomes remain attainable under that choice. Where the same connection frustrates every local choice under consideration, the architect has reason to examine the connection itself.

`C.30.ILC` keeps the entry label but recovers the architecture relation or structure claim. It treats conflict or frustration as architecture-shaping only when declared composition scales or declared scopes, the structure carrying the affected parts or scopes, conflict carriers, and residual-bearing loci are named. This lets FPF preserve the practical intuition without introducing a second ontology of levels, a hidden measurement pattern, a physics or biology transfer, a global optimizer proof, or a prescribed architecture work order.

### C.30.ILC:11 - SoTA-Echoing

| SoTA and practice source | What it contributes | FPF adoption stance | Practitioner implication |
|---|---|---|---|
| Which shared decision deserves analysis? [Kazman, Klein and Clements, ATAM, 2000](https://sei.cmu.edu/documents/629/2000_005_001_13706.pdf#page=35), on sensitivity and tradeoff points. | Identify the architectural property to which each response is sensitive. A tradeoff point involves different quality attributes. | **Adopt** this way to focus an investigation. **Adapt** it in §4 to trace one decision across uses and scopes, even for one attribute. For incompatibility, derive the choices each demand admits and test the complete choices together. | A shared sensitivity can direct a low-cost inquiry. Opposing changes in performance can still leave both responses within their limits (§5.1). Reopen the comparison if new uses, joint limits or later information change the available choices. |
| Can a constraint at one scale still matter at another after it ends? [Vanchurin, Wolf, Katsnelson and Koonin, 2022, E2](https://pmc.ncbi.nlm.nih.gov/articles/PMC8833143/), and [Akhtyrchenko, Katsnelson and Ustyuzhanin, 2026, C5 and §5.1](https://arxiv.org/html/2606.17091v1#S5). | The first relates competing optima across scales to frustration. The second compares how dynamics develop with and without an early spatial constraint against ordinary variation between runs in the models studied. | **Adapt** the question and the comparison in §4 and §5.1. Looking only at the present limits can miss a continuing effect of earlier decisions. Repeated comparisons cost more and require a defensible correspondence between the scales. | A measured difference or a Multi-Scale Path Divergence score alone cannot establish architectural impossibility. Reconsider the diagnosis if the effect disappears on repetition or a permitted intervention recovers the result. For the mathematical model and the limits of transfer use C.29. |
| Control and cyber-physical systems practice. | Local autonomy, feedback, supervisor relations, and rate separation can create cross-scope conflict. | Reuse through `C.30.LCA`, `B.2.5`, `C.27`, and `A.3.3`; do not let ILC carry control proof. | A control conflict is governed by control-structure or dynamics patterns only when those claims are being made. |
| FPF source-return and semantic-coarsening discipline. | Compressed views and reusable records can hide distinctions that matter in a wider scope. | Adopt: add `sourceReturnCondition?` when hidden distinctions carry the residual. | A bounded exception or source-return trigger may be the correct first move. |

### C.30.ILC:12 - Relations

* Builds on `C.30` and `C.30.ASV` for grounded architecture, selected-structure, and structural-view adequacy.
* Uses `A.22` for selected-structure grounding.
* When the residual concerns flow, control, function, allocation, module, or interface structure, use the applicable pattern: `C.30.TFS-REL` for the bounded architecture-use record connecting an architecture locus to a transformation-flow structure or network; `C.30.LCA` for the selected control structure, its description, and view conformance when current; `A.6.F` for function-use repair; and `A.6.M` for module-interface claim repair.
* Applies `C.16` or the characteristic pattern that defines or constrains the characteristic under evaluation for measurement or characteristic claims.
* Uses `C.29` for a remaining question about mathematical formulation, transfer or reliance. For a multilevel-learning or frustration lens, retain the applicable level or scale mapping and preservation/loss boundary; `MLU.Description@MultilevelLearningFrustration` is an available form for that account. Apply `C.31.ASAP` for a separate architecture scale-preference claim.
* Applies `C.32.P2S` when residual triage must continue through problem-to-structure architecturing; applies `C.32.MLAO` for alternatives that reduce losses across scales or scopes and `C.32` for candidate palettes; applies `G.5` only when selected-set result declaration is current.

For these claims and uses, apply:

| Claim or use | Pattern |
|---|---|
| Final local choice | `C.11` |
| Causal outcome claims | `C.28` |
| Source recovery and bounded reliance | `A.10` |
| Addressable provenance paths | `G.6` |
| A named assurance claim, when current | `B.3` |
| Ethical conflict description | `D.3` |
| Mediation and decision use of that description | `D.4` |

When audience availability is current, use `E.17` for a source-backed face and return to source and `E.24.PUB` for the publication occurrence, form, carrier, audience, bounded use, and availability. Use `C.30.ILC` only to triage a cross-scope architecture residual.

### C.30.ILC:End
