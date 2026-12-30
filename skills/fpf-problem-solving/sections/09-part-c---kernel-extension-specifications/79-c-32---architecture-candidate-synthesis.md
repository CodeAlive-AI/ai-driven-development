## C.32 - Architecture Candidate Synthesis

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.32:1 - Problem frame

Use this pattern to develop structurally different arrangements for one architecture question grounded in C.30. You may be designing a new whole, changing an existing one or considering a substitute that could support the same uses within the same limits and commitments. Build the configurations before comparison, archive or front-policy work, selected-set result declaration, publication or decision. Throughout the work distinguish how the whole is organised now from what someone proposes, requires, desires or expects. In C.30 terms, identify any actual `ArchitectureRelation` occurrences you rely on and the `U.Structure` values they relate to the whole. A proposal or expectation in an `ArchitectureClaim` can describe connections that have never existed.

Primary working reader: an architect or architecture-responsible practitioner preparing alternatives for one architecture question before comparison, selection, selected-set result declaration, publication, local choice, or project decision.

Typical entry phrases:

```text
"The functional structure is clear, but module allocation and placement change the trade-off."
"One platform proposal improves reuse and worsens evidence or control burden."
"A search or workshop produced options; which selected structures and architecture characteristics do they change?"
"We need a candidate palette with structurally different architecture configurations before choosing one."
"The architecture of the team or tool that changes the target holon no longer fits the target architecture."
```

**First-minute use slice.** A regulated product-family team has a C.30-grounded architecture question for one field-device-family holon. The question names its current obtaining `ArchitectureRelation` occurrences and their selected structures separately from candidate or expected structures stated only in the current `ArchitectureClaim`.

The work question is synthesis: how should required functions, constructive modules, field placement, control responsibility, and certification evidence be coordinated so maintainability, substitutability, latency, and evidence reuse stay acceptable?

Follow one field replacement through removal, fitting and acceptance. Keeping a common module can save the field team a replacement procedure if the common qualification covers the installed interfaces. Splitting the family can simplify each interface while requiring two sets of spares and evidence. Keeping the existing split and securing qualified local approval can suffice for an exceptional site. These are different configurations because they change what must fit, who can accept the replacement or what the field team must stock.

The team can describe these candidates before any field unit has been changed. To decide which to carry forward, establish which sites each can serve and compare the work left to the field team.

The primary `EntityOfConcern` is the candidate architecture palette for one C.30-grounded synthesis question. For each configuration identify the holon it describes, any obtaining `ArchitectureRelation` occurrences and their selected `U.Structure` participants, and any candidate, required, desired, or expected structures stated only in an `ArchitectureClaim`.

The described holon may be a system, product family, organization-as-system, discipline, AI-agent setup, built asset, episteme, Work occurrence, or another admitted holon kind. Do not admit a source label as a holon.

For example, *practice*, *culture*, *tradition*, *style*, *Method*, or *role* may refer to a Method, Method relation structure, relation among local system-role kinds, classification, assignment, Work structure, episteme, source-local meaning, or C.36 cultural-evolution relation. Recover the object and claim through its subject pattern; route unresolved claim-bearing *role* wording through `E.10.ROLE`.

ClaimScope and a bounded model-use structure qualify the named use; neither becomes the holon. Architecture pressure may concern Method-family structures, relations among local kinds, classifications, or assignments. Keep each as a selected structure or separate input for the named architecture use, not as a holon kind or function bearer by label. C.32 is not software-system architecture by default; software-system sources are one source family and one domain example.

What goes wrong if C.32 is missed: the team optimizes one visible structure, such as modules, placement, team responsibility, control relation, or evidence package, and then treats that local improvement as architecture synthesis. The competing structures, architecture characteristics, losses, and alternatives disappear before they can be compared.

What C.32 buys in practice: a practitioner can build a small set of candidate architecture configurations, each grounded in selected structure changes, architecture characteristics, known losses, and patterns for the next questions.

Start with what someone needs to obtain, find out or keep working. Work back to what could produce or maintain it. Sketch a first arrangement if needed, then try a different way to connect the parts or arrange the work (§4, step 4). For each design, explain how the connections affect the characteristics that matter in use. Give expected gains, known losses, what people could still do and what the next comparison needs. Stop if the existing account already settles the question.

A completed comparative palette makes at least two structurally different configurations recoverable, with their selected-structure changes, relevant characteristics, expected gains, known losses and next use. Count across the whole comparison. Two eligible wholes can supply one configuration each if their structures differ in a way that matters to the question. Different names or identities alone supply no structural difference. A single configuration can be the starting point for that construction; it is not yet the comparative palette. Preserve a source-return condition when omitted detail can change the receiving use.

Use C.32 only for candidate palette construction. Do not use it to ground the architecture claim, recover one structure, build characteristic criteria rows, design eval programs, handle architecture-influence correspondence, run archive or front-policy work, declare a selected-set result, publish it to an audience, choose locally, or decide the project architecture.

Use `C.32.MWA` instead when several structures of Methods, Work, subjects and their descriptions, capabilities and providers, and cultural change do not line up one-for-one and the needed result is one usable practice architecture. Keep C.32 for a palette of candidate configurations for one grounded architecture question.

For control alternatives whose observations, decisions and interventions must work together under information, time, resource and authority constraints, use `C.32.LCA` to construct and compare that connection. Bring its explained alternatives into the wider palette when other selected structures also change. `C.30.LCA` addresses the separate question of which control relations a description represents and what use that description or view supports.

Common exits by claim kind:

- `C.30` grounds the described holon, any obtaining `ArchitectureRelation`, its selected `U.Structure`, and any separate `ArchitectureClaim`; `C.30.ASV`, `A.6.F`, and `A.6.M` recover structural views, function wording, and module-interface relations.
- `C.32.HCS`, `C.32.ACS`, `C.32.ACE`, `C.25`, `C.31`, `C.31.ASAP`, and `C.16` govern starter heads, project criteria rows, eval programs, Q-Bundles, modularity or scale-preference claims, and measurement.
- `C.32.MLAO`, `C.32.CONWAY`, `C.32.FAIL`, and `C.29` govern residual-reducing frames, architecture-influence and transformed-architecture correspondence, candidate repair, and mathematical-lens use.
- Use `A.19.CPM` for comparison, `A.19.SelectorMechanism` for set-returning selection, `C.18` and `C.19` for archive, front, and current-pool treatment, `G.5` for selected-set result declaration, `C.11` for local choice, and `C.32.PAD` for a project architecture decision. For audience availability, use `E.24.PUB` for the publication occurrence, form, carrier and bounded use, with `E.17` when a source-backed face and return are needed.
- `C.30.AD`, `E.17`, `E.24.PUB`, `A.10`, and `B.3` govern architecture-description, publication-face, publication-occurrence, evidence, and assurance claims, respectively.

The first useful output is the small candidate palette. An adequate ordinary account can carry it; `CandidateArchitecturePalette@Project` is an optional working record. Its name introduces no new `U.*` kind, and the record does not establish selection, publication, evidence, assurance or decision authority.

When several wholes are eligible, use one description per whole and group them by the question, the result sought in use and any limits that apply to all of them (§4, step 1). If you use the form below, fill it once for each described holon. Keep its configurations, current relations and proposed changes together under its `describedHolonRef`. Refer to the linked descriptions as one palette. In an ordinary table you can instead name the whole in each row.

For a first pass, identify:

- one synthesis question, the intended use of the palette and the described holon for each configuration;
- relevant actual and proposed structures and what they contribute;
- the architecture characteristics under pressure;
- the configurations; and
- the sufficient stop.

Use `preservedStructure` and `lostOrHiddenStructure` to answer two questions (§4, step 5). Which connections would still work in this design and which ones would change or disappear? Which of them can someone reconstruct from this description? For example, a drawing may omit an approval step that still binds the installer. Include ClaimScope or a bounded model-use structure only when it affects synthesis. Add optional references only where they affect the next use.

```text
CandidateArchitecturePalette@Project:
  projectWorkOccurrenceRef?: U.EntityRef constrained to U.Work
  architectureSynthesisProjectUseRelationRef?: U.RelationRef resolving to the synthesis-use or work-use relation
  architectureQuestionCardRef?: C.30 ArchitectureQuestionCard@Project ref when that card is the intake
  describedHolonRef:
  architectureClaimRef?: C.30 ArchitectureClaimRef when a durable actual, candidate, required, desired, or expected claim is current
  currentArchitectureRelationRefs[]?: obtaining C.30 ArchitectureRelation refs only
  currentSelectedStructureRefs[]?: the U.Structure participants of those obtaining relations
  synthesisQuestion:
  intendedPaletteUse:
  claimScopeRef?: U.ClaimScope
  boundedModelUseStructureRef?: A.1.1 BoundedModelUseStructure, only when its organization changes synthesis
  architectureSynthesisFrameRef?:
  selectedStructureContributionRows:
    - structureKindRef:
      selectedStructureRef?:
      contributionToSynthesis:
      constraintOrAffordance:
      relationFunctionClaimRef?:
      sourceReturnCondition?:
  architectureCharacteristicCriteriaSetRef?:
  architectureCharacteristicCriteriaRowRefs?:
  qBundleRefs?:
  characteristicImprovementCycleRef?:
  architectureIdealityPressureRef?:
  scaleAmenabilityPolicyRef?:
  functionBearerFeasibilityRef?:
  candidateArchitectureConfigurations:
    - candidateId:
      candidateName:
      selectedStructureChanges:
        - structureKindRef:
          selectedStructureRef?:
          changeMade:
          relationFunctionClaimRef?:
      affectedArchitectureCharacteristicRefs:
      affectedCriteriaRowRefs?:
      architectureCharacteristicEvalResultRefs?:
      qBundleRefs?:
      expectedArchitectureGain:
      knownArchitectureLoss:
      constraintFit:
      preservedStructure:
      lostOrHiddenStructure:
      sourceCueRefs?:
      sourceSideReferent?:
      sourceReturnCondition?:
      nextUse:
  tradeoffFrontOrArchiveRef?:
  evolutionWindowRef?:
  architectureInfluenceCorrespondenceRef?: C.32.CONWAY frame or pair-row ref
  paletteStopCondition:
```

Across C.32, `@Project` is a compatibility and retrieval cue, not a project kind or relation assertion. `CandidateArchitecturePalette@Project`, `ArchitectureSynthesisFrame@Project`, and `ArchitectureCharacteristicImprovementLoop@Project` establish no composite project work, context, authority, viewpoint, or parthood by name.

When one of these records is local to one project, identify the composite `U.Work` and the direct relation by which synthesis framing, palette construction, or improvement feedback concerns that work. Otherwise no project-work relation is implied.

A cited `ArchitectureQuestionCard@Project` transfers neither project locality nor architecture truth: each affirmative `currentArchitectureRelationRef` must already resolve to one obtaining C.30 occurrence, while candidate, required, desired, or expected structure remains claim content until the C.30 predicate is independently satisfied.

### C.32:2 - Problem

Architecture synthesis is the constructive middle of architecture work. A practitioner may already know the described holon, architecture question and intended use, some obtaining architecture relations and selected structures, and some concerns, but still need to configure those structures together into alternatives for later comparison or decision.

The typical synthesis problem is multi-structure. State the effect needed and, where known, who or what is to produce it. Use `A.6.F` to distinguish what a design assigns a part to do, what the system can do and what it actually did. Where the claim involves a relation, use the applicable subject pattern to recover its predicate and bearer. If you know the effect but have yet to find what could produce it, use §4, step 4. Candidate module, placement, control, transformation-flow, information, evidence, Method, Work, local-kind, classification, or assignment structures may constrain or help explain a candidate, but a kind or assignment establishes no functioning, participation, capability, function bearing, or Work.

A control relation can improve supervision while increasing timing or responsibility burden; an information structure can improve maintenance access when exposed through a digital-twin view while still hiding source-return loss; a team structure can improve flow while failing to match module or deployment structure.

To establish responsibility, find the rule or agreement that assigns it in this field. Identify who is responsible for what, any other parties the rule names, when it applies and which instance you mean. Test that direct relation on the actual participants. Distinguish a missing rule for stating or testing the claim (`missing-governor` under A.6.RCD) from missing facts and from a claim that fails the test.

A functional description contributes only part of the synthesis. Recover the function or functioning claim and possible bearer, using `A.6.F` when that meaning remains unresolved. Module, Method, resource, placement, control, Work, evidence and assignment conditions can constrain its feasibility.

If no bearer can satisfy the function under the applicable constraints, mark the candidate infeasible: repair or reject it before treating it as a feasible option for choice. It can remain an explicit countercase for comparison or diagnosis. Missing feasibility evidence instead leaves the claim unresolved. Neighboring structures constrain the candidate; their labels do not establish function bearing.

The typical synthesis problem is also multi-characteristic. Architecture characteristics such as cohesion, coupling, substitutability, evidence reuse, work repeatability, latency, locality, control separation, source-return cost, and composite quality families often compete. Functional demands describe what the holon is to do; architecture characteristics describe whether the selected structures make those demands maintainable, controllable, evolvable, replaceable, inspectable, and otherwise acceptable in the current context.

One recurring candidate-generation heuristic is idealization: ask whether an existing bearer or resource can carry an additional required function under the selected-structure constraints, whether a support bearer can disappear, or whether a more general scale-amenable bearer can replace several special bearers. Admit that heuristic only as a candidate. The candidate must name the functions transferred to a bearer, the bearer removed or generalized, the architecture characteristics improved and worsened, and any BLP scale window or waiver when scale advantage is claimed.

Use C.32 to make the constructive translation explicit. Build a small palette whose candidates answer: which selected structures are configured together, which architecture characteristics improve or worsen, which constraints remain admissible, what source detail must remain recoverable, and which pattern supplies the next claim or test.

### C.32:3 - Forces

| Force | Tension |
|---|---|
| Decision pressure | Teams want one answer before the alternatives are explicit. |
| Candidate plurality | Several plausible variants may be useful for different reasons. |
| Source richness | Source cues can suggest candidate work without establishing the architecture claim. |
| Compression risk | A short palette can hide source distinctions needed later. |
| Neighboring claim patterns | Candidate construction supplies content for front use, selected-set declaration, publication, choice, evidence, assurance or decision; each receiving claim needs its own grounds when made. |

### C.32:4 - Solution

**What has to work, for whom?** → Check whether this whole must continue and what people need during the change. → Follow the result back to a connection that enables or limits it. → Try supplying the contribution another way or removing the need for it. → Follow each design through to use under the same conditions. → Check which changes must remain possible here and in the larger whole, who must still be free to choose and when. → What can the next decision rely on? What could call for another design?

Use an adequate existing candidate account directly. If you have no design yet, start with the effect the recipient wants. If that is still unclear, try the recipient’s work with the means already available. Where it stalls, compare what reaches the recipient with what they would use at that step. Try supplying the difference in thought. If the work already succeeds, look for a delay, cost or risk the recipient wants to reduce. Try removing its source and check what the recipient could then do. Use step 4 to sketch a first arrangement that could produce the effect. Return to steps 2 and 3 as you identify possible parts and connections. To start from one current or proposed configuration, trace a required result or constraint through the selected structures: which bearer and relation supply it, and where does the arrangement fail, impose a material burden or leave feasibility unknown? Use the applicable change in the table below to construct a variant, then follow its changed inputs and connections through to the receiving result. C.32.MWA.PP supplies this tracing and construction for performance and provision; C.32.LCA supplies it for control, and [C.32.CONWAY §4.1.1](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives) for the influence of the division of design work or a wider constraint on development or production. Keep the incumbent when it is adequate, including as a comparison candidate.

Construct each alternative far enough to explain how it could deliver the same required result. Identify what changes hands, who or what performs the changed operation, and which other work depends on its output. Two drawings of the same connections can support different inquiries while describing one arrangement. A different assignment, interface or order of work counts as an architectural alternative when it changes an operative connection. When assessing an architect's work, identify which connections the brief already specified and which ones the architect constructed and justified. Selecting from supplied designs can answer a selection assignment.

The palette retains the configurations needed by the receiving question. `ArchitectureSynthesisFrame@Project` can expose their connections and `CandidateArchitecturePalette@Project` can retain the result. Selection, publication and decision remain separately governed uses.

Work in seven steps:

1. State the synthesis question and the intended next use. Which whole is to be organized, and what makes another eligible if the brief allows a replacement? Name any current C.30 architecture relations and selected structures that can change that question.

   **What has to stay the same?** Suppose a different whole could deliver the same result. Try the substitution in the recipient’s work. Check what would be lost and which agreements or prior findings rely on the original whole. The work can depend on this particular whole continuing, on a property another whole could also have or on uninterrupted delivery. Check each that applies.

   Where continuity of a particular whole is claimed or matters to a requirement, right or inference, apply its identity rule at each step and across the transition as a whole ([A.1 §4.2](../05-part-a---kernel-architecture-cluster/02-a-1---recognize-a-whole-with-parts.md#a142---uholon-and-context-independent-recognition), B.2 §4.0). Replacing a part can preserve the whole. If the part itself must continue, test its identity separately. If continuity would fail, locate the change responsible. Could another component take over a function while you keep the connection that preserves identity? Could a different order preserve it throughout? Check delivery during the transition whenever the use requires it.

   If the brief allows different wholes, compare them for the same work in use. Trace the limits on the old arrangement to what the recipients rely on, to the design itself or to an applicable rule or agreement. Carry over what still applies and establish any limits specific to the replacement. A family can delimit the eligible alternatives. Attribute each arrangement to the whole it would organize. Treat the family itself as one holon only when its own construction warrants that claim.
2. Explain the contributions of the structures needed to explain the choice. Start with the effect the recipient relies on and any proposal for producing it, using `A.6.F` for unresolved function meaning, and constructive module/manufacture or placement/deployment structures when they shape the question. Add control, flow, Method, Work, local-kind or classification, assignment, information, evidence or scale structures only when they change it. Send unresolved claim-bearing role wording through `E.10.ROLE`.

   For each candidate treated as feasible, establish which bearers can supply the required functions. A design that fixes an arrangement still has to meet the conditions of its commission. Distinguish a demonstration in one allowed mode from a guarantee over operating conditions or choices that remain open. For a guarantee, establish that the arrangement or a timely way of adapting it covers the required combinations, using the information and authority actually available. Retain unknown or failed feasibility for investigation or repair.
3. State the characteristics and any Q-Bundle slots that matter for the comparison, reusing existing criteria rows when available. Use C.32.ACS when a criteria-row construction is needed. Keep functional demand, characteristic, criterion, evaluation result and decision distinct.

   **Which decision constrains several characteristics?** Start with a result that matters in use. Check where the design falls short or leaves little margin. Even with ample margin, [where could a small change have a large effect](73-c-30-ilc---cross-scope-architecture-residual-triage.md#c30ilc4---solution)? Trace each result back through the operations that determine it. Where the accounts use different names, establish which decisions, participants and resources they share ([C.30 §4.5](66-c-30---architecture-and-selected-structure-adequacy.md#c3045---architecture-characteristic-assignment)). Hold the independent conditions fixed. Take one admissible choice for the shared decision. Try completing the design and work out the relevant characteristics for that same completion. Vary the remaining choices together where one affects another. If no completion works, find what prevents it or leave feasibility open (below). Repeat for the other admissible choices, or derive bounds if you can decide the question without enumerating them. When the arrangement must work across conditions, check that your choices can be made in time as in step 2. A change can improve several results together. Separate optima can also require incompatible completions. For each recipient, trace how a change in a characteristic affects their work. Use that effect to propose a limit or to identify a preference. Check the proposal with those affected where possible. If the priorities are unsettled, compare the alternatives under each plausible ordering of the priorities. Identify any trade-off that would change the choice. Keep the settings with a completion that delivers the results needed together and respects all binding limits. If none does, [look for a different way to supply the contributions](86-c-32-mlao---architecture-candidates-to-reduce-cross-scope-re.md#c32mlao4---solution).

   If none of the combinations found so far works, which dependency prevents the required combination? Does improving one result make another worse, or could removing one obstacle improve both? Trace what each use requires. Try separating decisions, changing what they share or changing where or when the dependency must be met. Check each new design against the same requirements. One workable combination establishes feasibility. To rule a design out, cover all its settings and permitted ways to complete them. Otherwise keep it open while comparing further proposals.
4. Generate candidate architecture configurations. For a first arrangement, start with what has to be delivered, kept working or established and when (A.3.1 §4.1). If you can examine how someone already achieves it, trace the effect to the operation that produces it. Otherwise compare the demand with what would happen unaided. For each shortfall, try using an effect the available parts can produce. For a claim, look for a rule that would establish it and work back to its premises. Sketch what any missing part would have to do. From the way the proposed process works, derive what it needs to start, continue and finish where required. Check whether the available participants or components could meet those needs together under the conditions of use. Try connecting them. Where a contribution is missing, work back from it in the same way or identify what still needs developing. To devise another arrangement, follow the required effect back to a contribution it depends on. Try supplying it through a different component or connection. Try changing the interaction so the contribution is no longer needed. Trace each proposal forward through the affected uses. Where relevant, vary the decomposition, allocation, A.6.F function bearing, bearer count, placement, interface grammar, a control or transformation-flow relation, Method use, future assignment conditions, an independently established responsibility relation, evidence scope, or information structure. Check who could authorize a bounded exception and what use it would preserve.

   **Which changes must remain possible?** Establish [which combinations the parties must be free to choose](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia44---how-can-we-divide-the-decisions-without-losing-a-promised-arrangement). If two parties may change their contributions independently, take one permitted choice from each of two working designs under the same conditions. [Can you complete a design that combines those choices](75-c-31---modularity-and-reusable-structure-characteristics.md#c31411---which-choices-can-remain-independent) and meets the requirements? If you find a combination that rules out every completion, use the conflict to construct an alternative. What did one side rely on that the other can no longer supply? Could the connection carry it, could the receiving side obtain it elsewhere, or could the parties change the two sides together? A proposal that gives up a promised choice needs a change in the agreement. Check the resulting arrangement against all combinations still allowed, including joint changes by more than two parties.

   **Who may go first?** When both the old and the proposed designs work, can each team adopt its change whenever it is ready? What could a new part need that its old partner cannot supply? Which users could still encounter that combination? What could keep that use going? Try a temporary connection, a common supplier or a change to the [groups that must switch together](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia42---who-can-choose-the-order). For a temporary connection, find the earliest occasion on which someone could rely on it and the conditions for withdrawing it. Include work already under way. If only a particular order works, who could secure it? [Compare a prescribed order with freedom to go first](79-c-32---architecture-candidate-synthesis.md#c3251---choose-an-arrangement-for-an-accepted-document). When several orders work, [choose the first offer](88-c-32-mwa-rl---choose-which-changes-to-release-together.md#c32mwarl41---find-the-first-use-that-matters) from the earliest use it enables and what must stay available until the next change. If the recipient can choose when to adopt it, which continuations must remain possible after each choice?

   **Work back from the larger whole.** What must the part still deliver if the rest of the design can change? For each permitted arrangement of the rest, derive the contributions it can accept. Include any claim on the same time, staff or equipment. If both sides may choose independently, each contribution on offer must work throughout that range. Keep what all the arrangements can accept. A part can adapt to a request if its design allows it. If so, compare the whole response rule across the arrangements, including what can reach the part in time. If one contribution falls outside, find the arrangement that excludes it. Which operation there depends on the missing property? Could we change what that operation needs, or when it needs it? Work back from that operation to the earliest point when its actual prerequisites can hold. Seek a change in the dependency if the limit follows from what the operation consumes. Seek a change in provision if what it needs could be available in time but the arrangement fails to supply it. Test both together where each one alone leaves a shortfall.

   **How late can we leave the choice to the recipient?** For each option, work back to what must be ready when the provider learns of the choice. At each earlier commitment, what choices could the recipient still make, as far as the provider can tell? Find [one preparation that covers them all](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca442---can-we-still-make-the-earlier-choices-in-time). Could we prepare the common part, or have several alternatives ready? Check the authority, time and means for that preparation, including any work we will discard. If starting one option commits the recipient to it, we have moved the decision earlier. Does the agreement allow that? To find the latest feasible decision time, compare the times for which a common preparation exists. If earlier notice can always be retained and acted on later without changing those options or obligations, a feasible time implies that all earlier permitted times work as well. Under that condition you can search for the boundary. Check whether it too is feasible ([§5.1](79-c-32---architecture-candidate-synthesis.md#c3251---choose-an-arrangement-for-an-accepted-document)).

   **Which orders of changes could we promise?** For each feasible plan find the set of sequences it can serve. Include all permitted overlaps, work already under way and the evidence needed for acceptance. The plan includes later instructions. At each decision they must work together using only what each participant can tell in time. Until the requests become distinguishable, any preparation must serve all the possibilities still open. One plan must cover all the sequences the promise allows. Taking the union across incompatible plans would give the provider advance knowledge of the request.

   To find the limits of the freedom available from a finite list of plans, keep the sets that no other plan strictly enlarges. Each discarded set lies within a retained set. To choose a plan for a particular promise, compare costs and losses across all the plans that cover it. A plan covering less may cost less. If none covers it, trace the first conflict. Could we change how we supply a shared operation, change what each replacement needs, or agree a different [grouping or order](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia42---who-can-choose-the-order)? Return to [the product in use](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia45---can-we-make-the-switches-we-have-promised) to check the consequences ([§5.3](79-c-32---architecture-candidate-synthesis.md#c3253---can-the-field-team-choose-either-module-first)).

   To keep the old options, follow the proposed change through the larger whole again. Check who can decide in time, what still has to be done together and what becomes of work already under way.

   **Can we keep the method?** Find the operation or ordering that the new arrangement would change. [Does the method already allow that variation](../05-part-a---kernel-architecture-cluster/21-a-3-1---u-method-reusable-way-of-doing-with-explicit-applica.md#a3147---semantic-identity-and-variants)? A different submethod may fit the same whole. [Check each use of the replacement](../08-part-b---trans-disciplinary-reasoning-cluster/08-b-1-5-rs---evaluate-a-method-replacement-in-its-encompassing.md#b15rs41---name-the-proposed-change). If the arrangement would change a method we promised to keep, try changing its provision instead. Could someone else perform the same operation, or could we have its inputs ready earlier? Check that the method and our commitments allow that change too. [Distinguish changing the rule from changing the arrangements for using it](79-c-32---architecture-candidate-synthesis.md#c3251---choose-an-arrangement-for-an-accepted-document).

   Modal candidate wording creates no assignment occurrence and proves no Work occurred. Use a WorkPlan, policy, commitment, permission, decision, or other truthful prospective object when one applies. For a claim about actual Work, establish each performer System and its assignment under A.13. Use A.15.1 to admit the dated Work and recover the Method followed. If the account or its user needs precise attribution, name that assignment occurrence and its declared species, then apply F.6.

   F.6 identifies neither assignment nor performer, missing or failed F.6 attribution alone leaves the Work intact while its independent A.13/A.15.1 grounds still hold, and an assignment never carries responsibility by itself.
5. Explain which connections you propose to change, which ones would still work and how you know. Trace the effects on each use to identify expected gains, known losses, compliance with constraints and material unknowns. Separately, compare what the description shows with what someone needs to know to use the design. If a necessary detail is missing, say when and how to recover it from the source. Leave the dependent claim open if the detail cannot be recovered in time.

   Start with the event or service the comparison concerns. Use the question, the agreement or the next step in the work to identify what counts as delivery or performance. If availability matters, establish when the recipient can first use the result. For ongoing duties, check what must continue to work and for how long. For continuing service, try a request at a time when a proposed change could interrupt it. Check any duty to stay ready even when no request comes (A.3.1 §4.1). The work can finish, be accepted and become available to its user at different times. For each alternative trace what has to happen before the event in question. Which gains can the next operation use, and which will disappear in a wait common to the alternatives? Compare the alternatives under the same external circumstances and with the same available resources. Follow how each design changes the load and resources left for other work. Apply each binding acceptance criterion within its scope. A gain on one operation can trade against a loss on another ([§5.1](79-c-32---architecture-candidate-synthesis.md#c3251---choose-an-arrangement-for-an-accepted-document)). Compare the candidates under each operating condition that the evidence still allows. When the same choice holds throughout, carry it forward with that range of use. If the choice reverses, compare the circumstances that produced the two answers. Can the person choosing tell which apply in time? A preference among the candidates examined extends to all eligible configurations only when the comparison covers them or an applicable bound rules the others out.

   **Which earlier findings still apply?** A change can invalidate a finding about the same whole. A result established for a range of arrangements can cover a replacement. Check what the argument or permission covered. Apply all the changes together to the premises it used. What follows for this candidate? If the old argument fails, look for another sufficient one. Give the grounds that now support the conclusion or leave it open. A requirement for a particular proof or approval still needs to be met. If several uses call for a check, what would let one examination serve them all? Match what was examined, under which conditions, to what each use requires. Establish whether each may rely on the same evidence. Retain the local checks still needed. Include the work to make the finding usable in each place and to check it again after a change ([§5.1](79-c-32---architecture-candidate-synthesis.md#c3251---choose-an-arrangement-for-an-accepted-document)).

   If continuity is uncertain, retain what follows either way. Where the answer changes, identify what would settle the question. If the brief requires the original whole, a proposal known to replace it could satisfy only a revised brief. For a changed arrangement use the rule for the property at issue. For a single known use of a source, see A.10. To find and reassess uses of a changed source, see [A.10.1](../07-cluster-a-v---constitutional-principles-of-the-kernel/08-a-10-1---revalidate-affected-uses-when-a-relied-on-source-ch.md).
6. When a front, archive, search result, or pool-treatment policy is being used, cite `C.18`, `C.19`, or NQD and OEE support as generation or retention support only. Keep the C.32 candidate content separate from archive work, front membership, pool treatment, selected-set result declaration, publication, and local choice.
7. Stop when the palette supplies the candidate content needed by the receiving question, such as comparison, archive use, selected-set declaration, publication, choice or repair. That content need not perform the receiving operation in advance.

Together these contributions explain how the proposed relations make a configuration possible and what they constrain. Ordinary prose or rows can carry that account. Cite a defining rule through `relationFunctionClaimRef` only when the interpretation or receiving use depends on its identity; a pattern citation normally suffices to locate the rule. Name an evolution window when the expected use or comparison assumptions depend on that range of change.

**Architecture-characteristic improvement loop.** A completed palette can finish the current question. Reopen synthesis when changed characteristic pressure or feedback warrants another configuration. The practitioner uses characteristic pressure or criteria from `C.32.ACS`, `C.31`, `C.25`, `C.16`, `C.16.P`, `C.31.ASAP` or a local Q-Bundle to construct selected-structure changes, stating which characteristics should improve, whose work would benefit and which other uses could suffer. Recheck any limits protecting those uses.

`ArchitectureCharacteristicImprovementLoop@Project` is a local feedback record for reopening C.32 synthesis when characteristic pressure changes.

Keep each receiving claim with its subject pattern:

- Criteria rows stay with `C.32.ACS`;
- Q-Bundles with `C.25`;
- scale preference with `C.31.ASAP`;
- measurement with `C.16`; and
- eval programs and eval results with `C.32.ACE`.

Improvement-question framing and repeated-improvement method stay with `E.22` or `E.23`.

Use `A.19.CPM` for comparison, `A.19.SelectorMechanism` for set-returning selection, `G.5` for selected-set result declaration, `C.11` for local choice, and `C.32.PAD` for a project architecture decision. For publication, use `E.24.PUB` for occurrence and audience availability, with `E.17` when a source-backed face and return are needed.

For this loop, bring only the changed characteristic pressure into C.32 and return the next candidate palette. Open another synthesis question only when an evaluation result, front relation, retained alternative, rejected candidate or source-return trigger changes what must be configured.

To use an evaluation result as feedback, recover the bearer, criterion or characteristic, scale or qualitative basis, affected structures and conditions of comparison. [What has the evaluation established](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution)? A loss of margin can rule out an intended extension while leaving the present design usable. Find which operation or combination would exhaust the margin. Check what would have to run together. Try spreading the load over time, sharing it with another provider or changing what the work consumes. Follow the proposed extension back to the use that calls for it and try meeting that need another way. Compare the resulting options under the same demands and allowances.

```text
ArchitectureCharacteristicImprovementLoop@Project:
  projectWorkOccurrenceRef?: U.EntityRef constrained to U.Work
  architectureSynthesisProjectUseRelationRef?: U.RelationRef resolving to the synthesis-feedback or work-use relation
  describedHolonRef:
  currentArchitectureCharacteristicPressureRefs:
  architectureCharacteristicCriteriaSetRef?:
  architectureCharacteristicCriteriaRowRefs?:
  synthesisQuestion:
  candidatePaletteRef:
  architectureCharacteristicEvalResultRefs?:
  changedSelectedStructureRefs:
  improvementClaimPatternLocator: C.32.ACS | C.32.ACE | C.31 | C.25 | C.16 | C.16.P | C.31.ASAP | other pattern for the next question
  nextSynthesisQuestion?:
  sourceReturnCondition?:
```

| Synthesis position | Typical selected structure | What it contributes | First pattern for the next question |
|---|---|---|---|
| Functional demand | `FunctionalStructure` | A.6.F-recovered functional demands, dependencies, constraints, and candidate bearer pressure. | `C.30.ASV`, `A.6.F`, `C.30.TFS-REL` when flow relation is current. |
| Constructive bearer | `ModuleInterfaceStructure`, material, manufacturing, or component relation. | Candidate modules, interface grammar, substitutability, variation slots, and fabrication burden. | `A.6.M`, `C.31`, `C.30.ASV`. |
| Placement and locality | `PlacementDeploymentStructure` or `MaterialSpatialStructure`. | Location, latency, access, environment, maintenance, and source-return burden. | `C.30.ASV`, domain pattern when current. |
| Control and flow | `ControlStructure` and `TransformationFlowStructure`. | Feedback, supervisor relation, rate, flow relation, crossing, and transformation relation. | `C.32.LCA` for constructing and comparing control arrangements; `C.30.LCA` for control-description or view adequacy; `E.18`, `C.30.TFS-REL`, `C.27.TA` for timing and `C.27` for what it supports. |
| Method, Work, local-kind or assignment, information, and evidence | Method and Work structures; relations among local system-role kinds, classifications, or assignment structures; direct allocation or responsibility relations; information and evidence structures. | Prospective enactment burden, independently established responsibility, data custody, evidence reuse, assurance pressure, and source return. | `E.10.ROLE` for unresolved wording; A.2 and A.2.1 for recovered kind, classification, or assignment; A.15 for actual Work, with F.6 only when precise assignment-bound attribution is expressly consumed; the admitted direct domain predicate or missing governor for responsibility; `A.10`, `B.3`, `C.25`, and `C.31` when those claims are current. |

Candidate architecture changes are local C.32 entries for candidate configurations. They are not FPF work occurrences, method steps, or receiving-pattern claims. A change is admissible only when the selected structure being changed is named.

| Architecture-change kind | Constructive use | Minimum repair against overread |
|---|---|---|
| `configurationSynthesis` | Coordinate several selected structures into one candidate architecture configuration. | Explain how the selected structures work together. For an improvement claim, identify the alternative, characteristics and grounds. |
| `functionalAllocationChange` | Change the candidate A.6.F bearer or the module, Method, Work, local kind, separate System-classification judgment, assignment, control, or other structures that constrain its functioning. | Keep the functional predicate and bearer distinct from every neighboring structure; unresolved “role” wording goes through `E.10.ROLE`. |
| `functionBearerFeasibilityRepair` | Repair a candidate whose functional structure names a required function that no admitted bearer can bear under module, placement, resource, control, or evidence constraints. | Add or change an A.6.F bearer, split the function, change placement or resource access, change the direct control or responsibility relation, or reject the candidate. If a lower demand would make the candidate feasible, take the proposed change to the authority that owns the commitment. Compare against the demand in force until that authority changes it. |
| `functionBearerConsolidation` | Transfer a required function onto an existing bearer under the selected-structure constraints, remove a support bearer, or propose one more general bearer for several functions. | State the functions transferred, the bearer removed or generalized, the affected architecture characteristics, the lost options, and the BLP scale window or waiver when scale advantage is claimed. |
| `structuralSubstitution` | Replace one selected structure with another candidate structure. | Follow the same use through both arrangements. Name the parts that must still work together, how they could do so and which uses would be limited or lost. |
| `relationRetargeting` | Change an affected relation endpoint, direct responsibility relation, system-role assignment, dependency relation, admissible-use boundary, or source-return relation. | Name the relation kind and its predicate before using the change in a candidate; if a needed responsibility predicate is absent, record the missing governor. |
| `architectureInfluenceCorrespondenceSynthesis` | Coordinate candidate structures when an independently typed architecture or other source constrains transformed-side architecture content for a changed referent. | Use `C.32.CONWAY:4.1.1` to recover the operative constraint and construct applicable changes; name the changed referent and any independently grounded A.3.4 transformation separately; name each typed influence source by kind and its direct relation when an influence occurrence is asserted, otherwise keep the pressure synthesis-local with its `missing-governor`, unresolved-grounding, or false-predicate disposition; for each actual architecture side keep the C.30 holon, obtaining `ArchitectureRelation`, and selected `U.Structure` visible, and keep modal content in `ArchitectureClaim`; then prepare influence-source-side, transformed-side, joint, or bounded-mismatch candidates with affected architecture characteristics, expected gain, known loss, any needed source-return condition, and the pattern for the next question. |
| `decompositionOrAllocationChange` | Propose reallocation of a module, future assignment condition, Work boundary, evidence relation, data custody, control relation, or variation slot across structures; retarget responsibility only through its direct domain predicate. | State the proposed boundary, participant conditions, prospective object, and migration burden. Do not create an assignment or Work occurrence from candidate wording; return the missing governor when the needed responsibility relation has no current predicate. |
| `placementOrDeploymentChange` | Change locality, deployment, material placement, installation, or maintenance access. | Name the affected structure and the latency, access, source-return, or environment burden. |
| `flowOrControlVariant` | Change transformation flow, control depth, rate band, feedback boundary, or mediator relation. | State the timing, control, observability, or accountability burden created by the change. |
| `interfaceGrammarChange` | Narrow, split, widen, or stabilize an interaction boundary. | Apply `A.6.M` when module-interface relation repair is current. |
| `declaredScopeOrCompositionScaleChange` | Propose a change in how constituents are grouped in the identified whole, or split, merge, add or remove a declared scope. Identify the affected constituents, whole or scope in the candidate. | Name the affected reference, use `C.30.STRAT` when the wording is only a stratification term, and use `B.2` only when whole reidentification is current. |
| `boundedException` | A residual may cost more to remove than the benefit justifies. | Check the commitments and authority to accept it. State what the exception covers, when to reopen it and which rule would govern a wider use. |

**How do we decide what to change first?** Trace the required function to its proposed bearer. Check how the bearer gets its inputs and performs the function there. Follow its output to the operation that needs it. Establish separately what any acceptance procedure calls for, who may allow an exception and on what grounds. When the bearer cannot supply a usable result or qualify for that use, keep the intended effect fixed and try another allocation. When the grounds are missing, establish what evidence would decide between keeping and changing the arrangement ([§5.2](79-c-32---architecture-candidate-synthesis.md#c3252---find-the-condition-a-proposed-bearer-cannot-meet)).

**Which designs could we be overlooking?** Ask who can propose a division of the system that cuts across the division of design work. Who could work out its consequences for all the parts? Where a promising architecture needs a different arrangement among designers, [work out which decisions and communications it requires](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives). If you want to make that design easier to pursue, consider the inverse Conway maneuver. Trace other constraints on production, verification or approval separately. For a claim that one architecture influences another, use `C.32.CONWAY` to identify the relation.

To explain the search, name the design decision, the alternatives open to the designers and what helped or limited their exploration. A question about that search can end with competing explanations and what would distinguish them. For a proposal to change something, a report of a change or an exact pair under [C.32.CONWAY §4.2](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway42---exact-reusable-architecture-pair-row), establish the following.

- Identify what would change or did change. Establish any actual transformation separately under A.3.4.
- Identify each influence source by kind. Give the direct relation for each occurrence you assert.
- For each actual architecture, name the C.30 described holon, obtaining `ArchitectureRelation` and selected `U.Structure`.

Modal architecture content stays in an `ArchitectureClaim`.

In the C.32.CONWAY frame for a proposed or reported change, distinguish an absent kind or predicate (`missing-governor`), unresolved facts and a predicate that fails. None supports an exact pair row.

For a candidate change, say which side would change, which characteristics are at stake, what you expect to gain, what you would lose and when you need to return to the source. Consider changing either side or both, or accepting a bounded mismatch.

When developing alternatives, keep the candidate palette as the C.32 result. Use `C.32.CONWAY` for the explanation of the search and, where relevant, the change frame or an exact pair row.

Influence alone supplies no acting System, local system-role kind, System-classification judgment, assignment, Work, changed-referent identity, or transformation participation. Transformation, acting and Work attribution, exact influence, transformation-flow, and module-interface claims belong to `A.3.4`, `A.12`, `A.2.1`, `A.15.1`, `F.6`, the direct influence pattern, `E.18`, `C.30.TFS-REL`, or `A.6.M` when current.

Where you rely on a match, identify what corresponds in the designs, accounts or actual arrangements. Check by the rules of the field which connections, conclusions or possible actions carry across the match and in which direction. Use `C.34` to judge whether that suffices for the proposed use. Use `C.29` when mathematical representation choice, transfer or reliance is unresolved.

A richer dossier is optional. Open it when source views, relation notes, measurements, C.29 lens outputs, evidence or failure repairs affect the next architecture use. Ordinary use needs one recoverable account per configuration; a row is one convenient form.

**Downstream use.** The C.32 result is architecture-specific candidate content. Use `G.5` to declare a selected-set result, `C.11` for a fixed local choice, and `C.32.PAD` for a project architecture decision. Use `C.18` or `C.19` for archive, front, pool-treatment, or generation policy when that claim is current. Use `C.30.AD` for architecture-description work. For publication, use `E.24.PUB` for occurrence and audience availability, with `E.17` when a source-backed face and return are needed.

**Stop condition.** Stop when the palette supplies the selected structures, proposed changes, gains, losses, constraint fit and relevant limits needed for the next use. Retain source return where it protects that use.

**Lowering and return.** A single visible configuration can be the starting point for synthesis; use :4 to construct another configuration only when the question needs it. Recover a missing architecture claim through C.30 or candidate content through its available source or description. Repair an unqualified feasibility, gain or loss under C.32.FAIL, retaining the supported content and identifying what remains unknown.

When an adequate palette or retained configuration answers the synthesis question, stop; continue to comparison, selection, publication, choice, decision, evidence or assurance only for the receiving question that remains.

Reopen C.32 when a criteria row, eval result, retained alternative, front relation, source-return trigger or source-currentness change alters the structures under pressure or acceptable loss.

### C.32:5 - Archetypal Grounding



| Grounded working case | Synthesis question | C.32 candidate work | Stop condition |
|---|---|---|---|
| Regulated product family with growing field exceptions | How should functions, module interfaces, placement, and evidence scope be configured so substitutability and certification burden stay acceptable? | The architect opens the exception requests and the qualification report they cite. Suppose several variants require a differently placed connector, while the qualified unit may be installed only in the tested orientation. A common adapter that leaves the qualified unit in that orientation is one design to examine. Check whether the qualification covers operation with the adapter. Qualifying the other orientation separately is another option. If the report already covers both orientations, the existing family may need only a correction to its installation instruction. | Stop at palette unless G.5 selected-set result declaration, publication availability, assurance, or architecture decision is current. |
| Built-asset digital-twin handover where a view omits part of its source | What structure can the maintainer recover from the current view? If a new handover is commissioned, what information must reach the maintainer in time? | For the first question, use C.30.ASV and C.33 to recover the source structures, omissions and warranted use. For the second, develop proposals for the view, access to its source or the responsibility for maintaining it and trace each proposal to the receiving work. | Use C.30.AD.BA for the built-asset description, E.17 and E.24.PUB for the view and its publication, and A.10 for a claim of reliance. |
| Emergency department where the local desk is fast but requests for extra support can stall | Who can call for help, who must respond and what will each of them know in time? | Follow a request from the desk as far as it can be traced. Compare what each participant needs with what reaches them in time. Check how a missed request could be detected. Try changing the procedure, passing on the missing information, recording receipt, involving a coordinator or dividing the work by patient group. Check the time at the desk and the response together. Check the rule that would confer responsibility or identify the missing rule. A plan to assign a coordinator leaves the actual assignment open. | Stop with the proposed arrangements unless the job also calls for ethical mediation, an assessment of evidence, a staffing decision or a finding about actual assignments or work. Establish who may decide each matter before acting. For actual performers, local kinds, assignments and any required F.6 attribution see §4, step 4. |
| AI-agent review setup where local autonomy conflicts with policy scope | How should control, module-interface, evidence-refresh, and work-method structures be configured so autonomy and policy conformance stay jointly acceptable? | Prepare candidates that add supervisor relation, narrow model interface behavior, change evidence refresh cadence, or alter work-method responsibility. | Stop before safety, release, gate, or causal claims unless their subject patterns are current. |
| Method family whose shared template shortens drafting and lengthens review | Which arrangement gets an acceptable document to its reader earlier? | Compare drafting and review of each document with use of the template. Another candidate separates reusable checks on the common material from checks that need the completed document. Establish which checks can travel with the template. | Use the qualifying conditions and the reviewer’s availability to decide what can already be recommended. See §5.1. |

#### C.32:5.1 - Choose an arrangement for an accepted document

A team must deliver a document after an independent review. Under one design the author drafts for 50 minutes and the reviewer needs 20 minutes. A shared template changes those times to 35 and 30 minutes. Both designs preserve the same review of the finished document. For this comparison assume those durations, a common start, an immediately available author, review after drafting and no rework. The reviewer has time to finish once available, is authorized to accept the document and accepts it when the review ends. In this agreement, delivery occurs when the accepted document becomes available to the reader. Acceptance gives the reader immediate access.

If the reviewer is ready for either handover, the template delivers at minute 65 and the existing arrangement at minute 70. Even this joint improvement would fall short if we required delivery within an hour and at most an hour of combined effort. Where could we save another five minutes of work on the path to delivery (§4, step 3)? Set both limits aside. Which design delivers earlier with a later appointment? If the reviewer first becomes available at minute 60, both drafts wait. The existing arrangement delivers at minute 80 and the template at minute 90. The template now saves five minutes of effort at the cost of ten minutes to delivery. The earlier delivery now comes from the original design. Even an inexact appointment can settle the choice. Availability by minute 39 puts the template ahead throughout that range.

How late can the reviewer arrive before the recommendation changes? If the reviewer becomes available at minute *r* and starts as soon as the draft is ready, the existing arrangement finishes at max(50, *r*) + 20 and the template at max(35, *r*) + 30. For *r* below 35 the reviewer waits for the draft in either design. From 35 to 50 only the template review loses time as the appointment slips. At 40 the two finish together. After 50 the template always costs ten more minutes of elapsed time. The template finishes earlier exactly for *r* < 40. A latest arrival of 39 suffices for a strict gain even if the exact appointment remains open ([§4, steps 3–5](79-c-32---architecture-candidate-synthesis.md#c324---solution)).

A third design could qualify common material once and review its use in each finished document. Who can authorise reuse of that finding? For each document apply [step 5](79-c-32---architecture-candidate-synthesis.md#c324---solution) to the finding about that material. Could a local edit invalidate it? A new heading in the template leaves this work in place unless a check or its input actually changes.

These times are consequences of the stated designs. Suppose instead that accepted documents are delivered together at minute 100. Both designs then meet the same delivery time under either appointment. If the recipient chooses the lower effort at equal delivery, the template can be selected without first resolving the appointment. To establish how long a particular release took, use its actual start and the event promised to the recipient. Use the delivery terms to identify the event and its evidence. Check what triggers the portal entry. A timestamp for the moment this reader gained access to this version can establish availability under this agreement. The first recorded download may be much later. If delivery is complete when a named recipient receives the document, establish when it reached them. If the agreement also requires their acknowledgement to complete delivery, use the time of that act. A receipt at minute 100 followed by a required acknowledgement at minute 120 completes delivery at minute 120. To establish what passed review, use the applicable criterion and the review result for that document. A comparison across releases also depends on what they had to deliver, reviewer availability and any rework. A shorter observed release can raise a question about the design without identifying what caused the difference.

**Can the authors change their method without consulting the delivery team?** Suppose the larger job now promises delivery by minute 80. The reviewer first becomes available at minute 50. Either drafting method produces an accepted document in time, at minute 70 without the template and minute 80 with it. The delivery team can offer immediate access or take ten minutes after acceptance to prepare a separate channel for the recipient. Each of those services works with the original method. Which choices can we keep?

As long as setup follows acceptance, keeping both services available requires acceptance by minute 70. To retain both drafting methods as well, the review of a template draft must therefore start by minute 40. An earlier appointment could do it. Unlike the strict gain above, the delivery promise includes equality at the limit. Telling the delivery team which method the author chose would let them avoid a late delivery by withholding one service. That would cost the recipient a choice.

**Could we keep the appointment and all the choices?** At minute 80 there is no time left for preparation. Which of the ten minutes actually need the accepted document? Suppose a separate operator needs only the recipient’s address for setup. The operator can start by minute 70 and work for ten minutes without delaying review. Access takes no further time once the document is accepted and the chosen route is ready.

**Can the recipient choose at acceptance?** Suppose we promise that choice and delivery by minute 80. The operator learns the choice instantly. If we can prepare the separate channel without committing the recipient to use it, we can start at 70 and meet both promises with either drafting method. The channel might go unused. But if only a request authorizes setup, a request at minute 80 leaves ten minutes of work and no time to do it. Requiring the recipient to order the channel by 70 would take away the promised late choice. If only the request authorizes setup and the operator can start on receipt independently of review, minute 70 itself works. This is the [last feasible choice](79-c-32---architecture-candidate-synthesis.md#c324---solution) for that offer.

When the agreement permits early setup, does the delivery method also allow it? If so, we can keep the method and arrange the operator’s time. Suppose instead the agreement defines this delivery method by requiring approval before any setup. Then starting earlier would mean adopting a different method. Is a replacement allowed? If the requirement also binds any replacement, this proposal fails. Can we instead qualify enough common material in advance to save ten minutes of final review, with the same assurance and without taking time the reviewer needs elsewhere?

**Which team could switch first?** Suppose the change is permitted. The authors want to start using the template and the delivery team wants to prepare the channel in advance. Both the original and the proposed arrangement meet the promise of a choice at acceptance and delivery by minute 80. Keep the appointment at minute 50. Which jobs would lose the promise during the change?

A single template draft reaching the old delivery service can leave no time to open the channel. The new service can also handle the original drafts. For one job at a time, with no other changeover costs, the delivery team can go first. If the authors must be free to go first too, what could cover just that interval? Reserve a review starting by minute 40 for every template draft that might still need the old service. A start at 40 gives acceptance at 70 and leaves ten minutes for either choice. Before releasing the extra slots, check which drafts still rely on them. Check [what each team can tell before committing the next job](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia45---can-we-make-the-switches-we-have-promised). If the early appointment cannot be secured, [reopen the order or grouping of the changes](79-c-32---architecture-candidate-synthesis.md#c324---solution).

#### C.32:5.2 - Find the condition a proposed bearer cannot meet

In each row follow the [required function](79-c-32---architecture-candidate-synthesis.md#c324---solution) into the proposed arrangement. If the design falls short, trace the first unmet demand to what the proposed part would need from its surroundings. Try changing that supply or using a different part. Where evidence is missing, specify what would show whether the arrangement meets the demand.

| Situation | First C.32 step | Candidate repair |
|---|---|---|
| A sterilization function is placed in a shared field module, but the field placement has no power and no certified evidence relation for that heat cycle. | Keep the functional demand separate from the module and placement structures. | Add a local certified bearer, split the function into pre-field and field steps, change placement, or reject the shared-module candidate. |
| A graph of an ML system shows retrieval, planning and action. In the proposed arrangement no interface enforces limits on use and no one has responsibility for refreshing evidence. | Follow an outdated item from retrieval to the point where it could affect an action. Check the components, interfaces, control rules and responsibilities separately. The graph alone cannot establish these omissions. | Try a retrieval service with a named party responsible for updates, supervision before action or a narrower range of permitted uses. Check the direct rule and actual parties before asserting responsibility. Report a missing rule where necessary. Reject an arrangement that cannot meet the demand. |
| A description calls review automatic. It identifies neither a system to perform it nor anyone responsible for exceptions. | Take one required check. Trace what must be inspected and how the result would be warranted. Consider what to do if the available evidence or an automated check leaves a case open. Use A.6.F to clarify which operation the system should perform and §4, step 4 to find a possible system. Look for a rule that makes someone responsible for the exception. | Propose an assignment, split the check or revise what evidence it covers within the brief. Cite the direct responsibility rule or report its absence. Until supported, keep automation as a suggestion. Use §4, step 4 for actual assignments, work and any precise attribution after performance. |

#### C.32:5.3 - Can the field team choose either module first?

A field team can replace two modules one at a time. It must be free to put either new module into service with the other still unchanged. The plant must test each chosen pair together after the call requesting that replacement. Both mixed pairs and the final pair will pass and be cleared for service as soon as the test ends.

The plant learns the order on the first call. The two mixed pairs need different settings of the plant’s only test fixture. It can hold just one setting at a time. The plant can prepare either setting in advance. The first test finishes in time if and only if the correct setting is in place when the call comes. Once the first replacement is accepted, there is time to reset and qualify the final pair.

With one fixed setting the plant must anticipate the order. Two schedules, each feasible on its own, cannot give the field team the choice. Keeping both settings ready on separate fixtures restores that choice if the line can use either on notice and finish the remaining work in time. Agreeing on the order beforehand could favour the cheaper single fixture. What if advance tests counted? One fixture could cover both orders if the plant could qualify one mixed pair early, prepare for the other and rely on the earlier result until it was needed. If requests may overlap, [check whether the line can serve both](79-c-32---architecture-candidate-synthesis.md#c324---solution) by their respective deadlines. [What makes the joint test necessary](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway53---does-qualification-require-a-joint-test)? Could the teams [redesign the interface](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives) so the approval rule would let them qualify each module separately?

### C.32:6 - Bias-Annotation

**Scope:** Limited to constructing a small candidate architecture palette for one C.30-grounded architecture question with a described holon for each configuration. C.32 is not a universal architecting Method, a software-architecture default, a comparison or selection rule, a publication route, or a decision procedure.

| Lens | Likely drift | Repair |
|---|---|---|
| Gov | A candidate, front member, generated option, or workshop consensus is treated as selected, authorized, accepted, published, or current. | Stop at the palette and use the pattern for the next claim; candidate wording creates none of those relations. |
| Arch | One visible structure, source diagram, functional graph, or organizational arrangement is treated as the architecture. | Ground the holon and architecture question, then coordinate only the selected structures and characteristics that change the candidate. |
| Onto-Epist | A description artifact, claim, model, role-shaped label, or proposed structure is treated as an obtaining architecture relation or world-side structure. | Keep the holon, obtaining relations, selected structures, modal claim content, source artifact, and candidate change distinct; use each direct subject pattern. |
| Prag | Building a dossier or searching for every possible design displaces the needed comparison. | Retain the alternatives the next use requires and how each arrangement works. Use rows or a fuller record where helpful. |
| Did | Formal records or software examples obscure the constructive move for another field. | Show how to work back from a use to a connection, change it and trace the consequences for that use. Include gains, losses, constraints and when to return to the source. Use dissimilar cases and keep the richer record optional. |

### C.32:7 - Conformance Checklist

| ID | Requirement | Purpose |
|---|---|---|
| `CC-C32-1` | The use names one synthesis question and intended palette use. For each configuration it identifies the described holon and the current architecture relations and selected structures that matter to this question. Add ClaimScope or a bounded model-use structure when the synthesis depends on it (§1). | Keeps the palette local without a generic context premise. |
| `CC-C32-2` | Can the recipient recover what each needed structure contributes to each candidate, under which subject rules and how the contributions fit together? | Prevents one-structure optimization from masquerading as synthesis. |
| `CC-C32-3` | Architecture characteristics and any quality bundles are named before candidate comparison. | Keeps functional demand distinct from architecture trade-offs. |
| `CC-C32-4` | Each candidate configuration names selected structure changes, expected gain, known loss, and constraint fit. | Makes the candidate actionable. |
| `CC-C32-5` | Compressed, generated or view-derived candidates carry a source-return condition when omitted distinctions change their receiving use. | Keeps dependent source-use or decision claims tied to recoverable grounds. |
| `CC-C32-6` | Archive, front, pool-treatment, G.5 result declaration, publication availability, local choice, and decision uses have named patterns for the next questions. | Keeps synthesis separate from downstream receiving claims. |
| `CC-C32-7` | Each configuration explains how its selected structures work together toward the required result and which dependencies constrain it. | Makes the synthesis usable beyond a list of parts. |
| `CC-C32-8` | When a source limits which designs people can explore or how they can realise one, consult [C.32.CONWAY §4.1.1](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway411---how-the-organization-of-design-shapes-the-alternatives) before relying on Conway’s law, mirroring or the inverse maneuver. Identify the kind of source and the direct relation or precise provisional status. Recover the C.30 relation or modal claim for each architecture involved, including both for a correspondence. Establish acting, Work and transformation facts separately. | Distinguishes a constraint on the design search from one on the use of a design and allows for both. |

### C.32:8 - Common Anti-Patterns and How to Avoid Them

#### C.32:8.1 - Architecture trade-off failures

| Anti-pattern | Repair |
|---|---|
| **Local structure win hides other-scope loss.** A module split, control placement, evidence scope, or direct responsibility-relation change helps one concern while worsening another architecture characteristic. | Trace the changed structure to gains and losses across all affected uses before comparing. Establish responsibility independently of a team label or assignment. |
| **Function and architecture characteristic collapse.** The candidate is argued from user-visible function while evolvability, coupling, cohesion, latency, evidence burden, or another architecture characteristic remains unnamed. | Recover the function through `A.6.F` or the structural-view pattern, then name the architecture characteristic separately. |
| **Function without feasible bearer.** A functional architecture, workflow, Method step, or searched graph asks for a function but A.6.F identifies no bearer that satisfies the functional predicate under the relevant module, resource, placement, control, evidence, local-kind, classification, or assignment constraints. | If there is no established bearer yet, leave feasibility open. If the constraints rule out all eligible bearers, repair or reject the configuration. Retain the failure where useful for diagnosis or comparison. |
| **Missing structural alternatives.** The receiving question requires alternatives, but only one configuration is visible or the alternatives differ only in description. | Use :4 to construct structurally different candidates from the limiting relation. If a supported incumbent already answers the question, retain it; if a needed alternative remains unknown, name the unresolved construction rather than a completed comparison. |
| **Description artifact stands in for candidate content.** A diagram, ADR, view, dashboard, benchmark output, or digital-twin view is the visible work product, but the selected structures and architecture-characteristic trade-off are still missing. | Recover the candidate content from the visible work product under its description, benchmark, publication or source-use rules. Use C.29 only for an unresolved mathematical representation choice, transfer or reliance question. |
| **Front member treated as durable optimum.** A front member, local winner, or benchmark leader is used as if the evolution window will stay fixed. | Record evolution window, source-return condition, and retained alternatives under the C.18 or C.19 predicates; use G.5 only to declare a selected-set result from those alternatives. If the result is published, use E.17 for a source-backed face and source return and E.24.PUB for the publication occurrence and audience availability. |
| **Software-source overfit.** A software architecture source supplies a useful architecture-change idea, but the described holon is not a software system. | Find what the developers could change independently, or which other result the change made possible. Trace the gain to the connection that enabled it. Look for a job in the new field that needs a similar contribution. Check which conditions of the argument hold there or could be arranged. If a premise fails, find another way to supply what it supported or leave that inference open. Try the change and check its effects in the new setting. |
| **Architecture-influence source omitted.** The candidate architecture for a changed referent cannot be built, tested, deployed, certified, or evolved under the current architecture, Work, communication, method, tool, deployment, evidence, selected-structure, or other source, but that source's kind and influence status are hidden. | Use `C.32.CONWAY:4.1.1` to recover the operative constraint and an applicable change; recover the source kind and either its obtaining direct relation or the precise provisional disposition, keep the acting System, any local system-role kind or assignment, Work, changed referent, and any actual transformation distinct, and prepare the applicable source-side, transformed-side, joint or bounded-mismatch alternatives, preserving the requirement each must meet. |
| **Method-defined dimensions lose their semantics.** A BIM, digital-twin, or view-method dimension already carries method-defined structure, constraint, cost, schedule, use-phase, or maintenance semantics, but the synthesis text keeps only the dimension name or dimension count. | Preserve the method semantics and map them to selected structures, constraints, characteristics, and source-return conditions. |
| **Ideality shortcut.** Fewer bearers, fewer modules, or one universal module is only a candidate direction until functions, architecture characteristics, scale window, safety, admissibility, and losses are named. | Keep it as one candidate and expose those missing tests before comparison. |

#### C.32:8.2 - More repair cues

| Repair cue | Symptom | First repair |
|---|---|---|
| `BenchmarkWinnerAsArchitecture` | A comparison result is treated as architecture selection. | Treat the result as comparison input or as source material for an A.10 evidence relation when that claim is current; admit a C.32 candidate only after selected structure, architecture-change kind, gain, loss, and pattern for the next question are recovered. |
| `ShortlistByName` | A set is called shortlist before the result fields required by `G.5` exist. | Keep it as a local palette or open `G.5`. |
| `SourceCompressionNoReturn` | A candidate hides source distinctions needed by its receiving use. | Recover what the use needs in time, or narrow that use. If the use still depends on omitted details, state when and how to recover them. |

### C.32:9 - Consequences

| Positive consequence | Cost or trade-off |
|---|---|
| Candidate architecture configurations are visible before local choice or decision. | Losses and constraint fits must be named earlier. |
| Architecture-characteristic improvement can reopen synthesis when needed. | A warranted next iteration identifies changed pressure, affected structures and usable feedback; a sufficient palette can finish the current question. |
| Multi-structure synthesis is reviewable. | The practitioner must keep functional, module, placement, control, Work, evidence, and other selected structures distinct when they matter. |
| Architecture characteristics and quality bundles are recorded as comparison inputs for the receiving pattern. | The palette may need characteristic repair through `C.25`, `C.31`, `C.16`, or later comparison, local-choice, selection, or selected-set result-declaration work through `A.19.CPM`, `C.11`, `A.19.SelectorMechanism`, or `G.5`, respectively, when those claims are being made. |
| Holonic architecture breadth is preserved. | Examples and candidates must name the described holon and selected structures instead of using domain defaults as unstated selected structures. |
| Source cues can inform architecture work without importing source-domain ontology. | Source-side expressions require recovery of referent, selected structure, architecture-change kind, and source-return condition. |
| Downstream G.5 result declaration and architecture-decision work stay cleaner. | The team must open the pattern for the next question when it wants to declare a selected-set result, publish it to an audience, make a local choice, or decide the project architecture. |
| Evolutionary and search practices are usable without hidden single-winner optimization. | The palette may need retained alternatives even when one candidate looks convenient. |

### C.32:10 - Rationale

Architecture practice needs a method between a grounded architecture question and an architecture decision. Use `C.30` to ground the question over selected structures of a described holon. Use `C.30.ASV`, `A.6.F`, `A.6.M`, `C.30.LCA`, `C.30.TFS-REL`, `C.25`, and `C.31` to recover the structures and characteristics. Later, use `C.18` or `C.19` for front, archive, or pool treatment, `G.5` for selected-set result declaration, `E.17` and `E.24.PUB` for their distinct publication jobs, `C.11` for local choice, and the applicable decision pattern for a project decision.

Use C.32 for the constructive middle: building a small set of candidate architecture configurations whose selected structures, allocations, characteristic trade-offs, known losses, source-return conditions, and patterns for the next questions are explicit.

The same middle repeats during improvement. A later criteria-row change, scale-row change, C.16 reading, C.25 or C.31 pressure change, C.31.ASAP scale-preference change, or C.18 or C.19 front, archive, or retained-alternative relation can reopen C.32 when it changes the architecture-characteristic pressure, the selected structures under stress, or the acceptable loss profile. The practitioner then synthesizes another candidate palette; the trigger does not decide the architecture.

The work is to make architecture content available for a later front, comparison, selected-set result declaration, publication, or decision.

### C.32:11 - SoTA-Echoing

**When is another design worth developing?** Sensitivity and trade-off analysis can identify decisions that affect several results. Comparing the structures themselves can reveal alternatives hidden by similar scores. If the present design meets the need and the user needs no further choice, stop there. When every design tried so far depends on the same limiting connection, ask what could replace it. In §4 we take the extra step of constructing a different way to supply the contribution and following it through to the result in use. Compare the effort of doing that with what could change if the obstacle were removed. Return to this question when a constraint or the freedom of choice promised to the recipient changes. The studies of software below supply methods to try wherever the corresponding dependence can be established.

| Source to inspect | Source-use class and why it matters here | Transfer into C.32 | Blocked overread |
|---|---|---|---|
| Architecture synthesis and quality-attribute optimization: Di Pompeo and Tucci 2023 (`https://arxiv.org/abs/2301.07516`), [ATRAF, §5.1.4](https://arxiv.org/pdf/2505.00688#page=12) (2025), and current FPF `C.32.HCS`, `C.32.ACS`, `C.32.ACE`, `C.25`, `C.31`, `C.16` | **Research comparison and FPF guidance:** In ATRAF the analysis of a particular architecture (ATRAM, steps 6–7) locates decisions with a strong effect on one characteristic and then examines their effects on others. Multi-objective analysis can expose competing aims. | **Adapt.** [Trace the joint effects](79-c-32---architecture-candidate-synthesis.md#c324---solution) before assuming a trade-off. Make the relevant characteristics and Q-Bundle slots explicit, reusing criteria rows or constructing them through ACS when needed. Use ACE evaluation results as feedback under the rule for the receiving inference. | A user function, metric, benchmark, scalarized score, evaluation result, or apparent improvement is not architecture synthesis, comparison, project architecture decision, or improvement-cycle closure. |
| DSM, multiple-domain matrix, and DSM modularization research, including Jiang and Luo 2026 (`https://arxiv.org/abs/2604.28018`) | **Research comparison with DSM lineage:** modularization is useful, while LLM-based DSM work also exposes divergence between functional priors and structural objectives. | **Adapt:** use DSM or clustering as one candidate-generation and inspection source; recover selected structures, structural objective, and engineering semantics before treating the result as architecture-synthesis material. | A cohesive cluster, graph partition, or generated modularization is not architecture adequacy by itself. |
| FPF architecture kernel: `A.22`, `C.30`, `C.30.ASV`, `C.30.ILC`, `C.31`, `C.31.ASAP` | **FPF architecture basis:** obtaining architecture relations connect a described holon to selected structures for a named architecture question and use. | **Adopt:** ground the holon, synthesis question and intended use, then use domain and research contributions to construct the relevant structures and alternatives. Recover each proposed change, gain, loss and use condition as the candidate develops. | Diagrams, source expressions, software-system templates, and platform proposals remain source cues until the described holon, selected structures, architecture criteria, gain, loss, and pattern for the next question are recovered. |
| ISO 42010:2022 architecture-description standard (`https://www.iso.org/standard/74393.html`) | **The 2022 standard:** it distinguishes architecture, description, view, viewpoint, concern, correspondence, and model kind, while leaving architecture itself outside the standard's subject. | **Adopt narrowly:** treat architecture-description artifacts as source cues or description material until a candidate selected-structure change is recovered. | An architecture-description artifact or publication face is not a candidate architecture by itself. |
| Ford, Parsons, Kua, and Sadalage, `Building Evolutionary Architectures`, 2nd ed.; overview at `https://evolutionaryarchitecture.com/` and O'Reilly page `https://www.oreilly.com/library/view/building-evolutionary-architectures/9781492097532/` | **Practitioner comparison:** guided incremental change makes affected architecture characteristics and feedback visible. | **Adapt.** Recover what the fitness function measures and how. Use [C.32.ACE](84-c-32-ace---architecture-characteristic-eval-programs.md#c32ace4---solution) to evaluate the affected criteria. Use the result to identify alternatives worth developing. State when to return to the source. Check separately [which first steps can be reversed and what would remain](87-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md#c32mwa431---what-can-practitioners-adopt-separately). | Evaluation results need a comparison, local-choice, or other preference-use assertion before they affect preference. They can start the next synthesis iteration when characteristic pressure changes and the feedback conditions in Solution 4 hold. |
| Shaw and Petre, `Design Spaces and How Software Designers Use Them` (`https://arxiv.org/abs/2407.18502`); Cortellessa, Diaz-Pace, Di Pompeo, Tucci, [Towards Assessing Spread in Sets of Software Architecture Designs](https://arxiv.org/abs/2402.19171) | **Research comparison:** Cortellessa and colleagues compare sets of alternatives using differences in how the designs were generated. The range of scores alone can miss structural diversity. | **Adapt:** preserve a candidate palette when one scalar winner would hide structurally different alternatives; distinguish objective-space signals from selected-structure differences. | A Pareto front, score, spread indicator, or generated set does not select the architecture and does not replace architecture-space inspection. |
| MOSA and open-system engineering from `C.31.RSA` (`https://www.cto.mil/sea/mosa/`; `https://www.cto.mil/wp-content/uploads/2025/03/MOSA-Implementation-Guidebook-27Feb2025-Cleared.pdf`); product-line variability and product-platform practice from `C.31.RSA` and `C.31.ASAP` (`https://www.sei.cmu.edu/library/variability-in-software-product-lines/`; `https://arxiv.org/abs/2605.21353`; `https://link.springer.com/article/10.1007/s00163-023-00427-1`; `https://arxiv.org/abs/2510.11089`); information-hiding lineage carried by `C.31.RSA` | **Standards, practice comparison and information-hiding lineage:** the sources expose interface conformance, substitution, variability, extension, exception, assembly, and hidden-change pressures. | **Adapt as candidate prompts:** change the interface grammar, substitution policy, variation slot, evidence scope, exception boundary, or bearer only when the current architecture question needs it. | Before a candidate is preferred, use `C.31.RSA` for reusable-structure accounting, `C.31.ASAP` for scale preference, `A.6.M` for interface grammar, `C.16` for measurement, `A.19.CPM` for comparison, `G.5` for selected-set result declaration, and `C.11` for local choice, as applicable to the current claim. |
| TRIZ ideality, Ideal Final Result and patterns of technical evolution as historical prompts | A contribution may be available from an existing component, from a shared resource or from a carrier capable of several uses. | **Compare** sharing, keeping separate components and changing the interaction to dispense with the contribution. Check shared failures and what happens when both demands grow together. Where sharing would break a promise, which alternative preserves it? | Fewer components alone say little about behaviour at scale. Use [C.19.1 §7.1](37-c-19-1---bitter-lesson-preference.md#c19171---c32-architecture-synthesis-use-relation) when relying on a scaling advantage or applying a declared preference for generality. |
| NAS survey line: Elsken, Metzen, and Hutter 2019 (`https://www.jmlr.org/papers/v20/18-598.html`); multi-objective differentiable NAS 2025 (`https://arxiv.org/abs/2402.18213`); hardware-aware NAS 2024 (`https://arxiv.org/abs/2404.12403`); Sutton's Bitter Lesson (`https://www.incompleteideas.net/IncIdeas/BitterLesson.html`) and scaling-law practice | **ML research and practice comparison:** functional graph search works under performance, resource, hardware, and transfer constraints. | **Adapt:** treat functional architecture as one selected structure and qualify bearer feasibility under the relevant module, deployment, resource, control, information and evidence conditions. Failed or unresolved feasibility can inform diagnosis and comparison; it does not make an option feasible for choice. | A neural cell graph, function graph, benchmark winner, or scale curve is not holonic architecture adequacy unless selected structures and bearers are recovered. |
| [Conway on design organizations](https://melconway.com/research/committees.html), [mirroring research](85-c-32-conway---architecture-influence-and-transformed-archite.md#c32conway11---sota-echoing), [DORA on loosely coupled teams](https://dora.dev/capabilities/loosely-coupled-teams/) and [Team Topologies](https://teamtopologies.com/key-concepts) | Conway asks what the organization lets designers explore. Independent testing and deployment tell us about the cost of changing a design we already have. | **Adapt** the design question in §4. Before ranking the proposals received, look for a division of the system that no group could develop alone. Could the groups reconsider an interface before fixing their designs? Compare changing how they work together with changing what the product requires of them. | Reopen the inquiry when a proposal falls between assignments or unexpected coordination suggests a dependency. Someone must still develop the design. Identify actual work, responsibility, ability to act and the means of deployment separately. |
| MAAD 2025 (`https://arxiv.org/abs/2507.21382`) and LLM-assisted ADD 2025 (`https://arxiv.org/abs/2506.22688`) | **Research comparison:** generated alternatives are practical, while the studies retain knowledge, trade-off, evaluation, and human-oversight limits. | **Adapt:** use AI outputs to widen candidate space, then recover source-side referent, selected structure, architecture-change kind, gain, loss, source-return condition, and pattern for the next question before palette admission. | A generated blueprint, evaluation report, benchmark, or agent consensus is not an authority relation for architecture adequacy, evidence sufficiency, assurance, gate passage, or decision. |

**Source-currentness boundary.** Use each source row only for the C.32 candidate-generation move that the row transfers. Recheck the row before using it again when:

- a named standard, guide, book edition, survey, or research line changes that move; or
- a receiving FPF pattern named in the row changes how it handles the source family.

If the project needs comparison, selection, selected-set result declaration, publication, local choice, decision, evidence, or assurance, leave C.32 and open the pattern for the next question.

Rows named as lineage, such as TRIZ ideality, information hiding, or mature DSM lineage, stay lineage until a current source relation is recovered.

### C.32:12 - Relations

- **Builds on:** `C.30` for the described holon, obtaining `ArchitectureRelation` occurrences, their selected `U.Structure` participants, and separately identified `ArchitectureClaim` content; `C.30.P`, `C.30.ASV`, `A.22`, `A.6.F`, `A.6.M`, `C.32.HCS`, `C.32.ACS`, `C.32.ACE`, `C.25`, `C.31`, `C.31.ASAP`, `C.16`, `C.16.P`, `E.22`, `E.23`, `C.19.1`, `C.30.LCA`, `C.30.TFS-REL`, `E.18`, `A.3.4`, `A.15`, and local patterns for recovering source-side architecture referents.

**Uses:**

| Need or use condition | Pattern |
| --- | --- |
| A residual starts the candidate work. | `C.30.ILC` |
| Residual-reducing multilevel framing is being used. | `C.32.MLAO` |
| Influence-source and transformed-side architecture content must be co-synthesized without inferring acting, Work, or transformation facts. | `C.32.CONWAY` |
| A defect needs repair before the candidate can serve its intended use. | `C.32.FAIL` |
| Candidate eval results are needed before later comparison or selection. | `C.32.ACE` |
| A source, description, view, decision record, eval report, handoff, or realized observation captures only part of selected structure. | `C.33` |
| We need to know which connections a proposal keeps or a description lets us recover, and whether the correspondence suffices for a particular use. | `C.34` |
| Recover the kind and assess the adequacy of a generated or discovered result before candidate palette use. | `C.35` |
| Mathematical representation choice, transfer or reliance remains unresolved. | `C.29` |


**Patterns for the next questions:**

| Question or use | Pattern |
| --- | --- |
| Explicit comparison claims | `A.19.CPM` |
| Set-returning selection claims | `A.19.SelectorMechanism` |
| Selected-set result declaration | `G.5` |
| Archive, front, or pool-treatment policy | `C.18` and `C.19` |
| Fixed local choice | `C.11` |
| Architecture-description work | `C.30.AD` |
| A source-backed publication face and source return | `E.17` |
| Publication occurrence and audience availability | `E.24.PUB` |
| Project architecture decisions | `C.32.PAD` |

- **P2S docking:** `C.32.P2S` uses C.32 for the candidate-synthesis stages after problem pressure, selected structures, architecture characteristics, and structural uncertainty have been recovered; C.32 continues to define the candidate palette.
- **Routes to:** `C.32.MWA` when one usable practice-architecture answer must be synthesized from several structures that do not line up one-for-one; C.32 retains general candidate-palette construction.
- **Boundary:** Use C.32 to construct a candidate architecture palette for one grounded architecture question over selected structures, identifying the holon each configuration concerns. C.35 may support C.32 by recovering a generated or discovered result's kind and assessing its adequacy for candidate-palette use, but C.35 does not select candidates, publish sets, or decide the project architecture. Evidence, assurance, gate, release, work authorization, Method rules, ethical mediation, and causal claims use their own patterns when those claims are being made.


### C.32:End
