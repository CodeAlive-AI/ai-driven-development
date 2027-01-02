## B.1.5 - Gamma_method - Order-Sensitive Method Composition and Work Enactment

> **Type:** Part B composition and grounding pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is marked informative

### B.1.5:1 - Problem Frame

Use this pattern when you need to decide whether identified Methods constitute one reusable Method, or to find which larger Methods, if any, include a known operation. Their contributions may depend on order, guards, joins, shared constraints or what each part must supply for the whole to work. If the recipient must devise the arrangement, begin with B.1.5.CM and use the qualification below on the resulting proposal.

A change of order can invalidate a protocol. A caller can depend on an interaction the implementer meant to hide. A “first–then” list may include contributions needed together. Look for the joins, adapters, cutsets or exposed interfaces on which the result depends.

**Primary EntityOfConcern.** When qualifying a proposed composition, take one candidate `U.Method` identified under A.3.1. Whether its part Methods and whole-forming facts qualify it as composite is a further claim. A C.2.1 episteme can carry that claim in its ClaimGraph with the candidate Method as its EntityOfConcern under the effective ReferenceScheme. An inquiry that starts with a known operation takes its search range from the question. Within that range it can identify several encompassing Methods or establish that none includes the operation.

**First useful move.** For a proposed whole, trace one proposed operation to the contribution the whole needs. Does the rule require or allow performing that operation? The whole may use only its result (§4.1). To find the wholes that include a known operation, follow its uses (§4.1). For construction use B.1.5.CM.

**What goes wrong if missed.** A flowchart becomes the method, a plan item a submethod, a log proof of enactment, an order edge a part, or a registry of alternatives a composite. A successor may then receive test reports without the means to test a revision.

**What this buys.** Decide which operations belong to each Method and what a successor must be able to obtain. Retain a useful description, plan, structure or selector result even if composition is unresolved. Use A.15.4 for reliance on appearances.

**Not this pattern when.**

- If the claim concerns one semantic way of doing and its composition is outside the question, use `A.3.1`.
- If the claim is a claim-bearing episteme that describes a method or relations among methods, use `A.3.2` and `C.2.1`.
- If the claim is intended work, use `A.15.2`.
- If the claim is a dated occurrence, use `A.15.1`.
- If the claim is structural component parthood, use `A.14`; use `C.13` for a needed construction account and `B.3.5` only when its additional assurance profile is elected.
- For a local selector or fallback, check which methods it admits under which conditions ([§4.6](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1546---select-a-structure-below-the-whole-method-threshold)). Use `G.5` to register a Method family or establish which candidates to pass on. Use `A.22` when the organization of the Methods itself needs explaining.

#### B.1.5:1.1 - Composition Question And Object Boundaries

`U.Method` is a non-agentive holon kind. A Method can have submethods and belong to several larger Methods.

Given independently identified Methods, which `methodPartOf` occurrences, claims and constraints qualify a candidate as composite? Which commitments let a practitioner identify, reidentify and enact the whole?

The whole method is not the diagram, code, schedule, event log, card, or work history that may describe, plan, record, or evidence it. Work enacts the method; the method does not perform work. An A.22-selected `U.Structure` may organize several methods and obtaining relations for one use without constructing another method.

`Gamma_method` names this method-composition discipline. Use the patterns above for related objects and B.1.6 for resource accounting.

### B.1.5:2 - Problem

When the objects and composition grounds are left unclear:

1. **Source-wording composition.** A label such as "step", "workflow", or "algorithm" is accepted as method composition without recovering the objects.
2. **Description-as-method.** A workflow diagram, BPMN model, code repository, proof script, table, checklist, or graph path is treated as the composite method.
3. **Order as mereology.** `SerialStepOf`, `ParallelFactorOf`, guarded choice, or fallback relation is placed in a structural part-whole chain.
4. **Typed joins disappear.** One submethod's intended result is assumed to satisfy the next submethod's precondition without checking their compatibility, any needed adapter Method or governed correspondence, and the failure route.
5. **Interface exposure is hidden.** Callers rely on internal interactions that should be encapsulated, or fail to see interactions that the composite method must expose.
6. **Run-time leakage.** The resource use, timestamps, telemetry and results of a particular execution are attributed to the Method itself. A reusable Method may stipulate a resource or time limit. Its use in a particular Work and the values actually observed need their own grounds.
7. **False whole method.** A method-family registry, fallback table, selector rule, or A.22-selected relation organization is treated as one whole method although no construction or whole identity has been recovered.
8. **Sequence becomes level.** A source list, vertical diagram, curriculum, or first–then account is treated as a subject hierarchy or level structure without an independently established level relation.
9. **Simultaneous contributions become stages.** Methods that contribute during the same bounded Work situation are forced into one before-after chain because the source, presentation, or review visits them one at a time.

### B.1.5:3 - Forces

| Force | Tension |
| --- | --- |
| Method reuse vs source examples | Teams need a reusable way of doing, while sources often show only one description, run, or plan. |
| Order fidelity vs compact modeling | Important sequences and joins must remain explicit without turning every diagram edge into ontology. |
| Order vs simultaneous contribution | A first–then condition must survive, while Methods that contribute together must not be invented as stages merely because they are described in sequence. |
| Whole-method identity vs relation usefulness | Some method-side relations are useful without asserting one composite method whole. |
| Interface exposure vs encapsulation | A composite method must state which interactions callers may rely on and which remain internal. |
| Assurance vs execution | Assurance needs joins, adapters, cutsets, and failure conditions; dated enactment, result, and evidence-use claims stay with their subject patterns. |

### B.1.5:4 - Solution

A.3.1 identifies the candidate `U.Method` and each proposed part. For the reverse question, start with one operation in §4.1. A larger Method may use only its result.

If the parts and arrangement are still yours to choose, use B.1.5.CM:4.1 to work from the whole result to the contributions and their conditions. Return here to test the resulting composition claim:

1. Name the same A.3.1 candidate Method and A.3.1 part methods.
2. In ordinary domain language, state the candidate's reusable whole action, what each part contributes, and the order, guard, adapter, or join condition that the whole action needs.
3. For every whole-forming statement other than B.1.5's `methodPartOf`, use A.6.RCD's lightest sufficient disposition: an existing direct predicate, a local compound claim, or a reusable predicate-definition episteme. A convenient edge label is not a relation-kind admission.
4. Add stable relation-occurrence identity, typed declarations, publication, or assurance only when a named dependent use consumes that extra result. Submit any relation-kind candidate to the E.24/E.24.UK admission predicates rather than admitting it here.
5. If the whole action, boundary, contribution, or reidentification rule is still missing, stop the composite claim. Retain any independently supported description, plan, structure, or other result under its subject pattern.

**How far can the available facts take us?** A local condition can show whether one result will do for the next operation, or which choice may follow it. To establish composition, return from each such link to the rule for the reusable action. What must it secure across the admitted branches, including the conditions for stopping? Which changes of the parts, their connections and the boundary does the rule allow? Compare [an admitted conditional operation](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1551---manufacturing-recipe) and [a choice that can be settled locally](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1552---emergency-intake). If the links alone settle the question, keep their grounds. Select an A.22 `U.Structure` only if a receiving use needs the organization itself (§4.6).

For planning, substitution or assurance, check the contribution of each Method (§4.1), the whole action, its conditions and identity (§4.2), the interactions a caller can rely on (§4.4) and any claimed enactment (§4.5).

#### B.1.5:4.1 - Recover Parts Before Composition

What does “step” denote here? Only an independently identified `U.Method` can be a method part. A constituent of a `U.MethodDescription`, an item in a `U.WorkPlan`, a dated `U.Work` or a work part has its own identity. The label can also indicate order, fallback, a selector, a mathematical representation, mechanism or formal substrate, or simply quote someone's words.

Start with what the encompassing Method must obtain or maintain. Work back to the proposed step. Could someone follow the rule using just its result, obtained separately? If so, which other branches still require or admit doing the step itself? Apply the same questions to a proposed part of that step. At each join, check what the performer of the next operation can conclude from what reaches them ([§5.6](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1556---which-operations-must-the-recipient-repeat)).

B.1.5 governs `MethodPartOfRelation`, expressed in Plain register as `methodPartOf(partMethod, wholeMethod)`. Both participants are `U.Method` values already identified under A.3.1. The predicate obtains exactly when the whole Method's stable construction rule names the part Method as a required contributor or as an admitted alternative for a required contribution, and that contribution participates in the whole's reusable action. It establishes neither A.14 structural-component parthood, a work part, nor a transformation part.

One `methodPartOf` occurrence is determined by the ordered pair `<part Method, whole Method>`. Every bounded alternative already admitted by the whole's construction rule can stand in `methodPartOf` at the same time; dated Work selecting one alternative does not start, end, or recur the other occurrences. For the same two Methods, the relation is atemporal: there is no cessation and later recurrence.

If the construction rule changes so that a part is newly admitted or no longer admitted, the composite Method must be reidentified or the claim remains unresolved; reidentifying either participant gives another pair. This is why the participant pair is sufficient for the family defined in B.1.5 even when enactments vary.

The same part Method may also stand in `methodPartOf` relations to several whole Methods. Test every pair against the construction rule of its whole. Each whole keeps its reusable action, applicability, boundary, constraints, interfaces, accepted variations, and reidentification rule. One supported pair says nothing about another and creates no unique containing Method, discipline-wide whole, kind inheritance, transitivity, fusion, or common-whole closure.

**From a known operation to its possible wholes.** Look for tasks whose rules require or admit the operation and for tasks that use its result. Ask a practitioner, read an instruction or follow a service call. A performance suggests a candidate. The stable rule can establish inclusion even before the first performance. What contribution does the whole require? Does the rule require or admit this operation for that contribution? A recipient may simply use an existing result.

For one pair, its construction rule can settle inclusion. For all applicable wholes, bound the population by the commission. Establish coverage by accounting for the members of that population individually or by a rule that covers them. Check the coverage of any registry you use. With partial coverage report the inclusions and what remains unexamined, even if you found none.

For each encompassing Method, find who or what depends on the operation, during it or afterwards. Include outside users. For a proposed design, try the use as the designer envisages it and follow what the recipient can actually do with the proposed contribution. Vary the output, timing or operating conditions and see what the caller could still do, deliver or justify. Check any agreements that limit the variations. Try one operation across those uses with their shared constraints. If it fails, trace the conflict back to the uses that impose it. Can the performer distinguish those uses in time to choose a variant? Would changing a caller remove the conflict? B.1.5.CM develops the combination and B.1.5.RS compares a replacement across its affected uses.

**What if we lack a way to make the contribution?** If a temporary substitute is available, follow what the next operation uses from it. Otherwise compare situations that require different results, grounds or next actions. What would the contribution have to change or let the performer distinguish? Can an available operation already produce that effect, perhaps in another practice (C.39 §§4.1–4.3)? If one attempt produces what another needs but loses it before use, locate the interfering step. Try moving it, separating its effects or restoring the lost result after it (C.39.INV §§4.1–4.4). Return any new condition to each affected use. For a known Method, find out whether the next performer needs its description, access to a suitable implement or coordination with another participant (C.32.MWA.PP).

**What must the successor be able to repeat?** Which inputs should change the answer and which should leave it alone? Trace what the receiving Method does with the answer. For a performance check, vary the pass criterion while holding performance fixed, then vary performance under the same criterion. In such a check, a successor who copies the observed answer can conceal a failure under either change. With reusable inputs, can the successor produce each required result from the operation’s inputs and the supplies still available (B.1.1 §4.4)? Trace the first missing contribution to the rule for the whole.

* If the Method starts with a qualifying result, secure a fresh one when the change requires it.
* If the rule calls for ordering and checking a result, recover what the caller can specify and what the supplier may choose (B.1.2 §4.3). If any means of production will do, the supplier's particular technique can stay outside the Method.
* If the rule requires a particular Method for producing the result as part of the whole, establish who can perform it, including any supplier allowed to do so. A change of performer can leave the part Method intact. Replacing the operation with an order for its output changes the whole if that substitution lies outside its permitted variations.

**Back to the handover.** If a supplier leaves, can another authorized performer obtain the governing version, apply the rule and get the answer to the user in time? Decide which operation to teach, which provision to secure or which boundary to revise ([§5.6](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1556---which-operations-must-the-recipient-repeat)). For the actual contribution, establish who selected the rule, who produced the answer and who used it (§4.5 and A.22 §4.5).

A source label, list membership, diagram containment, shared name, registry entry, description membership, plan position, or work decomposition does not make `methodPartOf` obtain. When the test fails, keep the apparent step under its subject pattern and do not add a negative part merely to complete a diagram.

#### B.1.5:4.2 - Test The Composite-Method Qualification

First identify the candidate Method under A.3.1 from its reusable action, participant meanings, applicability, preconditions, intended results, what the performer must do or avoid and what must hold during or after the work, limits, and failure or stop conditions. If the contribution of the whole is unclear, follow a request or a proposed use through the combination. Where there is no request, start with what someone is trying to do and try it with the proposed contribution. Try changing or interrupting one part while still delivering the final result. Who needs something that would then be missing, and when? Check the agreement and the receiving work (A.3.1 §4.1). Resolve the identity question there before claiming composition. B.1.5 then tests whether already identified part Methods and whole-forming facts justify calling that same candidate a composite Method; it does not create the candidate's Method identity.

State each whole-forming fact in ordinary domain language before choosing its representational or ontological disposition. The words *serial*, *parallel*, *guarded*, *iterative*, *fallback*, *adapter*, and *join* do not settle the claim by themselves.

| Composition cue | What the claim must let a practitioner decide |
| --- | --- |
| serial | which part Methods belong to the whole, what requires their order, and what permits the later Method to start. If it consumes a result of the earlier Method, establish how that result meets its precondition |
| parallel | which branches have no prescribed mutual order, which contributions the whole needs and which conditions they must meet together. Where continuation depends on combining results, establish that they can be combined. Account for shared resources across the permitted executions, including simultaneous access when required |
| guarded choice | which alternative Method is selected, the selection condition, what happens when no guard or several guards hold, and which whole contains that choice |
| iteration | which part Method repeats, what establishes another iteration, and the stop or failure condition |
| Method refinement or substitution | which Method may replace which other Method, for which use, and which whole semantics, joins, and exposed interactions must remain invariant |
| fallback or dispatch | which primary and alternative Methods are involved, the trigger for using the alternative, and whether the statement belongs to this whole or only to a selector registry |
| adapter or typed join | which upstream result meaning satisfies which downstream precondition, which adapter Method or governed correspondence is needed when those meanings differ, and which condition or failure route governs continuation |

Use B.5.MR for refinement or abstraction between models of Methods. Establish a comparison between the Methods themselves through A.3.1's identity and relation conditions. The model comparison alone replaces no constituent Method.

Before using a first–then or vertical list as Method architecture, make both checks.

1. **Preserve order.** Take the later operation. Trace its conditions of entry and continuation back to what must finish or become true first. Consider whether the later operation could start without the earlier finding. Check the rules on timing and access before acting. A rule can prescribe an order even when the later operation must remain independent of the earlier finding. Establish separately whether the performer needs that finding for the later operation, what they may learn and when. For a required handover, identify the result, any join or adapter, and what happens when the receiving conditions fail ([§5.6](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1556---which-operations-must-the-recipient-repeat)). Keep the order claim separate from any claim about levels.
2. **Test independent and simultaneous contributions.** Recover which contributions the whole requires, which can occur in either order, and which must overlap or use a shared resource. A construction rule can settle those questions for the allowed executions before any Work occurs. Where a working situation exposes a dependency, establish how far it applies. For a claim about dated occurrences, identify those Work individuals and their obtaining A.15.1 enactment relations.

Both answers may be true. A Method can contain an ordered segment while other Methods contribute during the same broader Work. The source's reading order and the fact that several Methods are used together decide neither which Methods are parts of one whole nor whether any level exists.

A functional layer can name a responsibility. Recover the Methods that realize it and the systems that perform them when those relations matter. Several Methods can serve the same layer while belonging to different encompassing Methods. For a proposed model of one Method, check which admissible executions it groups together. What else may the caller rely on in time? If the model must suffice alone, use only what it supplies. Check that the remaining possibilities agree on every required result and its specified grounds. If any one suitable action will do, find one the caller can take across all executions still indistinguishable at that decision. If the caller must retain a choice, can the same preparation support each promised option and let the caller exercise it in time (§4.4, B.1.5.RS §§4.1, 4.3)? If comparing models for refinement, keep the Method and the question fixed under B.5.MR.

Then use A.6.RCD. Reuse an existing direct predicate when one already governs the needed claim. Otherwise stop at a local compound claim when it closes this use, or publish a reusable predicate-definition episteme when several uses need the same rule. Continue to a relation-kind candidate only when a named receiver needs stable occurrence semantics that claim content cannot supply; E.24 and E.24.UK decide admission. Naming the link in a claim does not establish admission. An ordinary composition claim needs no new relation occurrence ([§5.1](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1551---manufacturing-recipe)).

Keep definition, signature, kind, and edition distinct. A predicate-definition episteme may independently satisfy ordinary A.6.0 `U.Signature` membership. It is not a `RelationSignature`; that specialization opens only for an admitted relation kind.

Changed predicate-definition or signature content identifies another episteme under C.2.1. Treat and connect the two epistemes as editions through `EpistemeEditionRelation` only when C.2.1's historical-continuation test passes: source use and the continuation rule identify which claim, EntityOfConcern, and scheme features must be preserved or may deliberately change, and the facts satisfy that rule. Revision or supersession Work, Method, provenance, and change facts are evidence for this test; no label establishes continuity. A failed continuity test makes the replacement non-continuing. Missing grounds leave continuity open.

The changed content triggers review of dependent claims; it does not by itself prove another relation kind or relation occurrence. If a relation kind is independently admitted, its pattern or declaration defines applicability and occurrence identity, while case facts establish obtaining, continuation, or cessation where relevant.

For order aggregation use B.1.4. State the inputs, combining rule, required ordering (`OrderSpec`), joins and independence conditions. Identify each claimed relation occurrence under its predicate. Ordinary prose can suffice. Add a record only where needed. Neither notation nor record changes Method identity or creates a relation.

If a required result can expire, check both its availability and the participant’s ability to select a usable result at the decision (B.1.4 §2.1). Work back from a possible gap to who could secure earlier receipt, prolong validity or revise the plan before commitment. Requiring receipt before deciding can prevent use of an expired result while leaving no way to decide by the deadline.

The composite-method qualification holds only when the candidate Method also has its reusable semantic action, generic participant meanings, applicability, preconditions, intended effects, what the performer must do or avoid and what must hold during or after the work, any invariants and where they apply, bounds, accepted inputs and outputs, failure and stop conditions, and interface decisions. Its identity includes the part Methods and construction architecture on which those semantics depend.

Cite an effective reference scheme or claim scope only when its variation changes a Method meaning or the use of a claim about that Method; neither is a generic container.

State the reidentification rule with the qualification. The same candidate continues through only those parameter changes, reorderings, or part substitutions that its A.3.1 identity rule already permits. Compare what the performer does in each version and under what circumstances. Check the preconditions, intended results, what the performer must do or avoid and what must hold during or after the work, limits, required joins and interface against the rule for the same Method. For instance, if one part must keep serving callers while another is being replaced, an arrangement that blocks both interrupts that service. A change outside those permitted variations identifies another `U.Method`. Use B.2 when a separate reidentification of the whole or emergence claim is current; a B.2 label is not needed to state a B.1.5 rule.

#### B.1.5:4.3 - Keep Order Out Of Structural Mereology

Source cues such as `SerialStepOf`, `ParallelFactorOf`, guarded choice, iteration, fallback, adapter, and typed join call attention to possible whole-forming claims. They are not admission evidence, they need not become relation kinds, they are not A.14 component parthood, and they do not make `methodPartOf` obtain by themselves.

Use A.14 for structural parts of a holon, C.13 for their construction account when needed, and B.3.5 when the additional assurance profile is elected. Use B.1.5 for the contribution of reusable ways of doing to a larger reusable way. A project may need both claims; each retains its participants and truth conditions.

B.1.4 can supply an order aggregation, partial-order test, or join/independence account. Recover the selected inputs and combining rule, including the required ordering specified by `OrderSpec`; B.1.5 still decides whether the Methods and their construction facts constitute one composite `U.Method`.

When the claim is a proper temporal restriction of one unchanged non-Work carrier, apply that subject's identity rule and A.14/B.1.4 rather than B.1.5. For MethodDescription history, compare the C.2.1 identity triples and assert `EpistemeEditionRelation` only when its historical-continuation predicate obtains.

For Work intervals, episodes, performed parts, retries, resumptions, or later occurrences, apply A.15.1's relations; generic `PhaseOf` is not their substitute. A temporal boundary becomes a B.2-family question only when a separate whole-reidentification, closure, or supervision claim remains.

Order, temporal restriction, episteme edition, Work segmentation, structural parthood, method composition, and whole reidentification remain different claims even when one source diagram uses one line for all of them.

#### B.1.5:4.4 - Expose The Composite Method Interface

The candidate Method's reusable action includes a boundary decision for each interaction:

- **exposed:** a caller system may rely on the interaction as part of the whole Method;
- **forwarded:** a caller system may address an internal submethod interaction through a declared designation or adapter;
- **encapsulated:** the interaction is internal and cannot be relied on from outside the whole Method.

An exposure decision contributes to Method identity whenever changing it changes the reusable action or its admissible boundary. That identity consequence does not wait for an outside party to rely on the Method.

A named caller, planner, auditor, substituting-method selection use, or assurance use instead determines when the decision must be stated or published for reuse. For each exposed or forwarded interaction, state what must hold before the call, what the interaction accomplishes or returns and what the caller can rely on during and after it. Include any adapter needed and what happens on failure.

**Which interaction must remain visible to the caller?** Hold the proposed external account fixed and vary an internal choice within the permitted range. Would the caller have to prepare differently or revise an earlier promise? If so, expose enough to support that choice in time, provide a way to request the needed variant, or secure the same condition for the caller across the variations (B.1.2 §4.3). Keep an internal choice private where the caller can rely on the whole result and has no other need for it.

##### B.1.5:4.4.1 - Composite-Method Boundary Account and Publication Form

Say what a caller may request and must supply, what it can count on during and after the call, and what ends the interaction. If the caller may submit another request before the first is complete, check what happens to both. Name any needed adapter, order condition, bound, or assurance limit. Explain an encapsulated interaction when a plausible caller could otherwise rely on it. This can complete an internal boundary account.

When a receiver needs the published account, say which MethodDescription edition is available, to which declared audience, for which bounded use, through which expression and carrier. A.3.2 and C.2.1 identify the description; E.24.PUB supplies the publication relations and their progressive explicitness. Name a reusable *boundary-account form* only when its arrangement rules matter. The form, its conforming expression and the carrier retain separate identities.

For disputed availability or publication identity, recover E.24.PUB's five participants `<description edition, audience declaration, bounded-use declaration, expression, carrier>`, its supporting expression and bearing relations, and the maximal continuous availability interval. If form conformance is used, the same expression must support the form-mediated claims. Publication activity is separate; identify dated publication Work only when that occurrence is asserted. Names and links retain their designation meaning.

An existing account can suffice. Check that it covers the described Method and edition, the applicable invariants, interactions, joins, limits and any publication conditions above. Its presentation supplies no Method parts or composition facts.

#### B.1.5:4.5 - Keep Method Qualification And Work Occurrence Separate

B.1.5 evaluates and grounds the composite-method qualification of a `U.Method` already identified under A.3.1. A separately constituted `U.MethodDescription` may state that composition claim. Neither object creates performed Work.

A dated `U.Work` occurrence can enact several Methods. Recover each performer through A.13. Establish the Work, time and containing System under A.15.1 and the `enactsMethod` relation for each Method claimed. For each, state the extent or performed part it covers.

F.6 enters only when the Method-enactment account also consumes assignment-bound attribution through the same obtaining A.13 assignment; missing or failed F.6 alone leaves independently grounded Work and enactment intact. If the same finding invalidates a premise consumed by A.13 or A.15.1 admission, recheck that premise and its dependent conclusions while preserving independently grounded history and relations.

The performing System acts under the recovered relations. An assertion or occurrence description may cite those facts and the MethodDescription used.

Parameter bindings, affected referents, resource use, telemetry, retries, results, transformations, production, evidence, evaluation, delivery, and acceptance remain separate objects and relations under their governors. They do not become method parts, method identity fields, or generic Work outcomes merely because a report places them beside the Work.

The composition link is not one-to-one. A Work occurrence may enact the whole method without exposing every submethod as a separate work part. An A.15.1 `TemporalPartOf_work` may enact the same whole method during its selected interval. An A.15.1 episode may span several method factors, repeat one factor, or be split by evidence policy without changing the method identity.

Conversely, a work part does not establish a submethod. A work part enacts a submethod only when that submethod is already an independently identified `U.Method` and a separate `enactsMethod(workPart, submethod)` occurrence obtains.

**Reader check.** Before saying that a work part enacts a submethod, name both sides:

- the occurrence-side object: parent `U.Work`, obtaining work-part relation, interval or boundary, and performer System recovered through A.13; only when this reader check consumes assignment-bound attribution, also name the covering A.2.1 assignment and obtaining F.6 relation; add any separately obtaining resource or evidence relation only when used;
- the method-side object: A.3.1 submethod, `methodPartOf` occurrence, whole-forming claim at its A.6.RCD disposition, preconditions, intended contribution and when it is required, interface boundary, and whole-Method identity;
- the cross-side fact: the `enactsMethod(workPart, submethod)` occurrence.

If one of these grounds is missing, leave that claim unresolved while retaining the independently supported claims. A Work part and a submethod each need their grounds. Keep a method-description node, evidence segment, mechanism material, system-component behavior, or `A.15.4` appearance-based reliance repair request under its subject pattern.

For a working question—what larger work is being done through this action now—use **B.1.5.EW**. It recovers the constitutive connections at the needed grain and shows how a changed encompassing condition changes the action. An ongoing whole need not be completed, and its constituents need not all act at once. When changing a constituent for use in one or several wholes, **B.1.5.RS** follows the change through their entry conditions, interactions and required results. The qualifications above still decide the corresponding Method and Work claims.

##### B.1.5:4.5.1 - Planning And Performed-Work Obligations

B.1.5 has three common use positions, but they are positions in use, not U-kinds:

- **Planning or description-side use.** To plan enactment, recover the Methods, `methodPartOf` facts, other whole-forming claims at their A.6.RCD dispositions, needed order and joins, interface boundary, invariants, and commitments for the whole. A resulting `U.WorkPlan` uses A.15.2 and may cite the MethodDescription edition on which it relies. Identify dated planning Work under A.13 and A.15.1 only when that occurrence is asserted; planning and its product remain separate from Method identity.

  Follow the proposal through each contribution to what the others could still deliver. Bring a predicted conflict back to whoever can change the proposal (C.43 §4.1.1). If a caller has already acted on an earlier version, find what that action committed and what remains reversible. Recheck the affected choices with those commitments in force. Include obligations and responses triggered by sending the proposal itself.
- **Performed-work use.** Apply §4.5 to the Work as a whole, including its performer, `enactsMethod` relation and any assignment attribution the claim uses. A.13 already requires a covering A.2.1 assignment.

  For entry, check capability fit and admission as required. To assess how the work was performed, check the relevant preconditions, order and exposed or forwarded interactions under their own rules. Ground resource use, evidence and results separately. None becomes a method part.
- **Assurance use.** Trace each required effect back through every admitted way of obtaining it. Look for losses that would block all those ways together and for a handover at which an allowed output could fail the next precondition. Identify the resulting cutsets, fragile typed joins, adapter points, mapping congruence or CL-sensitive edges, and the conditions under which the composite method is expected to hold. B.3 and related assurance patterns evaluate those hooks; B.1.5 only makes them visible.

Useful invariants remain:

- If the whole simply repeats the definition of its sole proposed part, recover the A.3.1 grounds for any claimed difference in identity.
- For a finite partial order where every sequence consistent with it is possible, look for two incomparable positions. Either can precede the other without creating a cycle. The order is then open even if the result is determined (B.1.4 §2.1).
- A throughput or quality bound identifies its characteristic, the conditions it covers and the rule that warrants the bound. A critical path, a bottleneck, parallel capacity or a bound on the combined result may supply those grounds.
- To transfer an improvement, compare the old and new contributions under the same demand. Follow the change through the joins and limits to the characteristic of the whole. If another unchanged constraint already fixes the result, relaxing this one alone cannot improve it (B.1.5.RS).

##### B.1.5:4.5.2 - Stop Before Transformation Composition

Method composition and Work decomposition establish no `U.Transformation` part, composite transformation, transformation atomism, or `TransformationPartOfRelation`. Even when several method parts address the same referent and one Work enacts the whole method, identify each transformation independently under A.3.4. If a claim needs transformation composition and no transformation-composition governor supplies its participants, obtaining rule, and occurrence identity, return `missing-governor[transformation-composition]` for the proposed whole and independently identified changes. Do not infer either composition or indivisibility from the gap.

#### B.1.5:4.6 - Select A Structure Below The Whole-Method Threshold

When the organization itself answers a needed question, use A.22 to select a `U.Structure` over independently identified Methods and obtaining relations. State its four identity discriminators: constituents, selected relation occurrences, applied constraints, and use frame. Ordinary prose or an existing adequate description can supply them.

An asserted dated selection Work needs its A.13/A.15.1 grounds; add an operation binding or result episteme when the receiving claim needs one. A local comparison can also suffice without selecting a structure. `MethodRelationStructure` is a local designator for a selected structure, not a new U-kind.

**What relation can we use already?** For a selector, establish which alternatives it admits under which conditions. For a Method family, establish the refinement, substitution or dispatch relations the question requires. For a diagram or mathematical model, find what each relevant mark denotes and check the relation it depicts against the rules or observations. Where the Method allows a change, such as a different order, supplier or fallback, trace it through both accounts. Check that every case grouped under the same mark permits the inference you need (§4.2). In a plan, recover the order the tasks require. These results can serve their own uses while the composition question stays open ([§5.3](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1553---learned-model-pipeline)).

Where labels recur under different effective reference schemes, resolve their local senses. An F.9 Bridge between senses can explain a correspondence. Establish Method identity independently under A.3.1.

The selected structure is a dependent organization for its named use. It does not create its constituents or relations, become a Method, or supply holonhood. Conversely, the internal construction of one Method whose composite qualification has been established does not become a second generic structure merely because a diagram can display it. Select a `U.Structure` when the organization itself is needed to answer the question or guide the work.

A selected structure is useful when the question concerns relation organization and does not require a composite Method.

### B.1.5:5 - Archetypal Grounding — Worked Slices

#### B.1.5:5.1 - Manufacturing Recipe

`AssembleFrame`, `InstallMotor`, `AdaptMotorConnector`, `RunFunctionalTest`, and `BuildAndVerifyPumpUnit` are `U.Method` values already identified under A.3.1; the last is now the candidate for a composite-method qualification. The four participant-determined occurrences `methodPartOf(AssembleFrame, BuildAndVerifyPumpUnit)`, `methodPartOf(InstallMotor, BuildAndVerifyPumpUnit)`, `methodPartOf(AdaptMotorConnector, BuildAndVerifyPumpUnit)`, and `methodPartOf(RunFunctionalTest, BuildAndVerifyPumpUnit)` obtain because the stable whole construction rule names each contribution.

Every already admitted connector-adapter alternative may stand in `methodPartOf` simultaneously; one Work occurrence selecting an alternative does not toggle those atemporal occurrences. Removing a contribution from the construction rule, adding a new admitted alternative, or changing a required order, join, whole result, or boundary outside the declared variations identifies another whole Method.

Here the functional test starts only with the installed motor connected to the test harness. Compare the supplier’s connector with the harness connection the test uses. If the motor cannot connect to this harness directly, use `AdaptMotorConnector` before the test. If the adapter fails, stop the build before testing.

In this one use, `PumpInstallBeforeTest` and `PumpConnectorAdapterJoin` are labels for local compound claim content in the `PumpBuildCompositionDescription-v1 : U.MethodDescription` episteme under A.3.2 and C.2.1, not relation-kind names or occurrence designators. Naming the order `precedesInMethod` would still leave the author to establish what the installed motor must supply for the test ([§4.2](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1542---test-the-composite-method-qualification)).

If several pump-family uses need the same parameterized rule, A.6.RCD can identify a reusable predicate-definition episteme. Only a later named receiver that needs stable occurrences can justify evaluating a derived-kind candidate under E.24 and E.24.UK.

The composite qualification additionally requires the candidate's generic participants, applicability, preconditions, accepted inputs, final effect, what must continue during the test or hold afterwards (for instance, whether the motor must stay connected throughout the functional test or remain connected for delivery), exposed start and abort interactions, encapsulated calibration interaction, failure routes, and reidentification rule. A list of the five names or an arrow diagram establishes none of these facts.

`PumpUnitBuildWork-2026-07-29` may enact the whole through one `enactsMethod` occurrence without four corresponding work parts. If a separately admitted `MotorInstallationWorkPart-2026-07-29` exists, it enacts `InstallMotor` only through its `enactsMethod` occurrence. Resource use, test telemetry, the produced pump unit, acceptance, and evidence remain under their subject patterns.

Start instead from the bench operator's functional test. Which procedures need the operator to run it? The build instructions require the test before release. Suppose the repair manual admits the same test to demonstrate restored service. Its acceptance decision uses the time to reach the required flow as well as the flow subsequently sustained. A warranty desk that accepts a copy of the certificate can use that result without running the test. The first two procedures give reasons to examine the test's design. If the test conditions and definitions meet both procedures’ requirements, a record of elapsed time and sustained flow can answer both. Keeping only the factory's steady-flow pass mark would leave the repair decision open. If the bench cannot measure the elapsed time, the repair decision still needs a timing observation. The repair team must obtain a suitable measurement or choose another admitted test.

#### B.1.5:5.2 - Emergency Intake

`RegisterPatient`, `AssessVitals`, `ClassifyUrgency`, and `RouteToCare` are independently identified Methods. For a one-off protocol review, the practitioner may state two local claims in ordinary language: the intended vital-sign result meaning of `AssessVitals` must satisfy the admitted input meaning of `ClassifyUrgency`; and the declared triage rule decides which admitted urgency category holds from the declared vital-sign conditions and, when the protocol uses them, the declared symptom conditions, then maps that category to one compatible `RouteToCare`.

For each admissible input, does the rule resolve even overlapping conditions to one admitted urgency category and map it to one compatible route? Return a demonstrated defect for repair. Missing observations can leave this patient’s route undecided even when the rule passes. In the review withhold that particular routing conclusion until a permitted route is established. Neither local claim admits `MethodResultPreconditionRelation` or `MethodDispatchRelation`.

The two claims can finish this protocol comparison. If the receiving question instead needs a selected `U.Structure`, recover all four A.22 discriminators: constituents, independently obtaining relation occurrences, applied constraints, and use frame. The local claims cannot be relabelled as relation occurrences. Identify dated selection Work only when that occurrence is asserted, and a separate result episteme when the judgment must persist.

The local claims leave composition open. No reusable whole action, complete precondition-to-result boundary, response to every guard conflict, or whole reidentification rule has been established. Return to [§4](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b154---solution) before treating the local comparison as an account of one reusable Method.

A wall poster may be a carrier bearing an expression that conforms to a publication form. A `U.MethodDescription` edition is the claim-bearing episteme conveyed by the expression; a publication occurrence makes that edition available to an audience for a bounded use.

For intake Work, recover each performer through A.13 and admit the Work independently through A.15.1. Only if this comparison also consumes which assignment covered that Work should it separately check the A.2.1 occurrence and obtaining F.6 attribution; capability or admission claims consumed by entry remain separate. None of these facts is a Method part.

If a later hospital protocol first identifies an A.3.1 Method such as `EmergencyIntakeMethod-v4` with the missing whole semantics, B.1.5 can test its composite-method qualification. Neither a poster, the one-off comparison, nor a later selected structure turns into that Method.

#### B.1.5:5.3 - Learned Model Pipeline

A neural-network pipeline may describe feature extraction, embedding, attention, retrieval, ranking, and explanation generation. Some blocks may be formal substrate or mechanism material, some may be constituents of a `U.MethodDescription`, and some may be recovered as `U.Method` values.

After the candidate whole represented by the pipeline and every claimed part have been independently identified as A.3.1 Methods, that candidate qualifies as composite only when `methodPartOf` occurrences, whole-forming claims at their A.6.RCD dispositions, an account of the accepted inputs and outputs, and a rule identifying the Method across its admissible variations are established. Include the joins, fallback routes, stops and interface decisions on which this particular pipeline depends. Where the grounds for Method composition are missing, identify what the graph does supply. It may be a MethodDescription, a mathematical lens, or an account of the mechanism. A claimed A.22-selected `U.Structure` needs its selection basis and receiving use. A diagram of the fallback registry could tell us which ranker to invoke if the first fails. The diagram relates descriptions and the registry selects a fallback. We still need the rule for what the pipeline as a whole must deliver ([§4.6](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1546---select-a-structure-below-the-whole-method-threshold)).

Suppose one dated training Work enacts the pipeline Method while three independently identified transformations occur: the feature store changes, model parameters change, and the ranking index changes. Common Work, shared data, Method order, and temporal adjacency do not establish transformation parts or one composite transformation.

Without a transformation-composition governor, retain the three transformations and return `missing-governor[transformation-composition]` for the proposed three-change whole; do not call them atomic either.

#### B.1.5:5.4 - Evidence Synthesis And Publication

`CollectDatasets`, `NormalizeSchemas`, `EstimateModel`, `CrossValidate`, `DraftManuscript`, and `EvidenceSynthesisAndPublication-v3` must first be A.3.1 Methods. B.1.5 can qualify the last as composite only when every claimed `methodPartOf` occurrence obtains and its whole-forming claims and constraints pass A.6.RCD's lightest sufficient disposition.

`NormalizeSchemas` must produce data that `EstimateModel` can use as specified. With legacy datasets the team may need adapter Methods. `CrossValidate` may be a critical cutset for later assurance. Suppose the team admits a dataset to `DraftManuscript` only after tracing the observations to their sources. In that case, check the trace for each dataset before drafting, even when publication Work has yet to begin.

A paper draft, workflow diagram, repository, or notebook may be a claim-bearing episteme, a representation, or a carrier; its form does not make it the Method. Publication Work is `U.Work`. Compute, storage, reviewer time, artifact production, release, and acceptance stay with their subject patterns.

`EvidenceSynthesisInterfaceDescription-v3 : U.MethodDescription` states that the Method exposes `Submit()` and `ReleaseArtifacts()`, forwards `CrossValidate.Folds(k)`, and encapsulates ad hoc scrubbing utilities. A submitting researcher can use this boundary account to distinguish supported calls from internal operations.

For the published account, `EvidenceSynthesisMethodsPage-2026-07` is the digital carrier of an ordered-text expression of that edition. `SubmittingResearchersAudienceDeclaration-v1` identifies the authorized submitting researchers; `SubmissionAndArtifactReleaseUse` states the supported submission and artifact-release operations, their conditions and any needed stronger-use boundary. If the selected `SubmissionReleaseBoundaryAccountForm-v3` constrains the arrangement, check that this expression conforms to it.

E.24.PUB tests whether the same expression conveys the required claims, is recoverable from that carrier, and is available to the declared audience for that use. Its five participants and maximal continuous availability interval identify the publication occurrence. Uploading or granting access may establish that availability; an assertion of publication Work has separate A.13/A.15.1 grounds. Availability alone establishes neither actual use nor the Method's composition facts.

#### B.1.5:5.5 - Ordered Preparation And Simultaneous Performance

A music-and-dance performance can contain both kinds of fact. Venue setup, safety checks, and interface checks may need an order before the public performance starts; a failed safety check may stop the unfolding. Preserve that order when the Methods and conditions support it. It is not a level structure.

During the performance, dancing, music making, sound mixing, lighting, and stage coordination may contribute at the same time. If the project identifies one performance Work whole, it may enact several Methods through separate relations. If it identifies several Work occurrences, state which overlap. Do not rewrite these contributions as five stages merely because a production plan or review lists them one by one. Conversely, do not erase setup, cue, or handoff order merely because the overall performance is simultaneous.

For each contribution, establish what must already hold when it begins and what must hold while it continues (§4.2). Preserve every continuation condition, but do not invent order among concurrent contributions.

#### B.1.5:5.6 - Which operations must the recipient repeat?

**Taking a sample.** A delivery team can accept an existing supplier’s test result or inspect the lot itself. On the inspection branch its acceptance procedure calls for sampling and uses the measured quality. Sampling in turn requires choosing locations and drawing samples there. The choice of locations tells the sampler which parts of this lot to test. These are two successive applications of [§4.1](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1541---recover-parts-before-composition). Sampling belongs to the acceptance Method even on a day when the team uses a certificate. To say what the team did that day, look at the [work performed](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1545---keep-method-qualification-and-work-occurrence-separate).

If the team calls selection and collection *layers*, ask which Methods each contains and what result one supplies to the other. Even an accurate measurement at the accessible edge needs a further reason to support acceptance of the whole lot. Who can change the locations if that reason fails?

Now require two independent assessments of this lot in sequence, with the first finding sealed until both finish. The second assessor must wait but must form a judgement without seeing the first finding. Whoever compares them needs both. This separates [the order from the handover](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1542---test-the-composite-method-qualification). A team supervising the process can check that the seals stayed intact without itself making either assessment.

**Deriving an expected answer.** The testing Method requires deriving the expected answer from the approved rule in the test programme and comparing it with the program’s actual answer. A supplier can perform the derivation. The rule says “accept 10 or above”. The program accepts 10. Copying its answer into the test would give the same verdict today. Change just the rule to “accept above 10” and the expected answer becomes rejection. Keep the old rule and change just the program to reject 10. The expected answer remains acceptance. Copying would pass both faulty combinations. A successor can reproduce the comparison only if the expected answer remains available on the terms [the Method requires](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1541---recover-parts-before-composition). If the team can order a fresh test, [who can choose its input](03-b-1-2---coordinate-decisions-about-system-aggregation-and-de.md#b1243---make-interface-choices-about-crossing-relations)?

### B.1.5:6 - Bias-Annotation

The following risks concern cross-domain order-sensitive composition of already identified `U.Method` values. B.1.5 does not cover sole-Method identification, description-only organization, dated Work decomposition, structural mereology, or transformation composition without a governor.

- **Gov:** each `methodPartOf` occurrence and each other whole-forming claim stays with its governor; a named receiver changes how much of the boundary account must be stated or published, not whether a world-side fact obtains.
- **Arch:** the whole is qualified from part Methods and construction facts; order aggregation, a selected A.22 Structure, and a separate claim about the identity of the whole remain distinct architectural objects.
- **Onto/Epist:** Methods and obtaining relation occurrences remain distinct from MethodDescription claims, boundary-account presentation, carriers, publication Work, and publication occurrences.
- **Prag:** ordinary use may stop at local claims; reusable definitions, relation kinds, declarations, publication, and assurance are added only when a named receiving use needs them.
- **Did:** trace what each operation needs from the others. An allowed output can still leave the next operation unable to start (§§4.2 and 5.1). A local choice can be settled before the boundary and identity of a whole Method are known (§§4.6, 5.2–5.3). Check separately which contributions must occur in order and which must be present together (§§4.2, 5.5). A rule may require the next performer to wait for an earlier operation to finish and forbid seeing its result (§5.6).

Construction and boundary accounts are useful when a join or outside reliance depends on them. Keep a local claim when it supplies the needed result, and use another pattern for a different object or relation.

### B.1.5:7 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| `CC-B1.5-1` | The candidate whole and every claimed Method part are independently identified as `U.Method` values under A.3.1 before B.1.5 tests the composite-method qualification. |
| `CC-B1.5-2` | Step wording, description nodes, plan items, Work occurrences, file modules, graph edges, registries, source wording, mechanism material, formal substrates, mathematical lenses, and evidence or publication-use claims are not Method parts by position or label. Keep each with its governor unless it is independently identified as a `U.Method` and `methodPartOf` separately obtains. |
| `CC-B1.5-3` | Every `methodPartOf(partMethod, wholeMethod)` occurrence passes the required-contribution or admitted-alternative test. Its identity is determined by the ordered pair; all bounded alternatives may obtain simultaneously, Work selection does not toggle them, and a changed admitted-part set reidentifies the whole Method or leaves the claim open. One part Method may have several whole Methods only through separately supported pairs and separately qualified whole constructions; no unique parent or closure property follows. |
| `CC-B1.5-4` | Every serial, parallel, guarded, iterative, fallback, adapter, substitution, or typed-join use states a decidable claim and selects A.6.RCD's lightest sufficient disposition. A relation kind and occurrence are required only after independent admission for a named occurrence-semantics use. |
| `CC-B1.5-5` | The already identified candidate Method specifies the participants’ roles in the method as a whole, applicability, preconditions, intended effects, what the performer must do or avoid and what must hold during or after the work, any invariants and where they apply, bounds, accepted inputs and outputs, failure and stop conditions, interface decisions, and reidentification rule before its composite qualification is accepted. |
| `CC-B1.5-6` | Exposed, forwarded, and encapsulated interactions are distinguished because changing the reusable action or admissible boundary changes Method identity. A named caller system, planner system, auditor, substituting-method selection use, or assurance use determines whether the boundary account must be explicit or published; reliance does not create its identity effect. |
| `CC-B1.5-7` | A boundary account states the interactions and conditions needed by its receiver. For publication, distinguish the MethodDescription edition, audience declaration, bounded-use declaration, expression and carrier; add a reusable form when its conformance matters. E.24.PUB supplies expression/bearing predicates and availability identity when needed. Publication Work and designation content remain separate claims. |
| `CC-B1.5-8` | A selected A.22 structure has its four identity discriminators: constituents, obtaining relation occurrences, applied constraints, and use frame. Dated selection Work, an operation binding, or a persisted result episteme has separate grounds when that claim is needed. A sufficient local comparison requires no selected `U.Structure`. |
| `CC-B1.5-9` | When the composite method needs a separate reidentification of the whole or emergence explanation, use `B.2` in addition to the B.1.5 method reidentification rule. |
| `CC-B1.5-10` | A temporal slice, episode, event-log segment, telemetry interval, engine stroke, detector component, or `U.WorkPlan` item is neither a Work part nor a Method part by appearance. Keep each with its subject pattern. A Work part enacts a submethod only through a separate A.15.1 `enactsMethod` occurrence; whole Work may enact the whole Method without mirrored Work parts. |
| `CC-B1.5-11` | A needed order aggregation preserves B.1.4's selected inputs, combining rule, order relations and required join or independence conditions. The `OrderSpec` may be stated in ordinary prose; use a separate record when the receiver needs it; neither adds Method identity nor establishes relation facts. |
| `CC-B1.5-12` | Typed joins name the upstream intended-result meaning and downstream precondition, plus an adapter or governed correspondence when those meanings differ, and a failure route; signatures do not establish the holder's ability. |
| `CC-B1.5-13` | Dated Work, performing Systems, separately declared assignment species, assignment occurrences, obtaining F.6 attributions, resource use and costs, yields, dissipation, telemetry, results, and production, together with separate evidence-, publication-use-, evaluation-, delivery-, and acceptance claims, use their subject patterns and do not become Method identity fields. |
| `CC-B1.5-14` | Assurance hooks identify the dependencies and scope the B.3 claim uses, including cutsets, fragile joins, adapter points or CL-sensitive mappings when relevant; no performance or quality claim follows from composition alone. |
| `CC-B1.5-15` | A method-composition claim establishes no A.14 structural-component relation, work-part relation, or selected-structure identity unless the corresponding predicate separately obtains. |
| `CC-B1.5-16` | Method parts, Work parts, common referents, method order, and temporal adjacency establish neither transformation parthood nor a composite transformation; missing transformation-composition governance returns `missing-governor[transformation-composition]` for the proposed whole and independently identified changes, without an atomism inference. |
| `CC-B1.5-17` | A composition inferred from a first–then or vertical account preserves its continuation conditions and identifies whether contributions are serial, unordered or required together. The Method’s construction can establish this organization. A claim about how the work actually proceeded has its own occurrence grounds. Source order creates no level; simultaneous use creates no Method part, composite Method, Work part, or level. |

### B.1.5:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| "The workflow diagram is the composite Method." | First govern the diagram as `U.MethodDescription` or another representation; identify the candidate and part Methods under A.3.1, then test `methodPartOf`, whole-forming claims at their A.6.RCD dispositions, whole semantics, boundary, and reidentification. |
| "Step A is part of the Method because it is a box." | Recover whether the box denotes a `U.Method`, description node, plan item, Work occurrence, claim, or lens expression; test `methodPartOf` only for an independently identified Method. |
| "Parallel branches can join because the picture rejoins." | State which branches may proceed in either order, what the receiver needs from them and which combinations satisfy that need. If the Method requires a join, specify its condition, any necessary correspondence and what becomes possible or remains blocked when it fails. Use A.6.RCD's lightest sufficient disposition. |
| "The production plan lists five Methods, so the practice has five stages." | Preserve any setup, handoff, or continuation order. Recover any required joint contribution from the arrangement. Use the occurrence evidence when the question concerns a performed case. The plan's row order establishes neither a total sequence nor a subject level. |
| "The selector table is the Method." | What does the table let the user decide? A local comparison can suffice (§4.6). For a registry or a set of candidates to pass on, use `G.5`. Select an A.22 structure when the receiving use needs that organization and all four discriminators are established; otherwise retain the sufficient local comparison. A composite Method needs its construction and commitments for the whole. |
| "The run proved the method structure." | Record the run as `U.Work`; relate it to the method through `enactsMethod` and use evidence only through its governing relation. A successful run neither creates method parts nor settles reidentification. |
| "The phase is a method step." | Recover the subject: use the carrier's identity rule plus proper A.14 `PhaseOf` for one unchanged non-Work individual, C.2.1 for distinct MethodDescription epistemes and any obtaining edition relation, or A.15.1 for Work temporal parts and occurrences. None is a Method part unless a `U.Method` and `methodPartOf` independently obtain; use B.2 only for a separately current whole-reidentification, supervision, or closure claim. |
| "The join improves throughput, so the method has emergence." | Identify the characteristic and the dependencies that govern the claimed gain, such as a bottleneck when one is decisive. Then open B.2 only when a separate claim about reidentifying the whole remains. |
| "The boundary-account prompts define the Method." | Recover the Method and its construction facts first. The account describes those facts; a selected form constrains eligible expressions. Use E.24.PUB when the publication relation or form conformance matters. |
| "The boundary account is a nice diagram." | State the interactions and their conditions. If a receiver depends on publication, identify which description edition is available to which declared audience and use through which expression and carrier. Open E.24.PUB's further predicates for the unresolved publication question. |
| "The same Work and referent make the transformations one composite." | Identify each transformation under A.3.4. Without a transformation-composition governor, return `missing-governor[transformation-composition]` for the proposed whole and independently identified changes; infer neither composition nor atomism. |

### B.1.5:9 - Consequences

B.1.5 buys inspectable Method composition without confusing the candidate Method, composition claim, MethodDescription, selected Structure, Work occurrence, resource use, and assurance argument. The practitioner can say which Methods are parts, which ordinary whole-forming claims and constraints qualify the candidate as composite, which interactions belong to its boundary, what Work enacts it, and where a stronger claim must stop.

The cost is proportionate explicitness: Methods, `methodPartOf` occurrences, whole-forming claim content, order and join conditions, interface decisions, whole semantics, and reidentification must be stated before the composite qualification can be relied on. Ordinary use can stop at local claims; reusable definitions, relation kinds, declarations, publication, and assurance are added only when a named receiver needs them.

### B.1.5:10 - Rationale

Tracing a part to the construction rule exposes brittle joins and accidental external dependencies before anyone relies on the Method. Order can decide whether an output will still be usable. The rule decides whether producing it belongs to the Method. `Gamma_method` concerns ways of doing. For resources actually used apply `Gamma_work`, for assurance B.3, for a selected organization A.22 and for a separate question of whole reidentification B.2.

### B.1.5:11 - SoTA-Echoing

The following published treatments provide bounded comparisons for Method composition. Their models illuminate distinctions; applying those distinctions to FPF Methods uses the construction and identity tests above.

| Published treatment and its contribution | Use in B.1.5 | Applicability limit |
| --- | --- | --- |
| Case and decision models in [CMMN 1.1](https://www.omg.org/spec/CMMN/1.1/About-CMMN) (2016) and [DMN 1.5](https://www.omg.org/spec/DMN/1.5/About-DMN) (2024), object/event records in [OCEL 2.0](https://www.ocel-standard.org/), and traces in [OpenTelemetry 1.58.0](https://github.com/open-telemetry/opentelemetry-specification/blob/v1.58.0/specification/overview.md) describe different objects. These named editions supply historical comparison examples; A.15 and A.15.1 govern the Work claims. | Distinguish a reusable composition account from records about its enactment. Recover the Methods and construction facts, then use the Work or evidence predicates for what happened. | A model or telemetry representation can support a claim without itself being the Method or establishing Method parts. |
| [Bosman et al., “A Calculus for Scoped Effects & Handlers”](https://arxiv.org/abs/2304.09697) (2024) separates syntax from handling semantics and provides explicit forwarding of scoped operations. [Matache et al., “Scoped Effects as Parameterized Algebraic Theories”](https://arxiv.org/abs/2402.03103) (2024) develops equational reasoning for scoped operations. | Use these software examples to examine scope, typed joins, forwarding and boundary behavior. Explain the preconditions, result meanings and failure routes of the proposed Method composition in its domain. | These calculi supply no general Method identity for manufacturing, clinical or organizational work. An FPF boundary change affects identity when it changes the reusable action or admissible boundary under A.3.1. |
| [Gogioso et al., “Constructor Theory as Process Theory”](https://arxiv.org/abs/2401.05364) (2023) connects abstract tasks to physical processes through a compositional formal treatment. A.3.1 develops the Method-side comparison. | Retain the distinction between a specified task and a process that realizes it when examining composition and enactment. | The formal bridge does not by itself identify an FPF Method part or dated Work; use their predicates. |
| [Borgo and Righetti, “Towards Applied Constructional Ontology”](https://journals.sagepub.com/doi/10.3233/FAIA250480) (2025) examines choices and difficulties in applying constructional approaches to foundational ontologies. A.1 develops the construction-sensitive comparison. | State constituents, construction facts and identity choices instead of treating a diagram or label as a constructed whole. | Method composition retains its predicate. Its order is not structural parthood, and the source's exploratory ontology comparison supplies no ready-made Method composition rule. |

### B.1.5:12 - Relations

B.1.5.CM constructs the prospective whole, constituent contributions, joins and boundary account that this qualification consumes. C.32.MWA.PP separately compares performance and provision arrangements. Useful cooperation or a shared provider does not supply a missing Method whole. When the question is how to teach the whole in a framework, use E.4.CM §4.5. A recurring problem can call for selecting the whole Method before the practitioner knows which familiar parts it uses.

- Uses `A.1` for the general non-agentive-holon recognition boundary; A.1 does not supply Method-part or whole-forming facts.
- Uses `A.3.1` to identify the candidate Method and every part Method before B.1.5 tests the composite-method qualification; B.1.5 governs only `MethodPartOfRelation` and the composite-construction test.
- Uses `A.6.RCD` for serial, parallel, guarded, iterative, fallback, adapter, join, substitution, and other whole-forming claims. Existing direct predicates, local compound claims, and reusable predicate definitions are valid stopping results; only a named occurrence-semantics need requires `E.24 for a kind candidate` and `E.24.UK`.
- Uses `A.6.REL` only when an independently admitted relation kind has an obtaining occurrence whose identity a receiver consumes. B.1.5 does not manufacture occurrence semantics for ordinary claim content.
- Uses `C.2.1` to identify predicate-definition, signature, and MethodDescription epistemes and any later episteme with changed identity-bearing content. Uses `EpistemeEditionRelation` only when C.2.1's historical-continuation predicate obtains; distinguish a non-continuing replacement from unresolved continuity (§4). A predicate definition may satisfy ordinary A.6.0 `U.Signature` membership; only an admitted relation kind can have a `RelationSignature`.
- Uses `B.1.4` when the receiving question needs order aggregation or its specification, with the selected inputs, combining rule, order relations and required join or independence conditions. `OrderSpec` states the required ordering; it needs no separate record when ordinary prose suffices.
- Uses `A.3.2` and `C.2.1` for MethodDescription claims and identity. Uses `E.24.PUB` when publication affects the receiving use: start with the edition, audience, bounded use, expression and carrier; recover further expression, bearing, form-conformance or availability predicates for the question that remains. Publication Work and designation remain separate.
- Uses `A.22.CGUS` when a first–then, guarded, branching, or returning unfolding is the useful result; an unfolding position is not a subject level or evidence that all contributions are sequential.
- Uses `A.15`, `A.15.1`, and `A.15.2` for dated `U.Work`, `enactsMethod`, and plans; uses `A.2`, `A.2.1`, and F.6 for local system-role-kind and Method alignment, separately declared assignment species, assignment occurrences, and obtaining Work–assignment attributions. The Method does not act, and neither a system-role kind nor an assignment performs Work.
- Uses `B.1.6` to construct a resource-accounting rule for prospective Works, derive a conditional bound from a proposed arrangement, or aggregate actual use through `Gamma_work`. A report of actual consumption relies on the relevant Work and resource relations.
- Uses `B.3` for cutset, weakest-link, CL-sensitive mapping, and assurance claims; composition alone supplies no assurance verdict.
- Uses `A.22` when the receiving use needs a selected organization and its four identity discriminators are established. Ordinary comparisons can finish without that claim; a dated selection occurrence has its separate Work grounds.
- Uses `C.13` only after B.1.5 supplies Method parts, whole-forming facts and constraints, and the whole reidentification rule; C.13 consumes those facts but does not create them or require one relation kind per fact.
- Keeps A.14 structural-component parthood distinct from Method composition; uses `B.3.5` only when its additional assurance profile is elected for the structural claim.
- Uses `B.2` when a separate reidentification of the whole or emergence-family explanation is current; ordinary composite-Method identity still needs its B.1.5 rule.
- Use `G.5` to register a Method family or establish which candidates to pass on. A local fallback rule can suffice (§4.6). For a choice entrusted to one decision maker, see `C.11`.
- Use `C.29` for an unresolved mathematical representation, correspondence or transfer question; an adequate local calculation can suffice. Use `A.6.1` for a needed law-governed operation declaration or application binding, and `E.20` when a proposed change affects mechanism meaning, suite semantics, wiring, governing-definition assignment or citeable-token meaning.
- Uses `E.10` for method, step, process, workflow, ownership/stewardship, requirement, and source wording precision recovery.
- Stops before any positive transformation-composition or transformation-part claim until a governor supplies participants, obtaining semantics, and occurrence identity.

### B.1.5:End
