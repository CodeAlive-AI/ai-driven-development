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

**First useful move.** Start with the question about the whole or its parts and the evidence already available. An accepted measurement of the identified whole can settle a question about its value. If the answer depends on constituents or their arrangement, distinguish part-whole construction, collection membership and grounding the collection as a whole. For other meanings of composition use §4.2.

**What this buys.** You can explain which change to a part or connection would change what the whole can do. For instance, a list of available performers can hide a missing interaction. A successful joint performance can hide a contribution you will lose at handover.

**Not this pattern when.**

- If the question is the local relation word, use `A.14`.
- If the question is constructive part-whole grounding, use `C.13`.
- Use `B.3.5` if the Working-Model assurance profile is prescribed for this claim or has been selected by someone entitled to choose it.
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

What must we establish about the whole? If we have to infer it from the parts, which of their contributions can occur together? Which effects follow from the connections between them?

#### B.1:4.1 - Holon Aggregation Claim Frame

Start with the claim about the whole. Locate the result or property it concerns. If the answer depends on how the whole is made up, start where that result is used or that property is measured or defined. Follow the work, design or argument back to what the contributors supply there. Consider what would happen if a contribution were missing or a connection changed. What could still supply the result? Check the combinations under §4.4. Check under §4.2 which contributors are parts and which supply something from outside. Use the following entries to record the grounds you need.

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

Keep the qualifications that can change the claim or its use. Start with the evidence for the whole. If it settles the question in the relevant conditions, no further decomposition is needed for that purpose.

**Which details must the model retain?** Hold fixed everything the proposed description tells you. Vary the arrangement in ways the work permits. If two arrangements fit the description and require different answers, find the first omitted relation that could distinguish them. Add it or obtain a bound that settles the choice. For an exact answer, show why every permitted change hidden by the simpler account preserves that answer. If one suitable course suffices, look for one that works across all arrangements the chooser cannot distinguish in time (§4.4, A.22 §1). A rule can do this for a whole class at once (§4.4).

A description may suffice for one use and omit what another requires (§5.1). When the history of construction matters, identify the prescribed Method and the assembly Work independently. Use a record for the arrangement and time it documents.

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

A dated Work can have temporal or operational parts under A.15.1. Establish each occurrence independently of the Method's composition. C.27.TA states timing, C.27 assesses what it supports, B.1.4 combines order or temporal relations and B.1.6 combines resources. To compose effects, establish their relation and rule of composition. Neither these calculations nor a role assignment establish Work parthood.


#### B.1:4.4 - Use mathematical and other representations

Before using Γ notation or another representation, name the object and selected relation. If you inherit a graph or calculation, trace a line or term back to how it was drawn or measured and forward to what the user infers. Check the proposed connection against the assembly, its design or evidence of operation, as the claim requires. If a line could show either a planned supply or an actual transfer, keep the latter open until you have evidence of delivery. A mathematical lens can then expose a property of the represented arrangement. A graph can represent dependencies, a construction can express parthood established under A.14 and C.13, and a calculation can check an invariant or a conservative bound. A factorization alone establishes no parthood for roles, Methods or Work. A notation confers no new U-kind. Ground the rule of composition in the subject. For an unresolved question of mathematical representation, transfer or reliance, use C.29.

**Infer across the composition scales the question needs.** Name the whole and the characteristic you want to explain. Where its value matters to someone using the whole, follow their work to the point where a different value would help or hinder them. Trace the value you want to explain back to the parts and their interactions. Include changes in what one part can supply when another acts. For an existing whole, use its established constitution. For a proposed assembly, identify the parts, their intended arrangement and the conditions stipulated in the design. Report the consequence as conditional until evidence of realization warrants an actual-system claim. For a system this can be an interaction between components. For an episteme, B.1.3 traces a joint conclusion to the claims, meanings and sources being combined. For a method, B.1.5 identifies which Methods are constituents, what they contribute and how to establish whether they can jointly produce or sustain the intended result with the inputs and time available. One constituent may supply a result to the next. Several may supply one result together without a prescribed order. For an occurrence of work, A.15.1 and B.1.5.EW distinguish its actual constituent work from work elsewhere that supplies a result. C.20 identifies what joins reusable practice and knowledge in one discipline.

**From the parts to the whole.** Follow what each part supplies to the point at which the contributions combine. Use the governing process, agreement or inference to derive how they combine. For a flow, for instance, account for what returns or accumulates before treating a sum of discharges as the delivery rate. Which inputs refer to the same occurrence, resource or population? In a total of distinct occurrences count a shared performance once. To assess what that performance achieved, check each use it could serve and each promise, assignment or rule it could help satisfy. When a contribution is consumed, allow for what remains available to the others. Follow interactions that change what a part can deliver. An intermediate assembly needs its own analysis only where the rule for the whole leaves that dependence open.

**What follows from incomplete information?** Find the combinations consistent with the arrangement and evidence. If none fits, resolve the conflict before drawing a conclusion. Otherwise apply the rule to those combinations or bound the results together. For a guarantee, state the claim about the whole and the range of situations it covers. Take any limit from the rule or agreement that sets it, derive it from the intended use or identify it as a target under consideration. Check the claim for every combination that can arise in that range. One attainable violation defeats it. An interval that straddles the limit leaves the guarantee open unless you can establish an attainable violation or a tighter bound. When the same contribution can enter several totals, recover the possible overlaps. For two finite sets counted on the same basis, the sum of the counts includes their intersection twice. Subtract the overlap once for the union. The overlap lies between zero and the smaller count, so the union lies between the larger count and the sum. Other constraints can narrow that range. Could learning the overlap change the requested finding, the decision or its grounds ([§5.2](01-b-1---holon-aggregation-and-part-whole-construction.md#b152---evidence-corpus))?

**From the whole back to the parts.** For an observed result, retain combinations that could have produced it. Attribute a necessary contribution only if all of them require it. For a design, keep arrangements that can deliver the required result under the specified conditions. To promise that result, establish how to choose and carry out an arrangement with what will be known in time (C.43 §§4.2–4.3). What does fixing one part or connection then require of the rest? An option for each part taken from a different workable arrangement can give an impossible combination. Before assigning the choices separately, establish that they will still fit together or agree how the participants will coordinate them (C.32.LCA §4.4).

**When this whole is itself a part, what can change inside it?** Take two ways to obtain the same contribution. Put each into the same larger assembly. Would either change what the other parts can do together? Look for a shared resource, a timing condition or a requirement to keep this very part. A difference can matter even when today's result is unchanged. Use the [construction rule for the larger whole](../05-part-a---kernel-architecture-cluster/02-a-1---recognize-a-whole-with-parts.md#a1421---how-do-i-find-the-whole) to establish what belongs to it and [derive the conditions on replacements](../09-part-c---kernel-extension-specifications/75-c-31---modularity-and-reusable-structure-characteristics.md#c31411---which-choices-can-remain-independent) from the uses that must remain possible.

**Whose capability survives a handover?** Separate what each participant received ready for use from what they produced. Remove the departing participant’s future contributions, including any decisions they made about what the others would see (§5.2). Keep what will still be available. Starting there, can the remaining team supply the missing contributions in time, obtain them elsewhere or reach the result without them? Follow the dependencies through the next use (B.1.1 §4.4). To assess independent revision, start before the first choice the team must make for itself. For a collective, establish the acting system (A.1, A.15) and its capability under those conditions (A.2.2 §§2.1, 8). To attribute a past choice, recover who could still choose and what they actually used (A.22 §4.5).

When you assert an actual encompassing whole, identify its obtaining part relation. A.1:4.2 gives the separate constructive test for possible participation in a larger assembly.

**Keep the question fixed when comparing abstractions.** A model of the complete assembly can be more or less abstract for the same question. Compare the feasible answers that each model admits under the same interpretation. Under B.5.MR a strict refinement admits at least one answer. Each answer it permits satisfies the earlier claims under the stated correspondence. The refinement excludes at least one previously admitted answer. If models answer different questions, explain how their results fit together for the receiving use. Identify the result each model must supply, check whether the results can hold together and apply the rule that connects them to the required judgement ([§5.1](01-b-1---holon-aggregation-and-part-whole-construction.md#b151---pump-skid)).

#### B.1:4.5 - Consider explanations within the existing whole

First ask whether the gain survives comparison on the same basis. Could a change of measurement, source, publication or representation account for it? Then hold the identity of the whole fixed. Follow changes in the parts, their connections, the methods and who actually did the work. Derive what each proposed explanation would change in the result. Where two fit, look for evidence on a connection on which they disagree.

If a supported explanation is sufficient for the receiving use, keep the existing whole and stop. Use B.2 when changed facts leave a consequential question about whether that whole remains sufficient or a new whole is required; retain an unresolved comparison when its deciding grounds are missing.

### B.1:5 - Archetypal Grounding (Worked Cases)

#### B.1:5.1 - Pump Skid

A pump skid can be a `U.System` holon whose parts include pumps, valves, controller, frame, and connectors.

B.1 recovers the holon aggregation claim. A.14 names component or portion relations. C.13 gives constructional grounding. C.16 carries characteristics of the whole such as maximum flow or pressure envelope. A drawn graph represents the selected dependencies or other structure of the skid.

Moving the pump on the skid preserves the assembled mass but can change the load at each support. If dispatch depends on a limit on gross mass, compare the certified mass of this assembly with that limit (§4.1). For lifting, use a certified load or applicable bound at each lifting point if that settles the comparison. Otherwise locate components and supports. Apply the force and moment balances for the specified conditions. If several load distributions fit, use a sufficient bound or obtain the support characteristics or measurements needed to decide. For a range of layouts, use load bounds first. Distinguish layouts that could require different lifting decisions. The model of mass distribution helps predict the loads. The support specifications give the loads the supports can carry. A precise answer to either question still leaves the comparison in [§4.4](01-b-1---holon-aggregation-and-part-whole-construction.md#b144---use-mathematical-and-other-representations) to be made for the same layout.

#### B.1:5.2 - Evidence Corpus

A corpus can be a collection under its own inclusion rule and a C.13 set account. This alone does not make it a holon. Treat an integrated claim-bearing corpus as a whole only after all six A.1 matters pass, including constructive part relations, assembly, a composition-grounded whole characteristic, and possible participation in a larger assembly. Coverage, source freshness and evidential diversity can already describe the collection. To see what integrating claims adds, ask what a reader can establish from their connection. Suppose two studies report 20 and 30 distinct visitors to two exhibitions. Did any of them attend both? Check how each study identifies a visitor and whether both count distinct people over the period in question. A claim linking the two populations can narrow the joint conclusion without changing either reported count. Here we assume comparable counts. By [§4.4](01-b-1---holon-aggregation-and-part-whole-construction.md#b144---use-mathematical-and-other-representations), the number who visited at least one is 50 less the number who visited both. It ranges from 30 to 50 if every overlap is possible. A target of at least 30 is already met. A target of 40 is met exactly when at most 10 attended both. A source establishing no overlap settles the total at 50. Recognition of the synthesis as a holon also requires the other A.1 conditions.

The corpus does not become an acting system. A review board, running review tool, or research team may instead be admitted as a System. If the current claim says only that it takes part in ordinary review or analysis, state the participation relation and stop there.

If it says that the System performed admitted `U.Work`, recover that performer's A.13 core and independently admit the Work under A.15.1. Add F.6 afterward only when the B.1 claim also needs assignment-bound attribution.

A short B.1 sentence may omit an unused assignment identifier only when every relation it consumes remains recoverable. A local kind and a separate System-classification judgment remain independently optional. The corpus may be an episteme or publication-side object under its subject patterns.

**For example, can the team test the next version?** A supplier chose boundary cases and supplied the expected answers. The team ran the tests. Now suppose the rule changes to include the boundary value it used to exclude. Find out who learns of the revision and who changes the expected answer. For revision, the changed rule yields the new answer at the boundary. The team's choice of tests is a separate question. Look for an earlier revision with the same scope for independent choice. Only if its evidence leaves that question open and the answer matters now, give the team the revised rule and leave it to choose the tests and expected answers. If finding the applicable rule matters too, start before that choice. A run with the updated tests already supplied can show execution while leaving the team's ability to revise them open.

#### B.1:5.3 - Method With Steps

An instruction to inspect the workpiece specifies a check. To include inspection in the Method, trace what its finding contributes to the prescribed result and check the rule for composing the Method (B.1.5, B.1.5.CM). To establish that this workpiece was inspected, check the job record under A.15.1.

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
| `CC-B1-1` | The result answers the question at its required scope. Identify the claim under §4.2. When choosing the composition or its model, show how the contributions can occur together, how the answer follows and which changes could invalidate it. |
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
| Graph as structure | A diagram or graph is treated as the part-whole structure. | Trace a line back to its source and check the connection in the assembly (§4.4). Name the selected structure and relation pattern. Keep the graph as representation or math lens. |
| Method as work | A method decomposition is used as evidence that work occurred. | Use A.15.1 for performed-work occurrence and evidence. |
| Collection as acting whole | A list or pool decides, acts or bears responsibility. | Apply the distinction in §6. A system-role kind, assignment, Method or Work alone cannot establish responsibility. |
| Emergence by narrative | “More than the sum” replaces analysis. | Try §4.5 before proposing another whole. |

### B.1:9 - Consequences

Trace a proposed change to a part or connection through the contributions that can occur together (§4.4). This can show what the whole would gain or lose, even when a summary of its parts stays the same. One notation can serve several claims about parts, roles, Methods and Work. Establish what each expression means and test the relations needed for the intended use. Use §4.5 to decide whether to reconsider the whole itself.

### B.1:10 - Rationale

An inference from constituents to a whole relies on accepted part-whole relations, constructional grounding, and the applicable subject patterns. This supports reasoning across different kinds of objects while retaining their own admission and relation rules.

A graph, algebra, tuple, matrix or embedding can support analysis once the practitioner knows which structure or relation it represents (§4.4).

### B.1:11 - SoTA-Echoing

For the question "does a collection-level calculation warrant treating the collection as a holon?", B.1 uses A.1:4.2's recognition criterion, A.14:4's distinction between belonging and parthood, and C.13:4.1's construction accounts. A collection account and a holon account support different claims; use the lighter account when it supplies the receiving result.

The corpus in §5.2 admits a coverage or diversity assessment as a collection. A correct aggregate alone supplies neither constructive part relations nor assembly. For a holon claim apply all six A.1 tests (§§4.1–4.2). In the pump-skid illustration the component relations and assembly are given as premises.

This conceptual comparison settles which account these FPF claims require and states the additional construction and recognition burden for a holon claim. It does not rank external ontology or engineering methods. Reopen the choice of account when the receiving claim, construction facts or applicable identity criterion changes.

### B.1:12 - Relations

- **Builds on:** `A.1` for holon recognition, `A.14` for relation vocabulary, and `C.13` for constructional grounding. Use `B.3.5` for Working-Model assurance grounding when that profile is prescribed for the claim or someone entitled to choose it has done so.
- **Coordinates with:** `B.1.3` for a joint inference from claims and sources, `B.1.5` for deciding which Methods constitute a whole and `B.1.5.CM` for devising it, `A.15`, `A.15.1` and `A.15.2` for enactment, performed work and plans, `A.22` and `C.30` for selected structure and architecture, `C.16` for characteristics of the whole, `C.29` for mathematical lenses, and `B.2` for whole reidentification.
- **Refined by:** `B.1.1`, `B.1.2`, `B.1.4`, and `B.1.6` for selected dependency, system aggregation, contextual-temporal aggregation, and work-resource aggregation cases.

### B.1:End
