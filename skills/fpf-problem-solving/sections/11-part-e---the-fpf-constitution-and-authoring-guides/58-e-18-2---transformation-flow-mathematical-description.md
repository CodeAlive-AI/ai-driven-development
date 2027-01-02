## E.18.2 - Transformation Flow Mathematical Description

> **Tech-name:** `TransformationFlowMathematicalDescription`
> **Plain-name:** mathematical description of a transformation-flow structure
> **Type:** Architectural pattern (E)
> **Status:** Stable
> **Normativity:** Normative unless marked informative
> **Placement:** Part E -> E.18 child pattern
> **Builds on:** `E.18` Transformation Flow Structure, `E.18.NET` Network of Transformation-Flow Structures, `C.29` Mathematical Lens Use, `C.2.1` `U.Episteme`, `E.17` publication machinery, `A.3.4` `U.Transformation`, `A.6.0` `U.Signature`, `A.6.5` slot discipline, `A.15` work family, `A.20`, `A.21`, and `C.30` architecture family.
> **Purpose:** record how a mathematical expression describes exactly one selected `TransformationFlowStructure` or `TransformationFlowStructureNetwork@Context`: how positions and relations in the work appear in the expression, which use it serves, what the reader can infer or do, which distinctions and operations are no longer available, and which relation a stronger project claim asserts and how to test that claim.

### E.18.2:1 - Problem frame

Use this pattern to describe exactly one selected subject mathematically. That subject is a transformation-flow structure or a network of such structures. The description may focus on an independently identified part of that subject. Section 4.2 distinguishes expression families by the structure and use they expose.

In a **graph representing selected creation relationships**, label each edge with its relation and direction where applicable. To trace an input to its source, read back along the link without reversing the relation. To show that the thing used or its supplier is a part, identify the whole and establish that relation separately. Choose the detail needed for the inquiry and state what a collapsed node retains. A graph whose nodes name only creator systems can describe a selected structure of those systems under A.22 and C.29. Use E.18.2 when the graph maps positions and relations in one selected transformation flow or network of flows. E.18.NET:1 shows what makes the commissioning and assembly flows members of such a network.

The primary EntityOfConcern of this pattern is the mathematical description `TransformationFlowMathematicalDescription@Context`: a `C.2.1 U.Episteme` specialization whose described ontic subject is exactly one selected `TransformationFlowStructure` under E.18 or one selected `TransformationFlowStructureNetwork@Context` under E.18.NET.

The one-TFS and network reference branches are mutually exclusive; `CandidateMathObject`, `ExpressionKind`, `MappingMode`, `PreservedStructure`, `LostStructure`, and `DeclaredUse` are fields of the description record. For instance, a drawing may show which cells the team calibrated yet leave out which rig it used on each (§4.1). The field `PublicationFaceRef?` references a separate E.17 publication face.

A single diagram can present several of the five values below. Identify which value the claim concerns.

| Value under concern | Pattern contribution used | Boundary |
|---|---|---|
| one selected compound structure of transformations and adjacent loci | E.18 defines one-TFS identity, allowed loci and relations, selection constraints, and local-value rules; apply those rules to select that structure | A graph or algebra can describe the structure. The structure and its expression have separate identities. |
| one selected network of independently identified TFS or nested-network members and cross-member relations | E.18.NET defines membership, boundary, and cross-member relation requirements; apply those rules to select the network and identify its obtaining cross-member relation occurrences | not a graph, record, view, or publication, and not several valuations or one internal subflow |
| mathematical description of exactly one selected TFS or network | `E.18.2` | records represented subject, expression kind, mapping mode, preserved/lost structure, declared use, and the boundary to stronger project claims |
| declared mathematical-lens use and its adequacy | C.29 defines the bounded adequacy test and returned lens-use result; apply it when adequacy, payoff, preserved/lost structure, or a stop condition is claim-bearing | Use the C.29 result here. E.18.2 does not define another adequacy test. |
| graph, table, equation or diagram as rendered | to check what can be read, inspect the expression on its carrier. Use `E.17` to construct or assess a publication face. For availability under `E.24.PUB`, establish that the intended audience can obtain the expression and recover the required content. Use the applicable view or architecture-description pattern when its membership or adequacy is at issue | the expression can convey the mathematical description. The selected TFS or network has its own identity |

For a constraint-governed unfolding structure (CGUS), use E.18.2 to describe the TFS or network it draws on. Use `E.18.3` to qualify the selected CGUS and `C.29` to assess a mathematical description of its own organization.

A graph, path expression, category object, algebra, tuple, or matrix may describe substrate positions, crossings, and condition labels, but the expression does not decide what claim or relation governs a continuation. A `GuardFail` event may supply facts for that judgement.

The expression may also describe preserved or lost structure, supporting relations to independently identified neighboring values, and stop or reconsideration questions; those claims remain in `TransformationFlowMathematicalDescription@Context` or a C.29 lens-use claim. The expression does not become the selected CGUS or its substrate and does not carry method, work, evidence, architecture, publication, or refresh authority.

#### E.18.2:1.1 - Use this when

- you need a mathematical description of one selected `TransformationFlowStructure` or one selected `TransformationFlowStructureNetwork@Context`, possibly focused on an independently identified part of that subject;
- a diagram or equation set helps compare composition, decomposition, coarser/finer partitioning, internal transfer, crossing, or refresh inside one TFS, or cross-member relations in one selected network, but the mathematical expression must not by itself authorize work;
- a source says "graph", "network", "path", "morphism", "algebra", "category", "workflow", "pipeline", "dataflow", or "functional diagram" and the claim being made is the mathematical description of one already selected TFS or TFS network;
- a reader needs to decide whether the visible object is one E.18 TFS, one E.18.NET network, an E.18.2 mathematical description, a C.29 lens-use claim, or only an E.17 publication face.

#### E.18.2:1.2 - What goes wrong if missed

A project source expression, source publication, or diagram can make a graph-shaped expression look like the flow structure itself. The team may then take mathematical neatness as evidence or as grounds for claims about work completion, gate readiness, architecture adequacy, or permission to act. The opposite error is also common: every graph-shaped structure is demoted to "just a diagram", so the selected structure, its slices, and its refresh boundaries disappear.

#### E.18.2:1.3 - What this buys

The practitioner can tell which inferences the mathematical expression supports. The record names exactly one represented E.18 TFS or E.18.NET network, the expression used, what the expression preserves, what it loses, the declared use, and the result returned after applying the pattern whose Solution answers any stronger claim.

#### E.18.2:1.4 - Not this pattern when

- one selected transformation-flow structure is the EntityOfConcern; use `E.18`;
- one selected network of independently identified TFS or nested-network members is the EntityOfConcern; use `E.18.NET`;
- one A.22-selected CGUS whose E.18.3 qualification uses an independently identified E.18 substrate is the EntityOfConcern; use `E.18.3`;
- one bounded transformation is the EntityOfConcern; use `A.3.4`;
- the claim is general mathematical-lens adequacy outside transformation-flow structures; use `C.29`;
- the question concerns the publication form, how the expression is presented to a reader or the publication of a view. Use `E.17` and the relevant view or architecture-description pattern;
- the claim is work planning, performed work, evidence, assurance, gate fit, gate decision, release, decision, or architecture adequacy; use the applicable row in §4.4 and keep the plan, Work, evidence relation, assurance result, gate result, release claim, choice, or architecture result returned there.

### E.18.2:2 - Problem

Transformation-flow structures are often easiest to inspect through mathematics. A graph can show dependency and reachability, a category can show composition, and a quotient can show coarser structure. A fold can reveal aggregation and a refinement can reveal lost detail. A wiring expression can show interface placement, and a tuple can make slot positions explicit.

Those expressions are useful because they preserve selected structure while ignoring other structure. If the expression is treated as the structure itself, the project may believe that a path in a graph proves a possible performed-work order, that a commutative square proves a real bridge, that a fold proves safe aggregation, or that a wiring diagram proves integration readiness.

Use E.18.2 to record a mathematical expression over one already selected E.18 TFS or E.18.NET network and state what that expression may be used for. This description does not select or reidentify that world-side subject, decide an atomic transformation, establish a work occurrence, pass a gate, settle an evidence case, or establish an architecture claim.

### E.18.2:3 - Forces

| Force | What must be preserved | Pressure to manage |
|---|---|---|
| Mathematical usefulness | Graphs, categories, tuples, algebra, morphisms, paths, slices, quotients, folds, refinements, factorizations, and wiring can expose structure that prose misses. | Mathematical form can look stronger than the claim it can carry. |
| EoC separation | The selected E.18 TFS or E.18.NET network, its E.18.2 mathematical description, its E.17 publication, and its C.29 lens-use adequacy are different values. | One visible source or publication face may present all of them at once. |
| Composition and decomposition | One TFS and recursive TFS networks need reviewable composition, factorization, slice, fold, and refinement claims. | The expression can hide which E.18 TFS, E.18.NET network, or independently identified part is being described. |
| Publication usability | Readers need diagrams, tables, equations, and views. | A publication face can be mistaken for evidence, gate passage, or performed work. |
| Related-claim economy | Apply E.18 to select one flow structure, A.3.4 to identify one actual bounded change, E.17 to publish a face, A.20 or A.21 to obtain validity or gate results, A.15 to identify plans or Work, and C.30 to state an architecture claim. | Restating those rules in E.18.2 would leave readers with several accounts of the same boundaries. |

### E.18.2:4 - Solution

Write a `TransformationFlowMathematicalDescription@Context` only when the mathematical expression changes how you describe the transformation flow. Name exactly one subject that the expression describes: one E.18 TFS or one E.18.NET network. Keep that subject reference, the mathematical description, any C.29 lens-use judgment, and any E.17 publication face separate.

If a separate representation, transfer or adequacy question remains beyond the sufficient local description, use C.29 and retain its result; add a lens-use record only when the receiving use needs one.

#### E.18.2:4.1 - First-use account

Start with what the recipient wants to infer about the selected structure or network. To choose an expression, trace the result back from its use to the work that supplied it. For a proposed flow, start with what the next operation requires and look for ways to supply it. Follow each contribution forward to see which later results depend on it (E.18 §5.1 and E.18.NET §4.7). When asked which results could be affected, trace possible uses as well. Distinguish these from established dependencies. Before excluding other uses, check the coverage of the search (§5.13 of E.18). You might draw a graph, adding one link for each direct dependency you establish. Where several inputs must work together, show the combinations that can supply the result. If a quantity must balance, write how the inputs, outputs and changes within the boundary are related (§4.2). Try varying the supplier, the result used or the way contributions are combined within the conditions of the task. Keep the connections that affect the answer.

For example, given a gearbox, trace its run back to the cell, the calibration in force and the rig used. To investigate the rig’s manufacture, continue to the work that produced it.

Given only a faulty rig, use the calibration records and the rig’s movements to find which calibrations could have involved it while it was faulty. Match them to the cells, production runs and gearboxes they could have affected. Check whether a later calibration ended that dependence and if so when. Before ruling out other gearboxes, [check that the search covered all uses in scope](56-e-18---transformation-flow-structure.md#e18513---refresh-every-actual-dependent-use). Suppose two rigs were available. If exchanging them between jobs would leave the proposed summary unchanged yet change which gearboxes need attention, retain the link from rig to job, obtain it independently or limit the answer to what holds whichever rig was used.

If the expression is given, take a conclusion the recipient needs. Find the entries, connections and rules you would use to derive it. Check how they relate to the work, using the definitions or tracing how the author obtained them. Test a variation left open by the expression and other grounds. If replacing the supplier or run changes the selected structure under E.18 §5.1, compare two possible subjects of the same visible expression. Do not treat them as two valuations of one subject. Work out whether the conclusion still follows. A list of rigs assigned to a shop can supply the same names as a record of use. Check the meaning against the instructions for making the list, then check actual use against the job record or other evidence of the operation. If the source of the entry is unknown, report only what the available grounds support. State the subject, mathematical object, correspondence, distinctions retained or lost and intended use in ordinary prose or equations when sufficient. Use this compact record when the receiving use needs a separately inspectable description:

```text
TransformationFlowMathematicalDescription@Context:
  # exactly one described ontic subject branch is present:
  DescribedTransformationFlowStructureRef?:
  DescribedTransformationFlowStructureNetworkRef?:
  DescribedSliceOrLocusRef?:
  CandidateMathObject:
  ExpressionKind:
  MappingMode:
  PreservedStructure:  # Trace a dependence in the work. Show how to find it in this expression.
  LostStructure:       # Try changing the supplier or the way inputs fit together. Name any difference this expression cannot show.
  DeclaredUse:
  BoundaryStop:
  C29LensUseRef?:
  PublicationFaceRef?:
```

Exactly one of `DescribedTransformationFlowStructureRef?` and `DescribedTransformationFlowStructureNetworkRef?` is present. The first points to one E.18 TFS; the second points to one already selected E.18.NET network.

`DescribedSliceOrLocusRef?` may cite an existing path, slice, `FlowPositionRef`, `ExposedFlowPositionRef`, member path, E.18.NET `NetworkCrossFlowRelationRowRef`, or other independently identified part without copying the fields that define that object.

`CandidateMathObject` identifies the mathematical object; `ExpressionKind` names its expression family. `MappingMode` states how its relevant elements and operations correspond to the described subject, the direction of inference, and the assumptions on which that correspondence relies. Distinguish analogy, fitted representation, simulation and an exact structure-preserving map as C.29 requires.

For `DeclaredUse`, name the conclusion or operation needed. Under `PreservedStructure` give the actual dependency or other property and show how to recover it from the representation. For instance, each calibration record identifies the rig the team used. Following the link from a run to the calibration then identifies the rig if the record is for the calibration in force at the run. Under `LostStructure` identify what could differ in the work without a difference in that representation. A list of rigs in the shop alone would leave the link open. If no relevant distinction is lost, explain why the user can recover all they need. For `BoundaryStop`, state how far the conclusion holds. If a further inference needs a missing detail or other grounds, identify them. Follow C.29 for these fields when the expression is claim-bearing. `PublicationFaceRef?` points to a separate E.17 publication face.

The compact record has no generic neighboring-object reference. When the receiving use needs a neighboring claim, cite its C.2.1 claim-bearing episteme in the subject-specific account; identify an ontic subject or relation occurrence only through a separately named, correctly typed reference supplied by the pattern for that claim.

For a one-TFS description, recover the E.18 selection S and the mappings the expression uses. The mapping beta resolves participant positions to constituents. The mapping rho resolves each connection q to one selected relation occurrence r. Retain the full incidences, participant meanings, order and multiplicity needed by the declared inference. If r also participates as a constituent, the expression must preserve its identity across the participant and relation representations when an inference follows that connection.

A valuation claim uses E.18:5.2’s tagged connection/cut domain, declared channels and regime. A value on a drawn binary edge is not automatically a value on r or on a cut. Name the cut’s path family, boundary and crossing incidences, and declare any aggregation rule. If an inference needs an omitted n-ary argument, multiplicity or boundary, recover it from the complete representation or another adequate source. Record the loss and stop any unsupported inference. Keep a conclusion already warranted on independent grounds (§4.1).

When the question is whether a proposed calculation on the summaries preserves an answer, compare the two orders for that answer. Connect the detailed models under the subject's constraints and interpret the result, then compare it with combining the summaries and their retained relations. A proof about the admitted arrangements can establish the comparison. If the question concerns only a threshold or existence, stop when a sufficient bound, compatible realization or independent ground gives the answer. That answer alone leaves open whether the calculation on summaries preserves it. A summary can give an exact answer if all admitted detailed cases it merges agree on that answer and the proposed calculation returns it. For a complete list of attainable outcomes, cover every detailed case and establish a detailed realization for each listed outcome. For one possibility, a single compatible realization or an existence proof suffices (C.29.1:4.3–4.5, C.37.MM:4.2).

Empty-path identity and associative concatenation belong to the mathematical description. Check E.18’s complete-path admissibility separately, including required side inputs, editions, modes and budgets. Those laws establish neither actual execution nor a prescribed Work order.

For a guaranteed ceiling, a bound covering all admissible outcomes suffices if the domain is nonempty and the bound lies at or below that ceiling. If that bound exceeds the limit, look for a realizable violation or a closer bound. An overestimate alone cannot establish failure. When the agreed criterion permits a specified risk, compare a supported probability or risk bound with that criterion. A list of possible outcomes by itself gives no probability. Reopen the omitted relation only when the available answer leaves the intended judgement open.

#### E.18.2:4.2 - Expression families

| Expression family | Use when it describes | Required boundary |
|---|---|---|
| graph, hypergraph, network expression, DSM, DMM, MDM, or matrix | dependency, selected internal relation, cross-member relation, adjacency, interface placement, clustering, or change propagation inside one selected TFS or across one selected TFS network | Select the subject separately using E.18's one-TFS identity and selection constraints or E.18.NET's membership, boundary, and cross-member relation rules. E.18.2 defines the description. The mapping can support conclusions about the represented relations. A claim that a particular Work or gate decision occurred needs grounds for that occurrence. |
| mathematical path or path slice | reachability, carried relation, currentness slice, refresh locality, or crossing-local replay | not a project procedure or performed sequence |
| tuple, record, slot relation, or typed relation expression | slot positions, relation arity, locus typing, and value placement | not a new U-kind and not a replacement for A.6.5 slot discipline |
| morphism, composition, category, operad, optic, or wiring expression | composition, interface, substitution, transfer law, or decomposition of selected transformations | use the mapping and grounded premises about interfaces, capacity, access and timing to establish the compatibility or feasibility they support. Actual execution has its own occurrence |
| quotient, fold, coarsening, refinement, or factorization | coarser or finer partitions, aggregation, retained or lost structure, and alternative decomposition | For two partitions of the same set, check that each new block lies within an old one. If so, splitting at least one old block gives a strictly finer partition. Compare the answers separately (§4.1). A finer partition may leave them all unchanged (§4.5). To claim strict model refinement under B.5.MR:4.2, hold the inquiry and interpretation fixed, show a feasible completion, establish preservation by all new completions and identify a previously admissible answer now excluded. |
| algebra, semiring, equation system, or constraint system | operation law, conservation, admissible composition, or constraint propagation over the selected structure | Apply A.6.0 for a separately needed formal-substrate declaration, A.6.1 for a reusable law-governed operation declaration and its application or realization claims, and the relevant subject and evidence patterns for any empirical-law claim. For a proposed cycle, [identify which quantities must return to their starting values and what the next use requires](../../dpfs/foundational-thinking-dpf-suite/phy/18-phy-3---derive-a-physical-limit-from-permitted-transformatio.md#phy341---specify-the-physical-change-and-what-must-remain-usable). For each additive quantity that must return, [check that its net change over the cycle is zero](../09-part-c---kernel-extension-specifications/64-c-29-bb---construct-a-balance-across-a-boundary.md#c29bb43---combine-the-local-balances). [Check any discrepancy](../09-part-c---kernel-extension-specifications/64-c-29-bb---construct-a-balance-across-a-boundary.md#c29bb45---use-uncertainty-or-discrepancy-to-choose-the-next-move) against the exchanges accounted for and the uncertainty in their values. |
| learned representation, embedding, simulation object, or differentiable surrogate | approximate structure, optimization, similarity, or predictive proxy over transformation-flow structure | not architecture adequacy, OOD guarantee, causal proof, or release readiness by itself |

Use these families to recognize expressions. They introduce no new FPF kinds. A local expression may combine several families; the record still names exactly one selected TFS or network subject, one current described part when relevant, and the declared use.

#### E.18.2:4.3 - Five-way subject, description, lens, and publication discriminator

Use this discriminator before writing or accepting a mathematical description:

```text
If the claim selects one TFS or its internal flow structure, use E.18.
If the claim selects independently identified TFS or nested-network members and the relation occurrences that obtain across their boundaries, use E.18.NET.
If the claim describes exactly one selected TFS or network with mathematics, use E.18.2.
If the claim evaluates that mathematical lens use, use C.29 with the E.18.2 description reference.
To publish a graph, table, equation, diagram or card under the rules of a publication form, use E.17 and the relevant view or architecture-description pattern.
```

The same visible source may require several records, but each E.18.2 description chooses one described ontic subject branch.

**Does a system use the expression to act?** Distinguish a change to what readers see from a change to the instructions that reach the performer. [Trace the revision in use to the action and its effect](56-e-18---transformation-flow-structure.md#e1851---s1---selected-structure-conceptual). To describe the interpretation itself, follow the expression as input to a transformation. To describe its subject, establish how the same expression corresponds to that subject ([§4.5](58-e-18-2---transformation-flow-mathematical-description.md#e18245---archetypal-grounding-worked-slices)).

Identify what each description contributes. One publication can combine a functional view, a claim about the mechanism and a mathematical description. For a network description, first identify the selected network under E.18.NET.

To assess the expression as a lens, apply C.29. To check what a rendering shows, inspect the expression as it appears on its carrier. If the commission calls for a publication face, use E.17 to relate that face to the source and the intended reader's use. Establish membership in a view or architecture description when the claim depends on it. These representations retain the selected TFS or network as their subject.


#### E.18.2:4.4 - Related claims

E.18.2 defines the mathematical description of the selected TFS or network. For any neighboring claim, use the row below that names the contribution needed for that claim:

| Current claim | Use |
|---|---|
| one bounded change under conditions | Apply A.3.4's occurrence test and identity rule to identify the changed referent, boundary, actual change facts, and continuity or reidentification basis. |
| one selected transformation-flow structure, flow valuation, path, slice, crossing, or refresh locus | Apply E.18's identity, selection-constraint, and local-value rules to select that TFS and identify the local values used by the claim. |
| one selected network of independently identified TFS or nested-network members and cross-member relations | Apply E.18.NET's membership, boundary, and cross-member relation requirements to select the members and identify the obtaining cross-member relation occurrences. |
| one A.22-selected CGUS qualified through an independently identified E.18 substrate, with constraints and guarded alternatives whose basis in an applied claim or relation is established separately from the events it concerns, plus preserved/lost structure, neighboring values connected by supporting relations, and stop or reconsideration questions | `E.18.3` qualifies that selected CGUS for this substrate use without identifying the substrate or neighboring values |
| mathematical-lens adequacy, preserved/lost structure, payoff, or stop condition | `C.29` returns the bounded lens-use result |
| method | Apply A.3.1's method criteria to identify the `U.Method`. |
| method-description membership | `A.3.2` tests one C.2.1 episteme against one admitted `U.Method` |
| mechanism or mechanism application | `A.6.1` supplies the mechanism declaration and application binding |
| formal-substrate signature | `A.6.0` supplies the profile-specific signature declaration |
| work plan | Apply A.15.2's plan-identity and intended-work rules to identify the plan and intended-work relations. |
| performed work | Apply A.15.1's occurrence and identity rules to identify the dated `U.Work` occurrence. |
| evidence use | Recover the evidence and its support for the named reliance under the subject rules and `A.2.4`; use `A.10` when its source-to-use account is implicit or must remain replayable |
| assurance use | `B.3` returns the bounded assurance result for that reliance |
| internal step validity | `A.20` returns the constraint-validity result |
| gate profile or decision | `A.21` supplies the gate profile, aggregation, decision, and publication minima |
| release | Apply A.15.1 to test and identify an actual release action as Work; test a separate subject-release claim with its named predicate or return the A.6.RCD result. |
| local choice | `C.11` returns the `ChoiceResult` |
| architecture | `C.30` carries the architecture claim |
| architecture structural view | `C.30.ASV` returns the structural-view adequacy result |
| functional structure or unsettled function-like wording | Use `C.30.ASV` for the functional structural view; use `A.6.F` to recover the object or claim from unsettled function-like wording, then apply its subject pattern. |
| module interface | `A.6.M` supplies the module-interface relation |
| reusable-structure characteristics | `C.31` carries the reusable-structure claim |
| publication face or explanation-faithfulness use | use `E.17` to construct or assess a face and `E.24.PUB` to establish availability to the intended audience. For an official issue, establish the issuing act under the applicable terms. If its effect matters, establish when and under which rule that issue takes effect. For actual receipt, establish what reached the recipient. Use `E.17.EFP` for explanation faithfulness. |

### E.18.2:4.5 - Archetypal Grounding (Worked Slices)

**Refrigerator principle scheme.** A vapor-compression diagram can be a published expression of a functional view. The cooling cycle can be a selected `TransformationFlowStructure`. The thermodynamic laws are mechanism or formal-substrate claims. The graph or equation set that describes the cycle is an E.18.2 mathematical description. To test net energy balance over a proposed cycle with only two heat exchanges and work input, compare the independently established heat rejected with heat absorbed plus work supplied, all over the same cycle. If these are all the exchanges, any excess of input over output must remain in the system, and an excess of output draws on stored energy. For measured values, check for omitted exchanges and measurement error. Equality satisfies the balance test. To show return to the initial state, also compare the state variables after composing the steps of the cycle. The model can leave out maintenance work, sensor uncertainty and installation context. It does not prove the refrigerator works or authorize a repair.

**Two ways to describe the flows that equip an assembly cell.** Start from the dependency you need to trace. In a build-the-builder network, consider the work of building a calibration rig and the work of commissioning a cell with that rig. Follow the rig from its manufacture to its use. A nested wiring diagram can show which flows form a network within a larger network. A finite path through the nesting leads to a particular input or output exposed to another flow. The drawing can leave it unclear which items were approved for use together. To show the combinations, connect the participants in each approved combination by one labelled link (a hyperedge). With the roles marked as well, a hypergraph can then show which participants are related, how many there are and what part each plays, yet omit which flows belong to which nested network.

For example, suppose a commissioning team can use a rig on a cell only with a fixture qualified for that rig and cell together. Match the rig, cell and fixture identifiers in the applicable qualification. Separate lists of rigs and fixtures approved for the cell could admit a pair never qualified together. To report actual use, match those identifiers in the evidence from one commissioning operation. Label a hyperedge with the relation it records, such as qualification or actual use. Either drawing could omit which workshop made the fixture. Both E.18.2 records refer to the same E.18.NET network and explain which questions each drawing answers. If a diagram presents the result to readers, distinguish the expression from the rules of its publication form (E.17).

**Two branches on one supply.** At one instant each branch may draw 1 A or 3 A. Their currents add at the common boundary and the model has no other load there. Suppose an interlock allows exactly the pairs (1,3) and (3,1). For an installation, follow the switching logic to the branch states. With the stated currents, one branch high and the other low throughout the regime suffices to infer the total. To claim the exact pair list, also establish that either branch can be the high one. Separate readings of each branch need not show which currents can occur together. Compose under that rule first: either pair gives 4 A. Now keep just the two individual sets of currents and combine them independently. The full list of pairs is (1,1), (1,3), (3,1), (3,3), giving totals of 2, 4 and 6 A. Both calculations establish compliance with a 6 A limit. The 6 A pair in the second calculation has no realization with this interlock. To decide a 4 A limit for this installation or report its exact total, retain the interlock or obtain an independent sufficient bound or measurement for the same use. A bound of 4 A alone settles the limit, while an exact total requires bounds or evidence that determine the value.

Suppose instead that the only new restriction on the four independent pairs is that at most one branch may be high. The pair (1,1) and both pairs with just one high branch are then possible, giving totals of 2 and 4 A. For the inquiry about possible totals, adding that constraint to the independent model is a strict refinement: all three surviving pairs were allowed before, at least one survives, and 6 A is excluded. For the question solely about compliance with a 6 A limit, all four original pairs already pass. A claim over a switching interval also needs the reachable intermediate states.

**P2W carry-through.** A P2W source expression or publication may draw a graph-shaped path from formal substrate to principle frame, mechanism position, method selection, work planning, work, and evaluation. The graph-shaped expression can be an E.18.2 description of the selected TFS or network used in that account. The P2W move itself remains `E.18.1`; work planning remains A.15; dated work remains `U.Work`.

**Neural-network dataflow.** A transformer architecture diagram may describe layers, attention blocks, residual connections, and graph-like connection structure. If the current claim selects one TFS, use E.18; if it selects independently identified TFS or nested-network members plus cross-member relation occurrences, use E.18.NET; if it is an architecture claim, use C.30.

If the current claim is the mathematical graph, tensor-shape relation, or wiring expression that describes one such selected TFS or network, use E.18.2.

For benchmark superiority, apply the relevant comparison test. For training Work, apply A.15.1's occurrence and identity rules. For an evidence claim, recover its subject-support grounds and use A.10 when the source-to-use account is implicit or must remain replayable. For release, test the release action as Work and any separate subject-release predicate. For causality, apply the causal predicate and test for that claim. Use any grounds the diagram or an accompanying record actually carries for those conclusions. A wiring arrow cannot supply a missing observation of training or release.

**Circuit and algorithm.** A logic-circuit schematic can describe a transformation-flow structure realizing a Boolean relation. The netlist, wiring graph, algebraic normal form, and truth table are different mathematical or formal descriptions. They do not by themselves decide whether the selected method exists, whether the CMOS mechanism is valid under voltage and timing conditions, or whether a dated powered run occurred. Take a drawing that partitions a fixed set of gates into disjoint, nonempty blocks covering the set. Splitting one block into two such blocks while retaining the others strictly refines the partition. Each new block lies inside an earlier one, and the same gates are covered. An extra label can leave all the blocks unchanged. If the truth table and the expanded circuit allow exactly the same Boolean output for every admitted input, the input–output answers stay the same. Timing at the output would require a timing model and its own correspondence.

**Which revision affects the valve (§4.3)?** A paper flowsheet on a wall can describe valve operations. A controller can also interpret an approved, machine-readable flowsheet to dispatch those operations. To change the drawing for a reader, edit its published representation. To change the running sequence, establish which revision the interpreter loads, what its instructions mean and which commands reach the actuators. For the actual valve movements establish the response of each actuator under load. A rendering can change while those instructions stay identical. An edited instruction can change the executed sequence when it reaches the running system. Compare the dosing example in [E.18 §6](56-e-18---transformation-flow-structure.md#e186---archetypal-grounding).

### E.18.2:4.6 - Bias-Annotation

| Bias | How E.18.2 prevents it |
| --- | --- |
| Graph-as-world bias | One selected TFS stays with `E.18`, and one selected network stays with `E.18.NET`. A graph or algebraic object used in E.18.2 retains its mathematical kind; a stronger claim needs the result returned by the pattern whose Solution answers that question. |
| Path-as-procedure bias | A mathematical path or path slice can express reachability or locality; method and work-plan claims stay with method and work-plan patterns. |
| Diagram-as-architecture bias | Architecture adequacy stays with `C.30`, `C.30.ASV`, and related architecture patterns; E.18.2 records only the mathematical-description relation. |
| Math-as-authority bias | No mathematical expression authorizes work, passes a gate, settles evidence, grants release, or proves assurance by itself. |
| Publication-as-description bias | Distinguish the mathematical description, a visible expression on its carrier and any publication face constructed for readers. Use `E.17` for the publication face. |

### E.18.2:5 - Conformance checklist

- `CC-E18.2-1` The current EntityOfConcern is `TransformationFlowMathematicalDescription@Context`, not the selected E.18 TFS or E.18.NET network itself.
- `CC-E18.2-2` Exactly one described ontic subject branch is present: `DescribedTransformationFlowStructureRef?` or `DescribedTransformationFlowStructureNetworkRef?`. The optional `DescribedSliceOrLocusRef?` resolves through the selected E.18 or E.18.NET subject and does not duplicate its fields.
- `CC-E18.2-3` The mathematical expression family is named without minting a new U-kind.
- `CC-E18.2-4` For a claim-bearing expression, state its declared use and `BoundaryStop`. Check how the reader gets from the work to the representation and back to the claimed result. Show which connections or distinctions the reader can recover and which the representation omits (§4.1). Identify which inference would require returning to the omitted information or obtaining other grounds. If the claim is that combining the summaries preserves the answer from the detailed models, establish that comparison for the stated domain. For the decision itself, a sufficient bound can settle a threshold, a jointly admissible case or an existence proof can establish possibility, and independent grounds can settle the requested answer.
- `CC-E18.2-5` C.29 is used when mathematical-lens adequacy, payoff, obstruction, preserved/lost structure, or stop condition is being evaluated beyond the local description relation.
- `CC-E18.2-6` Graph, path, slice, morphism, algebra, category, tuple, quotient, fold, refinement, factorization, wiring, and network-expression language can describe the selected subject mathematically. To assert which ontic structure or network is selected, identify it independently using E.18 or E.18.NET.
- `CC-E18.2-7` No mathematical expression proves work occurrence, authorizes action, passes a gate, settles evidence, or establishes architecture adequacy by itself.
- `CC-E18.2-8` A claim about what a rendering shows identifies the expression on its carrier. Use `E.17` for a publication face and `E.24.PUB` for availability to the intended audience. Changing the layout alone leaves the mathematical description and its selected TFS or network identifiable on their own grounds.
- `CC-E18.2-9` When selected TFS, selected network, work, method, mechanism, signature, evidence, gate, decision, architecture, function, module-interface, or reusable-structure claims are current, apply the contribution named for that claim in §4.4 and keep the result it returns. E.18.2 records only the mathematical-description relation for one already selected ontic subject.
- `CC-E18.2-10` Distinguish the claims carried by a source expression or publication face by their current EntityOfConcern and relation position. Keep separate records when the receiving use needs their independent identity or reconstruction.

### E.18.2:6 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
|---|---|
| **Graph-as-world.** A graph-shaped expression is treated as the project-world structure because it is visually convincing. | Pick a connection on which the conclusion depends. Check what that mark denotes, then establish which participants actually stand in the corresponding relation (§4.1). Use §4.3 to distinguish the structure or network, its mathematical description, the judgement about its use and its publication. |
| **Path-as-procedure.** A mathematical path or path slice is read as a required project procedure. | Keep it as a mathematical relation over a selected structure; use method or work-plan patterns for procedures. |
| **Algebra-as-mechanism.** An operation law or equation system is treated as a realized mechanism. | Use A.6.0 for formal substrate and A.6.1 for mechanism claims; keep E.18.2 to the expression relation. |
| **Fold-as-identity.** A quotient, fold, or coarsening erases detail and is then used as if nothing was lost. | Try two ways the same summary could have arisen. Check the conclusion against the detailed cases the summary covers (§4.1). Return to a missing dependency when the conclusion needs it and no other grounds suffice. Use C.29 when the adequacy of the fold matters. |
| **Diagram-as-architecture adequacy.** A clean diagram is treated as proof that the architecture is good. | Use `C.30` for the architecture claim, `C.30.ASV` for architecture structural-view adequacy, and `C.31` for reusable-structure characteristics; `E.18.2` only describes one already selected TFS or network mathematically. |

### E.18.2:7 - Consequences

| Consequence | Benefit | Cost or mitigation |
|---|---|---|
| Mathematical descriptions retain their subject, correspondence and declared use. | Graphs, paths, slices, quotients, and wiring can describe the selected subject without being mistaken for that subject. | A receiving use may need separately inspectable records. |
| E.18 and E.18.NET stay about selected ontic structures. | One TFS and one network of independently identified TFS members remain inspectable without becoming their mathematical descriptions. | Readers must choose E.18, E.18.NET, or E.18.2 by the current EntityOfConcern. |
| C.29 remains general. | E.18.2 does not duplicate the whole mathematical-lens pattern. | A separate representation or transfer question needs the applicable C.29 result. |
| Boundary to work, gates, evidence, and architecture is explicit. | Mathematical prestige does not replace project checks. | Stronger claims require the contribution and returned result named for that claim in §4.4. |

### E.18.2:8 - Rationale

A label such as “graph” or “morphism” does not by itself identify what is being described. To use the label, name the current EntityOfConcern: E.18 keeps one selected TFS, E.18.NET keeps one selected network, A.3.4 keeps bounded transformation, E.18.1 keeps P2W carry-through, and E.18.2 keeps one mathematical description of exactly one selected TFS or network.

E.18.2 has a narrower scope than C.29. C.29 answers the general question "is this mathematical lens use adequate for this declared purpose?" E.18.2 answers the local question "what mathematical expression describes this one selected TFS or network, and which declared use does that expression serve here?" Using C.29 for adequacy avoids a second set of lens-use rules. Graphs, paths, categories, tuples and algebras remain useful for describing transformation flows.

### E.18.2:9 - SoTA-Echoing

| Practice tradition | Distinction kept for E.18.2 | E.18.2 invariant | Practitioner implication | Return if |
|---|---|---|---|---|
| FPF strict-distinction, selected-structure, architecture-description, and view apparatus (`A.7`, `A.22`, `C.30.AD`, `E.17`) | A description or view can expose one selected TFS or network without becoming that structure or evidence. | The mathematical description names exactly one subject branch, expression, preserved/lost structure, declared use, and boundary stop. | A readable model can guide inspection without authorizing action. | The selected E.18 TFS or E.18.NET network, publication face, evidence relation, or architecture claim changes. |
| Applied category theory, wiring diagrams, and graph rewriting (Fong & Spivak, arXiv [`1803.05316`](https://arxiv.org/abs/1803.05316); Spivak, arXiv [`1305.0297`](https://arxiv.org/abs/1305.0297); Baez & Fong, arXiv [`1504.05625`](https://arxiv.org/abs/1504.05625); Bonchi et al., arXiv [`1602.06771`](https://arxiv.org/abs/1602.06771); Patterson/Spivak/Vagner, arXiv [`2101.12046`](https://arxiv.org/abs/2101.12046)). | Formal expression is useful because it preserves some structure and drops other structure. | Quotient, fold, refinement, factorization, and wiring claims name what survives and what is lost. | For a coarser description, check which detailed cases now look alike and whether their answers agree. If the summaries will be combined, compare summarizing before and after composition (§4.1). A bound may survive even when the summary admits unattainable combinations. | The preserved/lost structure, mapping mode, or C.29 lens-use adequacy changes. |
| Digital-thread, research-object, and source-reference practice (RO-Crate paper, arXiv [`2108.06503`](https://arxiv.org/abs/2108.06503); Di Cosmo/Gruenpeter/Zacchiroli, arXiv [`2001.08647`](https://arxiv.org/abs/2001.08647); ISO 23247 digital-twin lineage). | Replay works only when record kinds remain distinct. | E.18.2 descriptions cite one E.18 TFS or E.18.NET network and exact related records rather than absorbing work, evidence, gate, and publication claims. | A trace graph can remain useful without becoming proof, plan, or performed work. | Source-currentness relation, work-family law, evidence, gate, or publication-use relation changes. |
| Engineering architecture practice uses functional, dataflow, and interface diagrams under explicit view, viewpoint, and correspondence discipline. | A diagram may describe architecture, transformation-flow structure, method, mechanism, or publication face according to the current EoC. | E.18.2 keeps only the mathematical-description relation; architecture adequacy remains under `C.30`, architecture structural-view adequacy remains under `C.30.ASV`, and reusable-structure characteristics remain under `C.31`. | Functional and dataflow diagrams can be used without mistaking a sign for the structure or claiming more for the architecture than the diagram shows. | The architecture selected structure, viewpoint, or correspondence relation changes. |

### E.18.2:10 - Relations

- Apply E.18's one-TFS identity, position-resolution, selection-constraint, and local-value rules to select one `TransformationFlowStructure` and identify the flow valuation, path, slice, crossing, resolved connection annotations, and actual dependent refresh used by the claim.
- Apply E.18.NET's membership, boundary, and cross-member relation requirements to select one network of independently identified TFS or nested-network members and identify its obtaining cross-member relation occurrences.
- Apply A.3.4 to identify an actual bounded `U.Transformation`, its changed referent, boundary, facts, and continuity or reidentification rule.
- Apply C.29 to evaluate mathematical-lens use and retain its returned adequacy, preserved/lost structure, payoff, obstruction, or stop result when that claim is current.
- Use C.2.1 for description-episteme identity and E.17 for publication faces and their publication boundary.
- Use A.6.0 for formal-substrate signatures, A.6.1 for mechanisms and applications, A.6.5 for slot discipline, and E.20 for mechanism-method placement.
- Apply A.15.1 to identify performed Work, A.15.2 to identify work plans, A.20 to obtain internal-step validity, A.21 to obtain gate results, A.10 for an implicit or required-replayable source-to-use account, B.3 to obtain assurance, and C.11 to obtain local choices.
- Apply C.30 to state architecture claims, C.30.AD to identify architecture descriptions, C.30.ASV to evaluate structural views, A.6.F to recover unsettled function-like claims and their subject patterns, A.6.M to state module-interface relations, and C.31 to state reusable-structure characteristics.

### E.18.2:End
