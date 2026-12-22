## C.30.ILC - Cross-Scope Architecture Residual Triage

> **Type:** Architectural subpattern under C.30
> **Status:** Stable
> **Normativity:** Normative for FPF pattern, companion-text, and project-description use that claims architecture-specific residuals across declared scopes.

### C.30.ILC:1 - Problem frame

Use this pattern to decide **where to intervene when a local improvement impairs another result**. Does the loss follow from the way contributions fit together? Can a different local choice recover both results within the present architecture? Or is there a particular connection to reconsider?

**Follow the effect.** Start with the outcome at stake and the alternative being considered. Ask what the outcome depends on and what the alternative changes. Where the outcome depends on composition, trace how the contribution of a constituent reaches the whole. Where a contribution, resource or piece of information has several uses, ask what each use draws on and under what conditions. Follow whichever dependencies can change the answer. A constituent can serve several wholes. A single use can draw on several constituents. The resulting account can cross both scales of a holon and the boundaries of particular uses.

These questions often arise when practitioners say things like:

```text
"Optimization at the component scope breaks the wider holon."
"We added modularity, but integration exceptions grew."
"Local agent autonomy conflicts with the control or policy scope."
"At one scale window the architecture is stable; at the next, bespoke bridges appear."
"The team optimizes latency, but the evidence or assurance scope becomes unrepairable."
"We may need to add, split, or mediate a constituent or encompassing whole, a declared scope, a control layer, interface grammar, work scope, or evidence scope, but it is not clear which architecture move is admissible."
```

**Where to look first.** In an assembly cell, the motion of each arm contributes to the cell’s cycle. The controller also supplies records for an audit. An assembly team retunes the arm controllers. Individual arms finish faster, yet the team reports more cell stoppages and more audit exceptions. Which effect, if any, follows from the change?

- For the stoppages, compare the time the arm controller takes to acknowledge a request with the interval the cell controller allows. Use the active configuration and the recorded reason for a stop to distinguish a timeout from a shortage of material. To explain an increase across jobs, also check which jobs and operating conditions were compared.
- For the audit exceptions, compare the records the retuned controllers supply with the information the auditor needs to settle the question under review. Changed audit criteria can produce more exceptions even if the controllers supply the same records.

If the earliest possible acknowledgement comes after the cell’s deadline, that interface cannot support a cycle that depends on a timely reply. Where the cell can continue after a timeout, check the result of that alternative. If a particular stop prompted the inquiry, establish what triggered it. Counts of stops and exceptions tell the team where to investigate. The result of the investigation determines whether to change the exchange, the control functions, the evidence supplied for the audit or something else. Use C.30.ASV when a structural view helps establish that result.

Name the affected composition scales or scopes and the dependency that links the results. Explain which choice remains possible within the present arrangement. If the arrangement prevents the combination, identify what would have to change and why. An ordinary explanation can finish the work. Use `CrossScopeArchitectureResidualTriageRecord@Context` when a comparable record would help the recipient.

The primary `EntityOfConcern` is the remaining loss across scales of a holon or across other declared scopes in the described holon or holon family for a named architecture concern and intended use. The described holon may be an admitted system, organization-as-system, episteme, method, work occurrence, discipline, or another admitted holon kind. Publication-family material uses the episteme and publication patterns. A MethodDescription is an episteme; a Method uses `A.3.1` and the relations claimed for it.

A phrase in a description, a diagram label, or a mathematical-lens output may make the residual visible, but it is not the residual itself and does not become the center of this pattern.

**What is in conflict?** A `CrossScopeArchitectureConflict@Context` concerns an arrangement of one holon or family in which improving one result impairs another across scales of composition or across the scopes in which those results matter. It can also concern a combination of results that the arrangement rules out. Trace the dependence through the actual structure. It might concern what can pass through an interface, how a resource is allocated, the timing of an action or what evidence is accessible. The grounds can differ. A physical limit constrains what can happen. An acceptance rule identifies what a recipient will take. A hypothesis about what the recipient needs is open to correction.

**Composition** tells you which parts constitute a whole and, with the way they interact, what their contributions can achieve together. **Scope** tells you where a claim holds or a condition applies. Determine both wherever the inference needs them. For a contribution to several wholes, find out whether they can use it on the same terms. Even at a single scale, two uses may compete for one resource. Different purposes can also be served together.

For example, an auditor wants to reconstruct who acted. A public reader wants to compare counts. Those purposes are compatible. Ask whether both recipients need the same view of the controller log. Suppose the auditor can identify the operator only from a name in the export, and the publication rule excludes names. A single identical export cannot serve both uses under these conditions. Giving the auditor access to a separate view would let the publisher omit names from the public one. If the auditor can already consult the internal log, the proposed extra export may be unnecessary.

Keep a conflict confined to one scale and scope with its subject method. Where the connection across scopes is still a conjecture, state what observation or design fact would settle it.

Use `FrustrationResidual` for a loss that persists as one result improves at another’s expense. State which local changes have been tried and what remains, or give a reason why changes of that kind cannot suffice. With one shared export and the two conditions above, changing the name field alone always leaves one use unsupported.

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

It asks which declared composition scale, declared scope, aggregation scope, control layer, organizational scope, work scope, evidence scope, system scope, environment scope, scale window, interface grammar, allocation boundary, publication section, or source-return condition bears the residual. For a composition scale, identify the kind of whole, its constituents and the relation the residual depends on. A system, a body of knowledge or an occurrence of Work can each have relevant constituents. Comparing a service model with a less detailed model of the same service raises a different question. Which relevant distinctions does the second model still carry? Use B.5.MR if the comparison is one of refinement.

Use the subject pattern when the issue under repair is only ethical value framing, ethical conflict structure, ethical mediation or decision use, measurement, scale relation, coarse-graining relation, mathematical-lens validation, candidate generation, residual-reducing candidate-set work, final selection, causal outcome, evidence, or assurance. Return to C.30.ILC when a dependence across composition scales or scopes raises a question about the arrangement itself.

### C.30.ILC:2 - Problem

A local comparison answers which variant improves the chosen property of a part. An architect also needs to know what the change permits the whole to achieve, which other uses it affects and whether a different arrangement is worth considering. The answer depends on how the contributions interact and on which choices are still open.

A loss can arise because the parts no longer work together, because one use precludes another, or because a model hides a combination that would work. Locate the dependence before choosing what to change.

For a multilevel, scale or coarse-graining treatment, retain its mapping and assumptions. Use `C.29` to establish or check a mapping or other unresolved mathematical step. For an architecture preference across a stated scale window use `C.31.ASAP`.

Use `C.32.MLAO` and `C.32` for residual-reducing candidate work, and use `G.5` only to declare a selected-set result. If that result is made available to an audience, use `E.17` for a source-backed publication face and return to source and `E.24.PUB` for the publication occurrence, form, carrier, audience, bounded use, and availability.

An ordinary conflict between structures is not enough for the RG lens or frustration mathematical lens, but a conflict between structures assigned to different declared composition scales or scale windows may be enough when the mapping, preserved-structure line, and lost-structure line are recoverable. The first C.30.ILC output is the grounded residual account and first warranted move.

Without a pattern, teams either discuss the residual as vague `complexity`, treat it as an ordinary negotiation problem, jump into measurement, use mathematical frustration language as proof, or jump to candidate generation too early. `C.30.ILC` keeps the first move small: identify whether the residual is architecture-shaping and name the first admissible architecture move or subject-pattern application.

The practical work is often not to draw another view. It is to assign the residual to the locus named by value that can bear it: declared composition scale, declared scope, structure connecting the affected parts or uses, structure kind, constraint, characteristic or Q-bundle, evidence-reuse boundary, source-return condition, or non-architecture claim kind.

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

1. **Recover the use and the scope of the decision.** What would each participant be able to do, with what result and under what conditions? Establish which results are sought together, which are alternatives and which situations the answer has to cover. Distinguish a preference, a condition of acceptance and a conjecture about how to achieve the result. If the proposed test misses what matters in use, reconsider that test with the recipient.
2. **Find what connects the results.** For each change follow the contribution that changes, through its interactions, to every affected use relevant to the decision. Ask in the other direction what each use depends on. Where the dependencies meet, identify the choice, limit or relation they share. In a composition, explain how the parts jointly produce the result at the scale of the whole. For a shared resource establish who can use how much of it and when. If the accounts only meet in a description, check how they relate in the proposed or operating arrangement itself.
3. **Work out what the arrangement permits.** Hold the relevant conditions fixed and compare the available choices. To show a trade-off, establish what improves and what deteriorates for the change in question. To show feasibility, give a way to obtain the whole combination. To rule it out, explain what blocks every way still open within the stated boundary. Test the full combination when several contributions depend on a common limit. Each pair can fit while their total exceeds it. If the choice can be revised as conditions vary, establish what the decision maker can learn in time. The ability to choose a different arrangement in each situation helps only when that choice is available.
4. **Locate what would have to change.** Which choices can be varied locally while the same arrangement of parts, interfaces and responsibilities remains in force? If one works, give its conditions. If a shared relation prevents the needed combination throughout that range, identify that relation and what a different arrangement would have to make possible. If a loss remains acceptable, give the grounds for retaining the arrangement. When evidence is incomplete, identify what could change the choice and the best warranted action in the meantime.

**Why start at that connection?** A particular choice can cause a loss even when the architecture permits a better choice. Suppose several results depend on one decision. Work back from each result. Which options would make that result impossible under the conditions of use? If this rules out every available option, identify what in the arrangement makes the decision common to all those uses or limits the options. If an option remains, work forward again. Can the contributors actually obtain all the results together with that choice and the means they share? Removing a single obstruction may only expose another one. Follow the proposed change back through the dependent uses before treating it as sufficient. If the obstruction was an assumption about use, resolve that question with the affected participants before redesigning the parts. If the connection is fixed and the result is negotiable, take the incompatibility to whoever can revise the agreement.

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

**Layer, level, tier, stack, and declared-scope labels.** Use `declaredHolonScaleRefs` for the named parts and wholes. State the kind of holon and what each constituent belongs to. Use `declaredScopeRefs` to say where each condition applies, as with the two uses of the log. A practitioner’s “system level” may refer to the cell as a whole or to a decision entrusted to the cell operator. Which fact matters to the proposed change? For control functions, ranges of operation and other scopes see C.30.STRAT:4.2.

For Work, check which actions actually formed part of the occurrence. An inspection may belong to a delivery even when it finished before packing began. An inspection for another order can compete for the same inspector during packing.

**An application to method design.** The evidence available to a method depends on what its evidence selection submethod admits. Take a method for reconstructing how a community chose among variants of a practice. One of its submethods selects the evidence. Suppose it admits only the inventor’s account. In a community that chose by comparing results after the inventor left, only the groups’ records preserve the reasons for the choice. Improving the transcription of the inventor’s account leaves the decisive evidence out. Change the selection rule to admit records of the comparison and check which variants the groups actually considered. Revising the rule in a handbook changes the description. The investigation gains access to the evidence when the investigator applies the rule and obtains the records.

**Reading existing architecture records.** Read the previous field `declaredCompositionScaleRefs` as `declaredHolonScaleRefs`. The individual reference and type `declaredCompositionScaleRef` and `DeclaredCompositionScaleRef` correspond to `declaredHolonScaleRef` and `DeclaredHolonScaleRef`. The System-specific forms `declaredSystemCompositionScaleRef` and `DeclaredSystemCompositionScaleRef` correspond to `declaredSystemHolonScaleRef` and `DeclaredSystemHolonScaleRef`. The old actions `splitDeclaredCompositionScale` / `mergeDeclaredCompositionScale` and `splitDeclaredSystemCompositionScale` / `mergeDeclaredSystemCompositionScale` have the same meanings as `splitDeclaredHolonScale` / `mergeDeclaredHolonScale` and `splitDeclaredSystemHolonScale` / `mergeDeclaredSystemHolonScale`, respectively. A saved record with these fields keeps its references to the same parts or wholes. In a saved record, check the scope and source behind an earlier `AssuranceRequirementRef` before using it as an `AssuranceConditionRef`. For an older `acceptBoundedException` entry, consult the decision or standing rule to learn whether the exception took effect. Keep its status open if that basis is missing.

For a source label such as layer, level, tier or stack, identify the scopes involved and where their conditions conflict. A control-layer reference can name the decisions sharing a responsibility. A holon-scale reference locates a constituent or a whole. Grinding and packing may compete for the same power supply even when neither controls the other. Use the applicable declared scopes, including `OtherDeclaredScopeRef` for a functional grouping when needed. If hiding a drawing layer concealed an annotation needed to read the design, restore its visibility for that use. To change the equipment itself, identify what that change would make possible in use, maintenance or another affected activity.

A move such as `splitDeclaredHolonScale`, `splitDeclaredScope`, or, when System composition is at issue, `splitDeclaredSystemHolonScale` is admissible only when the affected composition scale, scope, selected structure, System constituent or encompassing System, aggregation scope, control layer, organization scope, work scope, evidence scope, system scope, environment scope, rate band, scale window, publication section, or source-return condition is named.

Recover which structure, System composition or rate band the source refers to and what separates its members.

**When does the remaining loss call for an architectural change?** A conflict is architecture-shaping only when the account identifies the declared composition scales or declared scopes, the selected structure or structure kind that carries them, and the conflict carrier: constraint, objective, admissibility condition, tempo, resource allocation, information-transfer relation, or condition for relying on the result. A failed repair can locate a loss worth investigating. To show that meeting the requirement demands a change to the arrangement, identify what blocks every eligible local choice (§4). A change may still be preferable on cost or other grounds when a local repair works. Complexity-growth pressure is only a candidate reason to add, split, mediate, or stabilize structure when that change is expected to reduce the residual enough to justify the new cost and its own residue.

Identify the constraints whose combination matters, their connections and what their sources establish. When different models group the arrangements differently, check whether the apparently conflicting conditions can occur together in the use under inquiry. If separate summaries lost their pairing, restore the joint constraint before attributing a conflict to the architecture. The loss of that relation can itself answer a question about the descriptions. If an exchange can return an acknowledgement no earlier than 10 seconds after a request and the receiver accepts it only within 5 seconds of that same request, the design cannot complete that exchange as specified. The two bounds already settle the design decision. To attribute a particular cell stop to this conflict, establish which request was outstanding at the deadline, whether a reply had arrived by then and which rule actually stopped the cell. A competing explanation matters when it changes the causal account or the action the recipient needs. Apply C.28 when attributing a change in the rate of stops across jobs to the retuning.

**Multilevel optimization boundary.** First establish whether local optimization at one composition scale or scope degrades another declared composition scale or scope. This triage neither optimizes the architecture nor proves that one global function exists. A mathematical treatment needs a recoverable mapping between declared levels, scopes, scale windows or coarse-graining steps, with the distinctions preserved and lost for its use. Retain an adequate domain treatment directly. Use C.29 when formulation, transfer or reliance remains unresolved; its `MLU.Description@MultilevelLearningFrustration` form is optional unless the receiving interface requires it.

Conflicting structures can enter this lens only when each structure is assigned to a declared composition scale, scope, scale window, or coarse-graining step and the mapping identifies the interacting levels in the mathematical model. If scale window, RG relation, coarse-graining relation, preserved structure, lost structure, or conflict residual slope becomes an architecture scale-preference claim, use `C.31.ASAP` and use C.29 for any remaining mathematical formulation, transfer or reliance question.

If the practitioner needs to generate residual-reducing candidate architecture moves, apply `C.32.MLAO` for ways to reduce the loss across the affected scopes and `C.32` for the candidate palette. Use `A.19.CPM` for comparison under a declared comparator, `G.5` only when selected-set result declaration is current, and `C.11` when final local choice is current. For audience publication, use `E.17` for a source-backed face and return to source and `E.24.PUB` for the publication occurrence and audience availability. Use `C.32.PAD` when a project architecture decision is current.

Stop the C.30.ILC use at the residual and first admissible move. If the case is only a conflict between two selected structures with no recoverable assignment to different declared composition scales or scopes, keep it in `C.30`, `C.30.ASV`, `D.3`, `D.4`, `C.28`, evidence, assurance, or decision patterns as applicable.

**Stop condition.** Stop when the account names the residual and the first warranted move, including a supported conclusion that no architecture move is needed. The triage does not measure scale preference, generate candidate architectures, mediate ethical conflict, or select a decision. Apply a subject pattern only when making a claim of its kind:

| Claim kind being made | Subject pattern to apply |
|---|---|
| measurement or characteristic claim | `C.16` or the characteristic pattern that defines or constrains the characteristic under evaluation |
| scale window, RG relation, coarse-graining relation, preserved structure, lost structure, or conflict residual slope | `C.31.ASAP` for an architecture scale-preference claim; `C.29` for a remaining mathematical formulation, transfer or reliance question. |
| multilevel learning or frustration mathematical treatment with recoverable level or scale mapping | Retain an adequate domain result; use `C.29` for an unresolved formulation, transfer or reliance question, with its MLU form when needed. |
| candidate generation or residual-reducing candidate architecture moves | `C.32.MLAO` for alternatives that reduce the loss across the affected scopes; `C.32` for the candidate palette; `G.5` when selected-set result declaration is current; `E.17` for a source-backed publication face and source return and `E.24.PUB` for the publication occurrence and audience availability when publication is current; `C.11` when final local choice is current; `C.32.PAD` when a project architecture decision is current |
| final local choice | `C.11` |
| causal outcome claim | `C.28` |
| evidence or assurance | `A.10` for source recovery and bounded reliance; `G.6` for addressable provenance paths; `B.3` when a named assurance claim is current |
| ethical conflict description, mediation, or decision use | `D.3` for the ethical conflict description; `D.4` for mediation and decision use of that description |

**D.3 and D.4 boundary.** D.3 connects each ethical claim to the affected entity, relevant part–whole relation or other declared scope, value premise and any frame edition used, expected consequence, horizon, and evidence use or uncertainty when current, then states the tension among the sides. Identify the conflict-description episteme when the receiving use needs to cite or revise it. A D.4 use takes that description into mediation, refusal, evidence demand, causal return, assurance return, architecture return, accepted residual, or bounded decision use.

`C.30.ILC` handles architecture-specific recognition: whether the conflict or residual is borne by declared composition scales or declared scopes within a selected structure. Such a residual may concern allocation, interfaces, control rates, work reuse, evidence reuse, scale windows, or coarse-graining loss. Structural views may help describe the selected structure and locate the residual. `C.30.ILC` is a triage and architecture-move pattern, not an ethical mediation pattern.

**Architecture-move examples.**

| Cue | Admissible architecture move | Non-admissible overread |
|---|---|---|
| Component optimization breaks integration | expose hidden coupling; add interface grammar; change allocation | Treat local performance as whole-holon adequacy. |
| Modularity reduces local work and increases exceptions | Use a covered exception, seek a decision about a proposed one, or revise the module boundary, work scope or evidence scope. | Treat a proposal as permission, or hide exceptions in an average with no declared scope, comparator and measurement basis. |
| Local autonomy conflicts with control scope | Check what the local agent can observe and affect before it must act. Consider changing control or allocation if the required coordination is missing (`C.30.LCA`). | Treat autonomy label as causal or safety proof. |
| Evidence reuse hides source loss | Recover what the new use needs or narrow reliance. For a subsequent use state when to return to the source. Use `A.10` for source recovery and bounded reliance, and `G.6` when the provenance path must remain addressable | Treat reused evidence as automatically valid in the wider scope. |
| A scale window changes the residual | Use `C.31.ASAP` for a preference over scale. Use `C.29` for a remaining formulation, transfer or reliance question. | Treat two observations as a universal scale law. |
| A frustration lens with recoverable level mapping or scale mapping makes candidate moves comparable | Resolve a remaining question of lens adequacy through `C.29`. Use `C.32.MLAO` and `C.32` when a residual-reducing candidate palette is current; use `G.5` only when selected-set result declaration is current | Treat an unassigned or same-scope structure conflict as RG mathematics or frustration mathematics, or treat a conflict across scales or scopes without a recoverable mapping as a global optimizer, proof, or selected architecture. |

**Worked slice A — clean module layout, bad flow.** A team redraws its module boundaries and reports more order-to-cash exceptions. For the proposed layout, trace one eligible order through the required handoffs and identify any new transfer the design imposes. For the current workflow, compare the handoffs actually used for comparable orders before and after the change. The redrawn boundaries may simply expose transfers that already occurred. A new transfer can justify inspecting its interface. Attributing the rise in exceptions to that transfer requires comparing its effects under the relevant conditions. Use C.30.TFS-REL for the flow and C.16 for the exception measure. Suppose an order specification permits an alternate handoff for returns under a stated amount. A qualifying return can use it under that rule. If another order requires the customer’s agreement to the change, the team can explain the delay and request the exception. The original handoff stays due until the agreement takes effect.

**Worked slice B - AI agent control conflict.** An agent pursuing a local objective enters a mode the supervisor has prohibited. Could a local rule have prevented the violation? Use the information available to the agent before it acts. If it can exclude that mode and still do the required work, check that repair. If two situations still indistinguishable by the time it must act, even with the local checks available, require incompatible actions, even perfect local optimization cannot meet both demands. Investigate an earlier signal, a change to who chooses or a revision of the requirements (§4, `C.30.LCA`). Establish safety, causality and gate decisions separately.

**Worked slice C - evidence scope residue.** A reusable certification evidence set removes repeated evidence work for several product variants, but one variant has a hidden environment difference. `C.30.ILC` names the work scope or evidence scope and source-return condition. The practitioner uses `A.10` for source recovery and bounded reliance, and `G.6` when the provenance path must remain addressable. Check what the applicable certification rule accepts as evidence for that variant.

**Worked slice D - frustration residual before synthesis.** Several decompositions reduce local module work but each creates a different integration, control-rate, or evidence-reuse residual in another declared scope. `C.30.ILC` records the residuals and first architecture moves. If the team needs a residual-reducing candidate palette, stop the C.30.ILC use and apply `C.32.MLAO` for the residual-reducing frame and `C.32` for the candidate palette. Use `G.5` only when the palette or retained set must be declared as a selected-set result for downstream use.

A multilevel-learning or frustration treatment retains the relevant level, scope, scale-window or coarse-graining mapping and the distinctions it preserves or loses. Use C.29 for a remaining formulation, transfer or reliance question; an adequate domain result can finish without its record form.

### C.30.ILC:5 - Archetypal Grounding

| Archetype | Without C.30.ILC | With C.30.ILC |
|---|---|---|
| Composition scales and scopes | A residual across component, system, episteme, publication-use, control, environment, or product-line scopes is called generic complexity. | The affected declared composition scales or declared scopes, the structure carrying the affected parts or scopes, the residual, and the first architecture move are named. Two drives each drawing 6 A meet their separate 8 A limits. If both currents are drawn from the same 10 A DC supply line, their total of 12 A exceeds its limit. If 6 A is sustained, staggering the starts still leaves 12 A once both are running. If 6 A occurs only at startup, the engineer can test a staggered schedule using the startup and running currents and the supply limit throughout. |
| Episteme as described holon | A diagram, measurement note, or conflict memo has its own structure, but a second description about it is interpreted as if it selected a repair. | The episteme can be the described holon; the description of that episteme remains separate from decision, evidence, measurement, selection, or mediation and is governed by the subject pattern when those claims are being made. |

### C.30.ILC:6 - Bias-Annotation

* **Local-success bias.** A local improvement is treated as whole-architecture improvement. Repair by naming the wider declared composition scale or declared scope and the residual.
* **Pseudo-level bias.** `Level`, `layer`, or `scope` sounds precise but no declared composition scale or declared scope exists. Repair through `declaredHolonScaleRefs` or `declaredScopeRefs`.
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
| CC-ILC-9 | A mathematical treatment retains the mapping, assumptions and preservation/loss conditions needed by its use. C.29 is selected for unresolved formulation, transfer or reliance, not merely because mathematics is present. Candidate synthesis, selected-set declaration and publication retain the applicable C.32.MLAO/C.32, G.5, E.17 and E.24.PUB conditions. | Preserves the multilevel treatment and the ordinary sufficient result without importing ontology, proof or selection from the triage record. |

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
| Scenario-based architecture trade-off practice, with ATAM-like reasoning used here as lineage and practice source for concern, scenario, sensitivity point, and trade-off recognition rather than as a decision or evidence method. | Architecture work often starts from cross-concern and cross-scope trade-offs rather than one local measurement result. | Adopt and adapt: use the conflict cue for triage, require declared composition scales or scopes, structure carrying the affected parts or scopes, and subject patterns for final selection, evidence, assurance, and gate passage. | A residual can start an architecture move without becoming a decision, proof, or safety case. |
| Vanchurin, Wolf, Katsnelson, and Koonin multilevel learning and frustration line, plus the Akhtyrchenko, Katsnelson, and Ustyuzhanin 2026 MSPD paper as selected source pressure rather than full-literature ranking. | Local optimization at one declared composition scale, scope, or relation between affected structures can create persistent residual in another; frustrated optimization and MSPD-like reasoning can be candidate mathematical lenses when a level mapping or scale mapping is recoverable. | Use this line for architecture triage. A remaining mathematical formulation, transfer or reliance question uses `C.29`, with `MLU.Description@MultilevelLearningFrustration` available when that form helps retain the mapping and preservation/loss boundary. | First recover composition scales or scopes, structure carrying the affected parts or scopes, conflict carriers, residual-bearing locus, local repair, and the first architecture move. Keep an adequate domain result; apply `C.32.MLAO` and `C.32` when residual-reducing candidate work is needed and `G.5` when selected-set result declaration is current. |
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
