## C.35 - Assess Generated or Discovered Results for Architecture Use

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.35:1 - Problem frame

Use this pattern when deciding what architecture work can rely on in a generated or discovered result. A search, simulation or analysis can suggest a design, rule one out or reveal how a system works. Which conclusion does this result support? Check before relying on it, including when you consider a candidate under `C.32`.

Primary working reader: whoever must assess an architecture result produced by DSM and MDM modularization, MBSE query and view generation, graph grammar, model transformation, NAS, DSE, QD, OEE, and NQD search, LLM-assisted architecture design, code-agent mapping, simulation, benchmark trace, or source discovery.

Typical entry phrases:

```text
"The LLM generated an architecture diagram; can it seed synthesis?"
"The DSM clustering suggests modules; is this a candidate architecture yet?"
"The MBSE query produced a view; which organization is observed, proposed, or still unestablished?"
"NAS found a Pareto point; what architecture claim can use it?"
"A graph grammar transformed the model; what preservation and bearer boundary must be checked?"
```

**Primary working object.** The generated or discovered result on which the next architecture use would rely.

**First useful move.** Point to what the tool or investigator returned. Identify the arrangement or property the result concerns. For a search, check what the tool or investigator considered and what counted as a match, even if the search returned nothing. If you have no use in mind yet, take a connection or limit from the result or from the question the search was meant to answer. Trace what would become possible or fail if you made, removed or changed it. Consider what this might help someone design, check or explain. For a search, [distinguish which designs qualify from what a particular run returned](97-c-35---assess-generated-or-discovered-results-for-architectu.md#c354---solution). State the use you can support and any limits on it. Distinguish supported, refuted and unestablished claims about existing organization from proposals for a possible organization. Keep a proposal modal; add C.30 claim identity when the receiving use needs independent reidentification.

Keep a representation distinct from its represented object when correspondence or representation operations matter. Use `C.30.AD` or `C.30.ASV` for architecture descriptions or views, and `C.29` for a remaining mathematical-representation choice, transfer, or reliance question. Publication detail enters only when availability or form changes the use.

**Normal first result.** A short sentence can suffice; reuse an adequate existing account. When separate lines help, use:

```text
Result: <result relied on>
Organization: <organization concerned; whether the claim about it is established, refuted or unestablished, or presents a proposal>
Next use: <supported use and any unresolved condition>
Limit and return, if needed: <material limitation and how to resolve it>
```

Work back from what a practitioner must establish to take that step safely. Stop here if the account and the sources, rules and skills available in time supply those grounds (§4). Only when result identity, branch evidence, or a receiving claim must be reidentified independently, extend those four facts into the optional `StructuralSynthesisDiscoveryAdequacyNote@Project` C.2.1 episteme:
~~~text
StructuralSynthesisDiscoveryAdequacyNote@Project:
  resultRef:
  organizationConcern:
  nextArchitectureUseAndCondition:
  forbiddenOverreadOrReturn?:
  resultKindAndIdentityRule?:
  admissibleUse?:
  unresolvedConditions?:
  representationRef?:
  representedObjectRef?:
  publicationFormRef?:
  publicationOccurrenceRef?:
  presentationCarrierRef?:
  projectWorkOccurrenceRef?: U.EntityRef constrained to U.Work
  structuralSynthesisAdequacyNoteProjectUseRelationRef?: U.RelationRef under a named architecture-use or work-use predicate when that relation identity is material
  groundedArchitectureQuestionRef?:
  resultBranch?: transformation | discovery | generative-proposal
  generationOrDiscoveryMethodRef?:
  generationOrDiscoveryWorkRef?: U.EntityRef constrained to U.Work
  generationOrDiscoveryWorkAttributionRefs?: refs to obtaining F.6 performedUnderAssignment relations only when the note or receiving use expressly represents attribution
  workToTransformationOrProductionClaimRefs?:
  transformationBranch?:
    exactSourceObjectRefs:
    exactResultObjectRefs:
    transformationTraceRef:
    preservedStructure:
    lostStructure:
    actualTransformationRefs?:
  discoveryBranch?:
    observationOrExtractionBasis:
    observedInferredUnknownStatus:
    coveredRegion:
    unexploredRegion:
    uncertainty:
    validation:
  generativeProposalBranch?:
    constraintRefs:
    proposedOrganizationContent:
    knownOmissions:
    validationNeeds:
    declaredBaselineComparison?:
      exactBaselineObjectRefs:
      preservedStructure:
      lostStructure:
  obtainingConstraintGovernedUnfoldingStructureRef?: A.22.CGUS reference only
  sourceLabelRecoveryRef?:
  obtainingStructureRefs?: A.22 U.Structure references only
  modalArchitectureClaimRef?: C.30 ArchitectureClaimRef or C.2.1 ClaimAddress to its claim
  candidateAdmissionCondition?:
  bearerOrRealizationBoundary?:
  obtainingRealizedHolonStructureRefs?: positive A.22 references only
  measurementOrEvalReturnRefs?:
  bearerFeasibilityQuestionRef?:
  nextClaimOrRuleRef?:
  receivingClaimKind?:
~~~
Use the longer form for the same four facts and just the further details the recipient needs. For a comparison, use `preservedStructure` for the connections, operations or limits shown to carry over and explain why. In `lostStructure` say what the intended recipient could establish or do with the source but loses with the result, given the other information and means available at the time. Report uncertainty separately (§4). The note’s EntityOfConcern is the result designated by `resultRef`, not the reference value, representation, publication occurrence, form, or carrier used to reach it.

When publication detail is relied on, `publicationFormRef`, `publicationOccurrenceRef`, and `presentationCarrierRef` refer to the form, occurrence, and carrier, respectively; omit every one that the receiving use does not need.

The note's ClaimGraph states the organization concerned, supported next use, and any material limitation or unresolved condition. A plausible mistaken inference is corrected when that changes reliance. Do not open or fill the dossier merely to prove completeness.

Here `@Project` is a compatibility and retrieval cue only. It establishes no project entity, composite-work identity, context, authority, viewpoint, or parthood.

When the note is used in one project, `projectWorkOccurrenceRef` identifies the composite `U.Work` and `structuralSynthesisAdequacyNoteProjectUseRelationRef` identifies the relation by which that project Work uses the note. The suffix or either reference alone establishes no project locality. The admission-note episteme, its result, and the composite project Work remain distinct.

When reliance depends on the result's generation or discovery history, retain the operation and the material source, input, performer and condition facts needed to establish that history and its bearing on the result. For an express claim about a `U.Work`, `generationOrDiscoveryWorkRef` names that independently admitted occurrence: its performers have A.13 cores and A.15.1 supplies Work admission.

Include the Method reference when the receiving claim depends on that Method. `generationOrDiscoveryWorkAttributionRefs` appear only for precise assignment-bound F.6 attribution. Missing or failed F.6 attribution alone leaves independently admitted Work intact; recheck an admission premise questioned by the same finding and any conclusion depending on it. The operation, Work, attribution, admission-note episteme, result, representation and publication objects retain their distinct identities.

`actualTransformationRefs` cite independently identified A.3.4 bounded changes. A positive link from Work to an actual transformation or produced entity uses the declared predicate governing that link and its supporting facts, including A.15.PROD when its branch is selected. Return `missing-governor` under A.6.RCD when no predicate governs the link; leave missing case facts unresolved and reject a link contradicted by them.

An entry in `obtainingStructureRefs` resolves to an A.22 `U.Structure` with independently identified constituents, obtaining relation occurrences, applied constraints and a named use frame. An incomplete basis for a claim about existing organization leaves that claim unestablished.

A proposal records a possible or intended organization. To say that this organization now obtains, identify the arrangement actually in use and the grounds for the claim. Supply `modalArchitectureClaimRef` when the proposed arrangement must be independently reidentified. A result, representation, publication item, graph, cluster or description supplies only the structural facts it establishes.

**Adoption test.** Using only the account and what the next practitioner can draw on, reconstruct the four points in §1 in any equivalent wording. Recover the result, the organization concerned and whether the claim about it is established, refuted or unestablished, or presents a proposal, the supported next use and any unresolved condition, material limitation or required return. Use those grounds to justify the next step. In a search, distinguish finding one qualifying design from ruling out alternatives (§4). Where necessary, follow the references to distinguish claim content, an obtaining A.22 structure, its representation, and a publication-side object for that use. Additional identity, branch, Work, bearer, publication, evaluation, or next-claim detail appears only when the receiving use relies on it.

**What C.35 buys in practice.** The practitioner can keep a useful generated or discovered result without treating it as authority for architecture claims. Architecture use attaches to the result; changing a rendering or file does not silently change the admitted claim, and admitting a carrier does not silently admit claim content.

**Ordinary working move.** Explain the organization concerned, its actual or proposed status, what remains unestablished, and the use the result supports. Stop when the next move and any material limit or return are clear. Before claiming an existing A.22 structure, identify its constituents, their actual relationships, the constraints that apply and the use under consideration. Say when evidence leaves the present arrangement uncertain. Describe a proposal as what someone could or intends to build. Add claim identity, representation, branch, Method, Work, bearer, publication or evaluation detail when the intended use depends on it; use C.29 for an unresolved mathematical-representation choice, transfer, or reliance question.

**Not this pattern when.** If the current question is how to search, choose, measure, decide, authorize, publish, govern a reusable generator, govern a cultural-evolution case, or run the work itself, use the pattern that defines or decides that question first, including `C.36` for the cultural-evolution relation bundle. Use C.35 only when a generated or discovered result must be admitted or rejected before another architecture claim relies on it.

### C.35:2 - Problem

Modern architecture work receives claim-bearing outputs, representations, publication items, and other results from DSM clusters, MDM slices, MBSE queries, generated views, graph grammars, model transformations, LLM architecture proposals, AI-assisted ADD, code-agent relation graphs, NAS graphs, DSE traces, Pareto fronts, QD archives, benchmark traces, simulations, and source-corpus mining.

These results can expose candidate decompositions, relation gaps, hidden invariants, feasible search regions, trade-off points, source labels, or overlooked organization. They are not automatically obtaining A.22 structures, realized holon structures, eval results, evidence sufficiency, or decision authority.

C.35 handles the gap between result identity and architecture use. It first asks what the result is; which claim, represented object, or proposed organization it carries; whether representation or publication distinctions matter; and which architecture use is proposed. It then asks only the questions belonging to the result's branch:

- For a transformation, identify the source and result. Compare what a recipient could infer or do using each. Trace the steps between them to establish what carried over and locate any loss (§4).
- A discovery names its observation or extraction basis, what is observed, inferred, or unknown, the covered and unexplored region, uncertainty, and validation.
- A generative proposal names its constraints, proposed organization or claim content, known omissions, and validation needs; identify the source of a constraint when its authority or edition matters to the recipient. A claim to preserve structure also needs an identified baseline.

Method, performed Work, attribution, bearer feasibility, and publication detail enter only when the receiving use relies on them.

### C.35:3 - Forces

| Force | Tension |
| --- | --- |
| Discovery value vs authority overread | Generated and discovered outputs widen the candidate space; any selection, decision, proof, or realization claim still needs its own rule and support. |
| Result, proposal, obtaining structure, and representation | Claim-bearing result, modal architecture proposal, obtaining A.22 structure, represented object, representation, publication form or occurrence, and presentation carrier have different identities; include only the distinctions on which the architecture use relies. |
| Search quality vs architecture adequacy | A Pareto point, benchmark score, archive member, or cluster objective can guide synthesis only through the evidence required by its branch and the rule for the next synthesis claim. |
| Model transformation vs preservation | Graph grammars and model transformations can return useful results, but the transformation claim needs its rules, source and result objects, trace and preservation/loss account. An express baseline comparison also needs the preservation relation it claims. |
| Bearer feasibility | A feasibility claim needs a viable bearer and applicable constraints. The bearer may be proposed; a claim that it actually exists requires its independent admission. |
| Reusable generator boundary | One-case generated output stays with C.35 and its declared next use; reusable-generator or mechanism-suite claims require the patterns that define or constrain those claims. |

### C.35:4 - Solution

**What qualifies?** Before interpreting a search result, compare the question put to the tool with the job. Trace the proposed use to the effects the recipient relies on. For each effect, check whether and how the search represents it. For quantities, check the variables, scales and units used. Find out whether the search excludes designs that fail to produce it, favours designs that do better, does both or ignores that effect. Check the constraints and the objective together against the work. If two activities can call on the same machine, separate bounds on their durations can leave a collision undetected. Compare what each candidate would require during the overlap with what the machine can deliver. One design meeting every applicable constraint can settle feasibility within the model. An unfinished search may still supply a feasible design or a record of alternatives examined. A claim that none qualifies needs grounds covering every admissible alternative, such as an exhaustive search or a proof of incompatible constraints. When searching a simplified model, map the allowed starts, changes and finishes into it. If every qualifying sequence would still qualify in the model, proving that the model has none excludes them in the original task. The converse can fail even if each change is possible in isolation. To carry out a proposed sequence, [recover the corresponding changes in the original task](96-c-34---assess-structural-correspondence-for-architecture-use.md#c344---solution).

**Which designs qualify by comparison?** To test a feasible design for dominance by another, start with the feasible alternatives. Under the Pareto rule, a rival dominates this design exactly when it does at least as well on every criterion and better on at least one. Set a rival aside for this test if it is worse or incomparable on any criterion, or if all criteria tie. Distinguish incomparability under the rule from missing evidence. For unresolved comparisons, check what values are possible together. Establish that at least one completion fits the evidence. If none fits, revisit the evidence and assumptions before judging dominance. One established instance of dominance refutes the claim that the design is nondominated. The evidence may already rule out the claim without identifying a particular rival. Try to complete the missing facts consistently so that every feasible rival falls short of dominance. If the evidence admits completions but none of that kind, some rival dominates in each, possibly a different one each time. To establish nondominance, rule out every completion in which a feasible rival dominates. If both kinds of completion remain possible, the claim is open. For a large set, seek a solution to the original constraints with these comparison conditions added. For the entire nondominated set also show that every feasible design left out is dominated by some feasible alternative. State the set searched and the set covered by the argument. Two designs with identical values can both qualify. Say if you keep one representative per value vector. To keep developing them, [which changes can the retained design support](122-c-40---develop-branching-search-from-reusable-material.md#c404121---which-parents-can-replace-one-another)?

To call a design best, establish that under the applicable preferences it ranks at least as high as every admissible alternative. A verified bound may suffice. When minimising a single quantity, compare the value achieved by a feasible design with a proved lower bound on all feasible values. If the permitted scale admits no value at or above the bound and strictly below the one achieved, that design is optimal. If costs must be integers, round the lower bound up to the least integer at or above it. Equality with the achieved cost then certifies optimality. Where the scale leaves room for improvement, the bound alone settles neither the existence of a better design nor its absence. Check the units, any rounding, the question the solver ran and the limit on how far it may stop short (§11). With incomparable alternatives there may be no greatest design. Selecting one may require a further preference or a choice by the authorized recipient. A unique optimum excludes ties for best. A unique feasible design excludes every other feasible design regardless of preference.

**Who contributed what?** If any verified solution meets the brief, you can accept a design on those grounds regardless of who proposed it. To credit a participant with designing the organization, compare what their instructions, examples, tools and available sources supplied with the choices the design required. For each consequential choice, look in proposals, work records or observations for the step that settled it. Establish who made it and what help they had then. A participant given the organization can still have designed the check. Distinguish what a run returned, what the recipient adopted and what was installed. Look for the decision and installation evidence when those facts matter.

Use the smallest sufficient path:

1. Try the next use with the short account in §1. Check the facts that the reader must rely on. Stop if these already warrant the requested answer or action and any required checks are complete.
2. When organization status affects use, distinguish an obtaining structure, a refuted or unestablished claim about existing organization, and a proposal. Apply A.22's four discriminators to a positive structure claim. Add C.30 claim identity when the receiving use needs independent reidentification. Distinguish the representation when correspondence or representation operations matter; use C.29 for a remaining mathematical-representation choice, transfer, or reliance question.
3. When the receiving use relies on how the result arose, select the branch for that claim. A complex result may need separate accounts for claims arising through different operations; do not infer one branch's basis from another.

   - **Transformation.** Identify the source and result and trace the operation. Take a relationship, constraint or choice the recipient depends on. Check how the source establishes it and find what would do that work in the result (C.34 §4). Distinguish what was left out from what you have yet to verify.
   - **Discovery.** Follow a reported connection back to the observation or extraction rule and the material examined. Separate what was seen from what was inferred. Check how the finding was validated and what remains uncertain. To assess an apparent absence, check whether part of the relevant system lay outside the examination and how the procedure could miss a connection inside the region examined (C.33 §4). State what was covered and what is still unexplored.
   - **Proposal.** Trace the proposed arrangement from what its users need to what its parts would have to supply. Compare their joint demands with the available means. State the constraints, known omissions and checks still needed. Identify the source of each input the commissioning decision depends on. If the proposal promises that a feature will still work, start from the existing arrangement. For example, trace how a user can obtain a service or connect two components. Repeat with the proposed arrangement under every condition the promise covers (C.34 §4). Check any requirements on the parts themselves, such as the location of mounting holes.
4. When reliance depends on how the result arose, establish the operation and the history facts material to that use. Add the Method, independently admitted dated `U.Work`, and production, discovery-use or Work-to-change relation only when those claims are being made; retain the premises and evidence each requires. A rule can allow several results. To identify what a run returned, recover its output or establish the inputs and all conditions that determined it, including tie resolution and any random draws that mattered. If different outputs remain possible, a successful rerun can establish admissibility while leaving the original result open.
5. Add bearer feasibility, realized structure, publication, archive or front policy, evaluation, measurement, decision, reusable-generator, or next-claim references only when the intended use relies on that claim. Use the pattern for that claim rather than copying its dossier into C.35.
6. Stop when the intended user can derive from the available grounds which next move the result supports, with any unresolved condition, material limit or required return (§1, Adoption test). Materialize the optional full note only when those facts or their relied-on branch details need an independently reidentifiable result.

Use these patterns when their questions arise:

| Pattern | Question or use |
| --- | --- |
| `C.32` | Candidate-palette use. |
| `C.32.ACE` | Eval programs and results. |
| `C.16` | Measurement. |
| `C.29` | An unresolved mathematical-representation choice, transfer, or reliance question. |
| `C.30.AD` or `C.30.ASV` | Descriptions and views. |
| `G.5`, `C.18`, and `C.19` | Selected-set, archive, front, and pool claims. |
| [C.40 §4.2.10](122-c-40---develop-branching-search-from-reusable-material.md#c404210---where-did-an-option-disappear-and-how-could-we-get-it-back) and [§4.2.1](122-c-40---develop-branching-search-from-reusable-material.md#c40421---which-part-of-the-search-must-we-be-able-to-change) | Did generation or selection exclude a proposal? What can the next designer change? |
| `E.24.PUB` | Publication occurrence, form, and carrier. |
| `E.17` | A publication that is an episteme projection. |
| `C.32.PAD` and `C.32.ADR` | Project architecture decisions and their ADR-like publication, respectively. |
| `E.20`, `G.1`, `G.10`, or `G.11` | Only when the current question concerns a reusable generator or mechanism suite. |

**When the result describes a process or shows one sequence.** Compare what it shows with the choices and ordering rules of the proposed or existing process. To look for a different route, start where an alternative is allowed and test whether it can still lead to an acceptable finish (C.34 §4). To rule out every alternative, cover all possible departures from the route shown. A demonstration of one successful run can still be useful on its own. C.35 assesses the result for the declared architecture use. Cite an A.22.CGUS structure only when its positive A.22 and A.22.CGUS basis already obtains; retain an unestablished claim about an existing organization as unresolved, and a proposal as modal claim content.

The structure itself, when it exists, remains with `A.22.CGUS`, `E.18.3`, `C.32.P2S`, `E.23`, or another pattern defining the structure. If the encountered item is only a route card, narrative sequence, demonstrative slice, generated publication form, or presentation carrier, recover its claim-bearing result and represented object before making any positive structure claim.

When the encountered item is a narrative sequence, `A.6.3.NAR` governs only the selected-source carry-through, ordering and connective account, loss, reader use, and return.


### C.35:5 - Archetypal Grounding

C.35 is the pattern for admitting or rejecting a generated or discovered result before another architecture claim relies on it. The result may come from search, clustering, query, learning, transformation, simulation, or discovery. C.35 does not search, select, decide, or realize architecture. It asks what the result is, which organization it concerns, whether the claim about that organization is established, refuted or unestablished, or instead presents a proposal, what use it supports, and which conditions or limitations affect further reliance.

**What a generated proposal establishes.** An LLM returns proposal `MedicalDeviceProposal-7` and diagram `MedicalDeviceDiagram-7`. An architect considering it for the candidate set records the following.

```text
Result: MedicalDeviceProposal-7.
Organization: proposed arrangement of device components. The proposal leaves open which parts of that arrangement are already installed.
Next use: C.32 may examine the proposed arrangement as an alternative now. Its feasibility remains open.
Limit and return: before relying on feasibility, establish the applicable constraints and that components capable of meeting them can be provided under the intended conditions. To establish what is installed, use the device's applicable as-built evidence.
```

This is enough for the immediate candidate-use boundary. Add the generative-proposal branch only if the receiver relies on its constraints, omissions, or validation needs.

Treat `MedicalDeviceDiagram-7` as a separate representation when graphical correspondence matters, using C.30.AD or C.30.ASV for its architecture description or view and C.29 when a mathematical-representation choice, transfer, or reliance question remains. Even for a first design, a reader may need to know what guided the designer. Trace a choice to the brief, instructions or comparison used at the time. Distinguish the intended use, any prescribed arrangement and the designer’s proposal. The output alone can fit several such accounts. A claim to preserve the organization of an earlier design requires a baseline.

**DSM and MDM clustering.** A team groups the rows of a dependency matrix using co-change observations and interface data. Check whether the reported groups satisfy the grouping rule on that matrix. If the rule allows several groupings, the saved output identifies the one returned by this run. Reproduction also suffices when the procedure and its inputs determine the same choice, including any tie-breaking or random choices that mattered. To infer that the corresponding components perform one function, the team must relate the observed dependencies to that function and check what the matrix omits. A different decision is to reorganize the components into those groups. That proposal needs a reason the new allocation would serve the design. Use the discovery or proposal branch for the claim actually made.

Retain the matrix's mapping to the represented dependencies and the validity conditions of its operations; use C.29 when choosing, transferring, or relying on that representation remains unresolved. A comparison with an earlier modularization may add a declared baseline and preservation account, but clustering alone does not require one.


**NAS result.** A multi-objective neural architecture search returns a proposed neural organization and its graph. No evaluated alternative matched or improved on the proposal on every criterion and improved on it on at least one. Report that comparison over the evaluated set. To report the same conclusion over the full search space, establish coverage or a bound that excludes a dominating alternative. Keep the search constraints, hardware conditions and validation needed for deployment with the proposal.

The graph represents the proposal; C.29 applies when a separate mathematical-representation choice, transfer, or reliance question remains. The graph does not prove that the proposed relation occurrences obtain. C.35 does not invent a preserved-dataflow claim unless the run explicitly transforms or compares against a declared baseline.

`C.32` may consume the proposal as candidate input; `C.32.ACE` handles evaluation results.

**Graph grammar or model transformation.** A designer applies a graph grammar to a product-line model. The new graph shows parts with matching connectors. The source also specifies the clearance a tool needs to reach each connector during assembly. Follow the replacements from source to result. The rule matched the connector types and omitted the clearances. Two layouts can fit this graph even though only one leaves room for the tool. Recover the dimensions and check access in the intended assembly order before relying on buildability. This is the transformation branch. Identify both models, the Method, rules and trace and, when the particular run matters, the dated Work. State the claim the resulting graph supports.

If the resulting organization is only proposed, it remains modal content in an architecture claim and the graph remains a representation of that proposal, with C.29 used for an unresolved mathematical-representation choice, transfer, or reliance question. Source or result A.22 structures are cited only when their four discriminators independently resolve.

If the use additionally asserts an actual formal or world-side change, it cites the A.3.4 occurrence and the separately governed Work-to-change or A.15.PROD claim; otherwise `model transformation` remains the Method or operation-family label and no `U.Transformation` is inferred. C.34 may check preservation; C.32 may admit the proposal without actualizing it.

### C.35:6 - Bias-Annotation

| Bias | How C.35 counters it |
| --- | --- |
| Output authority bias | Identify the result, organization, claim status (established, refuted, unestablished, or proposal), and supported next use, with any material condition, limitation or return. Add representation, publication, branch, or other detail only when the use depends on it. |
| Pareto-point admission bias | Treat a Pareto point, benchmark score, archive member, or search trace as a candidate input cue until its branch-specific basis and the candidate-use rule are named. |
| Reusable-generator collapse | Keep one-case output admission in C.35; handle reusable-generator, mechanism-suite, model-family, or production-pipeline claims with `E.20`, `G.1`, `G.10`, `G.11`, or another pattern that defines or constrains those claims. |
| Bearer-free synthesis bias | Require bearer or realization boundary before treating a discovered function, relation, or candidate form as architecturally feasible. |
| Eval substitution bias | Handle eval programs and eval results under `C.32.ACE`; handle measurement under `C.16`; do not let good eval numbers act as candidate admission or decision authority. |
| Currentness freeze | Reopen when result identity or claim content, represented object or correspondence, source publication edition or source-use record, search space, query rule, validation trace, bearer constraints, realized structure, or eval return changes. A carrier-only change reopens C.35 only when availability or form changes the intended use. |

### C.35:7 - Conformance checklist

| Check | Pass condition |
| --- | --- |
| `CC-C35-1` | A sentence or four-line statement names the result, the organization concerned and whether the claim about it is established, refuted or unestablished, or presents a proposal, the supported next use and any unresolved condition, material limitation or required return. This is a conforming first result. |
| `CC-C35-2` | An optional materialized note has the result as its EntityOfConcern and repeats the readable minimum. It adds identity, representation, publication, project-use, branch, Method, Work, attribution, bearer, evaluation, or next-claim fields only when the receiving use relies on them. Any present publication-form, publication-occurrence, or presentation-carrier reference identifies the corresponding form, occurrence or carrier; absent publication apparatus creates no field-filling duty. |
| `CC-C35-3` | When branch evidence is relied on, the branch is selected for each claim; distinct operations in a complex result retain their separate bases. Transformation supplies source and result objects, trace, preservation, and loss; discovery supplies observation or extraction basis, what is observed, what is inferred, what remains unknown, coverage, uncertainty, and validation; generative proposal supplies constraints, proposed organization content, omissions, and validation needs, including the origin of any constraint on which the decision depends. For preservation identify the baseline and the correspondence. |
| `CC-C35-4` | A positive structure reference passes all four A.22 discriminators. An unestablished claim about existing organization remains unresolved; a refuted claim stays refuted; a proposal stays modal. C.32 may use a qualified provisional result without treating an unestablished or proposed organization as obtaining architecture. |
| `CC-C35-5` | Bearer or realization detail appears only when the intended use relies on feasibility or realization; any such question uses the rule that defines or tests it. |
| `CC-C35-6` | Use the pattern for each archive, front, pool, publication, eval, measurement, mathematical-lens, decision, evidence, assurance, gate, release, Method, or Work claim; an absent claim creates no C.35 field-filling duty. |
| `CC-C35-7` | The first result states what it warrants for the receiving decision. Feasibility has a qualified witness or other sufficient grounds. Claims of impossibility, optimality or uniqueness identify the alternatives covered or excluded and the grounds for that conclusion. |

### C.35:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it fails | Repair move |
| --- | --- | --- |
| LLM output as architecture | Plausible prose and a diagram may denote a modal architecture claim and its representation; neither supplies obtaining relation occurrences, an A.22 structure, bearer feasibility, decision, or realization. | Recover the proposal, adding claim identity when its use needs independent reidentification; distinguish the diagram and its correspondence when used. Use C.29 for an unresolved mathematical-representation choice, transfer, or reliance question. State the admission condition and return; C.32 can consume the modal proposal without actualizing it. Use `C.32.PAD` and `C.32.ADR` for decision and ADR claims. |
| Pareto point as admission | A Pareto result records trade-off position under chosen criteria; its graph, table, or file is a neighboring representation or publication item, not architecture adequacy. | Identify what the recipient needs to establish. If it depends on nondominance, check which feasible rivals the comparison rules out and which it leaves open (§4). Add search space, criteria, constraints, bearer boundary, and eval return only when the candidate use relies on them; then handle that use under `C.32`. |
| One output as reusable-generator governance | A single generated output does not by itself establish claims about the reusable generator's method, mechanism suite, dataset, prompt policy, or refresh process. | Keep the one-case output in C.35 and open `E.20`, `G.1`, `G.10`, `G.11`, or another pattern that defines or constrains the reusable-generator claim. |
| Cluster as module architecture | A cluster claim can expose co-change or dependency pressure while leaving functional-bearer semantics, interface substitutability, and obtaining relation occurrences unknown; its matrix or file does not settle that gap. | Recover the cluster result, extraction basis, observed and inferred content, unknowns, coverage, uncertainty, validation, and the representation correspondence required by its use. Keep unestablished claims about the existing organization unresolved and any proposed reorganization modal; handle modularity and reuse under `C.31` and candidate use under `C.32`. |
| Transformation output as feasibility proof | A graph grammar or model-transformation Method can return a useful claim and representation while proving neither an actual `U.Transformation` nor an obtaining A.22 result structure. | Recover the result, source and result objects, transformation trace, preservation and loss, and the bearer boundary needed by the use. Include the Method, Work and attribution when those claims are current. Retain a relied-on representation correspondence and use C.29 for a remaining choice, transfer, or reliance question. Keep a proposed result organization in its architecture claim; cite A.22 only after its four discriminators resolve, and cite A.3.4 plus the Work-to-change or A.15.PROD claim for any actual change. |
| Bypassing eval and measurement governance | A search score, benchmark, ablation, or validation trace can look like proof of architecture quality. | Use `C.16` for measurement readings, `C.25` for Q-bundle use, `C.32.ACE` for eval programs and eval results, and `C.32.PAD` for project architecture decisions. |

### C.35:9 - Consequences

Positive consequences:

- Generated or discovered results can enter architecture work without becoming authority. Ordinary use can stop with a sufficient account; additional detail appears only for a receiving dependency.
- C.35 keeps the result-use return visible. If the result cannot support the next architecture claim, repair returns to that result, the organization it concerns and any unresolved or refuted claim about it, the missing condition, and the required rule or test; the return never turns the proposal into an A.22 member.
- C.32 continues to define candidate-palette admission. C.35 supplies the result-use boundary that C.32 may need.
- Search, query, transformation, and AI-assisted results become auditable without conflating claim-bearing content, represented objects, representations, publication items, and carriers.
- Reusable generator governance stays outside C.35 until opened, which prevents one-case result review from becoming a hidden method or mechanism-suite pattern.

Costs and trade-offs:

- Assessing a result takes attention. Reuse a sufficient account; obtain further detail when it can change the warranted next use.
- Some outputs will be useful but not yet admissible. Supply the missing branch-specific basis, bearer boundary, validation, or next claim plus its required rule; keep useful outputs and leave irrelevant preservation rows empty.
- The pattern is narrow. It does not choose among alternatives, manage archives, define eval programs, or authorize work.

### C.35:10 - Rationale

Architecture synthesis receives results from search, model transformation, LLM proposal, code-agent mapping, DSM modularization, NAS, simulation, benchmark and source discovery. A short account can identify the result, the organization it concerns and the supported next use, with any condition or limitation that affects reliance. The larger record is justified by a receiving use that depends on its additional distinctions.

The result can carry a proposal, describe an obtaining structure or serve as a representation. Its selected use determines which distinctions and supporting results matter: representation correspondence, feasibility, evaluation, publication or decision authority, for example. Obtain each required result under its own subject rule; retain a mathematical representation's mapping and validity conditions, using C.29 when a separate choice, transfer, or reliance question remains.

The source families explain why the branches differ. MBSE query practice, DSM and MDM work, and code-agent mapping expose discovery questions about extraction basis, observation, inference, unexplored regions, uncertainty, and validation. Graph grammars and model transformations expose the distinct need for source and result objects, trace, preservation, and loss. Multi-objective NAS and LLM-assisted design expose proposal questions about constraints, proposed organization, omissions, and validation without inventing a source structure. The GonzoML intake supplies neural operation vocabulary; resolve a source label when its meaning is unclear and changes the branch-specific claim or use.

### C.35:11 - SoTA-Echoing

| Source or practice line | Use of the contribution | Contribution to the assessment | Boundary of use |
| --- | --- | --- | --- |
| MBSE query and view generation | Identify the source, selection rule and coverage of the query. | A complete, validated query can settle a claim about the model. | Claims about the installed architecture depend on evidence connecting that model to the installation. Reopen when the model edition, represented object, query or coverage changes. |
| [Google OR-Tools, CP-SAT solver statuses](https://developers.google.com/optimization/cp/cp_solver) | Distinguish a feasible solution, proved infeasibility, a search left open and an invalid model. Check the [status definition and bound](https://github.com/google/or-tools/blob/stable/ortools/sat/cp_model.proto#L634-L685). Even `OPTIMAL` can signal success on a feasibility problem or within an allowed gap. | Helps decide whether a search has already fulfilled the commission or whether coverage or a bound is still needed. | Solver conclusions apply to the encoded constraints, objective and stopping conditions. |
| Graph grammars and model transformations | Adapt rule-governed transformation as the transformation branch. | Identifies source and result objects, transformation trace, preserved structure, lost structure, and C.34 preservation exit. | Assess a proof returned with the transformation on its own grounds. Which constraints does it cover? Reopen when transformation rules, source object, result object, trace, or constraints change. |
| DSM, MDM, and modularization practice including Jiang and Luo, arXiv:2604.28018 | Adapt modularization and LLM-assisted DSM work as discovery. | Identifies extraction basis, observed dependencies, inferred clusters, unknown functional-bearer semantics, coverage, uncertainty, validation, and C.31 plus C.32 exits. | Cluster, partition, or MDM slice is not candidate architecture adequacy. Reopen when relation matrix, covered region, modularity objective, functional prior, validation, or solution pool changes. |
| Multi-objective NAS and Sukthanker et al., arXiv:2402.18213 | Adapt multi-objective search as a generative-proposal source. | Identifies constraints, proposed neural organization, known omissions, validation needs, search criteria, bearer boundary, eval return, and C.32 admission condition. | A Pareto point or neural graph is not holonic architecture adequacy. Preservation is claimed only against a declared baseline. Reopen when search space, constraints, criteria, hardware target, proposal content, or eval trace changes. |
| DSE, QD, OEE, NQD, and evolutionary architecture practice inherited through C.32 | Adapt retained alternatives and stepping-stone pressure as candidate-input practice. | Connects candidate input and its use conditions to the archive, front and pool policy for that use and C.32 candidate-palette rules. | These practices do not make C.35 a second candidate-set admission rule. `C.18`, `C.19`, and `G.5` define archive, front, and pool policy; `C.32` defines candidate-palette admission. |
| AI-assisted architecture design and AI-assisted ADD | Adapt generated decompositions, relation graphs, and decision proposals through the generative-proposal branch. | Identifies constraints, proposed organization or claim content, known omissions, source-label recovery, validation needs, and candidate-admission boundary. | An LLM proposal, ADD suggestion, benchmark trace, or agent consensus is not decision authority, evidence sufficiency, realization, or architecture adequacy by itself. |
| Sapunov, `Theory of Code Space`, and code-agent architecture-map practice | Adapt partial-observability mapping through the discovery branch. | Identifies observation or extraction basis, separate observed, inferred, and unknown content, confidence, covered and unexplored regions, active-passive comparison, and validation. | A code-agent map, JSON probe, benchmark score, dependency F1, invariant F1, or active-passive gap is not architecture adequacy, internal-state proof, safe-change authority, evidence sufficiency, gate passage, or release authority. |
| GonzoML neural-network architecture intake | Adapt neural architecture operation language as source-label recovery for discovery or generative proposals. | Identifies recovery for dataflow change, routing, gating, memory placement, cache placement, block substitution, pruning, distillation, NAS, ablation, and compute, memory, and latency trade-offs without choosing a branch by label. | Use clear source-local meanings directly. Obtain the branch-specific basis, bearer or characteristic needed by the architecture claim; ablation or benchmark gains alone do not establish it. |

### C.35:12 - Relations

- **Builds on:** `C.30`, `C.30.AD`, `C.30.ASV`, `A.22`, `C.32.P2S`, and `C.32`.
- **Uses:** `C.34` when the transformation branch or an explicit baseline comparison must preserve selected source structure; `C.33` when capture and loss in the output are the current issue; `C.29` when choosing, transferring, or relying on a mathematical representation remains unresolved.

**Coordinates with:**

| Pattern | Coordination |
| --- | --- |
| `A.3.4` | Each actual bounded change. |
| `A.13`, `A.15.1`, `A.2.1`, and `F.6` | `A.13` supplies actual performer assignment bases, then independent `A.15.1` governs performed generation or discovery Work; `A.2.1` concerns the assignments, and `F.6` applies only when precise assignment-bound attribution is current. |
| `A.15.PROD` and `A.6.RCD` | Production or Work-to-change claims. |
| `C.36` | A cultural-evolution case supplies the generated or discovered result; C.36 retains governance of that case. |

C.35 also coordinates with `C.30.STRAT`, `C.30.TFS-REL`, `A.6.M`, `C.31`, `C.31.ASAP`, `C.32.ACS`, `C.32.ACE`, `C.16`, `C.25`, `G.5`, `C.18`, `C.19`, `E.18`, `C.32.PAD`, and `C.32.ADR`.

- **Boundary:** C.35 governs admission of a generated or discovered result for architecture use before or around C.32 candidate admission. It does not build the candidate palette, select from alternatives, govern reusable generators, define eval programs, measure values, decide projects, supply evidence or assurance, authorize work, publish the result, or prove realization.

### C.35:End
