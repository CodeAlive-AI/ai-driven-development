## B.1 - Holon Aggregation and Part-Whole Construction

> **Type:** Part B holonic construction pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is marked informative

### B.1:0 - Use This When

Use this pattern to decide what several objects form together and what you can infer from their arrangement. Which claim about the whole needs the parts, the rule for belonging to a collection or a particular way of combining their contributions?

Typical moments:

- a product, research paper, or collection is discussed as a whole;
- a dashboard rolls part measurements into a characteristic of the whole;
- a team calls a role arrangement, method structure, or graph a decomposition, and its part-whole meaning is unclear;
- a collection needs characteristics of the whole without becoming an acting collective system;
- an aggregation claim is being used for architecture, assurance, evidence, or MHT reasoning.

**First useful move.** Start with the decision and the evidence already available. An accepted measurement of the identified whole can settle a question about its value. If the answer depends on constituents or their arrangement, distinguish part-whole construction, collection membership and grounding the collection as a whole. For other meanings of composition use §4.2.

**What this buys.** You can explain which change to a part or connection would change what the whole can do. For instance, a list of available performers can hide a missing interaction. A successful joint performance can hide a contribution you will lose at handover.

**Not this pattern when.**

- If the question is the local relation word, use `A.14`.
- If the question is constructive part-whole grounding, use `C.13`.
- If a publication choice or named current requirement elects the Working-Model assurance profile for the relation claim, use `B.3.5`.
- For unresolved uses of “role” start with `E.10.ROLE`. For a relation among local system-role kinds use `A.2.7`. See §4.2 for classification, assignment, participation, Method structure and mathematical representation.
- If the question is performed-work occurrence parts, use `A.15.1`.
- If the question is whole reidentification or emergence-family wording, use `B.2` or `B.2.P`.

### B.1:1 - Problem Frame

A claim about how a whole is constituted or what follows from that constitution needs the relevant part or collection relations. An observation or law applying to the identified whole can answer a question about its characteristic directly. Mathematical and computational representations can express or check a constitution once their correspondence with it is established.

### B.1:2 - Problem

When these distinctions are missed:

1. **Mereology and notation collapse.** A graph or algebra is treated as the part-whole structure itself.
2. **Decomposition by label.** A parameter, guard or entry in a procedure is counted as a constituent Method. A Method can itself have constituent Methods when their contributions realize its purpose or maintain its required condition under their rule of combination.
3. **Work occurrence is inferred from plan.** A method decomposition or schedule is treated as evidence that performed work had those parts.
4. **Collections become acting systems.** A list, fleet or community acquires agency or responsibility by plural naming. Establish an acting collective under A.1. For responsibility, establish the applicable predicate and its participants separately.
5. **Emergence becomes rhetoric.** A gain for the whole is explained by "synergy" or "more than the sum" without checking existing-whole explanations or B.2 whole reidentification.

### B.1:3 - Forces

| Force | Tension |
| --- | --- |
| Part-whole usefulness vs ontology explosion | FPF needs reasoning about the whole without minting a U-kind for every composed expression. |
| Constructional grounding vs math convenience | Algebra and graphs can make checks precise, but only after the ontology-side object and relation are selected. |
| Collection value vs false collective agency | Collections can have useful characteristics of the whole without becoming acting systems. |
| Method planning vs performed work | A method can guide expected decomposition; work occurrence parts require occurrence identity, timing, and evidence. |
| Emergence recognition vs ordinary repair | Some gains for the whole require B.2; many are explained inside the existing whole by ordinary part, method, measurement, or architecture repair. |

### B.1:4 - Solution

Which objects make up the whole? How does their arrangement support the claim you need to make?

#### B.1:4.1 - Holon Aggregation Claim Frame

When part-whole construction is current, recover:

```text
HolonAggregationClaim@Context:
  candidateWholeRef: U.Entity
  candidatePartRefs:
  aggregationPolicyRef?
  claimScopeRef?: U.ClaimScope
  qualificationWindowRef?
  identityOrRecognitionRule:
  partRelationRefs:
  constructionBasisRef?
  selectedStructureRef?
  wholeCharacteristicRefs?
  assuranceGroundingRef?
  neighboringNonPartRelationRefs?
  mathLensOrRepresentationRef?
```

This claim frame identifies the objects, relations, and qualifications needed to rely on the aggregation claim. Include optional fields when they change that claim or its use.

Choose the model from the condition the whole must meet. For example, the carrier’s dispatch limit in §5.1 calls for the skid’s assembled mass. The lifting engineer needs the load at each support. A layout change tests the simplification. Moving the pump leaves the mass unchanged but may alter a support reaction.

If maintenance also depends on how the skid was assembled, identify the prescribed Method and the actual assembly Work independently. Use the inspection record for the arrangement it documents. Follow each composition only as far as the decision needs it.

#### B.1:4.2 - Distinguish part-whole claims from other claims

| Source claim | Ontology-side recovery | Subject pattern |
| --- | --- | --- |
| “This object is made of these parts.” | Identify the whole, parts, part relations and construction rule. For holonhood apply all six A.1 components and the kind-specific conditions. | `A.1`, `A.14` for `ComponentOf`, `ConstituentOf`, `PortionOf`, `PhaseOf` and aspect vocabulary, `C.13` for sum, set and slice accounts. Apply `B.3.5` when its assurance profile is selected. |
| “These items belong to this collection.” | Establish the collection's own membership rule or its grounding as a whole. Neither implies `ComponentOf`. | `A.14`, `C.13`, `C.16` for a characteristic of the collection or whole. |
| “This role is combined from role factors.” | Does this concern local system-role kinds, classification, assignment, participation, naming or everyday wording? None establishes parthood by itself. | `E.10.ROLE` first, then `A.2.7` for relations among local system-role kinds or the pattern for the recovered claim. |
| "This method has steps, parameters, guards, or variants." | Method relation structure, method family, method description, or work plan; not performed work by default. | `A.3.1` for Method identity and `B.1.5` for composition. Use `B.1.5.CM` to construct a composite Method and `C.29` when a mathematical representation-choice, transfer or reliance question remains. |
| "This run contained episodes or concurrent sub-runs." | Work occurrence holarchy with timing, evidence, occurrence identity, and work-part relation. | `A.15.1`, temporal pattern, evidence-use pattern. |
| "This graph or algebraic notation represents the structure." | Mathematical or representation description of a selected structure. | `A.22` and the applicable architecture or description pattern; `C.29` when a separate mathematical representation-choice, transfer or reliance question remains unresolved. |
| "The whole shows emergence." | Check applicable explanations within the existing whole first. Use B.2 when changed facts leave a consequential question about whether that whole remains sufficient or a new whole is required. | `B.2`, `B.2.P`, or the characteristic, measurement, architecture, capability, or Work pattern. |

#### B.1:4.3 - Work Occurrence Holarchy

A dated Work can have temporal or operational parts under A.15.1. Establish each occurrence independently of the Method's composition. C.27 addresses timing, B.1.4 combines order or temporal relations and B.1.6 combines resources. To compose effects, establish their relation and rule of composition. Neither these calculations nor a role assignment establish Work parthood.


#### B.1:4.4 - Use mathematical and other representations

Before using Γ notation or another representation, name the object and selected relation. A mathematical lens can expose a property of a selected structure. A graph can represent dependencies, a construction can express parthood established under A.14 and C.13, and a calculation can check an invariant or a conservative bound. A factorization alone establishes no parthood for roles, Methods or Work. A notation confers no new U-kind. Ground the rule of composition in the subject. For an unresolved question of mathematical representation, transfer or reliance, use C.29.

**Infer across the composition scales the question needs.** Name the whole, the characteristic under investigation and the constituent conditions on which the answer depends. For an existing whole, use its established constitution. For a proposed assembly, identify the parts, their intended arrangement and the conditions stipulated in the design. Report the consequence as conditional until evidence of realization warrants an actual-system claim. For a system this can be an interaction between components. For an episteme, B.1.3 traces a joint conclusion to the claims, meanings and sources being combined. For a method, B.1.5 identifies which Methods are constituents, what they contribute and under which conditions their organization can achieve the intended result or maintain a required condition. One constituent may supply a result to the next. Several may jointly satisfy a requirement without a prescribed order. For an occurrence of work, A.15.1 and B.1.5.EW distinguish its actual constituent work from work elsewhere that supplies a result. C.20 identifies what joins reusable practice and knowledge in one discipline.

**What carries the inference across scales?** Apply an established rule to known values. To test sensitivity, vary a condition. Can the whole still behave as before? Does it retain its identity? In the reverse direction, an observed result constrains the possible arrangements. A prescribed result constrains design. For instance, a mass budget can leave several allocations open.

A law covering the full range can carry the inference in one step. Where an intermediate arrangement matters, establish its contribution. On the skid in §5.1, swapping two masses can preserve the total and change the loads on the supports.

**Whose capability will survive a change?** What did each participant receive ready for use? For instance, could the team test the next version (§5.2)? Follow each dependency back to a contribution at risk. Could the remaining team produce it, obtain it another way or succeed without it? Trace how the team would put the contributions together (B.1.1 §4.4). For a collective, establish the acting system (A.1, A.15) and its capability under those conditions (A.2.2 §§2.1, 8). To attribute a past choice, recover who could still choose and what they actually used (A.22 §4.5).

When you assert an actual encompassing whole, identify its obtaining part relation. A.1:4.2 gives the separate constructive test for possible participation in a larger assembly.

**Keep the question fixed when comparing abstractions.** A model of the complete assembly can be more or less abstract for the same question. Compare the feasible answers that each model admits under the same interpretation. Under B.5.MR a strict refinement preserves the earlier requirements, admits at least one answer and excludes at least one previously admitted answer. If models answer different questions, explain how their results fit together for the receiving use, such as the mass distribution of this skid and the loads its particular supports can carry.

#### B.1:4.5 - Consider explanations within the existing whole

Could better parts, a corrected part relation, improved measurement or a change of functional or architectural structure explain the gain? Check also the role or Method relations, the evidence for performed Work and any correction to the source, publication or representation.

If a supported explanation is sufficient for the receiving use, keep the existing whole and stop. Use B.2 when changed facts leave a consequential question about whether that whole remains sufficient or a new whole is required; retain an unresolved comparison when its deciding grounds are missing.

### B.1:5 - Archetypal Grounding (Worked Cases)

#### B.1:5.1 - Pump Skid

A pump skid can be a `U.System` holon whose parts include pumps, valves, controller, frame, and connectors.

B.1 recovers the holon aggregation claim. A.14 names component or portion relations. C.13 gives constructional grounding. C.16 carries characteristics of the whole such as maximum flow or pressure envelope. A drawn graph represents the selected dependencies or other structure of the skid.

A certified gross mass can settle the dispatch condition in §4.1. A certified load or applicable bound for each lifting point can settle a question about those loads. Otherwise locate the components and supports on the assembly drawing. Apply load balance under the specified conditions to find or bound the support reactions. If the assignment is to design a lifting assessment for a range of layouts, start from the permitted support arrangements and required decisions, then choose the measurements or bounds that distinguish the consequential layouts.

#### B.1:5.2 - Evidence Corpus

A corpus can be a collection under its own inclusion rule and a C.13 set account. This alone does not make it a holon. Treat an integrated claim-bearing corpus as a whole only after all six A.1 matters pass, including constructive part relations, assembly, a composition-grounded whole characteristic, and possible participation in a larger assembly. Coverage, source freshness and evidential diversity can already describe the collection. To see what integrating claims adds, ask what a reader can establish from their connection. Suppose two studies report 20 and 30 distinct visitors to two exhibitions. An editor who knows only those counts cannot tell how many people visited at least one exhibition. If a third source establishes that nobody visited both, a synthesis can establish the total of 50 for the two exhibitions. That inference uses a relation between the two sets of visitors. Recognition of the synthesis as a holon also requires the other A.1 conditions.

The corpus does not become an acting system. A review board, running review tool, or research team may instead be admitted as a System. If the current claim says only that it takes part in ordinary review or analysis, state the participation relation and stop there.

If it says that the System performed admitted `U.Work`, recover that performer's A.13 core and independently admit the Work under A.15.1. Add F.6 afterward only when the B.1 claim also needs assignment-bound attribution.

A short B.1 sentence may omit an unused assignment identifier only when every relation it consumes remains recoverable. A local kind and a separate System-classification judgment remain independently optional. The corpus may be an episteme or publication-side object under its subject patterns.

**For example, can the team test the next version?** A supplier chose boundary cases and supplied the expected answers. The team ran the tests. Now change the requirement to include the boundary value it used to exclude. Who obtains the new requirement? Who changes the expected answer? To examine the revision, supply the new requirement while leaving the team to choose the tests and expected answers. If finding the applicable requirement matters too, start before that choice. A run with the updated tests already supplied can show execution while leaving the team's ability to revise them open.

#### B.1:5.3 - Method With Steps

For the steps a machining method prescribes, use B.1.5. For the operations completed on this workpiece, use the job record and A.15.1. B.1.5.CM develops the step organization from the required result.

### B.1:6 - Bias-Annotation

| Bias risk | Failure | Mitigation |
| --- | --- | --- |
| Apparatus as ontology | A user infers the object kind from the form of a graph or other representation. | Recover the holon, relation, selected structure, and mathematical-lens use separately. |
| Decomposition as parthood | Source “role” factors, method steps, phases, or work episodes are treated as holonic parts by label. | Use `E.10.ROLE` when the role wording is unresolved, then the pattern for the recovered relation; use the Method, temporal, Work, or part-whole pattern for the other claims. |
| Collection as acting whole | A set, list, batch, fleet, or community receives agency or responsibility by plural naming. | Recover who or what belongs under the collection's own rule and the collection account, or admit the collective System under A.1. State responsibility separately by naming its predicate, participants, applicability, and occurrence identity; if no pattern or rule defines the needed claim, return that gap. |
| Emergence rhetoric | "More than the sum" replaces existing-whole explanation. | Check applicable existing-whole explanations; use B.2 only for a consequential question that remains about keeping or reidentifying that whole. |

### B.1:7 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-B1-1` | The result answers the question at its required scope. Identify the claim under §4.2. When choosing the composition or its model, explain which distinctions can change that answer and how the selected relations support it. |
| `CC-B1-2` | Part-whole claims name the whole and part participants, identity or recognition rule, part relation, constructional predicate and its defining pattern, plus any aggregation policy, selected structure, ClaimScope, or qualification window that changes the claim. |
| `CC-B1-3` | A.14 defines the relation vocabulary used here; C.13 defines the construction accounts. |
| `CC-B1-4` | Relations among local system-role kinds, classifications, assignments, participation relations, and Method relation structures are not treated as holonic parts merely because a label, graph, algebra, or naming convention composes them. `A.2.7` is used only for the first of those branches. |
| `CC-B1-5` | Performed work occurrence parts require A.15.1. |
| `CC-B1-6` | Mathematical and representation apparatus is named as lens or expression, not as ontology by spelling. |
| `CC-B1-7` | B.2 is selected when changed facts leave a consequential existing-whole versus new-whole question. A sufficient existing-whole explanation ends that inquiry; missing deciding grounds leave the comparison unresolved. |


### B.1:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Gamma as head ontology | Γ is treated as the thing that makes all wholes. | Recover the ontology-side claim first; use Γ only as constructional or mathematical apparatus when selected. |
| Graph as structure | A diagram or graph is treated as the part-whole structure. | Name the selected structure and relation pattern; keep the graph as representation or math lens. |
| Method as work | A method decomposition is used as evidence that work occurred. | Use A.15.1 for performed-work occurrence and evidence. |
| Collection as acting whole | A list or pool decides, acts or bears responsibility. | Apply the distinction in §6. A system-role kind, assignment, Method or Work alone cannot establish responsibility. |
| Emergence by narrative | “More than the sum” replaces analysis. | Try §4.5 before proposing another whole. |

### B.1:9 - Consequences

One notation can serve several grounded claims without confusing parts, roles, Methods and Work. The cost is establishing what each expression means and testing the relations needed for the intended use. Section 4.5 limits when to reconsider the whole itself.

### B.1:10 - Rationale

An inference from constituents to a whole relies on accepted part-whole relations, constructional grounding, and the applicable subject patterns. This supports reasoning across different kinds of objects while retaining their own admission and relation rules.

A graph, algebra, tuple, matrix or embedding can support analysis once the practitioner knows which structure or relation it represents (§4.4).

### B.1:11 - SoTA-Echoing

For the question "does a collection-level calculation warrant treating the collection as a holon?", B.1 uses A.1:4.2's recognition criterion, A.14:4's distinction between belonging and parthood, and C.13:4.1's construction accounts. A collection account and a holon account support different claims; use the lighter account when it supplies the receiving result.

The corpus in B.1:5.2 makes the comparison concrete. Its coverage or diversity can be assessed under the collection's inclusion and characteristic rules while constructive part relations and assembly remain unestablished. Those same collection facts remain insufficient for a holon claim under A.1, even if the aggregate value is correct. B.1:4.1–4.2 therefore preserve the collection result and require the six constructive components and kind-specific conditions for the stronger holon claim. In the pump-skid case, independently grounded component relations and assembly supply the corresponding part-whole basis.

This conceptual comparison settles which account these FPF claims require and states the additional construction and recognition burden for a holon claim. It does not rank external ontology or engineering methods. Reopen the choice of account when the receiving claim, construction facts or applicable identity criterion changes.

### B.1:12 - Relations

- **Builds on:** `A.1` for holon recognition, `A.14` for relation vocabulary, and `C.13` for constructional grounding. Use `B.3.5` for Working-Model assurance grounding when a publication choice or named current requirement elects that profile.
- **Coordinates with:** `A.15` and `A.15.1` for method and work, `A.22` and `C.30` for selected structure and architecture, `C.16` for characteristics of the whole, `C.29` for mathematical lenses, and `B.2` for whole reidentification.
- **Refined by:** `B.1.1`, `B.1.2`, `B.1.4`, and `B.1.6` for selected dependency, system aggregation, contextual-temporal aggregation, and work-resource aggregation cases.

### B.1:End
