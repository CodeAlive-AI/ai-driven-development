## B.1.1 - Dependency Structure and Relation Grounding

> **Type:** Part B holonic construction pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is marked informative

### B.1.1:0 - Use This When

Use this pattern when a claim about an assembly, its architecture or its assurance depends on connections among parts, members, phases, portions or outside suppliers. A single arrow can stand for order, mapping, parthood, supply of a resource or several relations at once.

**First useful move.** Take the conclusion or decision at issue. In the design, records or argument, follow a step needed to reach that conclusion. What connects it to earlier work or to another part? Try changing what the connection carries or when it holds. For a supply, trace the input back to its source and try dropping or delaying it. Follow the consequences for the result and its grounds. Check which relations could carry the effect (§§4.2–4.3). For instance, if a supplier stops approving releases, will the team also lose an input it needs to test them?

**What this buys.** You can tell which dependency a change removes and what the remaining arrangement can still supply. Use §4.4 to check a handover, find missing inputs or test whether new operations can replace the old ones.

**Not this pattern when.**

- If the current relation word is a mereology question, use `A.14`.
- If the current part-whole claim needs constructional grounding, use `C.13`.
- For an architectural claim about a selected structure, use `A.22` and `C.30`.
- To choose a mathematical representation, use `C.29`.
- If the current question is performed work, use `A.15.1`.

### B.1.1:1 - Problem Frame

A graph can show how the parts are connected. To rely on it, establish which relations its edges represent and what those relations imply for the whole.

### B.1.1:2 - Problem

1. **Ambiguous edges.** A single “depends on” obscures `ComponentOf`, collection membership, `PhaseOf`, `SerialStepOf`, `RepresentationOf`, source use, evidence or control.
2. **External suppliers counted as parts.** Supplying power, instruction or measurements can affect a holon from outside.
3. **Plans taken for performances.** Design, description, work and telemetry can share labels.
4. **Graph properties transferred without grounds.** For example, what does acyclicity tell us about the plant?
5. **Mappings treated as parts.** A display can both represent the system and be installed in it. Establish each relation separately.

### B.1.1:3 - Forces

| Force | Tension |
| --- | --- |
| Visual clarity vs relation precision | Graphs make dependencies visible but tempt one-edge-fits-all modeling. |
| Part-whole locality vs external influence | External systems can influence, measure, transform, or supply a holon without becoming its parts. |
| Mathematical checks vs ontology-side grounding | Acyclicity, cutsets, reachability, and flow checks help only after relation kinds are selected. |
| Design view vs run evidence | Design-time dependency descriptions and run-time evidence often share labels but concern different subjects and require separate claims. |

### B.1.1:4 - Solution

Work back from the conclusion. Which input could change the result, by what interaction and under which conditions? Include external deliveries that matter. Look inside a part when its arrangement could change the answer. Stipulated design relations give a conditional conclusion. For an actual whole, establish which relations obtain.

#### B.1.1:4.1 - Dependency Structure Frame

```text
DependencyStructure@Context:
  dependencyQuestion:
  intendedUse?:
  claimScopeRef?: U.ClaimScope
  qualificationWindowRef?
  candidateNodeRefs:
  selectedDependencyStructureRef?
  dependencyRelationRefs:
  relationParticipantRefs:
  relationGroundingRefs:
  partWholeRelationRefs?
  boundaryCrossingRelationRefs?
  orderRelationRefs?
  temporalRelationRefs?
  resourceRelationRefs?
  representationRelationRefs?
  evidenceRelationRefs?
  publicationOrSourceUseRefs?
  designRunTag?
  definingOrTestingPatternRefs:
```

Use this frame for established relations or for conditions of a design. To refer to one selected `U.Structure`, identify the constituents, obtaining relation occurrences, applied constraints and named use frame (A.22). Give the grounds for each relation.

#### B.1.1:4.2 - Graph Representation

Use graph language only when a graph is the selected mathematical or representation lens:

```text
DependencyGraphRepresentation@Context:
  representedDependencyStructureRef:
  nodeExpression:
  edgeExpression:
  graphPropertyChecks?
  mathLensRef?
  publicationOrViewRef?
```

Acyclicity, reachability, cutsets, weak links and flow are properties to examine on the graph. To interpret a path, check the rule for drawing each edge against what the participants can supply, use or do in the work. For a delivery, follow the same item or its required transformation through the handovers. Verify that they can occur together and in time. To rule delivery out because no path exists, establish that every permitted route would appear as a path. State the correspondence and limits needed for your conclusion. For unresolved questions of mathematical representation, transfer or reliance use C.29.

#### B.1.1:4.3 - Relation Grounding Guide

| If the edge means... | Recover... | Pattern that defines or tests the claim |
| --- | --- | --- |
| part of the whole | part-whole relation over admitted holons | `A.14`, `C.13`, `B.1` |
| an entity belongs to a world-side collection | the collection's belongs-to occurrence, or a separately grounded collection-as-whole claim | `A.14`, `C.13`, `C.16`, and the pattern that defines that collection's rule |
| phase of the same carrier | temporal phase relation | the carrier's identity and phase rules and `A.14`; `B.1.4` when the claim aggregates temporal phases |
| ordered step or branch | method, process-view, Work, or order relation | `A.3.1`, `A.3.2`, `A.15.1`, or the pattern that defines the order relation; `B.1.4` for an order-sensitive or temporal aggregation claim; `C.29` when a mathematical representation-choice, transfer or reliance question remains unresolved |
| performed work part | work occurrence relation with evidence and timing | `A.15.1` |
| external influence, signal, supply, measurement, or control | the obtaining relation and its participants, with the support required by the receiving claim | `A.3.4` for an actual transformation, `C.16` for measurement, and the defining pattern for the supply or control relation; `A.10` when the claim needs a source-to-use account for provenance or bounded reliance |
| a result used in further work | who produced it, who used it, in which work and by which method. Establish separately who chose the rule or could change it. | E.18.NET §4.7, A.22 §4.5 |
| representation, dashboard, digital twin, or architecture description | description or representation relation. Establish physical or epistemic parthood separately if the use requires it | `C.2.1`, `E.17`, `C.30.AD`, `C.30.AD.BA` |

#### B.1.1:4.4 - What Can We Still Produce? Conditions for Graph Tests and Replacement

Apply a graph test only where its correspondence holds. Adjacency alone establishes no parthood. Separate paths imply independence only under a rule that warrants it. A planned step gives no evidence of execution by itself. Whole reidentification needs B.2, and an architecture claim needs the holon, selected structure and architecture relation.

**What could we still produce without the supplier?** Trace a required result back to the operations that can produce it. Which inputs does each operation need **together**? Keep alternative ways separate. Can the successor carry out each proposed operation with those inputs? If you waive an approval, check which inputs the approver also supplied and whether they remain available. For the loss of a supply when an operation stops, see §5.3. Distinguish obtaining a finding from obtaining a favourable one.

**What can we build from here?** Take finitely many reusable inputs, products and operations. Include versions and origins that affect use. Given the inputs together, an authorised performer can always make the product. Results stay available together and extra items cannot interfere.

1. Mark what the intended maker can use at the start. When all inputs of an operation are marked, mark its product. Keep the first justification for each mark. If one construction suffices, stop at the goal and follow the marks back. For a large collection count missing inputs per operation. Process each first mark once, including initial ones. With lists of uses, one visit per input occurrence suffices. Mark products of operations with no inputs at the outset.
2. To rule out a construction, include all permitted operations and continue until nothing new follows. Any first missing product in a construction would have had all its inputs marked. A cycle alone gives no first product.

**Could we make the means of production too?** For each proposed operation that needs a means we lack, put the availability of that means among its inputs. What would make it usable here? Trace the work of obtaining it, including any conditions of access, qualification or installation. Under the same assumptions, add those operations and try the construction again. Every new mark still has a way of obtaining it from earlier ones. If making a tool requires that tool in working order, look for a different way to start. If you invent another operation, reconsider any impossibility that depended on the previous list being complete.

**Can we preserve every construction's result?** Suppose a future job can supply exactly the inputs of any old operation and request even an intermediate result. Use the same meanings for inputs and outputs. Treat a standing supply as an operation with no inputs. Write `N(I)` for everything the successor can obtain from its standing supply and inputs `I`. For each old operation `I → y`, test `y ∈ N(I)`. A failure with all permitted ways considered gives a lost job. Success on every operation suffices. In any old construction substitute the new ways in the order the old results became available.

For a narrower job, start with its actual inputs and ask for the required outputs. A successor might bypass a lost intermediate. To choose what to keep for several possible jobs, see C.18 §4.4.3. If inputs are consumed, choices conflict or time matters, check the combined work under those limits (C.40.JF §§4.3–4.4).

**What could get us started?** Suppose we can obtain extra inputs once and keep them. Mark everything we can make unaided. Still short of the goal? Start with the goal and collect a group of missing products. For every way to make a member, include at least one missing input. Repeat for newly included inputs. Include things with no maker if needed. We must supply something in that group. Otherwise what could we make first?

Consider **all** groups of missing items that contain a required product and in which every way to make a member needs a member as input. Supplying at least one member of each group suffices. Otherwise all the items still missing at a standstill form a group we missed. For independently available extra inputs, try adding one obtainable member of the group just found. Mark again. Branch over alternatives at each impasse. Every sufficient provision must enter that group, so we can find one if any works. Stop a branch at success or when entry is impossible. Search can be exponential. [Combine sufficient sets](31-b-5-rr---revise-reasoning-after-a-premise-or-question-change.md#b5rr431---which-losses-would-remove-every-ground-for-a-conclusion) when several products share inputs. [What if the very way of making things must change?](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394344---which-paradigm-should-i-learn-or-invent)

**Which alternatives must we compare?** Sometimes we already know the sufficient combinations. Think of several lists of inputs. The supply suffices exactly when it includes every item on at least one list. How can we replace the lists without ruling out any supply that used to suffice?

Take each old list in turn as the entire supply. Can you find a new list contained in it, possibly the same list? If every old list passes, any supply that worked still includes a new list. A failed comparison shows a loss if that supply can occur. With restricted supplies, look for an allowed one containing the old list but no new list. Only such a supply can witness a loss. For equivalence check both directions. With finitely many lists, first keep one copy of each distinct list, then strike out every list that contains a smaller one in full. Why must any equivalent collection include each remaining list if every supply is possible? Offer just the items on that list. Some list in the replacement must fit. If it omits even one item, its own supply would pass where it used to fail.

Keep a way to use each surviving combination if someone must do the work. Two ways needing the same inputs may differ in who can perform them. In B.1.2 §4.3 the lists specify what a supplier might deliver. In B.1.3 §4.5 they can specify which withdrawals together would break an argument. In each case establish what including a whole list means before comparing.

### B.1.1:5 - Archetypal Grounding (Worked Cases)

#### B.1.1:5.1 - Plant Supplier

Source graph: `PowerGrid -> Plant`.

Treating PowerGrid as an electricity supplier to Plant identifies the supply crossing. To include it in the component inventory we also need evidence about this plant’s composition. Test a separate part-whole claim under the chosen whole's identity and parthood rules; an independently admitted internal power subsystem can be both a supplier and a part.

#### B.1.1:5.2 - Digital Twin

Source graph: `DigitalTwin -> Turbine`.

Suppose the edge means “represents.” The maintenance planner can follow it from this model to the turbine it describes. For a list of replaceable turbine parts, follow the installation and assembly records for that turbine. A model of its rotor can help locate the rotor’s item number.

#### B.1.1:5.3 - Work Plan And Work Occurrence

Source graph: `Prep -> Weld -> Paint`.

The shop foreman needs to know whether this bracket can go to paint. In the routing sheet the arrow means that welding must precede painting. Suppose the route releases the bracket to paint on completion of welding and accepts the welder’s entry as confirmation. With that entry for this bracket the foreman can send it on. In an execution view, link the dated entries to the work they report.

**Change the route.** Suppose the welding station also translates the job's colour code into a mixing recipe. A supplier now delivers welded brackets with the code alone. The shop no longer has its welding station. The shop can translate between two recipe formats in either direction. Suppose these conversions are all it has. Can it start mixing? Neither conversion gives it the first recipe. Secure a recipe for this job or a way to derive it from the code. A supplied recipe can cover today's order. A translation from codes can serve new orders throughout its range.

### B.1.1:6 - Bias-Annotation

| Bias risk | Failure | Mitigation |
| --- | --- | --- |
| Graph as ontology | A graph node or edge is treated as the represented object or relation. | Recover the dependency structure and the relations, then use the patterns that define or test them before graph expression. |
| One-edge-fits-all | `depends on` hides several contributions. | Separate them under §4.3. Could one disappear while another remains? |
| External influence as parthood | Supply, measurement, teaching, source use or control is drawn as a component. | Establish what crosses the boundary and test parthood separately. |
| Design-description and run-occurrence collapse | A planned dependency graph is treated as evidence of performed work. | Separate design description, work occurrence, and evidence relations. |

### B.1.1:7 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-B1.1-1` | The selected participants, relations and any transfer from a representation support the stated conclusion. For a proposed arrangement the result identifies its assumptions. For an actual-dependency claim the relevant relations are established. |
| `CC-B1.1-2` | Graph, matrix, table and diagram wording distinguishes a representation from the organization it represents. When the receiving claim selects the representation's organization as a U.Structure, identify that separate organization by the four A.22 discriminators. |
| `CC-B1.1-3` | Part-whole edges use A.14 and C.13 discipline. |
| `CC-B1.1-4` | Boundary-crossing, transformation, evidence, source-use, publication-use, and representation relations are not recast as parthood. |
| `CC-B1.1-5` | Design description, run occurrence, and evidence are not mixed; the record names their separate patterns and uses a DesignRunTag or equivalent scope discipline when needed. |
| `CC-B1.1-6` | Graph checks are interpreted only through the selected relation's defining or testing rule. Use C.29 when a mathematical representation-choice, transfer or reliance question remains unresolved. |

### B.1.1:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| DependencyGraph as ontology | The graph is treated as the thing being built. | Check what the line stands for against the design or the assembly, or follow the work it depicts. Use §4.2 for the inference from the graph and §4.3 for the relation you find. |
| External supplier as part | Drawing a supplier inside the product is used to justify parthood. | Apply §4.3. To unpack contract wording use `A.6.C`. |
| Mapping as parthood | A model, dashboard or digital twin is counted as a part solely because it represents the asset. | Recover the representation, publication, architecture-description or evidence relation. Check any parthood claim separately (§4.3). |
| Order as component | A subsequent step is represented as a component of an earlier step. | Use the pattern that defines the order, method, description, or Work-occurrence claim. |
| Acyclicity as adequacy | The graph has no cycles, so the model is accepted. | Check whether the selected relation is grounded and whether graph checks answer the current concern. |

### B.1.1:9 - Consequences

To find out what a change leaves possible, try to build the required results using the remaining inputs and operations (§4.4). Preserving a particular result can be easier than replacing each operation throughout its range. The same representation can support several checks when users can recover the relation meant in each. To explain what the whole depends on, show these meanings in the diagram or alongside it. The cost may include separate views, a C.29 comparison or investigation of a previously hidden supplier.

### B.1.1:10 - Rationale

The same path may carry permission to proceed and material for the next operation. Changing one can leave the other necessary. Reconstructing the production of that material tests the claim about the whole.

### B.1.1:11 - SoTA-Echoing

A graph can settle reachability along its edges. To infer supply or parthood in §5.1, recover the relation itself. A.14 §4 and C.13 §4.1 supply the part and collection criteria. A.22 §4.1 identifies the selected organization. Recheck the correspondence if the relation or use changes.

For §4.4 adapt the implication test in [Maier, *The Theory of Relational Databases*, §5.1, Lemma 5.1 and Algorithm 5.1](https://www.inf.fu-berlin.de/lehre/SS10/DBS-Intro/Reader/MAIER/C05.pdf#page=2). One direction of the comparison suffices to preserve results. Knowing that some attributes determine another leaves open how to obtain its value. Establish the executable operation separately.

### B.1.1:12 - Relations

- **Builds on:** `B.1`, `A.1`, `A.14`, and `C.13`.
- **Coordinates with:** `A.15.1` for work occurrence, `B.1.4` for contextual and temporal aggregation, `C.29` for graph as mathematical lens, `A.22` and `C.30` for selected structure and architecture, `C.30.AD` and `C.30.AD.BA` for architecture description and digital-twin cases.
- **Can contribute evidence to:** `B.2` when dependency evidence bears on a consequential question about retaining or reidentifying the whole.

### B.1.1:End
