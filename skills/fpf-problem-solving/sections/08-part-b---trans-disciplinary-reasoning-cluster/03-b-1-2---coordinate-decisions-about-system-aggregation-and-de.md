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

Use an established fact about the whole directly when it settles the decision. Compare designs for the same intended use under the limits that apply to them all. Follow each proposed allocation or crossing to its effects in that use. Check separately which limits the design itself introduces. You can group designs with the same relevant consequence and grounds. Establish the facts for an actual assembly. Use the rows below as needed.

#### B.1.2:4.1 - Recover Each Result Or Blocker

| Working question | Subject pattern | Result or stop |
| --- | --- | --- |
| Which whole is being considered? | `A.1` and the kind-specific recognition pattern | For a design comparison, the proposed whole, its intended use and the arrangement under consideration. For a claim about an existing `U.System`, a recognized entity or the A.1 evaluation of its six constructive components and kind-specific condition, including any unresolved basis. |
| Which constituents are parts, portions, phases, or members, and how do they assemble? | `A.14`, the part-relation specialization, and `C.13` for constructive assembly grounding | For an actual system, the obtaining part relations and assembly. For a design comparison, the proposed relations and their consequences under the stated assumptions; otherwise the missing governor, participant identity, obtaining fact, or assembly basis. |
| Which boundary matters here? | A.1 for identity, A.14 and its specialization for parts, C.13 for assembly and the pattern for each crossing | If those facts or design stipulations settle the question, stop. If the use requires a choice among boundary readings, state what it includes, excludes and preserves, for what use. Cite the C.11 `ChoiceResult` or, for a project architecture decision after synthesis, the C.32.PAD `ArchitectureDecisionRelation@Project`. For another kind of choice identify the applicable predicate, source and result. Report a missing rule as `missing-governor`. For a decision under an existing rule, distinguish missing evidence from established lack of authority. Use C.2.1 for a durable claim about the decision and its grounds. Use §4.2 for a selected structure. |
| Which relation crosses that boundary? | The pattern for supply, flow, coupling, control, measurement, evidence, publication, transformation, commitment or the other relation at issue. Use F.9 for a needed correspondence or difference between F.17 local senses across semantic contexts. | Identify the participants, predicate and actual crossing or its proposed conditions. What relation, endpoint, binding or fact remains unresolved? To decide what the system can secure through an interface, check who can choose what and when (§4.3). |
| Which function is realized by which bearer? | The behavior, realization, allocation or part pattern (§4.5) | What must the bearer do and how would the proposed allocation support that use? For an existing system establish the realization or allocation. Establish parthood separately when claimed. |
| Which characteristic of the whole is claimed? | `C.16` and `A.19`; `C.29` when a mathematical representation-choice, transfer or reliance question remains unresolved | Recover the bearer, characteristic, assignment or value, and scale, together with any threshold, aggregation or inference rule, and lens-use boundary required by the claim; identify any missing basis needed for that claim. |
| What lets us inspect the claim? | C.2.1 for the account, A.2.4 for evidence or status use, A.10 for a source-to-use question, B.3 for assurance, C.29 for a mathematical lens, E.17 for a publication face | Identify the account and the evidence, assurance, description, representation, source or publication relation needed for this use. For architecture descriptions apply their specific pattern. |

If a fact is missing, check that at least one possibility remains. Do all the possibilities support the same conclusion and the grounds you must give? If so, return it with those grounds. Otherwise return the established contribution and identify the missing result that could change the answer.

#### B.1.2:4.2 - Select A Structure Only When The Joint Organization Matters

When a decision depends on several results together, explain how they combine for that decision. In a design comparison, the relations and constraints stipulated for each option can warrant a conditional conclusion. When the claim selects a `U.Structure` under `A.22`, identify the subject whose organization is selected. Establish its independently identified constituents, the relation occurrences that obtain for that subject, the applied constraints and the named selection-use frame with its admissible conclusion or action and stop or return condition. Relations between elements of a design can be present before the designed assembly exists.

The selected structure is non-agentive. Selecting it does not establish systemhood or the relations being selected. A diagram or other representation can express the selected organization; its form alone supplies none of the four discriminators.

#### B.1.2:4.3 - Make Interface Choices About Crossing Relations

Trace the recipient’s work to the step that uses an outside contribution. Try continuing without it, then with what the provider could supply. Note what the recipient could do in each case and when the contribution would have to arrive to help. Identify the endpoints, what each party can choose and what could prevent delivery. Distinguish an obligation, a working means of fulfilling it and an actual delivery. Apply §4.1 when choosing whether to expose a crossing, give it a namespace, bring the work inside, exclude it or keep the current arrangement. Who will meet each obligation and deliver the information to the right endpoint?

**Can the recipient secure what the job requires?** Suppose the recipient knows the job and can make just one request. For each available request find what the provider might deliver, including late or missing delivery where possible. Count items delivered together as one outcome. Use nonempty lists for a small menu. For a larger one try the intended request first. A bound covering its entire range can establish a guarantee. A bound that allows a violation leaves the question open until we know whether the violation can actually occur.

State what the recipient is trying to achieve. Mark each outcome that would suffice for that job. For a promise, make a separate set of marks against its terms. Read each set of marks for its own question. For a request to guarantee the result in question, every possible outcome of that request must have the corresponding mark. If all have it, that guarantee holds. One possible failure defeats its guarantee. A missing fact about an outcome matters if it could change the answer.

**What must we agree before committing the whole?** Work back from each promise to the outside contributions it needs and when. Keep alternative ways of meeting the promises together (B.1 §4.4). For requests drawing on one supply, apply the provider’s terms to the requests together. Trace the deliveries to the work and resources they would share. What combinations could the provider accept, and what could it then deliver together? Ask for a missing fact or commitment when the answer depends on it. Include capacity already held for other work and any change triggered by the requests themselves. A guarantee for each request made alone leaves their joint fulfilment open.

Which histories are possible under the same proposed rules? For a promised chance of success, fix one feasible rule. For each circumstance the promise covers, calculate or bound the chance of success over the outcomes that can arise there ([C.11 §4.2.2](../09-part-c---kernel-extension-specifications/21-c-11---decision-theory.md#c11422---probe-worthiness-rule)). Check individual guarantees as well. For a guarantee covering every case over a bounded number of decisions, work back from the required results. Start with the last decision on each course. For each possible joint delivery, which actions would meet all the promises? Keep only actions that work across all deliveries the decision maker could still confuse at that point. Work back through earlier choices, keeping a choice only if it leaves a way to proceed after every possible response (C.43 §4.3). When the next decision maker may have forgotten an earlier choice or never learnt it, bring the possible histories together again by what that decision maker can tell in time. Require the same instruction wherever they cannot distinguish histories that remain possible together. If none works, reconsider earlier choices you can still set. An earlier rule may prevent the conflict. Where a choice must remain open, keep every promised alternative available from the same preparation, even if the same agent will decide later. Check the instructions together, including decisions made separately by several parties ([C.32.LCA §4.4](../09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)). For continuing service, what must we be ready to do again after each delivery? Show that the starting arrangement supports it and that the same rule meets each demand in time while restoring readiness for every continuation still owed. Include any cumulative use of reserves. A plan for each finite stretch of work can assume different starting commitments.

Where no choice remains, find why. If an allowable delivery rules out every action, identify the shortfall and the terms that permit it. If the difficulty is deciding in time, group deliveries by the action that would work. Can the provider commit to one such group or tell us in time which group covers the delivery? Return the consequence to both parties while they can revise the proposal. Check what the revision would leave for the other promises (C.43 §4.1.1).

**Would a change of supplier preserve every guarantee?** For fixed outcome lists and jobs defined by acceptable outcomes, apply B.1.1 §4.4. For each old request find a new one whose possible outcomes are all on the old list. If none works, a job accepting exactly the old list exposes the loss. Check whether that job matters here. A supplier can retain the full range of deliveries and lose a guarantee by taking over the choice between them ([§5.0](03-b-1-2---coordinate-decisions-about-system-aggregation-and-de.md#b1250---who-chooses-the-test)).

**How many requests must the service distinguish?** Suppose the recipient can choose any one request from a finite menu, each has a fixed nonempty list of possible outcomes and every set of acceptable outcomes can define a job. Keep one request per distinct list that contains no other list as a proper subset. Each discarded list contains a retained one, so a retained request can meet every job the discarded one secured. Conversely, each minimal list defines a job of its own. A new service with exactly the same guarantees must offer a request confined to that list. Any strict reduction would give a new guarantee, so it must offer the list itself ([B.1.1 §4.4](02-b-1-1---dependency-structure-and-relation-grounding.md#b1144---what-can-we-still-produce-conditions-for-graph-tests-and-replacement)).

A narrower commission can cost less. For each available request find all the required jobs it secures. Choose a set of requests that covers every such job and compare the costs of complete covers. If the provider already knows something about the job, a single request may secure different results under different information. For each job, check the full range of outcomes still possible under the provider’s rule and what each party can know in time ([§5.0](03-b-1-2---coordinate-decisions-about-system-aggregation-and-de.md#b1250---who-chooses-the-test)).

For a sequence of requests, follow how each response affects the next choice (B.1.5.RS §4.3). To assess the recipient's own ability, identify which choices it must make without supplied answers (A.2.2 §2.1). To credit actual work, follow who chose the rule, what was ordered and delivered, and who used the result (A.22 §4.5).

#### B.1.2:4.4 - Characteristics of the Whole

Infer a characteristic of the system from those of its constituents only after the bearer, characteristic relation or assignment, scale, and aggregation or inference rule are selected under their subject patterns.

Use the way the constituents contribute to decide what to calculate (B.1 §4.4).

- For an additive quantity, identify what contributes once and what contributes on each use. Add non-overlapping contributions to the same total ([§5.1](03-b-1-2---coordinate-decisions-about-system-aggregation-and-de.md#b1251---pump-skid)).
- For a limiting quantity trace what each indispensable element must withstand or supply to support the proposed performance. Where all must carry the same load, the smallest applicable rating bounds the load you can promise on those ratings. What the installed assembly can actually carry depends on its condition and the way it is used. For a shared load, follow the connections to find what sets each share. Can the operator choose the shares, or does the assembly determine them? If any division of a nonnegative load among finitely many elements is available up to their individual limits, assign each in turn as much as it can take of the remainder. If any load remains after the last assignment, every element has reached its limit. The load then exceeds the sum of the limits, so no other division could work. Otherwise the assignments give a way to carry the load under these assumptions. For an installed system establish which divisions its connections and controls actually allow. If the connections restrict the division, work out which shares can occur together for each available setting. To guarantee performance, find a setting or a way to adjust it in time that keeps every resulting share within its limit and meets the other conditions on the assembly ([C.39.SA §4.3.1](../09-part-c---kernel-extension-specifications/115-c-39-sa---choose-which-parts-and-wholes-matter-and-what-the.md#c39sa431---name-the-composition-law-in-the-decision-it-supports)).
- For a logical property such as emergency stop availability, trace each way of obtaining the result back to the states of the parts and any outside contributions it depends on. Use the rule for the whole to check which combinations suffice. To show possible failure, find one admissible combination in which the property is false. If success requires at least one working alternative, look for a single situation in which each alternative lacks something indispensable. Check the whole rule too. If it calls for exactly one response, two simultaneous responses can also defeat it. For a capability, check which functions suffice together under the circumstances in question. A common dependency can disable several alternatives at once. Establish who can select and engage a working alternative in time.
- For an architecture characteristic identify which change in connections or allocation could alter the result even with the same parts.

Use C.16 and A.19 for the characteristic, scale and aggregation rule. Retain the assumptions, correspondence and limits of any mathematical lens (C.29). For capability, check the whole's coordinated performance conditions (A.2.2 §8). Reconsider whole identity under B.2 only if changed facts leave that question open and consequential.

#### B.1.2:4.5 - Functional Elements And Bearers

A functional element in a functional view is not automatically a system part. If the function is still to be found, follow what the recipient does to the first point where a change in what reaches them could affect their work (A.1.STM §§4.0–4.1). What could the assembly supply or prevent there? Vary what else might supply it. Keep the responses that would serve the intended use, including any the recipient must remain free to choose. If another source could take over or create a new need, reconsider which response, if any, the whole must supply. For a claimed function, start with the specified behaviour. Trace the response back to the operations and connections it needs. Use the design to locate proposed bearers. For an installed system, follow those connections on the equipment or in evidence of its operation. Compare any installation records with what you find. If the response fails, distinguish the assigned function from what each part still does. Identify each bearer under its own identity rule. Establish the allocation or realization and any claimed parthood separately. C.2.1 identifies a claim episteme when one must be cited; C.30.ASV qualifies an architecture structural view when that is the use.

Use A.6.F only to resolve an unclear function expression and A.6.M only to resolve module or interface wording. Neither pattern admits the bearer or establishes allocation or parthood. One bearer can realize several functions and one function can require several bearers when the domain relations support those claims.

### B.1.2:5 - Archetypal Grounding (Worked Cases)

#### B.1.2:5.0 - Who chooses the test?

A team can order one executable test, choosing input 9 or 10. Each test includes an independently derived expected answer. Under a new agreement the team can still order one test, but the supplier chooses the input. Either test may still arrive and either will exercise the runner. Of these two inputs, only 10 distinguishes the rule “accept 10 and above” from “accept strictly above 10”. The team can no longer count on getting the test at 10. If the request is all that tells the supplier which input is needed, then to secure either input on demand, the service must distinguish two requests, one for each input. Restoring the team's right and means to specify the input restores the choice without changing the parts of either system.

Apply [§4.3](03-b-1-2---coordinate-decisions-about-system-aggregation-and-de.md#b1243---make-interface-choices-about-crossing-relations) to the smaller promise. To exercise the runner, either test suffices. If the supplier already sees the scheduled input for each run and must supply it, one request to deliver the scheduled test can secure either input under that schedule. Can the team itself change the schedule in time? If it must also take over from the supplier, [how will it obtain the expected answer](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1541---recover-parts-before-composition)?

Under the first agreement, suppose the team must order the same input again tomorrow but will have no record of today’s choice. If it merely needs to exercise the runner twice on the same input, it can agree in advance to request 9 on both days. If it must accept either choice from a customer today, that agreement gives up a promised option. Try arranging for the customer or supplier to report today’s order before tomorrow’s deadline. If both choices can still look alike then, the team cannot guarantee the repeat ([§4.3](03-b-1-2---coordinate-decisions-about-system-aggregation-and-de.md#b1243---make-interface-choices-about-crossing-relations)).

#### B.1.2:5.1 - Pump Skid

Suppose inspection and assembly records establish the complete inventory of skid S, recognized under A.1. Pump P, frame F, valve V and controller C are its components (A.14, C.13). Grid G supplies power to S. Dashboard D displays a description of S. For the inventory, list the four components with their grounds. Keep the external supplier and the description separate.

If inspection leaves V's part relation unresolved, give the three established components and that gap. Reopen affected results after changes to assembly or supply. A maintenance crew deciding how to isolate the skid may need to include the electrical supply in the structure it examines (§4.2). G remains external. Mass, reliability and safe isolation each require further grounds.

For [the total in §4.4](03-b-1-2---coordinate-decisions-about-system-aggregation-and-de.md#b1244---characteristics-of-the-whole), count the controller's mass once even when two functions share it. If the supplier charges for each use, two uses can incur two charges. To decide whether the power source belongs in the inventory, [check how the skid is assembled](../09-part-c---kernel-extension-specifications/26-c-13-constructional-mereology.md#c1341---solution-sketch). The supply contract alone would tell the crew too little.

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
| `CC-B1.2-3` | Identify the participants in each crossing and the relation between them. For a joint commitment show which deliveries can occur together and how the participants can meet it with the choices and information available in time. Establish any parthood separately. |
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
| Digital twin as part | A model or dashboard counts as a part solely because it represents the system. | Recover the description relation; add parthood only if its predicate independently obtains. Follow :4.1 for a further question about relying on or publishing the description. |
| Redundancy as arithmetic | Redundancy is averaged into a better system score. | Which failures together can disable all alternatives? Include loss of a shared supply. Can the operator identify and activate a working reserve before the function is lost? Check the scale and applicable existing-whole explanations and use B.2 when the decision still depends on whether the existing whole is sufficient. |

### B.1.2:8 - Consequences

Positive consequences:

- System aggregation remains practical for engineering systems and organizations.
- Boundary and interface decisions expose the facts and rules they depend on. For a single request with known possible deliveries, you can check which guarantees a change of supplier preserves. Can you make a request for which every possible outcome meets the goal? Include late or missing deliveries where possible (§4.3).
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
