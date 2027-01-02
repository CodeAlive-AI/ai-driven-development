## C.13 — Constructional Mereology (Compose‑CAL)
> **Status:** Stable
> **Type:** Pattern

**At a glance.** Use C.13 when a practitioner must show how entities and relations that obtain form one whole, collection, aspect, or measured portion. The account names the relations and conditions on which that construction or delimitation depends.

**Use this when.** Use this pattern after the direct relation patterns have identified the participants and relations that obtain, when you need a compact, inspectable account of how they assemble a whole, form a collection, distinguish an aspect, or delimit a measured portion. Reuse an existing ordinary account when it already supplies those facts and their construction rule; the notation is optional. To assess what measurements of parts establish about a whole, see §4.1.1.

**First useful move.** Start with the construction or delimitation the recipient needs explained. When its extent needs choosing, use the relation the question concerns. In an assembly, vary how the same parts are arranged or how a part is used in its enclosing whole. For a collection or a measured portion, consider how a change in membership or boundary would affect the answer. Follow the relevant relation as far as the conclusion or its required grounds depend on it (C.39.SA:4). Once the relevant participants and relations are established, state the construction or delimitation rule. Use `sum`, `set`, or `slice` where the notation helps.

**What goes wrong if missed.** A readable component, belongs-to, or aspect statement may lack its construction account; or the opposite mistake occurs and a diagram, list, or `Γ_m` expression is treated as if it created a whole, a relation, or a holon.

**What this buys.** A compact three-form construction discipline that keeps integrated assembly, collection, aspect, and measured-portion accounts distinct while leaving relation conditions, whole identity, evidence, and public relation names with the patterns that define them.

**Not this pattern when.** Not this pattern when the current question is only relation vocabulary, evidence or assurance without a structural claim, epistemic representation, a selected dependent `U.Structure`, temporal phase without an aspect claim, public-kind admission, or transformation composition without a direct transformation-composition governor.

### C.13:1 - Intent

Provide three forms of construction account: how constituents assemble an integrated whole, how entities form a collection under that collection's own belongs-to rule, and how an aspect or measured portion is distinguished from its bearer or whole under its own rule. The calculus records how already identified entities and obtaining relations support that named object.

Also known as *“Γₘ mereology”* and *“constructor-based composition”*.

**Layer.** *calculus.*
**Depends on.** A.14 and the direct relation patterns for participants, obtaining conditions, and occurrence identity; the direct kind pattern for the candidate whole and its identity or reidentification rule.
**Consumed by.** A.1 when candidate holon recognition needs constructive assembly, B.3.5 when a named assurance use needs a structural grounding account, and subject patterns that need a compact construction narrative.

Compose-CAL keeps exactly three narrative forms—`sum`, `set`, and `slice`. A materialized construction trace is a C.2.1 episteme about the construction facts. Its claims can designate entities, relation occurrences, rules and identity conditions. Designation alone does not make the trace a participant in the construction; any such participation needs its own direct relation basis.

### C.13:2 - Problem Frame

FPF needs both readable structural relations and a recoverable account of how constituents assemble a whole, entities form a collection under its belongs-to rule, a facet distinguishes an aspect, or a boundary delimits a measured portion. A relation name alone may leave the construction opaque. A constructor expression alone can commit the opposite error by treating syntax as the source of entities, relation obtaining, or whole identity.

### C.13:2.1 - Problem

A bare list of `ComponentOf`, collection-specific belongs-to, or `AspectOf` claims does not say which assembly, collection rule, or facet makes them one construction. A bare `sum`, `set`, or `slice` expression also leaves the construction unexplained: the same constituents can participate in different assemblies, a collection need not be an integrated holon, and an arbitrary facet label does not establish an aspect. The construction account must therefore name world-side facts and preserve the candidate's direct identity or reidentification rule.

### C.13:3 - Forces

* **Parsimony vs truth.** Three construction forms are easier to reuse than an open constructor catalogue, but no form may replace a missing direct relation or assembly rule.
* **Readable statement vs constructive account.** Practitioners need ordinary component, belongs-to, and aspect statements; reviewers may also need to inspect how those relations support the described construction.
* **Input set vs assembly.** The same entities can be assembled through different obtaining relations and can therefore yield different wholes.
* **Continuity vs extensional snapshots.** Constituents and part-relation occurrences can change while the same whole continues when its direct reidentification rule permits the phase change.
* **Construction vs evidence.** A trace states the construction account; evidence and assurance separately support or warrant the claim content.
* **Cross-domain reuse vs owner bypass.** Systems, epistemes, methods, and work occurrences can all need constructive grounding, but their direct patterns retain kind, part, and identity authority.

### C.13:4 - Solution

#### C.13:4.1 - Solution sketch

Choose the form by the relation you need to explain. Use `sum` for an assembly, `set` for membership in a collection, and the appropriate `slice` for an aspect or a bounded portion. The same object can enter both an assembly and a collection. Establish its connection to each under the corresponding rule ([§5.2](26-c-13-constructional-mereology.md#c1352---collection-and-aspect)).

**Which sources belong to the assembly?** Trace the required characteristic back to how the proposed constituents combine. For a system, follow the contribution to the connections the assembly rule requires. For an episteme, identify the content incorporated under its composition rule. The same conclusion may rely on material that remains outside that content ([§5.3](26-c-13-constructional-mereology.md#c1353---episteme-method-work-and-discipline-holons)). Hold those constituents fixed and vary a connection. If this changes the result, recover the connection on which the result depends. Then hold the result fixed. Could a source outside the assembly supply the same contribution? If so, identify what the construction rule requires of the source itself for inclusion. Establish whether those relations obtain. Even when every way of achieving the result uses the same source, it could supply all of them from outside ([§5.1](26-c-13-constructional-mereology.md#c1351---pump-skid-integrated-assembly-not-a-parts-list)).

Apply the identity rule separately to the whole and to any constituent that must continue through a change. When the whole itself must fit into a larger assembly, check whether the proposed connections there preserve what constitutes this whole here ([A.1 §4.2.1](../05-part-a---kernel-architecture-cluster/02-a-1---recognize-a-whole-with-parts.md#a1421---how-do-i-find-the-whole)).

**Do two branches share a part?** Follow each assembly down to what it incorporates. Where two descriptions name the same kind of part, use its identity rule to tell whether the assemblies share one part or each has its own. For a shared part, keep both connections. If its two uses can coincide, can it serve both at once? Even separate parts may rely on one outside supplier. If the identification is uncertain, carry each possibility through the use that depends on it. A breakdown into disjoint parts is appropriate only where the rule warrants that separation.

| Form | Practical reading | Facts required before the trace is truthful | What the form does not establish |
| --- | --- | --- | --- |
| `Γ_m.sum(parts)` | These constituents are assembled as this integrated whole. | one identified candidate whole; identified constituent entities; the constructive part-relation occurrences that obtain; the assembly rule or method and its applicability; the candidate's identity or reidentification rule | that proximity, one drawing, a parts list, or the constituent set alone makes the whole; that every constituent change ends the whole |
| `Γ_m.set(elems)` | These entities belong to this collection under the collection's own rule. | one identified collection; identified entities; the belongs-to occurrences that obtain; the collection's belongs-to and identity rules | that the notation creates the collection or relation; component integration, acting-system organization, agency, A.1 holonhood, constructive parthood, or transitive belonging |
| `Γ_m.slice(entity, facet)` for an aspect; `Γ_m.slice(whole, portionBoundary)` for a measured portion | This aspect or portion is distinguished under the rule for its own relation. | For an aspect: the aspect, bearer, facet rule, obtaining AspectOf occurrence and identity rule. For a portion: the portion, whole, same-stuff/content basis, boundary, extensive measure and unit, obtaining PortionOf relation and identity conditions; see :4.1.1. | a facet establishing a measured portion, or an amount identifying a particular part without its boundary |

The familiar argument lists are readable shorthand, not complete ontological signatures. A complete use names the described object and states the direct facts beside the shorthand. Input order does not matter to the list of designated inputs, but assembly relations, rules, facets, portion boundaries and identity conditions do matter. The same input set under a different assembly can yield another whole.

A construction may obtain in the world even when no trace episteme has been written. When another piece of work needs an inspectable trace, materialize a C.2.1 episteme whose claim content names the described object; its constituents, entities that belong, bearer, or containing whole; the relation occurrences that obtain; the construction rule; and the identity conditions.

Creating, editing, publishing or losing the account does not, by itself, establish a change in the construction it describes. A register update that also changes belonging must be assessed under the collection's constitutive rule.

Do not add a fourth constructor merely to carry time, execution order, parallelism, representation, evidence, or a domain label. Keep those claims with their direct patterns beside the construction account.

##### C.13:4.1.1 - A measured-portion account

Use the portion profile of `slice` when the receiving work needs to inspect a `PortionOf` claim. Establish independently that the proposed portion x and the whole y each qualify as a holon ([A.14 §5.1](../07-cluster-a-v---constitutional-principles-of-the-kernel/14-a-14---mereology-components-portions-aspects-phases.md#a1451---portionof--metrical-part-of-a-measurable-whole)). State what delimits x within y, why they are the same kind of stuff or content, the extensive measure μ and its unit or declared conversion, and the conditions under which both identities and the relation hold. An amount alone leaves the particular portion unidentified. These facts support the ordinary sentence “x is a portion of y under this measure and boundary rule.”

`Γ_m.slice(y, portionBoundary)` is optional shorthand for that account. Its second argument identifies the delimiting rule; it is not the aspect profile's facet argument. The result describes x and its already established PortionOf relation. For `ProperPortionOf`, also check `0 < μ(x) < μ(y)` under A.14:5.1; additivity alone does not establish it. For a joined portion, apply A.14's disjointness and admitted-join conditions before adding measures. A boundary, unit or measure change reopens the affected account; the direct identity rule decides whether the portion or whole continues.

**What can measurements of the parts establish about the whole?** First recover how the characteristic of the whole depends on its construction (C.16). Measurements can constrain it even when no PortionOf claim is needed.

* For an additive total, put measurements on a common basis and match the portion boundaries. Each contribution must enter once. For two overlapping portions their sum counts the intersection twice. Where the portions and their intersection and union admit the same additive measure, subtract the intersection once to obtain the measure of the union. Account for any remainder before claiming the total.
* For a limit that must hold everywhere throughout an interval, one established violation in scope rules out compliance. To establish compliance, bound the characteristic throughout the uncovered region and times as well. Include measurement uncertainty in both inferences.
* For a property of the arrangement, compare possible assemblies with identical exact values for the measured characteristics of the parts. If the property can differ, obtain evidence of the connections that determine it. Greater precision in those same values cannot distinguish the assemblies.

**Can I reuse the total after a change?** Match the old and new boundaries on the same basis. For an additive measure, remove the contribution of what left and add that of what entered, provided the differences admit that measure. The shared portion cancels only to the extent that its measured contribution is unchanged. Even if you cannot track individual portions, a [complete balance](64-c-29-bb---construct-a-balance-across-a-boundary.md#c29bb42---identify-transfers-and-internal-production-or-removal) of transfers and internal changes can give the new total. Otherwise measure the new extent or bound what remains uncertain. To establish that a particular portion survived, apply its identity rule. For a limit, check any newly exposed region and what the change could have affected elsewhere. For an arrangement, return to the connections even when every measured amount is unchanged ([§5.6](26-c-13-constructional-mereology.md#c1356---what-a-measurement-leaves-open)).

When B.3.5 is elected for the PortionOf assertion, link `tv:groundedBy` to the C.2.1 account of the portion and declare `validationMode=axiomatic`. Evidence needed to establish its boundary, measure or other facts remains subject to the receiving assurance question. Without that profile election, the direct relation remains usable under A.14.

#### C.13:4.2 - Normative Standard (high‑level)

* **C13-N1 — Direct facts first.** A C.13 trace is conformant only when every named constituent or collection entity and every named part, collection-belonging, or aspect occurrence is independently identified under its direct pattern.
* **C13-N2 — Whole identity stays direct.** The candidate whole follows its direct identity and reidentification rule. Equality of an input list or trace does not decide whether the existing whole continues or a new whole must be identified; a permitted constituent replacement can preserve one whole, while the same constituents under another assembly can form another whole.
* **C13-N3 — Construction form.** `sum`, `set`, and `slice` are the only C.13 forms. Reordering or duplicate designation does not change the listed inputs; it does not merge distinct entities or relation occurrences and does not erase assembly, facet, or portion-boundary differences.
* **C13-N4 — Mereological discipline.** Direct part patterns and A.14 govern acyclicity, antisymmetry, transitivity where applicable, recurrence, and occurrence identity. C.13 does not strengthen a direct relation by calculus convention.
* **C13-N5 — Trace separation.** A materialized trace is a C.2.1 episteme. Its notation or publication alone establishes neither the described entities and relations, their construction and identity rules, nor holonhood.
* **C13-N6 — A collection account is not component assembly.** `set` supports a collection account; it does not imply integrated assembly, `ComponentOf`, system agency, or A.1 recognition. Use `sum` only when constructive part relations and assembly are independently grounded.
* **C13-N7 — Elected assurance grounding stays with B.3.5.** A direct structural Working-Model edge can be used without a C.13 trace. For publication, check the commission, rules and agreements. If they call for a construction account, supply it even if no profile is elected. Where no such terms or assurance profile call for a trace, the direct edge may be published without one. Supply any other grounds the recipient needs. Check who may choose the profile for this claim. The terms may leave that choice to the publisher or give it to the recipient. If an authorised party has selected B.3.5 for the claim or an applicable rule, agreement or commission prescribes it, follow B.3.5 for the required `tv:groundedBy` link and declared `validationMode`. C.13 supplies the reconstructible trace content. Evidence, warrant, currentness, and reliance remain separate, and neither the link nor the mode replaces the direct construction or identity facts.
* **C13-N8 — Subject owners remain authoritative.** Method, work, and discipline construction may use C.13 only after their direct patterns identify parts and whole-forming relations. A selected dependent `U.Structure` does not become a whole, collection, aspect, or holon by selection or name.
* **C13-N9 — Transformation composition stays fail-closed.** A C.13 entity-construction trace, method decomposition, work decomposition, common changed referent, or temporal subdivision establishes neither transformation parthood nor a composite transformation. Without a direct transformation-composition governor, retain the independently identified changes and the blocker; infer neither composition nor atomism.

#### C.13:4.3 - Scope, applicability, terms & notation

Use Compose-CAL when the claim concerns the construction of one system, episteme, method, work occurrence, discipline, collection, aspect, or measured portion and its direct part patterns already supply the required participants and obtaining relations. Do not apply it merely because a sentence contains `part`, a diagram groups nodes, or a selected structure organizes relations.

- **`Γ_m`** — the three-form notation for a C.13 construction narrative.
- **construction trace** — claim content that names the object being described; its inputs; the direct relations that obtain; its construction rule; and its identity conditions; when materialized, it is a C.2.1 episteme.
- **constructive part relation** — a world-side relation occurrence governed by its direct pattern; it is designated by the trace but not created by it.
- **assembly rule or method** — the rule explaining the construction: assembly from constituents, collection belonging, aspect distinction under a facet, or portion delimitation under a measure. The account cites that rule separately from the object it describes.
- **identity or reidentification rule** — the direct rule that identifies the described object and says which changes preserve or end it.

**Alias readiness.** These are common readable projections only when their direct relation meanings match the case:

- `ComponentOf` may accompany a `sum` construction;
- an ordinary belongs-to sentence may accompany a `set` construction; the collection's own pattern supplies its meaning, occurrence history, and any recurrence rule;
- `AspectOf` may accompany a `slice` construction;
- `PortionOf` uses the measured-portion profile of `slice` in :4.1.1, with A.14's same-stuff/content, measure and boundary conditions;
- `ConstituentOf` needs the direct logical or content-part relation; material mixtures use the pattern for their portion or component relation.

The readable label and the trace answer different questions. The label states which direct relation obtains; the trace explains how the relation set supports this construction. Neither one is evidence merely by being present.

#### C.13:4.4 - Structural CT2R Typing-Grounding Use

When a target kind or logical representation must reuse both a `Γ_m` construction account and an independently grounded Working-Model relation, start with what the recipient must establish about the whole. Trace the relevant connection, membership, facet or boundary back to the facts and rule that establish it (§§5.1–5.2). Show what the trace, model and target rule each express about that relation. Could the relation differ between two admissible constructions that look the same in the target representation? If so, identify what the recipient can no longer establish. The `StructuralCT2RTypingGroundingUnfoldingStructureBlock` from `B.3.5` is an optional way to record that account.

Use `A.22` when the receiving question needs a selected structure and `A.22.CGUS` when potential continuations and their conditions are at issue. C.13 supplies the subject-side construction relations. Recover any required bridge, kind intent, proof, empirical evidence and admissible reuse under their governing patterns. Apply `A.7.1` when an inadequate working account must be diagnosed against the subject construction.

Use this split especially when a readable relation label such as ComponentOf, a collection's belongs-to predicate, AspectOf, ConstituentOf, or RepresentationOf is being reused beyond what its sentence warrants. The label does not by itself prove constructive grounding or a wider structural projection. Name the construction trace and Working-Model relation, the target kind or logical representation, any bridge used, the part relations, membership or boundaries the recipient can recover, the distinctions they have lost, and the proof or evidence relation required by the stronger claim. If the evidence instead diagnoses a mismatch that requires revision of the working ontology, apply `A.7.1`.

### C.13:5 - Archetypal Grounding

#### C.13:5.1 - Pump Skid: Integrated Assembly, Not A Parts List

The workshop needs to establish whether it has assembled a pump skid that can be treated as one unit. Ask what connections give the proposed whole its interfaces and operating characteristics. That question determines what to look for beyond the parts on the packing list. For PumpSkid #7 the identified entities include the pump, motor, baseframe, manifold, enclosure, pipes, cables and connectors. Inspect the actual fastenings, couplings, enclosure connections, terminals, flanges and seals required by the assembly rule. If the question later concerns replacing a part, the skid's reidentification rule determines which replacements preserve PumpSkid #7.

Trace the flow at the outlet back to the pump shaft. During a test a drive on the workshop floor could turn the shaft just as fast as the skid motor. Even if the workshop has only that one drive, the flow leaves open whether the drive belongs to the skid. Here the assembly rule requires the motor to be mounted on the baseframe and coupled to the pump. Inspect both connections. A temporary coupling to the drive on the floor can account for the flow while the motor mounts are still empty ([§4.1](26-c-13-constructional-mereology.md#c1341---solution-sketch)).

The shorthand `Γ_m.sum{Pump, Motor, Baseframe, Manifold, ...}` is truthful only with those facts beside it. It records an integrated-assembly construction; it does not make the relations obtain. The composition sustains skid-level boundary, interface, load-envelope, and operating characteristics not attributable to one constituent alone.

A more detailed account can establish more about the same motor, such as the torque it can deliver. To compare two models of **skid performance**, use the same question about the skid in both. State how the model of the coupled parts predicts the whole's performance. Under B.5.MR:4.2 a strict refinement preserves the earlier assertions in every admissible configuration, admits at least one configuration, and rules out a previously possible performance answer.

The same parts unconnected on a pallet do not form the skid. A bill of materials and drawing are epistemes about intended or possible assembly. They do not substitute for actual part relations, assembly, or identity. The same part set connected in a different assembly may constitute another whole.

#### C.13:5.2 - Collection And Aspect

The installed pump can be a component of the skid (§5.1) and a member of a fleet. Removing it from the skid can leave its fleet registration intact. A fleet register can identify one collection and the pumps that belong to it under the registration rule. `Γ_m.set{Pump-1, Pump-2, ...}` reports that collection only after the fleet identity, registration rule, and each belongs-to fact have been established. If the fleet itself passes all six A.1 matters, a separate `sum` account may report its independently grounded constructive parts and assembly.

Reuse the filled Reactor-7 case in `A.14:5.3`: `Γ_m.slice(Reactor-7, thermal-boundary)` reports ThermalEnvelope-7, the insulation panels, seals, and boundary interfaces picked out by the thermal-boundary rule, the obtaining `AspectOf` occurrence, and the enclosure identity and ending conditions. A permitted panel replacement can preserve the aspect while requiring a current trace; dismantling the enclosure, changing the facet rule, or reidentifying Reactor-7 ends the reported occurrence.

#### C.13:5.3 - Episteme, Method, Work, And Discipline Holons

A theory episteme may use C.13 only after C.2.1 identifies the episteme and the direct semantic-part rule in A.14 and any applicable claim-composition rule identify its constituents, their integration and the assembly and reidentification rule. When the question is what their grounds support together, use B.1.3:4. C.2.1 claim-graph content helps constitute the episteme but does not thereby supply a C.13 part predicate. Does the theory incorporate the argument for a result, or does it cite that result from another work? Follow its derivation. If the theory takes the result as a premise and leaves the proof to the cited work, it can use the result without containing that proof. Check what it incorporates before putting the argument in its `sum` trace (§4.1). The trace then reports the claim-bearing assembly rather than creating it.

A composite Method may use C.13 after B.1.5 or its direct Method-composition pattern identifies submethods, whole-forming relations, constraints and the whole Method's reidentification rule. For the operational parts of a particular performance, A.15.1:4.1a and B.1.5.EW:4 ask what work was done through each constituent. For instance, an inspection Method can permit either checking a current calibration certificate or performing a new calibration. If the inspector checked an existing certificate, that check belonged to the inspection Work. Whether the earlier calibration itself belonged to a larger Work depends on how that work was constituted. A recipe, plan, work breakdown or common performer can help locate the performance. Establish the actual part relation from the work performed.

A discipline may use C.13 only after C.20 and its direct relation owners identify the constituent entities required by the case, the whole-forming relations that obtain among them, and the discipline identity or reidentification rule. Do not infer parts from C.20 card positions or from objects merely associated with the discipline. For example, a practice, organization or canon item enters a `sum` trace only when a direct part predicate independently obtains.

#### C.13:5.4 - Selected Structure And Transformation Stops

A selected `BoundedModelUseStructure` organizes identified model-use relations for a use. Selection does not by itself establish constructive parthood, agency, holonhood, or an MHT. C.13 can discuss construction of an underlying system, episteme, method, or work whole when its direct facts are available; it does not turn the selected relation organization into that whole.

Mounting, wiring, fluid-connection, and configuration changes may each be independently identified `U.Transformation` occurrences. A skid entity-construction trace does not make those changes constituents of one composite transformation. If a use requires transformation contribution, parthood, composite identity, or holonhood and no direct governor supplies the relevant compatibility and reidentification law, retain the separate changes and the blocker. Missing composition facts establish neither composition nor indivisibility.

#### C.13:5.5 - Scope Justification

The same three forms work across mechanical, biological, informational, Method, Work, and Discipline cases: `sum` reports integrated assembly, `set` collection belonging, and `slice` either an aspect or a measured portion under its distinct profile. Using them does not replace the patterns that define the particular entities and relations. Order and timing remain with Method and temporal patterns; evidence and warrant remain with assurance patterns; public kind admission remains with E.24.UK; the direct identity rule decides whether the existing whole continues or a new whole must be identified, with B.2 used when reidentification is at issue.

#### C.13:5.6 - What a measurement leaves open

**Where is the cut?** EndPortion-5 extends from the left end face of the 20 kg Billet-20 to a specified cross-section. Under the same measurement conditions its 5 kg constitutes 25% of the stock. Suppose the billet and that region of its metal each independently meet the holon criterion. Together with the boundaries, the material and the two masses, this supports `ProperPortionOf(EndPortion-5, Billet-20)`. The mass alone leaves the cut unidentified. After separation, inspect the new boundaries and stock identity before carrying the relation forward. If the cut turns some metal into chips, deduct that loss as well as the mass of the finished piece when calculating what remains ([§4.1.1](26-c-13-constructional-mereology.md#c13411---a-measured-portion-account)). A surface temperature limit throughout cutting calls for a different check. A reading above the limit even after allowing for error rules out compliance. Readings below it at the two ends leave open what happened near the cut.

**How much text do the passages occupy?** With pagination fixed, the text on pages 1–10 of a 120-page report has an extent in whole pages. Two passages can share a page. Count it once in their combined extent, or allocate fractions by an additive rule. After reflow locate the text again. Its role as a logical constituent needs separate grounds. If the reader still needs the same sentences, use the wording to find them and measure their extent under the new pagination.

**Does the route close?** A surveyor can measure the distance from a fork to a gate along a marked path before deciding whether the stretch or the path qualifies as a holon. A `PortionOf` claim needs both decisions (§4.1.1). On a walking tour, the lengths of the waymarked legs give distance walked under a suitable distance rule. To test closure follow the connections. The leg from the entrance to the pond joins the leg to the pavilion, which joins the return leg to the entrance. The tour closes although no individual leg does. The same lengths with a different final junction could leave the tour open. To recognize a holon apply [A.1 §4.2](../05-part-a---kernel-architecture-cluster/02-a-1---recognize-a-whole-with-parts.md#a142---uholon-and-context-independent-recognition), including identity and how this circuit could form part of a longer tour that permits continuing at a revisited junction. The distinction between [the measure and the arrangement](26-c-13-constructional-mereology.md#c13411---a-measured-portion-account) tells the guide which junction to check before promising a return to the starting point.

### C.13:6 - Bias-Annotation *(cognitive anti-patterns and counter-moves)*

| Bias | Symptom | Counter-move |
| --- | --- | --- |
| **Constructor-centrism** | The trace is treated as the real structure and the direct relation as decorative. | Recover the entities and obtaining direct relations first; use the trace only as their construction account. |
| **Declaration-centrism** | A readable part edge is accepted without identifying the assembly, collection rule, facet, or identity conditions. | Check the relation under its own rule. When the recipient needs a construction account, give the shortest one that explains the assembly, membership, aspect or portion and identifies what would preserve it (§4.1). Meet any separate obligation to supply a trace (§4.2, C13-N7). |
| **Collection mistaken for composition** | A belongs-to statement or `set` trace is used to infer an integrated assembly or acting system. | Keep collection identity and belonging separate; use `sum` only with independently obtaining constructive part relations and an assembly. The same candidate may have both accounts when both claims pass. |
| **Snapshot extensionalism** | Any constituent replacement is taken to end the whole, or the same input set is taken to guarantee the same whole. | Apply the candidate's direct identity and reidentification rule; include assembly relations and conditions. |
| **Temporal leakage** | Sequence, phase, or work order is encoded as structural construction. | Keep order and time with their direct method and temporal patterns. |
| **Evidence-created structure** | A current drawing, trace, or evidence record is taken to make the assembly obtain. | Keep construction facts, trace claims, evidence, currentness, and receiving reliance separate. |
| **Subject-owner bypass** | Method steps, work items, a selected structure, or several changes are declared parts by generic C.13 notation. | Require their direct composition owner; stop before structure holonhood or transformation composition when that governor is missing. |

### C.13:7 - Conformance Checklist *(normative, calculus‑level)*

The following regulate a C.13 use.

| ID | Requirement | Purpose |
| --- | --- | --- |
| **CC-C13-1 — Three forms.** | Use only `sum`, `set`, or `slice` for the C.13 construction narrative. | Preserve a small cross-domain calculus. |
| **CC-C13-2 — Direct basis.** | Name the object being described; its inputs; the direct relation occurrences that obtain; its construction rule; and its identity or reidentification rule. | Prevent notation-created entities and relations. |
| **CC-C13-3 — Assembly-sensitive identity.** | Do not infer the identity of the described object from the input list alone; preserve assembly relations, rule conditions, and the direct reidentification law. | Distinguish the same inputs under different assemblies, and one whole surviving a permitted constituent change. |
| **CC-C13-4 — No order or time by constructor.** | Keep execution order, parallelism, temporal coverage, and phase with their direct patterns. | Preserve the boundary among structural construction, temporal extent, and method order. |
| **CC-C13-5 — Narratability.** | State the construction in ordinary language before or beside the shorthand. | Keep the construction usable without notation. |
| **CC-C13-6 — Direct-relation discipline.** | Use ComponentOf, a collection's own belongs-to predicate, AspectOf, PortionOf, or ConstituentOf only with the meaning defined for that relation; the trace defines none of them. | Keeps public relation meanings with the patterns that define them. |
| **CC-C13-7 — Trace separation.** | Treat a materialized trace as a C.2.1 episteme about construction. A change to the account alone establishes no change in the described construction; any constitutive effect requires its direct rule. | Keep ontology and epistemics separate. |
| **CC-C13-8 — Collection belonging is not component parthood.** | A `set` construction establishes no integrated assembly, acting eligibility, or holonhood. | Prevent collection-to-system drift. |
| **CC-C13-9 — Facet or portion-boundary explicitness.** | An aspect `slice` names the aspect, bearer, facet rule, AspectOf occurrence and identity rule. A portion `slice` names the portion and whole, same-stuff/content basis, delimiting boundary, extensive measure, compatible unit and identity conditions under :4.1.1. Keep temporal windows with their temporal pattern. | Make each slice reconstructible under its own relation. |
| **CC-C13-10 — Subject owner.** | Apply C.13 to method, work, or discipline holons only after their direct patterns identify parts and whole-forming relations. | Permit accepted holon construction without generic decomposition. |
| **CC-C13-11 — Published-edge boundary.** | A direct structural Working-Model edge remains usable without a trace. Supply any construction account due in its own right. If an authorised party selects B.3.5 for this assertion or a rule, agreement or commission prescribes that profile for it, link the assertion to the applicable trace and declare the validation mode under B.3.5. C.13 does not treat that publication apparatus as the world-side relation, assembly, or identity rule. | Keep direct use, construction, and elected publication assurance distinct. |
| **CC-C13-12 — Dependent structure stop.** | A selected `U.Structure` is not a holon, agent, or a new whole named by an MHT claim merely by selection, label, or diagram. | Preserve the dependent-structure boundary. |
| **CC-C13-13 — Transformation stop.** | Do not infer transformation composition, parthood, holonhood, or atomism from entity construction, method or work decomposition, timing, or missing part facts. | Preserve the missing-governor boundary. |

### C.13:7.1 - Common Anti-Patterns and How to Avoid Them

* **Constructor as public relation.** A `Γ_m` trace is shown as the relation the working reader should use. Keep the direct relation in ordinary prose and use the trace only for the construction account.
* **Trace as cause.** A diagram, formula, parts list, or trace publication is said to create the assembly. Recover the actual inputs, obtaining relations, assembly, and identity rule.
* **Item in a collection treated as a component.** A `set` construction is used to infer integrated assembly structure. Keep collection belonging distinct; use `sum` only after constructive part relations and assembly independently obtain.
* **Same parts, same whole.** Two assemblies with the same component names are treated as one whole. Compare their obtaining relations, assembly rules, boundaries, and identity conditions.
* **Temporal constructor drift.** A phase, schedule, or assembly order is modeled as a Compose-CAL constructor. Keep temporal and method claims in their own planes.
* **Method or work shortcut.** Recipe steps, plan items, or WBS rows are called parts of an actual method or work occurrence. For a Method, establish which operations it incorporates (B.1.5). For performed Work, find which operations actually took place as part of it (A.15.1 §4.1a, B.1.5.EW §4). A permitted alternative may have gone unused.
* **Transformation shortcut.** Changes of constituents are called parts of one transformation because the entity was assembled. State which transformation-composition governor is missing and retain the separately identified changes.

### C.13:8 - Consequences

**Benefits**

- **Inspectable construction.** A practitioner can recover which inputs, relations, and rule support the described construction or delimitation.
- **Identity clarity.** The account distinguishes the input list from the assembly and keeps whole reidentification with the direct identity rule.
- **Human-first use.** Ordinary component, belongs-to, aspect and measured-portion sentences remain readable; notation is optional shorthand for a named construction use.
- **Plane separation.** Order, time, evidence, representation, kind admission, and receiving reliance keep their direct owners.
- **Cross-domain reuse.** The same three forms can describe system, episteme, method, work, discipline, collection, aspect and measured-portion cases without claiming one universal part relation.
- **Composition limits.** Missing direct part or transformation-composition governors remain visible instead of being hidden by a trace.

**Costs and mitigations**

- A truthful trace needs more than a parts list: relation occurrences, assembly, and identity conditions must be named. Reuse a direct pattern's existing facts rather than duplicating them.
- A world-side construction can obtain before anyone writes a trace, and its direct relation claim can remain usable without an assurance profile. When an authorised party chooses B.3.5 for that claim or an applicable rule, agreement or commission prescribes the profile for it, materialize the required trace and validation mode without treating publication as the cause of construction.
- The same inputs can support different assemblies, and one whole can survive permitted replacements. Always carry the direct reidentification rule.

> **One-line takeaway.** Show how the parts form a whole (`sum`), what makes an item belong to a collection (`set`), or how a facet picks out an aspect or a boundary delimits a measured portion (`slice`). Give the facts and rule behind the notation.

### C.13:9 - Rationale (informative)

**Why exactly three forms?**

`sum`, `set`, and `slice` keep three recurring practitioner questions apart:

- `sum` asks how identified constituents and constructive relations assemble an integrated whole;
- `set` asks which entities belong to a collection under that collection's identity and belongs-to rule;
- `slice` asks which aspect is distinguished under a facet rule, or which measured portion is delimited under a boundary rule. These profiles keep their different relation conditions.

The forms are intentionally small, but their inputs do not determine ontology by themselves. An assembly is more than a set of part names; a collection is not automatically a holon or agent; and a facet label is not an aspect occurrence. The direct patterns provide relation obtaining and occurrence identity, while the candidate's direct pattern decides whether the existing whole continues or a new whole must be identified.

**Why traces remain epistemic.** A construction can obtain before anyone writes its account. A materialized trace is claim-bearing content used to inspect, communicate, or support that account. Evidence and assurance may warrant the claim, G.11 may govern the selected edition's currentness, and the account may be relied on in receiving work or declined for that use. None of those epistemic results changes the world-side assembly by itself.

**Why order, time, selected structure, and transformation composition are outside.** Method order and temporal extent answer different questions from parthood. A selected `U.Structure` is an organization of relations for a use, not automatically another holon. Entity construction also supplies no law by which several actual changes compose into one transformation. Keeping these stops explicit prevents an economical notation from becoming an ungoverned ontology.

### C.13:9.1 - SoTA-Echoing

**Which assembly does `sum` describe?** For a complete inventory without double counting, [Partridge, Mitchell and Grenon, *A Framework for Composition* (2021), pp. 16, 19–21, 32–34](https://doi.org/10.17863/CAM.66459) offer a disjoint breakdown covering the whole. They also explain when branches overlap. **Adapt** their distinction in §4.1. Where the same part serves two assemblies, keep both connections. Splitting the part to make the inventory disjoint could hide what both uses depend on. Reopen the account when a shared part is replaced or the use requires a different breakdown.

**Which connections matter?** [Rumana (2024), §§2–3](https://doi.org/10.1007/s11229-024-04534-x) distinguishes the work of the parts in sound localisation from the anatomical relations organising them. **Adapt** the question in §4.1. Once you know which operation supplies the next, check which actual connections organise the parts. The same causal sequence can leave their arrangement unspecified. The anatomical criteria concern that mechanism.

`A.14:14` supplies the source decision used by the `set` and `slice` forms. For `set`, it requires the collection's own belongs-to rule and blocks both automatic parthood and the conclusion that separate parthood is impossible. For the aspect profile of `slice`, it requires an obtaining `AspectOf` relation with its bearer, facet rule, and identity conditions. The portion profile instead uses A.14:5.1's same-stuff/content, extensive-measure and boundary conditions; it introduces no AspectOf claim. An ordinary change to a collection rule or occurrence, aspect or bearer, facet rule, portion boundary or measure, identity condition, or materialized trace reopens the affected construction account and the claim it reports.

### C.13:10 - Relations

**Builds on**

- **A.14 and the patterns for each relation.** They define and test the participants, conditions, recurrence, and occurrence identity for component, collection-specific belongs-to, aspect, portion, constituent, and other constructive relations.
- **C.2.1.** It governs the identity of a materialized construction-trace episteme.

**Coordinates with**

- **B.3.5.** Governs the required trace link and validation mode only for a structural Working-Model edge for which an authorised party chooses the profile or an applicable rule, agreement or commission prescribes it. Its publication and assurance apparatus does not create the construction or decide whole identity.
- **A.1 and B.2.** A.1 consumes constructive assembly as one component of holon recognition; B.2 consumes construction and direct reidentification facts when the question is whether the existing whole continues or a new whole must be identified. C.13 decides neither public-kind recognition nor whole reidentification.
- **B.1.5 and direct method-composition patterns.** Supply submethods, whole-forming relations, constraints, and whole-method reidentification before a method construction is narrated.
- **A.15 and direct work-mereology patterns.** Supply work parts and whole-forming relations before a dated work construction is narrated.
- **C.20 and direct discipline-composition relations.** Supply discipline constituents, whole-forming relations, and identity conditions before a discipline construction is narrated.
- **A.22 and A.1.1.** Keep selected relation organization and bounded model use distinct from construction of the underlying holon.
- **A.3.4.** Identifies each actual bounded change independently; C.13 supplies no transformation-composition law.
- **C.29.** Keeps formulas, graphs, diagrams, and traces as representations of independently recovered objects when representation is at issue.
- **A.7.1 and A.22.CGUS.** Handle diagnostic return and the wider structural projection from construction to a target kind or logical representation when those uses are at issue.

**Constrains**

- A pattern that relies on a constructive whole states that whole, its constituents, the part relations that obtain, the assembly rule, and the identity rule rather than relying on a list or diagram.
- Collection, aspect, portion, method, work, discipline, selected-structure, and transformation cases keep their direct owners and stop at missing governors.
- New construction forms require a separate parsimony and use argument; ordinary time, order, evidence, representation, and domain labels do not justify one.

**Provides**

- the three construction narratives `Γ_m.sum`, `Γ_m.set`, and `Γ_m.slice`;
- a plain-language discipline for connecting those narratives to direct facts without making the trace their cause;
- explicit unassembled-collection, selected-structure, existing-whole continuity or new-whole identification, and transformation-composition stop conditions.

### C.13:End
