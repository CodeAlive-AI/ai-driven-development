## C.32.MLAO - Architecture Candidates to Reduce Cross-Scope Residuals

> **Type:** Architectural subpattern under C.32
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.32.MLAO:1 - Problem frame

Use this pattern when you have located a loss that persists under the present architecture and need alternatives for a given period. What prevents the contributions from working together? What could change that dependence? Start from the affected results and the connection identified under `C.30.ILC`. A change may help the whole and harm a constituent, or improve one use of a shared result while impairing another. Both effects can occur together.

Primary working reader: an architect or architecture-responsible practitioner who has already recovered a residual and must prepare candidate changes without calling a local improvement a whole-holon optimum.

Typical entry phrases:

```text
"The local architecture improvement made another scope worse."
"The platform helps product teams but grows evidence exceptions."
"Local agent autonomy conflicts with the control or policy scope."
"The method template speeds authoring and slows review."
"The graph looks better, but which architecture change reduced the residual?"
```

**First-minute use slice.** A product-family team finds that local variants ship earlier while the family spends more time on certification exceptions. A narrower interface might eliminate a class of exceptions. Could [one examination](79-c-32---architecture-candidate-synthesis.md#c324---solution) cover the shared design while each installation still needs a local check? Keeping an uncommon variant can also be adequate. For each candidate, follow one affected delivery through certification and identify the change that would remove a check or add work. Each trace can establish where work is removed, added or transferred in that delivery. For a conclusion about the family, establish which deliveries the claim covers. Recover their mix or frequency when it could change the comparison. If the same check can be eliminated for every variant and that alone settles the choice, the mix can remain open. Use applicable rules, bounds or records of the mix to determine whether the choice holds across the deliveries in question. The team can make this comparison before installing either design.

The primary `EntityOfConcern` is a residual-reducing candidate frame for one grounded architecture question. The frame identifies conditions that conflict when the required contributions are combined. Each pair may be compatible while the whole combination exceeds a shared limit. Identify the combination the original question actually requires. A candidate may change how contributions are provided or connected. If it depends on a different use or a revised agreement, say who can choose that change and assess it on that basis. When previous work transferred a burden, follow it to the participant who now bears it. The described holon can be a system, organization-as-system, discipline, AI-agent setup, built asset, episteme, work occurrence, or an instance of another admitted holon kind. Recover source labels such as practice, culture, tradition, style, or method before architecture use. Use `E.10.ROLE` for unresolved `role` wording: it may resolve to a local system-role kind, an assignment occurrence, a participant position in a direct relation, a function claim, an organization or representation position, or ordinary wording. Carry only the recovered object or relation, never a generic role-side structure. Candidate Systems, assignments, Methods, plans, and structures remain modal content until their own facts obtain; a publication family appears only under its applicable pattern. Use `E.24.PUB` for a publication occurrence and audience availability; add `E.17` when a source-backed face and source return are needed. C.32.MLAO is not a universal optimizer, adequacy claim, selector, decision, assurance argument, publication pattern, or software-system-only pattern.

What goes wrong if C.32.MLAO is missed: local success is called whole-holon architecture success, or an optimization phrase hides the residual that shifted to another composition scale or another declared scope.

For each design you develop, explain how it would reduce the loss, who might take on new work and which uses would still be possible. Include when to go back to the source if a later use needs details you left out.

Begin with the scoped conditions the affected contributions must meet together. Trace their connection to the recipient and propose a change that could make the conditions jointly achievable. Include any work, delay or loss a proposal moves to another participant.

A reader should be able to trace the gain and any new burden to the affected parts, wholes and uses. Show which connections each proposal would keep or change, what remains unresolved, the period the assessment covers, when to stop and what would call for another look.

Use C.32.MLAO only after residual triage. Do not use it to recover the residual, justify a mathematical lens, rank or select candidates, choose locally, declare a selected-set result, publish it to an audience, or decide the project architecture.

Common exits by claim kind:

- `C.30.ILC` when the residual is not recoverable yet.
- `C.32.ACS` when architecture-characteristic criteria rows are missing.
- `C.32.ACE` when eval programs or eval results are the current claim.
- `C.29` when a question remains about choosing, transferring, or relying on a mathematical representation; a sufficient subject-level mathematical result can finish without that separate account.
- `A.19.CPM` for explicit comparison, `A.19.SelectorMechanism` for set-returning selection, `C.11` for local choice, and `G.5` for selected-set result declaration.
- `C.18` and `C.19` for archive, front, pool treatment, or stepping-stone retention.
- `C.30.AD` for architecture-description work, `E.17` for a source-backed publication face and source return, and `E.24.PUB` for the publication occurrence and audience availability.
- `C.32.PAD` for project decision.

The first useful output is an account of candidate changes, the residual each addresses and its possible new burden. An ordinary explanation can suffice. Use `CrossScopeArchitectureResidualOptimizationFrame@Project` when a structured record helps retain or compare these contributions:

In an earlier candidate card, read `affectedCompositionScaleOrScope` as `affectedHolonScaleOrScope` and `declaredCompositionScaleRefs` as `declaredHolonScaleRefs`. Interpret the referenced parts, wholes or scopes as recorded. C.30.ILC gives the spellings for split and merge actions.

Use `declaredHolonScaleRefs` for the parts or wholes to which the residual can be traced under the stated constituent relation. Use `declaredScopeRefs` for the scopes involved.

For a first pass, name the residual, affected holon, scopes and structures, candidate changes, expected burden and relevant window. Keep unknown structure, criteria or feasibility as questions to resolve. In `preservedStructure` say which connections people or components could still use. In `lostOrHiddenStructure` distinguish the ones the change would remove from the ones the account leaves out. Before a candidate supports a comparison or stronger claim, supply the criteria, ClaimScope and other bindings that use requires. Add front, archive, NQD, OEE, C.29 lens, ideality, scale-amenability, function-bearer, and architecture-influence-correspondence refs only when that support is current for the candidate being framed.

```text
CrossScopeArchitectureResidualOptimizationFrame@Project:
  projectWorkOccurrenceRef?: U.EntityRef constrained to U.Work
  residualOptimizationFrameProjectUseRelationRef?: U.RelationRef defined by the exact synthesis-use or work-use pattern
  describedHolonRef:
  optimizationQuestion:
  objectiveBasisRefs:
  claimScopeRef?: U.ClaimScope
  residualTriageRef:
  declaredHolonScaleRefs?:
  declaredScopeRefs:
  selectedStructureRefs:
  residualBearingLoci:
  candidatePaletteRef:
  architectureCharacteristicCriteriaSetRef?:
  architectureCharacteristicCriteriaRowRefs:
  qBundleRefs?:
  evolutionWindowRef:
  dynamicFrontOrArchiveRef?:
  nqdOrOeeSupportRef?:
  steppingStoneRefs?:
  architectureIdealityPressureRef?:
  scaleAmenabilityPolicyRef?:
  functionBearerFeasibilityRef?:
  architectureInfluenceCorrespondenceRef?: C.32.CONWAY frame or exact pair-row ref
  residualReducingCandidates:
    - candidateRef:
      selectedStructureChanged:
      affectedHolonScaleOrScope:
      affectedArchitectureCharacteristicRefs:
      affectedCriteriaRowRefs?:
      architectureCharacteristicEvalResultRefs?:
      residualReduced:
      newBurden:
      preservedStructure:
      lostOrHiddenStructure:
      sourceReturnCondition?:
  comparisonInputRefs?:
  receivingOperationPatternRef?:
  c29LensOutputRef?:
  metaHolonTransitionRef?:
  stopCondition:
```

Here `@Project` is a compatibility and retrieval cue only. It establishes no project entity, composite-work identity, context, authority, viewpoint, or parthood. When the frame is used in one project, `projectWorkOccurrenceRef` identifies the exact composite `U.Work` and `residualOptimizationFrameProjectUseRelationRef` identifies the direct relation by which that work uses the frame. The frame, the residual-reducing synthesis work, the candidate architectures, and the project work remain distinct.

### C.32.MLAO:2 - Problem

Many architecture problems are residual problems. A local module boundary improves one team and creates integration exceptions elsewhere. A control relation improves response and creates audit or timing burden. A platform improves reuse and creates evidence decay. A method family speeds authoring and harms transfer.

A change can improve a local characteristic and still leave the combination infeasible. A conflict can also be present in the original design. Identify which conditions meet at the relevant boundary and follow each candidate change to the required result, its costs and its remaining limits.

### C.32.MLAO:3 - Forces

| Force | Tension |
|---|---|
| Local fit | A candidate may help one scope while harming another. |
| Optimization language | Objective, residual, front, and matrix language sounds decisive before the claim is typed. |
| Recognizing the affected parts and uses | Identify any parts and wholes involved, where each outcome matters and what couples the outcomes. Use declared refs when the receiving claim requires them and `C.30.STRAT` when ordinary wording leaves the relevant distinction unresolved. |
| Candidate action | When performing repair work, the practitioner must use the residual triage to prepare candidate changes. |
| New burden | A residual-reducing candidate can create another cost or loss; inspect the affected scopes rather than presuming either losslessness or a positive new burden. |

### C.32.MLAO:4 - Solution

Develop candidate changes around one recoverable residual; record them in the form needed for their use.

Work in eight steps:

1. Start from a `C.30.ILC`-compatible residual triage.
2. Name the affected composition scales or scopes and the selected structures that carry the residual. Supply declared refs when the receiving use requires them.
3. Explain why reducing the residual matters. Reuse adequate architecture-characteristic criteria and Q-Bundle slots; develop missing criteria through `C.32.ACS` when needed for the proposed use.
4. Develop or reuse a C.32 candidate palette. Investigation of a candidate may expose structure or criteria not yet understood.
5. For each candidate, state the residual it is expected to reduce, why changing the selected structure would reduce it, and the characteristics or criteria affected.
6. Assess the new burden, loss, exception, or source-return load that the candidate could create within the declared evolution window. State what is expected and unresolved; if none is identified, say which affected structures, scopes, and criteria were inspected.
7. Record the evolution window and any support that only keeps candidate plurality or directionality alive, such as NQD, OEE, an archive or front, stepping-stone retention, ideality, or BLP.
8. Stop at the frame, or name the pattern for the next question when a later claim is current: use `A.19.CPM` for explicit comparison, `A.19.SelectorMechanism` for set-returning selection, `G.5` for selected-set result declaration, `C.11` for local choice, `C.32.PAD` for an architecture decision, `C.30.AD` for architecture-description work, and `C.29` for a remaining question about choosing, transferring, or relying on a mathematical representation. For publication, use `E.24.PUB` for the occurrence, form, carrier, audience, bounded use and availability; add `E.17` when a source-backed face and return to source are needed.

**Which conflict or loss would ease, and how?** Follow the change through all the contributions that must coincide. After a split, which contributions still depend on the same resource, rule or decision? Could each group change its part on its own, test it on its own and put it into use while the other parts stayed as they were? Check each freedom separately. For independent changes, derive [which mixtures have to work](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia42---who-can-choose-the-order). For a return to the previous arrangement, follow [what the new one has already put into circulation](87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md#c32mwa431---what-can-practitioners-adopt-separately). Use steps 2–6 for the affected scopes, structures, criteria and possible new burdens. Name what could still be done, what would be lost and which changes would now need another group’s help or agreement. Leave any dependent conclusion open while a premise is missing.

**Change the connection that makes the conflict unavoidable.** Start with [a set of demands the present arrangement cannot meet together](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc4---solution). Keep the demands fixed. For each shared decision, find which choices the separate uses would allow. If the uses have no choice in common, try giving them distinct decisions. If a choice could serve them all but the work needed to supply it will not fit, change how that work is provided. Check the new arrangement against the other demands as well. A conflict can involve several decisions whose separate ranges look adequate. Keep the permitted combinations when working back to what must change.

**What should change when earlier work limits the later choices?** With the current arrangement, trace how a local improvement commits a resource, preserves a setting or rules out another configuration. Which later use loses an option, and at what point could someone still keep it? Compare the courses that remain possible after the early constraint ends ([C.30.ILC §4](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc4---solution)). If the choice can be made later, try postponing it until the participants can tell what they need. If the commitment must be early, trace each possible later demand back to what would already have to be available. Try preparing what all can use and reserving time or capacity for the rest. Check that one preparation can serve all the demands you cannot yet distinguish and that you can finish on what you will learn later (C.32.LCA §4.4.2). Try leaving each part of the commitment open in turn, then check the choices left open together. There may be several ways to do this without giving up any more freedom than necessary. If a commitment has already been made, work back from the lost option to what it would take to recover it. Include the work of recovery, any interval without service and what else depends on the old choice. Compare the resulting proposals under the same later demands. An arrangement that performs well once reached can still be unusable if the transition defeats a protected use.

**Could a change in the organization open another design?** Where must the designs of the parts match? Could the designers use an existing agreement, or could one group adopt the other’s interface? For an unresolved choice, find who could have raised it, who could still revise each design and how they could reach agreement. Before attributing a lost alternative to the division of design work, check [which routes were actually available](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives). If none served, propose a way to explore the alternative. What could the groups change within the present division instead? If they already developed the design, find what prevented its use ([§5.1](86-c-32-mlao---architecture-candidates-to-reduce-cross-scope-re.md#c32mlao51---would-a-common-reserve-let-both-teams-finish)).

**Should we assign shares in advance or let the participants draw on a common supply?** If the parts can draw for themselves, derive [which draws can occur together](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) under their actual permissions and information. Who, if anyone, must know the whole demand? If one holder must make a final allocation, use the following calculation. Take the period the allocation must cover. Trace which jobs can coincide and which choices the participants may still make. Form cases from demands that can occur together, including coordination. Keep separate any differences in what the participants could know or do in time. For this calculation assume a finite list covering all such cases (the conditions below), one fixed supply and a minimum for each part in each case. Trace each part’s work to what it must draw on that supply. To justify a minimum, show both how the part could manage on that amount and why less would fall short. Assume the amounts add, division is unrestricted and any surplus can go unused. The totals below are lower bounds. They suffice if the parts can work together at their minima with what each can learn in time under the proposed allocation.

* For shares fixed before the condition is known, give each part its largest requirement across the conditions. Their sum is necessary because each share must cover its own peak. Check what each part would do with that same share across conditions.
* If the holder knows the condition in time, add the requirements in each condition first. Take the largest sum. With partial information, find fixed shares for the conditions still possible on each observation available to the holder. Take the largest total across observations.
* For a final allocation, which conditions must the holder distinguish? First compare the sum of the individual peaks for all conditions with the supply. If it fits, those shares need no additional information to fit. Otherwise start with all conditions. Try omitting one condition, recompute the peaks and keep the omission only if their sum still exceeds the supply. Try each condition in turn ([C.30.ILC §4](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc4---solution)). The conditions left form a minimal conflict. Together they force the shares over the limit, but dropping any one of them would suffice to fit. If removing a condition would have made the shares fit, removing it after further omissions still would, because none of the peaks can rise. One such search need not expose all conflicts. Repeat it on any group of conditions still possible on a single observation for which the shares would exceed the supply. For each such conflict, every observation must let the holder rule out at least one of its conditions. This splits the group even when different observations leave overlapping sets of conditions possible. If every such minimal group is split, the calculated shares fit on every observation. Any excess would contain such a group. A single condition over the limit defeats even a fully informed allocation. Compare the saving with the delay, authority and means needed to reassign the resource.

**Will the proposed allocation work?** Check each part’s choice of action on what it will know, including its own share. Even a holder who can tell two conditions apart might assign a part the same amount in both. Could it need different instructions? If the minima fail together, seek other allocations and [local rules that work together](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) across all observations. If all you have is a bound, distinguish a proven sufficient supply from a minimum no arrangement could improve on. If supply falls short, trace what the parts use it for. Could [one check serve several uses](79-c-32---architecture-candidate-synthesis.md#c324---solution)? Recalculate the demand including preparation, conversion, local checks and any repeated work ([§5.1](86-c-32-mlao---architecture-candidates-to-reduce-cross-scope-re.md#c32mlao51---would-a-common-reserve-let-both-teams-finish)). Could the parts change when they need the resource or how they obtain it?

**Should the work be split or should someone mediate?** Identify what one party needs that the other cannot supply under the current conditions. If different demands could each be served separately, find who could distinguish them before routing the work. Check which commitments and limits would still be shared. If an intermediary could change the contribution, derive what it must return from what the recipient needs to do or establish. Which inputs would let it produce that result? Test both new connections together, including delays, failures and what happens if the same intermediary is needed elsewhere. If the available inputs leave incompatible results indistinguishable, changing their form alone cannot help. [Work back to the missing observation or decision](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence).

For a claim of improvement across scopes, identify what is being compared and for whom. Recover the work each proposal entails, what can proceed concurrently and what determines completion. Compare each change with the same starting arrangement. To attribute a difference in frequency to the design, compare the designs on a common mix of cases under the same rules for counting and accepting them. Examine the effects of changes to those rules separately ([§5](86-c-32-mlao---architecture-candidates-to-reduce-cross-scope-re.md#c32mlao5---archetypal-grounding)).

| Candidate change family | Consider when | Proposed repair and what to examine |
|---|---|---|
| `splitScope` | One scope carries incompatible tempo, functional demand, constraint, or admissibility condition. | Try separate units. Check what they still have to coordinate. |
| `mergeScope` | Mediation creates more burden than separation saves. | Remove the boundary. Check for new coupling. |
| `addMediator` | Direct cross-scope dependency is brittle. | Introduce an intermediary. How could it fail? |
| `addControlStructure` | Rate, feedback, policy, or supervisor conflict persists. | Adds or changes control relations, states timing burden, and names any direct control-responsibility predicate with actual participants; if none is admitted, records the missing governor instead of inferring responsibility from the control structure. |
| `addInterfaceGrammar` | Variation grows through unmanaged interface variants. | Names allowed variation, conformance expectation, and exception risk. |
| `repairFunctionBearerGap` | A residual-reducing functional change has no feasible bearer at the affected composition scale or within the declared scope. | Proposes or changes a feasible bearer, splits the function, changes placement, resource access, or control relations, or rejects the candidate. Any responsibility change uses its direct domain predicate; if none is admitted, record the missing governor. |
| `addEvidenceScope` | Reusable candidate bearer lacks reusable evidence scope. | Makes evidence maintenance part of the candidate. For a current evidence use, apply `A.10` for source recovery and bounded reliance, and the applicable subject rule to judge whether the evidence supports the named claim or satisfies the applicable condition for acceptance. |
| `addWorkMethodScope` | Repeated work remains bespoke because method structure is missing. | Proposes reusable method structure for the repeated work and names review or training burden. |
| `repairArchitectureInfluenceCorrespondence` | Which option does the division of design work exclude? If a rule, operating arrangement or performed Work constrains the change, establish how it does so. For a correspondence between two architectures, identify the structures on each side. | Use `C.32.CONWAY` for the design question and the wider relation. Compare changing the source of the constraint, the proposed design or both with accepting a bounded mismatch. Distinguish a change in the way designers work together from a change to the product alone. Establish any actual A.3.4 `U.Transformation` separately. |
| `proposeBoundedException` or `applyBoundedException` | Does the proposed exception need a new decision? If a standing rule or an authorized decision already covers the case, state why it applies. | Record the consequences, cost of removing the exception and conditions for reconsideration. While a decision is pending, assess the proposal conditionally. |

**Comparison-input boundary.** Compare consequences while developing alternatives. Leave the formal comparison and any choice to the receiving method. For each alternative, explain how you expect the change in connections to reduce the loss, what new burden could arise and which uses could continue or have to change. Include source-return conditions when a later use needs omitted distinctions, and C.29 lens-output references when used.

Those references are diagnostic inputs only.

Admitted profiles and a `ComparatorSpec` belong to the receiving explicit-comparison pattern.

If the current claim is explicit comparison, use `A.19.CPM` with admitted profiles and a declared `ComparatorSpec`. If the claim is local choice over an existing option set, use `C.11`. If the claim is set-returning selection, use `A.19.SelectorMechanism`. If the claim is selected-set result declaration, use `G.5`. For publication, use `E.24.PUB` for the occurrence and audience availability, with `E.17` when a source-backed face and source return are needed.

**What does the model let us change?** Before acting on a change in a residual vector, a graph partition, a front of alternatives, a dependency matrix (DSM), a renormalization group analogy or a claim about frustration, find what the calculation or comparison says about the work (C.29). For instance, if a partition cuts fewer links, identify the exchanges those links represent. Follow each exchange now handled within a group. Would a shared check or a wait for someone else actually disappear? Trace work moved to another group too. State which connections matter, what the model reveals or omits and what, if anything, justifies expecting a reduction in the loss. Use the relevant comparison, selection or choice pattern for any further claim.

**Method, culture, and episteme discipline.** For a Method-family, culture, practice, or episteme case, first name the described holon, optimization question and use, selected structures, and the pattern that defines or constrains each load-bearing claim. If a publication family or publication face is in view, decide whether it is the described holon, a selected structure, an architecture description, or an MVPK face before using it. C.32.MLAO defines only the residual-reducing architecture candidate frame; use the applicable patterns for Method, Work, publication, evidence, ethical, and decision claims.

**Dynamic candidate discipline.** A preferred or retained candidate is bounded by an evolution window, source conditions, and the pattern for the next question that admitted the preference or retention. NQD, OEE, C.18, and C.19 can keep a front, archive, pool, or stepping stone visible; they do not select the architecture and they do not turn a front member into a durable optimum.

**Ideality and BLP discipline.** TRIZ ideality can suggest residual-reducing candidate changes: remove a support bearer, transfer a useful function onto an existing resource, or generalize a bearer so fewer selected structures carry more useful functions. BLP can prefer a more general scale-amenable bearer only inside its declared scale window and audit boundary. Both lines guide candidate generation. When removing a bearer, inspect transferred functions and possible coupling, evidence, control and source-return burdens; retain the applicable scale boundary and receiving comparison or choice rules.

**Function-bearing feasibility.** Identify what would perform the required function under the applicable interface, placement, resource, control, information and evidence conditions. A compatible qualified bearer can support a design-time feasibility claim. An assignment alone leaves its capability open. Failure to find a bearer leaves a search question. When a named bearer fails, reject that configuration for the stated use. To rule out the design across all permitted bearers, establish that the constraint excludes them all. A changed bearer, split function or different placement can be a further candidate. A reduction in the required function changes the promise and needs the authority to revise it.

**Architecture-influence and transformed-side discipline.** When a residual is carried by one independently typed architecture-side source constraining architecture content for a changed referent, use `C.32.CONWAY`. For each actual side, keep the exact C.30 described holon, obtaining `ArchitectureRelation`, and selected `U.Structure` together; keep candidate, required, desired, or expected content in an exact C.30 `ArchitectureClaim`. Keep the changed referent and any actual A.3.4 `U.Transformation` separate. Then prepare residual-reducing candidates that change the influence-source side, the transformed side, both sides, or a bounded mismatch as comparison inputs or downstream candidate alternatives. Influence, transformation, flow, Work, and module-interface claims belong to their exact relation pattern, `A.3.4`, `E.18`, `A.15`, or `A.6.M` when current. Use `C.29` when a separate question remains about choosing, transferring, or relying on a mathematical representation of structural similarity.

**Level, stratification-term, and whole-reidentification discipline.** When stratification wording leaves the relevant object or relation unclear, use `E.10.ARCH` and `C.30.STRAT`. When `BOSC`, `MHT`, `MET`, `MFT`, emergence, boundary-crossing or promotion wording leaves the claim kind unclear, use `E.10` and `B.2.P`. Use the recovered subject pattern directly when the meaning is already clear. Use `B.2` only when a whole-reidentification question remains after the existing-whole explanation check; otherwise use the subject pattern for architecture, boundary, capability, function, measurement, publication, work, or lens claims.

**Stop condition.** Stop when the needed candidate account explains the residual, affected scopes and structures, proposed changes and possible new burdens. Preserve the distinctions, loss and source-return conditions needed by its receiving use. An exploratory account may finish with unresolved questions; comparison or decision inputs must meet their receiving rules.

**Reconsideration condition.** A changed residual, structure, criterion or evolution window reopens the affected candidate claims. Preserve any supported account and useful provisional questions. A missing binding blocks the use that needs it; it does not erase independent information. Retain a candidate for a new window only when its premises hold, and revise or retire the affected claim when they do not. Use `C.30.ILC` when the residual is missing, `C.32.ACS` when criteria rows are missing, `C.32.ACE` when eval results are needed but not current, `C.29` for a remaining mathematical-representation choice, transfer, or reliance question, and `A.19.CPM`, `A.19.SelectorMechanism`, `C.11`, `G.5`, or `C.32.PAD` when the downstream claim is current.

### C.32.MLAO:5 - Archetypal Grounding

An assignment proposed below is part of a plan. To change responsibility identify the predicate and participants (§4). Use `missing-governor` only if no applicable predicate exists. For actual Work recover the performers under A.13 and establish the Work under A.15.1. Add F.6 for precise assignment-bound attribution. Establish any relation between Work and actual change separately.

**Which comparison matters?** Reviewer effort, author effort and elapsed time to acceptance can give different orderings even for one document. Use the work and availability in each candidate to determine the ordering the recipient needs ([C.32 §5.1](79-c-32---architecture-candidate-synthesis.md#c3251---choose-an-arrangement-for-an-accepted-document)). A count of recent exceptions can locate a burden. To attribute the change to a shared design, compare the product mixes and trace which checks each variant calls for under the applicable rules. If those rules also changed, distinguish their effect from the effect of the design. A new mandatory check on every product can raise the count under either design. If two production units still have to wait for the same inspector, splitting them may leave the original delay in place. Follow the work through both units as in [§4](86-c-32-mlao---architecture-candidates-to-reduce-cross-scope-re.md#c32mlao4---solution).

| Grounded working case | Residual-bearing locus | Residual-reducing candidates | Stop condition |
|---|---|---|---|
| Regulated product family where shared platform reduces engineering work but grows certification exceptions | Product-variant scope against family evidence scope; module-interface and evidence-scope structures | For an exception about a new mounting bracket, compare its attachment and loading with those covered by the shared qualification. A bracket already included needs no separate qualification on this ground. If it introduces a different load, compare retaining a common attachment with qualifying the variant separately, including the work each option creates for production and certification. | Stop before assurance, G.5 selected-set result declaration, publication availability, or decision unless those claims are current. |
| Clinical triage speeds up intake but misses more escalations | Intake procedure and hospital escalation. Distinguish a patient class, a proposed assignment and the escalation itself. | If urgent cases wait behind routine work, compare a direct route for that class with a dedicated intermediary. Who can recognize urgency in time to choose the route? | Ethical mediation and staffing decisions require their own grounds (D.3, D.4 or the governing staffing rule). |
| AI-agent review setup where local agent quality improves while policy violations increase | Agent task scope against policy-control scope; control and evidence-refresh structures | Trace a missed violation. Was a decision allowed without a check, or did the check use obsolete evidence? Compare supervision, narrower permissions and earlier refresh accordingly. | Stop before safety, gate, release, or causal claims unless their subject patterns are current. |
| ML inference workflow where the searched functional graph improves quality and exceeds edge-device resource limits | Functional graph against deployment and resource scopes; module-interface, placement, and resource structures | Identify the limiting resource. Check peak demand or total use over the relevant period as appropriate. Try splitting the function, changing placement or adding capacity. Include the cost of communicating across the split. Reject a design that cannot fit. | Stop before release, benchmark, G.5 result declaration, or publication claims unless the definition and test for each current claim are applied. |
| A template saves authoring effort and takes longer to review | The author gains time while reviewers must reconstruct the basis of local changes. | Include the original arrangement in the comparison. Compare a shared template with per-document review and a template that carries accepted checks on its common material. Trace where the remaining checks can start. | The review appointment can reverse the order of delivery even when the total effort saved stays the same (C.32:5.1). |
| A digital twin hides details needed for maintenance | The asset family and the particular intervention. Reference designations, information and maintenance plans. | Which component could the technician mistake for another? Compare a separate detailed view, timely access to the original designation and changing who is responsible for the identification. | Assess the description, publication and use of evidence separately where needed (C.30.AD.BA for the description, E.24.PUB for publication, E.17 for a source-backed face and A.10 for the evidence path). |

#### C.32.MLAO:5.1 - Would a common reserve let both teams finish?

Two teams share eight hours of a reviewer’s time. They have their materials ready, the reviewer can serve either team, and all work can run consecutively within the day. Depending on which edition the customer orders, the teams need six hours and two, or two and six. The estimates include handover. The customer can choose either edition.

If the reviewer must divide the day irrevocably before learning the order, each team needs six hours booked. That takes twelve. Could the reviewer book two hours each and keep four unassigned? With permission and timely notice the reviewer can give the other four to the team that needs six. A message after bookings close cannot guide this choice. Now let each team request just the work its edition requires. Both teams know what to request at the start of the day. If the reviewer can serve them in turn as requested, there is no need to learn the edition before committing to serve both. The demands always add to eight. Giving each team an independent right to call for six hours would again require twelve.

Now suppose both teams can need six hours on the same day. Even perfect notice leaves a shortage of four. Which checks could be completed earlier and remain valid for either edition? For each proposal go back to [§4](86-c-32-mlao---architecture-candidates-to-reduce-cross-scope-re.md#c32mlao4---solution) and count both the preparation and any checks needed again on the day.

**Who could have proposed sharing the checks?** Four of each team’s six hours test the same property of the same component under identical conditions. Each team developed its own format. A finding issued for one format is inadmissible under the other. Could one team have adopted the other format? Suppose neither could see the other’s specification until both were fixed, and no common specification or intermediary was available. The formats might have matched by chance. To arrange a match, let each team see the other’s draft while both can still revise their specifications. If the teams agree on a format and [one finding serves both uses](79-c-32---architecture-candidate-synthesis.md#c324---solution), four common hours and two more per team fit in eight. A requirement for independent examinations would still call for twelve.

After the specifications are fixed, suppose recovering that same design takes an extra hour of the same reviewer’s day. Nine hours would be needed, even if the result of the common check is admissible. Could the conversion be completed beforehand while both teams still have access to the originals? If the groups had already agreed on the shared check and only the booking blocked it, what would reorganizing design work add? Return to [§4](86-c-32-mlao---architecture-candidates-to-reduce-cross-scope-re.md#c32mlao4---solution) with the constraint that actually excludes the option.

### C.32.MLAO:6 - Residual And Trade-Off Failure Modes

| Failure mode | C.32.MLAO repair action |
|---|---|
| **Local improvement shifts the residual elsewhere** | Record the scope and selected structure that improved, the scope and selected structure that worsened, and the new burden created. |
| **Universal optimizer is assumed** | Treat optimization as bounded residual reduction over the identified composition scales or scopes, with comparison inputs, pattern for the next question, and stop condition. |
| **Proxy result substitutes for comparison or choice claim** | When a score, vector, graph partition, front, DSM, or C.29 lens output is used to prefer a candidate, follow the affected connections back into use (§4). Identify the structures involved. State which dependencies the design would keep or change, which the model omits, the characteristic at stake and which pattern covers the proposed comparison or choice. |
| **Level or scale wording leaves the relevant distinction unclear** | Use `E.10.ARCH`, `C.30.STRAT` or `C.16.P` for the unresolved meaning, and `E.10`/`B.2.P` for an unresolved whole-reidentification claim. Keep adequate ordinary wording and supply exact refs only where the receiving claim needs them. |
| **Software-source overfit** | Treat software examples as domain lineage; admit other holons only after selected structures and affected scopes are recoverable. |
| **Lossless repair is assumed** | Inspect possible new burdens in the affected scopes. Name any expected burden or loss; if none is identified, state the inspected structures, criteria, and evolution window without claiming universal losslessness. |
| **Front member is treated as durable optimum** | A front member has archive or front membership under an evolution window; membership does not establish a durable architecture optimum. |
| **Stepping stone is erased too early** | Keep retained stepping stones visible through `C.18` or `C.19` when they preserve future residual-reduction reach. |
| **Architecture-influence residual is hidden** | A residual between one typed influence-side architecture source and transformed-side architecture content must open `C.32.CONWAY`; keep the changed referent and any actual transformation separate, and use C.32.CONWAY:4.1.1 to construct the applicable source-side, transformed-side, joint or bounded-mismatch candidates, preserving what the recipient needs to do. |
| **Ideality is used as optimum** | Treat ideality as direction for candidate generation, not as an adequacy claim that a bearer may be removed. |
| **Universal bearer admitted by name** | Establish the declared criteria, safety and admissibility boundaries required for the intended use, with an eval result when the claim depends on it. A scale-advantage claim or applicable policy selects C.19.1 and its scale window. |
| **Functional graph has no feasible bearer** | Do not claim feasible residual reduction. Distinguish an unresolved feasibility question from demonstrated infeasibility; revise the candidate or retain it for an appropriate exploratory use. |

### C.32.MLAO:7 - Conformance Checklist

| ID | Check | Purpose |
|---|---|---|
| `CC-C32.MLAO-1` | The use starts from a recoverable residual triage. | Prevents premature optimization. |
| `CC-C32.MLAO-2` | Affected scopes and selected structures are named, with declared refs where the receiving claim requires them. | Keeps multilevel wording reviewable. |
| `CC-C32.MLAO-3` | Each candidate states expected reduction and why it should occur, affected architecture characteristics and possible new burden, preserving unresolved questions. | Prevents one-sided optimization. |
| `CC-C32.MLAO-4` | Comparison inputs, comparison results, selection results, and choice results name their pattern for the next question. | Keeps C.32.MLAO from performing comparison, selection, or choice locally. |
| `CC-C32.MLAO-5` | Use C.29 when mathematical-representation choice, transfer, or reliance remains unresolved; retain a sufficient subject-level result. | Keeps mathematical adequacy outside this pattern. |
| `CC-C32.MLAO-6` | Source-return conditions are present when compression hides distinctions needed for a later use. | Keeps later source-use or decision-use claims tied to recoverable sources. |
| `CC-C32.MLAO-7` | Evolution window, dynamic front or archive relation, and any NQD or OEE support are typed as retention or generation support only. | Blocks static-optimum and selector overread. |
| `CC-C32.MLAO-8` | Influence-source and transformed-side architecture content stay distinct through exact C.30 holon, obtaining-`ArchitectureRelation`, selected-structure, or modal-`ArchitectureClaim` refs; the changed referent and any actual A.3.4 transformation stay separate; `C.32.CONWAY` is used when correspondence candidates are being prepared. | Preserves kind distinction among architecture content, influence, Work, actual transformation, and structural similarity. |

### C.32.MLAO:9 - Consequences

| Positive consequence | Cost or trade-off |
|---|---|
| Residual-reducing architecture candidates are made explicit. | The practitioner must recover the affected scopes and structures, expected residual reduction, possible new burdens and the uses that remain possible or would be lost. Establish the grounds for any further comparison or choice. Unresolved level or whole-reidentification wording uses `C.30.STRAT` or `B.2.P`. |
| Optimization language is usable without carrying architecture adequacy. | No scalar selector or architecture decision is available by wording alone. |
| Holonic breadth is preserved. | Non-software cases must recover their selected structures and patterns for the next questions. |
| Residual triage and candidate framing stay distinct. | The team may need both `C.30.ILC` and C.32.MLAO. |
| Compressed representations can guide action. | Source-return triggers must be visible when a later use needs omitted distinctions. |

### C.32.MLAO:10 - Rationale

`C.30.ILC` names cross-scope residuals and first architecture repair directions. `C.32` creates candidate palettes. C.32.MLAO is needed when the constructive candidate work is specifically about reducing a residual across the identified composition scales or scopes.

The work is to prepare candidate architecture changes for later comparison by naming residual reduced and burden created, not by using an optimizer phrase, scalar output, or locally improved structure as the candidate frame.

Multilevel learning, frustration, RG-like, DSM and Pareto material can suggest candidate changes. Recover the source contribution and its applicable meaning before use; a source cue does not itself establish an architecture claim. A comparison or stronger conclusion needs the relevant structures, scopes, criteria and loss conditions under its own rules.

### C.32.MLAO:11 - SoTA-Echoing

These rows document transfers from source practice into C.32.MLAO. Each row names the part of the residual-reducing frame that uses the source's contribution; none imports its source-domain ontology into FPF.

| Source to inspect | Why this source is load-bearing here | Transfer into C.32.MLAO | Blocked overread |
|---|---|---|---|
| Current FPF architecture residual, criteria, eval, comparison, and level-recovery line: `E.10`, `E.10.ARCH`, `C.30.STRAT`, `B.2.P`, `B.2`, `C.30.ILC`, `C.32.ACS`, `C.32.ACE`, `A.19.CPM`, `A.19.SelectorMechanism`, `C.11`, `G.5`, `C.29`, `C.31`, `C.31.ASAP`, and architecture source section 15.3 | Current local law for architecture residuals across holon scales or other scopes. C.32.MLAO starts only after residual triage; use the applicable patterns to recover criteria, eval, stratification terms, whole reidentification, comparison, selection, choice, and selected-set result declaration. | Require C.30.STRAT recovery when stratification wording is ambiguous and B.2.P recovery when BOSC, MHT, MET, MFT, or emergence wording is ambiguous. Before candidates support comparison, selection, choice or selected-set result declaration, supply the scope, structure, criteria, loss and evidence bindings required by that use. | Resolve unclear predicates before relying on them. An ordinary same-scope structure conflict uses its subject pattern; it does not by itself establish a cross-scope residual. |
| Vanchurin, Wolf, Katsnelson, and Koonin, `Towards a Theory of Evolution as Multilevel Learning` (`https://arxiv.org/abs/2110.14602`); Wolf, Katsnelson, and Koonin, `Physical foundations of biological complexity` (`https://arxiv.org/abs/1803.09975`); Akhtyrchenko, Katsnelson, and Ustyuzhanin, `Directing Open-Ended Evolution ... via Multi-Scale Path Divergence`, submitted 2026-06-12 (`https://arxiv.org/abs/2606.17091`) | Competing optima suggest looking for an effect across scales. In the 2026 study the authors measured the effect of an early constraint separately from the Multi-Scale Path Divergence score (C5, Appendix B.7). | **Adapt** that comparison through C.30.ILC §4. Ask what early work made unavailable. Try deferring the commitment or recovering a lost option, then include the work each change requires (§§4, 5.1). | The score alone cannot tell us which intervention will help. Check what the scales and outcomes mean in this application. Use C.29 for unresolved questions about transfer. Reconsider the proposals if the effect disappears under comparable later conditions. |
| Evolutionary architecture: Ford, Parsons, Kua, and Sadalage, `Building Evolutionary Architectures`, 2nd ed. (`https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/`) | Current practitioner architecture line for guided incremental change over declared architecture characteristics, affected selected structures, and feedback from source-side fitness functions. | Assess the new burden a residual-reducing candidate could introduce, preserving a supported finding of no identified burden and the stop or reopen condition; recover what each source-side fitness function does and use `C.32.ACE` when the current question is an eval program over architecture criteria. | A local eval improvement needs an architecture interpretation before a comparison, selection, or choice pattern for the next question can use it. |
| TRIZ ideality and laws of technical-system evolution, read with `C.19.1` BLP | Older heuristic line: systems tend toward more useful function with less cost, harm, and support apparatus; BLP supplies FPF scale-amenability discipline for general bearers. | Use ideality and scale amenability to generate residual-reducing candidates, not to select them. | Removing a part, consolidating functions, or choosing a universal bearer is not residual reduction without grounds for the affected structures, characteristics and possible new burden; a scale-advantage claim or applicable policy also requires the selected scale boundary. |
| Multi-objective and hardware-aware NAS: Elsken, Metzen, and Hutter 2019 (`https://www.jmlr.org/papers/v20/18-598.html`); Sukthanker et al., v3 revised 2025-02-04 (`https://arxiv.org/abs/2402.18213`); Sinha et al. 2024 (`https://arxiv.org/abs/2404.12403`) | Current architecture-search line where functional graph candidates are judged against hardware, latency, cost, and transfer constraints; useful as a general co-design lesson beyond ML. | Before claiming feasible residual reduction from a changed functional structure, name bearers that could perform it at the affected scopes. | A functional graph, resource score or Pareto member does not establish feasible residual reduction without a bearer that could carry the function under the stated constraints. |
| Architecture trade-off practice and `Software Architecture: The Hard Parts` (`https://www.oreilly.com/library/view/software-architecture-the/9781492086888/`) | Practitioner treatment of architecture trade-offs and context-dependent decisions. | Explain each candidate's expected residual reduction and possible new burden within the stated conditions. | A trade-off scenario, ranking, or preferred decomposition is not a decision inside C.32.MLAO. |
| DORA on [loosely coupled teams](https://dora.dev/capabilities/loosely-coupled-teams/) and [trunk-based development](https://dora.dev/capabilities/trunk-based-development/), [Team Topologies](https://teamtopologies.com/key-concepts) and [Amazon on rollback](https://aws.amazon.com/builders-library/ensuring-rollback-safety-during-deployments/) | DORA distinguishes independent testing and deployment. Teams can integrate code frequently yet rely on another service for every test. A team can supply that service to others. At DynamoDB a protocol change required preparation across services before activation. | **Adapt** in §4. Which dependence would a proposed change remove? Follow the result through testing, deployment and use. Admit organization, local-kind, separate System-classification, assignment, responsibility, coordination, Method, plan, and actual-Work residuals only when their selected structures, direct predicates, affected scopes, and modal or actual status are recoverable. | Recover the objects and relations an organization-design observation concerns. Apply System or assignment admission when those claims are current. An assignment alone establishes no responsibility, capability, function bearing or Work; stronger module, evidence, assurance and decision claims need their own grounds. |
| Design-space and architecture-spread research: Shaw and Petre 2024 (`https://arxiv.org/abs/2407.18502`); Cortellessa et al. 2024 (`https://arxiv.org/abs/2402.19171`) | Current research showing that useful alternatives need a design-space or architecture-space view, not only objective-space scores. | Preserve plural residual-reducing candidates when residuals shift differently across structures or scopes. | Candidate preference depends on declared architecture characteristics, losses, and a pattern for the next question. |
| C.18 archive and front stewardship plus C.19 explore-exploit governance | Current FPF pattern line for open-ended search, NQD, OEE, archive, front, pool treatment, and stepping-stone retention. | Treat NQD and OEE as generation and retention support for residual-reducing candidates, not as architecture selection. | Archive membership, front membership, retained stepping stone, or pool treatment is not architecture adequacy or decision. |
| Conway, [How Do Committees Invent?](https://melconway.com/research/committees.html), and the [comparison with mirroring research](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway11---sota-echoing) | The division of design work can narrow the alternatives explored before anyone evaluates them. | **Adapt** the explanation in §4. Establish whether the groups could already agree, including by adopting one side’s design. Compare opening a missing route with changing what has to be agreed (§5.1). | Extra coordination costs time. If designers already developed the alternative, find what prevented its use. An operating restriction can demand a different repair. Follow each proposal through the affected uses, including the cost of an exception. |

**Source-use boundary.** Each row states a bounded contribution. Recheck a dependent claim when a source or application premise changes materially. An unsupported transfer may remain historical background; retain independently supported candidate reasoning and identify the question that needs further work.

### C.32.MLAO:12 - Relations

- **Builds on:** `C.30.ILC` for residual triage, `C.32` for palettes, `C.32.ACS` for architecture-characteristic criteria rows, `C.32.ACE` for eval programs and eval results, `C.29` for a remaining question about choosing, transferring, or relying on a mathematical representation, `A.19.CPM` for explicit comparison, `A.19.SelectorMechanism` for set-returning selection, `C.11` for local choice over an existing option set, `G.5` for selected-set result declaration, `C.19.1` for scale-amenability preference claims, and `C.31` or `C.31.ASAP` for characteristic or scale-preference claims.
- **Uses:** `E.10.ARCH` and `C.30.STRAT` when stratification terms hide the recovered neighborhood; `E.10` and `B.2.P` when BOSC, emergence-family, MHT, MET, MFT, boundary-crossing, or promotion-like wording hides the claim kind; `B.2` when the recovered facts leave a question about retaining or reidentifying the relevant whole; `C.32.CONWAY` when residual reduction requires co-synthesis of exact influence-source and transformed-side architecture content; `A.6.M`, `C.30.LCA`, `C.30.TFS-REL`, and method or work patterns when their structures are the affected selected structures.
- **Patterns for the next questions:** `A.19.CPM` for explicit comparison, `A.19.SelectorMechanism` for set-returning selection, `G.5` for selected-set result declaration, `C.11` for fixed local choice, `C.30.AD` for architecture-description work, `E.17` for a source-backed publication face and source return, `E.24.PUB` for the publication occurrence and audience availability, and `C.32.PAD` for project architecture decisions.
- **P2S docking:** `C.32.P2S` uses MLAO when the architect needs alternatives to address a conflict across scales of a holon, control functions or other scopes.
- **Boundary:** Use C.32.MLAO only for residual-reducing architecture candidate frames after residual triage. Use the applicable patterns for mathematical-lens adequacy, evidence, assurance, gate passage, ethical mediation, causal claim adequacy, work authorization, and final selection.

### C.32.MLAO:End
