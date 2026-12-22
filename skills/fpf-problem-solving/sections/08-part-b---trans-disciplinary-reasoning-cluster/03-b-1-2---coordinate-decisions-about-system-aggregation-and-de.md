## B.1.2 - Coordinate Decisions About System Aggregation and Delimitation

> **Type:** Part B holonic construction pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is marked informative

### B.1.2:0 - Use This When

Use this pattern when you need several relations to decide what belongs to a system, where its boundary lies or what the assembly can do. Use A.1 if the machine, building or organization still needs recognition as a `U.System`.

**First useful move.** Start from the decision and the system or proposed assembly it concerns. Follow its use outward when the enclosing arrangement can change that decision, and inward when two possible internal arrangements give different answers. For example, could a change in who selects what a supplier delivers change what the receiving team can guarantee, even with the same equipment and staff?

**What goes wrong if missed.** A reader may infer components from placement in a diagram, treat a function as a physical part or attribute the supplier's contribution to the team.

**What this buys.** Decide which constituents form the assembly, which relations cross its boundary and which conclusions about the whole their combination supports.

**Not this pattern when.**

- If the only open question is whether an entity qualifies as a `U.System`, use `A.1`.
- If one part-whole relation is the question, use `A.14` and its specialization.
- If constructive assembly grounding is the question, use `C.13`.
- If the question is a functional claim, use its behavior or realization predicate; use `A.6.F` when the function wording is unresolved and `C.30.ASV` when architecture-view conformance is needed.
- If bearer allocation or parthood is the question, use the allocation or part-relation pattern; use `A.6.M` only when module or interface wording needs repair.
- If a mathematical aggregation lens is the question, use `C.29`.
- For the system-of-interest role in an extended enterprise or the system-in-hand for local investigation or change, use `A.1.STM` and `A.1.SCR`. For a technical system-role assignment, Work, transformation, service or access, evidence, description, or publication, use its subject pattern.

### B.1.2:1 - Problem Frame

B.1.2 specializes B.1 for system holons. Each relation retains its defining pattern.

Keep the following meanings separate when identifying the whole:

1. **The system whole.** For an existing system whose identity matters, establish it under A.1 and its identity rule. For a proposed design, identify the system to be built through its intended use, arrangement and assumptions.
2. **Its environment.** Here this means the external referents and crossing relations relevant to the stated delimitation and use. Name a surrounding medium separately when it is the subject.
3. **A containing system.** To place `S` in a larger system, establish the part-whole relation. Interaction or spatial surrounding alone leaves parthood open.
4. **System-of-interest and system-in-hand.** The system-of-interest is the product System that a named extended enterprise is organized to create, change, sustain in use or retire. The system-in-hand is the system locally being investigated or changed. Use A.1.STM:4.1 and A.1.SCR:4.7 to establish the grounds for the designation or local focus. Neither establishes System identity, environment, parthood or architecture; any technical system-role classification and assignment also needs its own grounds.
5. **Use qualification and neighboring relations.** `Context` is not one world-side container supplied by B.1.2. When claim scope, effective reference scheme, or a bounded model-use structure qualifies a use, recover that qualifier under its subject pattern. Recover any system-role assignment or other neighboring relation separately. None delimits the system, identifies its environment, or establishes containment by itself.

For a system-aggregation decision, use :4.1 to recover the identity, part, boundary, crossing or characteristic results needed by that decision. Use :4.2 only when their joint organization changes that decision.

### B.1.2:2 - Problem

When these distinctions are missed:

1. **Boundary by drawing.** A box in a diagram is accepted as system delimitation.
2. **External relations become parts.** Suppliers, grids, sensors, controllers, teachers, measuring instruments, or digital twins are placed inside the system because they interact with it.
3. **Functional and physical structures collapse.** A resistor symbol, control function, chassis function, or service label is treated as a physical component by name alone.
4. **Characteristics attributed to the whole lack grounding.** Mass, capacity, reliability, safety, throughput, assurance, or agency-like characteristics are rolled up without saying which bearers, relations, and scales support the claim.
5. **Transformation becomes containment.** A tool, teacher, actuator, script, or controller changes a holon and is then treated as its part or containing whole.
6. **Coordination record becomes ontology.** One aggregate-shaped record creates systemhood, parts, boundary, crossings, allocation, evidence, and representation instead of pointing to independently governed facts.

### B.1.2:3 - Forces

| Force | Tension |
| --- | --- |
| Engineering concreteness vs broad FPF holon scope | System aggregation must be practical for systems without making all holons systems. |
| Delimitation vs external dependency | A named use needs a system boundary while critical relations can cross it and remain external. |
| Component structure vs functional structure | Physical or organizational bearers may realize several functions, and one function may require several bearers. |
| Conservative roll-up vs redundancy | Weakest-link and conservation checks are useful, but redundancy or substitution may require B.2 whole reidentification. |
| Description vs described system | A description must preserve the distinctions needed for the decision while remaining distinguishable from the system it describes. |
| Coordination vs ownership | One decision may need many facts, but the coordinating pattern must not become the source of all those relations. |

### B.1.2:4 - Solution

Which parts, allocations or external relations could make a difference to the whole?

Use an established fact about the whole directly when it settles the decision. To compare designs, hold their common requirements fixed and follow each proposed allocation or crossing to its consequence for the intended use. You can group designs with the same relevant consequence and grounds. Establish the facts for an actual assembly. Use the rows below as needed.

#### B.1.2:4.1 - Recover Each Result Or Blocker

| Working question | Subject pattern | Result or stop |
| --- | --- | --- |
| Which whole is being considered? | `A.1` and the kind-specific recognition pattern | For a design comparison, the proposed whole, its intended use and the arrangement under consideration. For a claim about an existing `U.System`, a recognized entity or the A.1 evaluation of its six constructive components and kind-specific condition, including any unresolved basis. |
| Which constituents are parts, portions, phases, or members, and how do they assemble? | `A.14`, the part-relation specialization, and `C.13` for constructive assembly grounding | For an actual system, the obtaining part relations and assembly. For a design comparison, the proposed relations and their consequences under the stated assumptions; otherwise the missing governor, participant identity, obtaining fact, or assembly basis. |
| Which boundary matters here? | A.1 for identity, A.14 and its specialization for parts, C.13 for assembly and the pattern for each crossing | If those facts or design stipulations settle the question, stop. If the use requires a choice among boundary readings, state what it includes, excludes and preserves, for what use. Cite the C.11 `ChoiceResult` or, for a project architecture decision after synthesis, the C.32.PAD `ArchitectureDecisionRelation@Project`. For another kind of choice identify the applicable predicate, source and result. Report a missing rule as `missing-governor`. For a decision under an existing rule, distinguish missing evidence from established lack of authority. Use C.2.1 for a durable claim about the decision and its grounds. Use §4.2 for a selected structure. |
| Which relation crosses that boundary? | The pattern for supply, flow, coupling, control, measurement, evidence, publication, transformation, commitment or the other relation at issue. Use F.9 for a needed correspondence or difference between F.17 local senses across semantic contexts. | Identify the participants, predicate and actual crossing or its proposed conditions. What relation, endpoint, binding or fact remains unresolved? |
| Which function is realized by which bearer? | The behavior, realization, allocation or part pattern (§4.5) | What must the bearer do and how would the proposed allocation support that use? For an existing system establish the realization or allocation. Establish parthood separately when claimed. |
| Which characteristic of the whole is claimed? | `C.16` and `A.19`; `C.29` when a mathematical representation-choice, transfer or reliance question remains unresolved | Recover the bearer, characteristic, assignment or value, and scale, together with any threshold, aggregation or inference rule, and lens-use boundary required by the claim; identify any missing basis needed for that claim. |
| What lets us inspect the claim? | C.2.1 for the account, A.2.4 for evidence or status use, A.10 for a source-to-use question, B.3 for assurance, C.29 for a mathematical lens, E.17 for a publication face | Identify the account and the evidence, assurance, description, representation, source or publication relation needed for this use. For architecture descriptions apply their specific pattern. |

If grounds are missing, check whether the remaining possibilities support the same decision. Give that decision and its grounds when they do. Otherwise return the established contribution and identify the missing result that could change the answer.

#### B.1.2:4.2 - Select A Structure Only When The Joint Organization Matters

When a decision depends on several results together, explain how they combine for that decision. In a design comparison, the relations and constraints stipulated for each option can warrant a conditional conclusion. When the claim selects a `U.Structure` under `A.22`, identify the subject whose organization is selected. Establish its independently identified constituents, the relation occurrences that obtain for that subject, the applied constraints and the named selection-use frame with its admissible action and stop or return condition. Relations between elements of a design can be present before the designed assembly exists.

The selected structure is non-agentive. Selecting it does not establish systemhood or the relations being selected. A diagram or other representation can express the selected organization; its form alone supplies none of the four discriminators.

#### B.1.2:4.3 - Make Interface Choices About Crossing Relations

Which external contribution does the system need? What can the recipient specify and what may the provider decide? Identify the endpoints, the relation and the conditions of provision. Distinguish an obligation, a working means of fulfilling it and an actual delivery. Apply §4.1 when choosing whether to expose a crossing, give it a namespace, bring the work inside, exclude it or keep the current arrangement. Who will meet each obligation and deliver the information to the right endpoint?

**Can the recipient still secure what the job requires?** Suppose the recipient knows the job and can make just one request. Characterize the possible outcomes of each available request. Use a list for a small menu. Otherwise try the intended request first. A bound covering its entire range can establish the guarantee. A possible violating outcome defeats it. A wider estimate containing a violation may leave it open. Count items delivered together as one outcome. Include late or missing delivery where possible. Each list must be nonempty.

Mark the outcomes that meet the job's requirement. Can the recipient choose a request whose entire list is marked? A possible outcome known to fail defeats that request’s guarantee. An unresolved outcome leaves it open unless another ground settles it. To compare arrangements across all such jobs, apply B.1.1 §4.4. For each old request find a new one whose possible outcomes are all on the old list. If none works, a job accepting exactly the old list exposes the loss. Check whether that job matters here.

**How many requests must the service distinguish?** With a finite menu and every set of acceptable outcomes possible, retain one request per distinct minimal list. This is the least number that keeps exactly those guarantees (B.1.1 §4.4). If the supplier can already tell which job it is, check whether the same request still has the same possible outcomes across jobs.

**Example.** A team can order one executable test, choosing input 9 or 10. Each test includes an independently derived expected answer. Under a new agreement the team can still order one test, but the supplier chooses the input. Either test may still arrive and either will exercise the runner. Of these two inputs, only 10 distinguishes the rule “accept 10 and above” from “accept strictly above 10”. The team can no longer count on getting the test at 10. To secure either input on demand, the service must distinguish two requests, one for each input. Restoring the team's right and means to specify the input restores the choice without changing the parts of either system.

**Back to the decision.** The comparison holds for fixed sets of possible outcomes per request and requirements on the outcome alone. For a sequence of requests, follow how each response affects the next choice (B.1.5.RS §4.3). To assess the recipient's own ability, identify which choices it must make without supplied answers (A.2.2 §2.1). To credit actual work, follow who chose the rule, what was ordered and delivered, and who used the result (A.22 §4.5).

#### B.1.2:4.4 - Characteristics of the Whole

Infer a characteristic of the system from those of its constituents only after the bearer, characteristic relation or assignment, scale, and aggregation or inference rule are selected under their subject patterns.

Useful families include:

- additive quantities such as mass, cost, energy stock, or material amount;
- limiting quantities such as pressure rating, weakest connector, safety class, or availability bottleneck;
- logical or capability claims such as emergency-stop availability or vulnerability exposure;
- architecture characteristics that depend on selected structure.

Use C.16 and A.19 for the characteristic, scale and aggregation rule. Retain the assumptions, correspondence and limits of any mathematical lens (C.29). For capability, check the whole's coordinated performance conditions (A.2.2 §8). Reconsider whole identity under B.2 only if changed facts leave that question open and consequential.

#### B.1.2:4.5 - Functional Elements And Bearers

A functional element in a functional view is not automatically a system part. Recover the functional claim and its intended behavior, the bearer under its kind and identity rule, the independently established realization or allocation relation, and any obtaining parthood relation. C.2.1 identifies a claim episteme when one must be cited; C.30.ASV qualifies an architecture structural view when that is the use.

Use A.6.F only to resolve an unclear function expression and A.6.M only to resolve module or interface wording. Neither pattern admits the bearer or establishes allocation or parthood. One bearer can realize several functions and one function can require several bearers when the domain relations support those claims.

### B.1.2:5 - Archetypal Grounding (Worked Cases)

#### B.1.2:5.1 - Pump Skid

Suppose inspection and assembly records establish the complete inventory of skid S, recognized under A.1. Pump P, frame F, valve V and controller C are its components (A.14, C.13). Grid G supplies power to S. Dashboard D displays a description of S. For the inventory, list the four components with their grounds. Keep the external supplier and the description separate.

If inspection leaves V's part relation unresolved, give the three established components and that gap. Reopen affected results after changes to assembly or supply. A maintenance crew deciding how to isolate the skid may need to include the electrical supply in the structure it examines (§4.2). G remains external. Mass, reliability and safe isolation each require further grounds.

#### B.1.2:5.2 - Resistor In A Circuit

A resistor symbol in a circuit diagram is a functional or design-description element. The physical bearer may be a packaged resistor, a length of wire, a transistor region, or a module. Recover the function, bearer, allocation or correspondence, and any part relation separately; B.1.2 only coordinates them for the circuit decision.

#### B.1.2:5.3 - Digital Twin Of A Building Asset

A BIM model, asset register, dashboard, or digital twin may describe the built asset and its systems. It is not the asset's part by being linked in a model. Identify what the model or account says about the asset; use C.2.1 if that description needs clarification. Follow the further questions in :4.1 only when the use depends on them. Establish any claimed parthood through its relation.

#### B.1.2:5.4 - Lathe And Workpiece

For the change a lathe produces in the workpiece, see A.1:5.4. For a parts inventory, use the assembly evidence as in B.1.2:5.1.

### B.1.2:5.5 - Bias-Annotation

| Bias risk | Failure | Mitigation |
| --- | --- | --- |
| Box as ontology | A diagram boundary becomes system delimitation by appearance. | Establish the facts, then any further choice among boundary readings under §4.1. Check the four discriminators in §4.2 for a selected structure. |
| Interface as part | Supply, signal, measurement, control, publication, or evidence relation becomes a component. | Recover the crossing occurrence under its subject pattern and keep it separate from parthood. |
| Function as bearer | A functional block or symbol is treated as a physical or organizational component. | Recover function, bearer, allocation or correspondence, and any parthood claim separately. |
| Description as system | BIM model, dashboard, digital twin, register, or source record is treated as the system. | Identify the description and the system it describes; use C.2.1 if that relation is unclear, and the applicable further pattern only for a remaining question. |
| Transformation as containment | A tool or teacher changes a holon and is read as its part or containing whole. | Use A.3.4, A.15.1, A.12, and the participation or crossing pattern; require a separately obtaining part-whole relation for containment. |
| Coordination as ownership | A convenient B.1.2 record is treated as the source of all named facts. | Use its subject pattern for each relation the conclusion needs; select an A.22 `U.Structure` only when the organization changes the decision. |

### B.1.2:6 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-B1.2-1` | A design conclusion identifies the proposed whole and the stipulations on which the conclusion depends. When the conclusion needs an existing `U.System`, give its recognition under A.1 or identify the unresolved recognition question. |
| `CC-B1.2-2` | The result identifies the system and the relations the named decision depends on. A design comparison states the assumed arrangements. Conclusions about as-built parts or actual crossings identify the obtaining relations under their subject patterns. When a distinct use-relative inclusion/exclusion choice is claimed, it cites the applicable C.11 `ChoiceResult`, C.32.PAD `ArchitectureDecisionRelation@Project`, or another admitted result; distinguish a missing rule (`missing-governor`), missing facts and an established breach. Any durable C.2.1 episteme states but does not create those facts. An optional selected structure separately satisfies all four A.22 discriminators. |
| `CC-B1.2-3` | External supply, signal, control, measurement, source, publication, evidence, transformation, or coupling claims retain participant bindings and relation patterns; none becomes parthood by crossing or importance. |
| `CC-B1.2-4` | When a conclusion uses functional elements, their bearers, an allocation or a part relation, it identifies the grounds for each relation used. |
| `CC-B1.2-5` | A claim about a characteristic of the whole names its bearer, characteristic relation or assignment, scale and supporting evidence. A roll-up or other inference identifies the rule and any mathematical-lens boundary it uses. |
| `CC-B1.2-6` | Changing, controlling, teaching, measuring, or repairing another holon does not make that holon a part of the acting system; any containing-whole claim has its part-whole relation. |
| `CC-B1.2-7` | Description artifacts, models, dashboards, digital twins, and registers remain distinct from the system holon and from any selected structure they describe. |
| `CC-B1.2-8` | A claim to have selected a `U.Structure` identifies its subject and establishes the four A.22 discriminators for that subject. A conditional conclusion about a proposed design identifies the stipulated organization that warrants it. |
| `CC-B1.2-9` | Environment, containing system, the system-of-interest role in a named extended enterprise, the local system-in-hand, and any claim or model-use qualifier remain separately identified; `Context` is not used as their common owner. |

### B.1.2:7 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Box as boundary | A diagram rectangle determines system membership. | Follow the identity, part and crossing questions in §4.1. An account of the decision can cite its grounds. |
| Supplier as component | External supplier or grid is treated as part of the system. | Recover the supply, commitment, evidence, source-use, or other crossing relation under its subject pattern; infer no parthood. |
| Function block as module | A functional block is treated as a physical component. | Recover the functional element, proposed bearer, allocation or correspondence, and any obtaining part relation separately. |
| Digital twin as part | A model or dashboard appears inside the system aggregate. | Recover the description relation; add parthood only if its predicate independently obtains. Follow :4.1 for a further question about relying on or publishing the description. |
| Redundancy as arithmetic | Redundancy is averaged into a better system score. | Which failures together can disable all alternatives? Include loss of a shared supply. Can the operator identify and activate a working reserve before the function is lost? Check the scale and applicable existing-whole explanations and use B.2 when the decision still depends on whether the existing whole is sufficient. |

### B.1.2:8 - Consequences

Positive consequences:

- System aggregation remains practical for engineering systems and organizations.
- Boundary and interface decisions expose the facts and rules they depend on.
- Practitioners can distinguish functional architecture, module allocation, and physical parthood within a shared diagram.
- The description remains distinct from the system it describes; any further claimed relation between them needs grounds.

Costs:

- A decision diagram needs clarification when a relevant relation or its basis cannot be recovered from the diagram and its available explanation.
- Some familiar component lists must be split into physical parts, functional elements, external systems, sources, and descriptions.
- Claims about characteristics of the whole need scale and relation discipline.

### B.1.2:9 - Rationale

A service provider can contribute to the operation of an organization while remaining outside it. A change to the interface can transfer a choice even while the same parties deliver the same items. A parts inventory alone would miss the change.

### B.1.2:10 - SoTA-Echoing

The pump example uses A.1 for recognition, A.14 and C.13 for parts and assembly. The inventory can remain incomplete even where the electrical supply is known. For §4.3 adapt the question in [Baston and Capretta, *Game Forms for Coalition Effectivity Functions*, p. 1](https://colmbaston.uk/files/types-abstract.pdf#page=1). What sets of outcomes can a participant secure whatever the others choose? Here the recipient chooses a request and the supply arrangement determines the possible deliveries. Establish those possibilities independently.

### B.1.2:11 - Relations

- **Builds on:** `B.1`, `A.1`, `A.14`, `C.13`, `A.22`, and the relation patterns selected for the decision.
- **Coordinates with:** `A.6.F` for function wording, `A.6.M` for module/interface wording, subject patterns for bearer identity and allocation, `A.22` and `C.30` for selected structure and architecture, `C.16` and `A.19` for characteristics, `C.29` for mathematical lenses, `A.3.4` and `A.12` for transformation and acting-side externalization, and `C.30.AD` or `C.30.AD.BA` for architecture-description cases.
- **Can contribute evidence to:** `B.2` when changed system facts raise a consequential question about continuing with the existing whole or identifying a new one.

### B.1.2:End
