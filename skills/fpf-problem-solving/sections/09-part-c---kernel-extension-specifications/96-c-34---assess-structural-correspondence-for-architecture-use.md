## C.34 - Assess Structural Correspondence for Architecture Use (Equivalence and Morphisms)

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.34:1 - Problem frame

Use this pattern when you need to establish for architecture work which conclusions about one structure hold for another. Two diagrams can show the same links even though only one shows who can authorize a change. For each conclusion or action you would base on the first diagram, work out which facts it requires and what the second diagram establishes about them. For a change, who could still make it and on what authority?

Use this comparison when relating views, descriptions, source models, generated graphs, candidate architectures, realized structures, abstraction levels, coarsened models, or transformed models.

Typical entry phrases:

```text
"These two diagrams look equivalent; what relation is preserved?"
"The model query and the architecture view should correspond; what was lost in projection?"
"The generated graph matches the module graph; is the semantic relation the same?"
"This candidate preserves dataflow but changes control authority."
"The neural architecture replacement keeps shape but changes routing and memory placement."
"The narrative order preserves the architecture trade-off; what selected source structure is still same enough for this use?"
```

The first useful result explains which conclusion you can draw about the second arrangement from what you know about the first, and why. In `preservedRelationsOrConstraints`, name the participants on each side. Say what connects them or which combinations of their actions or arrangements are ruled out. In `directionality`, say which way you can use the match. For example, every permitted delivery may appear as a route on a map, even if some routes require permits you cannot get. An ordinary account can suffice; reuse an adequate existing account. `StructuralPreservationAdequacyNote@Context` is an optional working form:

```text
StructuralPreservationAdequacyNote@Context:
  selectedSourceStructureRefs:
  selectedTargetStructureRefs:
  architectureClaimRef?:
  mappingMode:
    exactEquivalence | isomorphism | homomorphism | correspondence |
    projection | abstraction | coarsening | simulationRelation |
    nearSameness | declaredOther
  preservedRelationsOrConstraints:
  preservedInvariantsOrCompositions?:
  lostStructure?:
  relationTypeSemantics?:
  relationObservationClass?:
  directionality:
  scopeOrScaleWindow?:
  lensUseOutputRef?:
  correspondenceRecordRef?:
  constraintGovernedUnfoldingStructureRefs?:
  admissibleUse:
  nonAdmissibleUse?:
  preservationLossReturnCondition?:
  nextClaimOrRuleRef?:
  receivingClaimKind?:
```

Tell the next architect what you matched and why. State where the comparison applies, what you could establish in each direction, which decisions or conclusions that supports and what an omission or uncertainty still leaves open.

Two accounts can agree on where a message goes but differ on who may send it. The first agreement can settle a question about destinations even while permission remains in doubt.

To start without a proposed match, try the work that led you to consult the two accounts. Trace one step to what it needs. Find what plays that part on each side and check how it got there (§4). If a match is already proposed, start with the conclusion you hope to draw from it.

For a current claim limited to mathematical-lens use, generic bridge translation, measurement, structural view adequacy, architecture-description correspondence, candidate synthesis, decision, evidence, assurance, gate, release, or work authorization, use the pattern that defines or tests it. Use C.34 only for the architecture-specific preservation claim.

### C.34:2 - Problem

Architects use one account to reason about another or about a proposed change. A generated graph may have to show every module the team would need to change together. A candidate design may move equipment but still have to provide each contracted interface. A review of a neural network may depend on whether a proposed replacement can route the same signals with the memory available. Each question calls for a different comparison.

Visual similarity, label sameness, graph isomorphism, or formal vocabulary does not by itself establish architecture adequacy. An edge-isomorphic graph can lose relation semantics. A projection can preserve module names while dropping control authority. A category-theoretic morphism can be useful as a C.29 lens without proving architecture equivalence. A DSM cluster can preserve co-change pressure while losing functional bearer semantics.

C.34 makes the preservation claim explicit before the result is used.

### C.34:3 - Forces

| Force | Tension |
| --- | --- |
| Equivalence vs use | Exact equivalence is rare and often unnecessary; the declared use decides how much preservation is enough. |
| Formal rigor vs practitioner action | Formal mapping modes help only when preserved and lost structure are named in architecture terms. |
| Shape vs semantics | Two graphs, views, or diagrams can have the same shape while their relation types differ. |
| Compression and loss | Identify which relation the receiving work has to recover through a projection, model or narrative. Test the links used in its derivation. A supported end-to-end correspondence can resolve an end-to-end question. Establish the individual links when the answer relies on them or the commission asks about them. |
| Cross-context reach | A change of team, tool or composition scale can preserve the relevant meanings or change them. Establish the structural correspondence needed in the claimed direction. A transfer between different local senses also needs its semantic Bridge. |

### C.34:4 - Solution

**Find or check a match.** Begin with the conclusion or action at issue. Work back to the participants, relationships and rules on which it depends. For each, look for its counterpart by tracing how the two accounts were produced, or by following the same work in the two arrangements. To match records of the same station, for example, look for the designation in force at the time and check it against the installation. To find what could serve in its place after a redesign, trace the supplies, actions and results the neighbours rely on. Several new parts may have to supply them together.

**Test the inference.** Take the argument you used in the first arrangement and try it in the second. Check each premise there, including the meaning and direction of each link. Every connection in the source can have a counterpart in the target even when the target has extra connections. To rule one out in the target on the strength of its absence in the source, show that any such target connection would have a source counterpart. If several matches fit, work out what follows under each. Look for an assignment, observation or design rule that would distinguish them where they give different answers. Keep any conclusion supported across them all. A particular match may itself be what you were asked to establish.

**What must get through?** A path from each earlier input to the user can still leave the user unable to recover the required result. Pick a point at which the new design discards, combines or stores information. What can the user still draw on, including later access to the original? Try changing the earlier inputs while keeping everything available to the user the same. If one and the same later request would require different exact answers, the design fails that use. To find how much to keep, look for a family of possible histories in which each pair can be separated by some such request. The request may differ from pair to pair. A store that alone must carry those distinctions until the request arrives needs at least as many distinguishable states as there are histories in that family ([CMP.11 §4](../../dpfs/foundational-thinking-dpf-suite/cmp/19-cmp-11---derive-a-computational-lower-bound-from-indistingui.md#cmp114---solution)). Capacity leaves the encoding, timely update and recovery to be shown. For a choice among acceptable actions, [check for a feasible choice across all the histories still indistinguishable](127-c-40-oc---characterize-a-subject-for-a-possible-change.md#c40oc4---solution).

**Can we make the changes in the order shown?** A view can group several configurations together. One change may leave a configuration from which the next change is impossible, even though another member of the group permits it. Start with the allowed initial configurations in the first group. At each step follow the proposed change from every remaining configuration. Keep all results in the next group shown. At the end keep only acceptable finishes. Carry forward anything that constrains later changes, including outstanding commitments and authority. You can keep exact conditions in place of lists. Each retained result comes from a configuration already reachable. Trace one predecessor at a time back from a qualifying finish to recover a possible sequence. One such sequence can settle possibility without exploring the rest.

If nothing survives, check coverage. Did you allow every possible start and every permitted way of making each change? Only then does the empty result exclude this sequence. At the first failure compare the configurations reached by all the preceding steps with those from which the next step can succeed. If the view grouped them together, [refine the grouping](../../dpfs/foundational-thinking-dpf-suite/cmp/21-cmp-13---construct-a-computational-abstraction-for-the-prope.md#cmp1345---refine-the-lost-distinction-and-continue-from-the-affected-computation) so the search can tell them apart. To change the design, work back from the required finish as well. Which attainable configuration could you [connect to one from which the rest works](106-c-39-inv---invent-a-method.md#c39inv441---what-would-a-new-operation-have-to-do)? Check other sequences separately. If the team must succeed despite uncertainty, [check what each participant can decide in time](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions).

For a grouping, ask how membership is determined. If both models use the same membership rule, apply it to the target. To use a grouping you worked out for the source, check what each test in the rule reads and establish that its result carries over. Include the effect of any extra members or links. One new link can join two formerly separate components. If membership is assigned independently, inspect the assignments or an applicable allocation rule and the facts it uses. For an assignment whose preservation is in doubt, keep the matched entities and links fixed. Could two different assignments fit them? The match alone cannot settle a question the assignments answer differently. If authority depends on the assignment, check who may act. Correspondence between two disciplinary models can matter even when both are at L2. A claim of model refinement has its own test in `B.5.MR:4.3`.

To review a correspondence, establish what the commission supplied and which choices it left open. A registry may fix the entities and the meaning of its fields while leaving the matching rule to a service or team. Inspect how the contributors justified that rule and where it can be used again. An earlier work record can show who chose it and what help was available. Running a supplied match can establish the comparison requested. To credit independent construction, establish the consequential choices the performer made under the stated conditions. Use `C.39.QR:4.3` when that attribution changes what work you can entrust to them.

Work in this order:

1. Use the work in question to find the connections to compare. State what each description, diagram, observation or tool result concerns. Name the source and target structures, including what the marks or labels denote on each side.
2. Name the intended architecture use: view correspondence, candidate comparison, structure recovery, generated-output admission, realization check, eval support, decision repair, or another receiving claim.
3. Choose a way to describe the match you established. For instance, compare two graphs with one kind of link and no parallel edges. To establish a graph homomorphism, give each source vertex one image and show that every source edge gives an edge between its images, respecting any required directions and labels. Two vertices can have the same image. For a graph isomorphism show that the assignment pairs vertices one to one, covers the target and also takes every target edge back to a source edge. These tests concern the chosen graphs. Check what their edges represent before applying the result (§5). A weaker sufficient correspondence can finish the work; an already established stronger result can be reused within its scope. Use `exactEquivalence` only when preservation of the entire selected structure is established within the declared scope.
4. For each relation or constraint the argument uses, name what it relates or limits and what the match establishes on the other side. For a rule of action include who may or must do what. Use FPF distinctions where the claim depends on them. Include relation-type semantics when edge or link meaning changes the use.
5. State directionality and scope or scale window, with any material lost or hidden structure. Distinguish an observed loss from preservation left unestablished by incomplete observation. Neither supports a claim requiring the missing preservation, but each selects a different next inquiry or repair.
6. Retain the mathematical definition, mapping and proof conditions needed by a formal preservation claim. Use `C.29` when choosing, transferring, or relying on that mathematical representation remains unresolved.
7. Cite `C.30.ASV`, `C.30.AD`, or their correspondence records when the relation is view or architecture-description correspondence.
8. Cite `A.6.3.NAR` when the target episteme or representation is a narrative rendering whose ordering rationale, preserved selected source structure, source-return condition, and any unresolved stronger assertion with the pattern that defines it must stay inspectable.
9. Use `F.9` for cross-context or cross-tradition substitution or claim transport that requires a Bridge. Use `F.15` when the receiving use needs its static or regression conformance tests.
10. Stop when the supported use and its grounds are clear, with any material limitation and the condition for resolving it. Apply an additional mapping, Bridge or conformance rule when that use requires it.

A route card, a published narrative, a framework or a demonstration may show just one way to proceed. For a question about permitted order, take two steps and derive from the governing rules when each can come first. Repeat with the presentation and the conventions and sources available to its reader. Does this allow a forbidden reversal or rule out a permitted one? Seeing only one order performed can leave the other unsettled. Where the rules leave a choice, establish which alternatives and subsequent moves are recoverable and when. Use the sequence test above to see whether a whole route is possible.

When both accounts require the same finite set of steps once each, taken one after another, and allow exactly the sequences consistent with their fixed precedence constraints, compare the orders in which each pair can occur on complete routes. With at least one such route in each account, this suffices. An order allowed by one account and forbidden by the other would reverse a required pair. Conditional permissions can defeat that shortcut. Suppose the only rule is that C needs at least one of A and B to have finished. Both orders of each pair occur, just as with no restrictions, but C cannot come first. To compare sets of finite routes, take any route to an acceptable finish in one account and follow the same steps in the other, retaining all reachable configurations as above. Does an acceptable finish remain? Show this works for every route you need to preserve. Reverse the comparison to find newly permitted routes. Where the reader has to act before learning which configuration applies, also check for a common way to proceed at that choice. For this comparison of a constraint-governed unfolding structure (CGUS), state the source and target, how you matched them, which orders and branches agree, what is missing, which way the conclusions travel and the use that supports.

`A.22.CGUS`, `E.18.3`, `C.32.P2S`, or another structure pattern continues to define or constrain the selected unfolding `U.Structure`; cite a `ClaimGraph` only if that structure claim must travel independently.

A demonstrative slice is a `U.Episteme` that presents one traversal of a qualified CGUS. Its correspondence to that structure may be checked here; `DemonstrativeUnfoldingSlice@Context` is a lineage cue, not a slice identity.

When that presentation is a narrative, `A.6.3.NAR` defines its source selection, ordering and connective account, preservation/loss, use, and return, not the selected structure.

The C.34 result identifies which inferences the match warrants, in which direction and for what architecture use. Distinguish a demonstrated loss from a match still in doubt.

### C.34:5 - Archetypal Grounding

C.34 is the pattern for a declared architecture preservation claim. It is used when a practitioner says that one description, view, model, generated output, or realized observation is same enough as another for a specific architecture use. The account identifies a sufficient warranted mapping, preserved structure, direction, scope and supported use, together with any material loss or uncertainty and the rule needed by further reliance.

**What a pair of diagrams preserves.** Two diagrams show all three stations A, B and C, with links A–B and B–C. In one, a link records data dependency. In the other, it records control authority. For the question “which stations are joined by some path when link direction and meaning are ignored?”, both give the same answer. Matching all the stations and links preserves connected components under that definition.

A planner now needs the crew responsible for each station. One crew could have A and B and another C, or one crew could have all three, with exactly the links shown. Connectivity leaves both crew assignments possible. The current allocation record can identify the responsible crew, as can a rule assigning stations by connected component together with the current assignment of each component to a crew. To dispatch a crew, use the duty rule for this shift. If it sends the responsible crew, the assignment settles whom to send. If it provides cover for an unavailable crew, also check who is on duty. If the decision concerns who may authorize a control action, inspect the control relation with its direction and meaning intact. Use `C.30.ASV` or `C.30.LCA` when that relation needs recovery.

Source model and generated graph case. A code-agent dependency graph matches module names in the model used as the source, but marks several edges inferred and several regions unexplored. C.34 records the observation class and directionality, the supported dependency correspondence, and the dynamic wiring whose preservation is still unestablished.

For a proposed change, could the unresolved wiring affect a dependency the change relies on? Resolve that uncertainty, justify the change for all arrangements still possible or limit the conclusion. Check any separate assurance requirements for release.

**Which service can we change independently?** A service split preserves interface signatures. The two services share storage. Under the actual migration procedure a schema change for one service requires stopping the other. That defeats a promise to migrate independently under that procedure even though the signatures still match. Review the procedure and coupling before relying on that promise. Check substitutability against the rest of the interface contract as well.

Use `A.6.M` for substitutability, `A.6.F` for a function or bearer question, `C.31` for changed coupling, `C.30` for the changed structure and `C.32.PAD` for the affected decision as each question requires.

Neural substitution case. A candidate replaces an attention block with a state space model (SSM) block. Start with the operation the receiving block must perform. Trace which earlier inputs can affect it, how it gets the relevant information and when it must have it. Compare the routes, the information passed across the interface and access to stored state under both designs. Matching tensor shapes alone settles none of these questions. Where timing or capacity matters, check latency and resource use under the workloads at issue. Distinguish running the model from training it. A higher benchmark score may accompany a change in any of them.

Selected source structure and narrative structure case. An architecture narrative uses the order “pressure, alternative, trade-off, decision, residual.” To recover the grounds for a decision, match the option, condition and reason in the narrative to the source. Suppose the source records that B was selected because it met the custody condition and also gives the evaluations of the alternatives. The brief narrative preserves B and its reason and omits those evaluations. The resulting account includes the following.

| Aspect | Value |
| --- | --- |
| Mapping mode | `correspondence` |
| Preserved structure | The selected alternative and its connection to the custody condition in the source. |
| Lost structure | The evaluations of the alternatives that were present in the source. Recover them from that source if comparison among alternatives is commissioned. |
| Directionality | The source supports the narrative’s account of the choice and stated reason. From this faithful account one can recover those two facts about the source, but the same account fits different evaluations of the alternatives. |
| Admissible use | Recall the selected option and its stated reason. The headings on their own establish only presentation order. |

The narrative order is not exact equivalence and does not license implementation, evidence, or assurance use without the rule that defines or tests that downstream claim.

### C.34:6 - Bias-Annotation

| Bias | How C.34 counters it |
| --- | --- |
| Shape-equivalence bias | Which properties are determined by the nodes and links alone? Check direction and meaning where they affect the answer. |
| Formal vocabulary mistaken for adequacy | Keep graph isomorphism, morphism, functor, entropy, or simulation wording as lens or mapping support until the architecture use, preserved structure, and loss are declared. |
| Symmetric-equivalence overclaim | Require directionality and scope. A projection, abstraction, simulation relation, or coarsening often licenses one direction only. |
| Semantic-loss hiding | Make lost control authority, allocation, bearer semantics, placement, timing, confidence, or source-tradition meaning explicit before the mapping is reused. |
| Bridge-bypass bias | When the transferred result depends on a correspondence between different local senses, establish it under `F.9`. Apply `F.15` where the receiving use requires a conformance test. |

### C.34:7 - Conformance checklist

| Check | Pass condition |
| --- | --- |
| `CC-C34-1` | Source and target structures are named before the mapping claim. |
| `CC-C34-2` | The account establishes how far the match supports the declared use or identifies which part fails or remains open. A positive claim needs a warranted mapping sufficient for that use. No stronger match is required. |
| `CC-C34-3` | The account identifies the facts that support the intended inference in the target and the direction in which they carry over. Where independently assigned relations could change the answer, its grounds or the decision, the account establishes them or identifies what remains open. |
| `CC-C34-4` | Relation-type semantics, observation class, directionality, and scope are present when they affect use. |
| `CC-C34-5` | Each current mathematical-lens, view, description, Bridge, conformance, candidate-synthesis, measurement, eval, decision, evidence, assurance, gate, release, or work-authorization claim uses the pattern that defines or tests it. |
| `CC-C34-6` | The supported use and its grounds are clear, with any material limitation, recovery condition and rule required by the next reliance. |

### C.34:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it fails | Repair move |
| --- | --- | --- |
| Edge-isomorphism overread | The same pattern of links can coexist with different responsibilities or directions of control. | Derive properties defined by the preserved links. For a claim about an assigned relation, match the assignments or establish the rule and facts that determine them. |
| Semantic-loss hiding | A projection or coarsening can look clean because it drops the structure that the next decision needs. | Look for source cases that the mapping makes indistinguishable (§4). Could the next step, the conclusion or the grounds needed to justify it differ? Before comparing, revising a decision or admitting a candidate, state what was lost or remains unverified and when to return to the source. |
| Exact-equivalence overclaim | Exact equivalence is stronger than most architecture uses need and is often false. | Use a warranted correspondence, projection, abstraction, coarsening, simulation relation or near-sameness when sufficient. Exact equivalence may be retained when independently justified. |
| Generated graph proof overclaim | A generated graph can match labels or topology while hiding dynamic wiring, confidence, or unexplored regions. | Take a dependency the change relies on. Could the same graph result if that connection were missing or behaved differently in use? Check what the observations actually cover (§4). Use C.34 only for the preservation claim; handle generated-carrier admission under `C.35`, and apply the rules that define evidence, assurance, gate, or release claims when those claims are current. |
| Narrative-order equivalence overclaim | A narrative can preserve a useful path through selected source structure while dropping alternatives, relation semantics, measurements, or directionality. | Trace the sequence the reader could infer. At each step carry forward only the configurations actually reachable from the preceding steps (§4). Can the reader still recognise the alternatives the rules allow? State which inferences hold in each direction and where they fail or remain open. Use `A.6.3.NAR` for the narrative rendering relation. |
| Formal result mistaken for architecture adequacy | A morphism, functor, entropy value, or graph match establishes a result under its mathematical conditions; its architecture use also depends on what the mapping preserves. | Say how you matched the parts and what that permits you to infer about their arrangement or operation. Identify the evidence and the limit of that inference. Look for cases the mathematics leaves indistinguishable (§4). If it fixes the answer, show why the correspondence warrants that inference. Use `C.29` for a remaining mathematical-representation choice, transfer, or reliance question. |
| Bridge-governance bypass | A cross-context or cross-tradition mapping can preserve local structure while losing local sense. | Use `F.9` for the Bridge. Apply `F.15` when the current or changed use needs its conformance tests; reuse an adequate existing result. |

### C.34:9 - Consequences

Positive consequences:

- Architects can use partial sameness without asserting identity. This keeps comparison, projection, generated-output admission, realization checks, and decision repair usable.
- Formal methods can support the mapping without becoming architecture ontology. Examples include graph matching, category-theoretic morphisms, entropy, and simulation relations.
- Cross-context and source-tradition risks are visible early because directionality, scope, bridge loss, and the conformance rules for the receiving use are named.
- Later decisions can be repaired locally: the preservation note says which relation failed, which structure was lost, and which claim or check must be reopened.

Costs and trade-offs:

- Assessing correspondence takes attention. Reuse an adequate account; investigate further when a plausible preservation difference could change the intended use.
- The pattern does not prove formal equivalence by itself. When proof, measurement, evidence, assurance, gate, release, or work authorization is current, apply the corresponding rule or test.
- Some comparisons will lower from equivalence to correspondence or near-sameness. That lowering is a success when it prevents a false downstream claim.

### C.34:10 - Rationale

Architecture preservation is use-relative. The same two structures can be equivalent for one use, merely corresponding for another, and unusable for a third. For this architecture-specific claim, start from source and target selected structures, then establish a warranted correspondence sufficient for the next architecture use.

This keeps C.34 separate from its neighbors. `C.29` defines mathematical-lens-use accounts. `C.30.AD` and `C.30.ASV` govern architecture-description and structural-view adequacy, with records for uses that need them. `F.9` defines cross-context Bridges. `F.15` supplies static and regression conformance tests over a finite slice of governed objects and versions for one receiving use. `C.32` describes candidate synthesis. C.34 contributes the preservation claim those uses may need, but it does not replace them.

The source families explain the safeguards. Structural-equivalence research shows that symmetry can compact search only under explicit conditions. Applied category theory explains the capabilities of preservation maps; they remain formal lenses until tied to the architecture use. MBSE view practice makes projection and omitted structure ordinary. Sapunov and ToCS, plus GonzoML, show why observed relation maps and neural substitution labels need typed relation, confidence, and source-label recovery before architecture use.

[Seipp and Helmert (2018), Algorithms 1–2](https://ai.dmi.unibas.ch/papers/seipp-helmert-jair2018.pdf) test a plan found in an abstraction against the underlying planning task and use a failed step to refine the abstraction. Here a change shown in a view can stand for several detailed changes. Section 4 keeps all their possible results until the required sequence rules them out.

### C.34:11 - SoTA-Echoing

| Source or practice line | Use of the contribution | Contribution to the assessment | Boundary of use |
| --- | --- | --- | --- |
| Yang et al., `Structural Equivalence in Subgraph Matching`, arXiv:2301.03161 | Adapt structural-equivalence and symmetry discipline. | Supports a warranted mapping mode and the distinction between shape and the relations needed for use. | Subgraph structural equivalence does not define holon architecture equivalence outside declared structures and use. Reopen when the source graph, target graph, or use changes. |
| Fong and Spivak, `Seven Sketches in Compositionality`, arXiv:1803.05316 | Adapt applied category-theory preservation language; use `C.29` for an unresolved mathematical-representation choice, transfer, or reliance question. | Keeps morphism, functor, sketch, and composition vocabulary tied to preserved structure, lost structure, mapping mode, and architecture use. | Older source is lineage and still useful as applied compositional practice, but it does not become the default FPF architecture ontology. |
| Multi-view architecture, MBSE and [W3C PROV-DM, responsibility](https://www.w3.org/TR/prov-dm/#term-delegation) | Distinguish views of structure and the meanings of particular relations, including delegation. | Helps a reviewer identify the relation whose preservation would justify the target inference. | A correspondence over untyped links leaves responsibility open unless a rule or an assignment determines it. Reopen when the relevant mapping, relation or declared use changes. |
| Sapunov, ToCS, and code-agent architecture-map practice | Adapt partial-observation preservation discipline. | Makes relation observation class, inferred edges, unexplored regions, confidence and active-passive gap conditions on the warranted preservation claim. Incomplete observation can leave preservation unknown without demonstrating structural loss. | A code-agent map, JSON probe, dependency F1, invariant F1, or active-passive gap does not prove architecture equivalence, safe change, assurance, gate passage, or release readiness. |
| GonzoML neural-network architecture intake | Adapt neural architecture operation language. | Distinguishes dataflow, routing, memory and cache placement, resource boundaries, block substitution and affected characteristics in neural structure substitution. | Use clear source-local meanings directly. Recover an unresolved selected structure or preservation relation when it changes the architecture claim; benchmark gains alone do not establish that preservation. |

### C.34:12 - Relations

- **Builds on:** `A.22`, `C.30`, `C.30.ASV`, `C.30.AD`, `C.29`, and `F.9`.
- **Uses:** `C.16`, `C.25`, and `C.32.ACE` when a preservation, similarity, distance, entropy, loss, or compression claim is recorded as a reading or eval result.
- **Coordinates with:** `C.32`, `C.32.PAD`, `C.32.ADR`, `C.30.TFS-REL`, `C.30.STRAT`, `A.6.M`, `A.6.3.NAR`, `C.31`, `C.31.ASAP`, `E.18`, and `F.15`.
- **Boundary.** C.34 tests declared structural preservation for the architecture use. Where substitution or transfer relies on a Bridge between local senses, use F.9. Apply F.15 when the receiving use requires its conformance test. Candidate selection, project decisions, formalism interpretation, evidence and assurance retain their own grounds.

### C.34:End
