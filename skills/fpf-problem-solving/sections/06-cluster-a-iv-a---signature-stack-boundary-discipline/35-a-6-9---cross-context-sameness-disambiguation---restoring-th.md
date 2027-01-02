## A.6.9 - Cross-Context Sameness Disambiguation - Restoring the claim behind "same", "equivalent", and "align" (RPR-XCTX)
> **Type:** Relational precision-restoration pattern; Architectural (A) — A.6.P specialisation (RPR)
> **Status:** Stable
> **Normativity:** Normative

**Use this pattern when** a document, table row, boundary statement, or publication claim uses *same*, *equivalent*, *aligned*, *mapped*, or *corresponding* in a way that may hide ordinary designation, a non-semantic lane or id claim, or a real relation between local senses.

**What goes wrong if missed.** A label match, explanation, ID mapping, or partial correspondence becomes global identity or a licence for an unspecified use. Direction, use rule, tolerated loss, evidence, and the actual downstream act disappear inside one umbrella word.

**What this buys.** Separate claims about designation, identity, correspondence and use. State what holds, under which rule, and where the evidence runs out. Add a card only when the claims must travel together.

> **Builds on:** A.6.P for relational prose repair; F.17 for scheme-based SenseCells; F.18 for designation; F.9 for the direct Bridge relation, profile, bounded-use boundary, and card boundary; C.2.1 for claim and description identity; F.0.1, F.7, and F.8 for sense-family and downstream naming discipline; A.7 and A.6.6 for lane and identifier dispatch
> **Coordinates with:** A.10 for descriptive evidence-provenance paths and local reliance dispositions; B.3 for assurance; E.17.0 for View membership; E.24.PUB for publication occurrence, form, and carrier; C.3.3 for the `KindBridge` relation and C.3.2 for a classification grounded under the target kind definition; A.2.6 for scope operations; A.6.3.RT for representation transition; A.22 for structure; A.2.1, A.13, A.15.1, and conditional F.6 for system-role-kind, assignment, and Work claims

Use this pattern when umbrella sameness wording could hide which local senses, designation, lane, identifier, scope operation, representation transition, structure relation, or proposed use is current. The trigger starts a dispatch; it does not oblige the author to assert a Bridge or complete a card. Keep wording whose object, meaning and use are already clear.

For a question of correspondence across semantic contexts, test whether a Bridge obtains. If the relation is unresolved, say which meaning or fact is missing. To judge the use of an established Bridge, ask what must survive in the proposed direction under the stated rule and loss tolerance. Affirm or reject that use when the grounds suffice. Otherwise keep the Bridge and say what remains to establish (F.9 §4.2).

### A.6.9:1 - Problem frame

Cross-context prose routinely compresses a multi-part claim into one adjective: *same*, *equivalent*, *align*, *map*, *matches*, or *corresponds*.

First decide whether this is a Bridge situation at all. A positive F.9 case has two F.17 `SchemeSenseCell` endpoints whose `<ReferenceScheme, LocalSenseClaim>` projections differ, plus an applicable relation-semantic profile whose predicate is true for those cells. Labels, identifiers, systems, mapping implementations, selected structures, cards, and publications may help identify endpoints or support the predicate; none by itself supplies a resolved endpoint or makes the profile predicate true.

If a Bridge obtains, several questions still remain independent:

* what comparison, substitution, translation, explanation, publication, or other use is proposed;
* the direction of that use;
* the use-specific correspondence rule;
* the semantic-loss tolerance for that use;
* whether the C.2.1 claim about that use is affirmative or negative;
* whether current A.10 evidence or B.3 assurance supports relying on that claim;
* whether separate authorization is required; and
* whether any Work, assertion, publication, relation, operation application, or other receiving object actually occurred.

A.6.9 makes that dispatch visible. It prevents an explanation, mapping witness, score, or card from becoming global identity, authorization, or proof of performance.

### A.6.9:2 - Problem

When an umbrella predicate is offered as a complete answer, check what the context and the applicable rules actually warrant. These further inferences can fail:

* **Symmetry hallucination:** “equivalent” is read as symmetric even when the intended relation is narrower or broader.
* **Relation-to-use jump:** a true correspondence is treated as sufficient for the requested comparison or substitution.
* **Loss erasure:** “same” implies lossless transfer although units, granularity, preconditions, or stance differ.
* **Permission confusion:** “A is suitable for this comparison” is read as permission or authorization to perform it.
* **Implicit inversion:** relation symmetry is treated as two safe use directions, or endpoint order is mistaken for the safe inclusion direction.
* **Occurrence smuggling:** a named “publication use” or “mapping use” is treated as an actual publication or mapping operation.
* **Temporal incoherence:** an unpinned claim silently combines different glossary, schema, code-list, ontology, or model editions.

These are ontology and inference defects, not merely word-choice defects.

### A.6.9:3 - Forces

| Force | Pull | Push |
| --- | --- | --- |
| Brevity | One word such as “same” can refer back to an established match. | Check which object, action, direction, rule, tolerance and stopping point are recoverable in context. |
| Practical interoperability | Teams want shared labels and reusable mappings. | Shared labels and running code are not semantic identity or proof of a safe use. |
| Relation versus use | One semantic relation can remain fixed. | Different uses of it can have opposite polarity or different evidence. |
| Direction | A relation may be symmetric or oriented. | Every proposed use still has its own source-to-receiving direction. |
| Evidence evolves | Counterexamples and warrants change. | Evidence change should reopen reliance without silently reidentifying the Bridge. |
| Version drift | Canons and models change by edition. | The relation profile needs an applicability and as-of basis. |
| Practical safety | Cross-context reuse can save work. | Suitability, reliance, authorization, and actual performance must not collapse. |

### A.6.9:4 - Solution

Recover **what must be the same and for which action**. Look for the first step where one thing would be used in place of the other, or where a claim about both would be made. Which difference could matter to the answer, the grounds or the work still possible there? Take the applicable branch for each claim the sentence makes:

1. **Ordinary designation inside one semantic bounded context.** If both expressions resolve to the same `<ReferenceScheme, LocalSenseClaim>` projection, use ordinary designation. This settles the sense question without an F.9 Bridge. Use F.18 only when a durable name is needed. If the extent of a claim is also at issue, compare the two sets of slices under A.2.6 §7.6. A refit leaves the set unchanged. A revision can add slices, remove them or do both.
2. **Lane or reference-plane repair.** If the sentence confuses Object, Description, Carrier, or `CHR:ReferencePlane`, restore the kinds under A.7 or the governing plane rule.
3. **Identification or indexing.** If the sentence means same id, key, code, or index target, apply the identification or indexing rule. Use A.6.6 when the relation or its participants remain hidden. Identifier equality does not establish meaning correspondence.
4. **Scope operation.** For claim extent, recover the `U.ClaimScope`. Use A.2.6 §7.6 for changes of scope or expression and A.2.6 §7.5 for translation. `translate` requires an independently obtaining F.9 Bridge and a separate affirmative claim for that use, direction, rule and tolerance. Representation Work and structure crossing have their own conditions (items 6 and 7).
5. **Other locality hidden by context wording.** Route interpretation to the effective interpretation rules (`ReferenceScheme`); claim extent to `U.ClaimScope`; empirical grounding to one `EpistemeEmpiricalGroundingRelation`; time to the qualification window required by the temporal predicate; a deliberately asserted actual composite project Work to A.13, independent A.15.1 admission and A.15.6; viewpoint use to the E.17.0 viewpoint relation and one `U.ViewpointRef` resolving P; and any world-side subject claim to the pattern that defines its relation predicate and obtaining condition. A bare context word supplies none of these governed objects or claims.
6. **Representation transition.** A representation change is not a Bridge. For ordinary A.6.3.RT use, name the same concern, content to survive, target representation, source comparison, and supported use with its material limits. Add a source-return condition when a limitation, representation feature, misunderstanding or risk makes return necessary for that use, and name its destination. When a dependency across interpretation rules or another use makes claim identity material, independently constitute source episteme `X` and receiving episteme `Y`, require `EntityOfConcern(X)=EntityOfConcern(Y)` exactly, and state `v : X -> Y` with the relation between the endpoint interpretation rules, preservation, loss, and prohibited strengthening. Assert `RepresentationTransitionRelation@Context` only when every six-participant obtaining condition and actual dated representation-transformation Work are present; performed Work alone neither proves `v` nor makes that relation obtain. A Bridge supplies neither `v` nor the Work and makes no transition occurrence obtain.
7. **Structure comparison or crossing.** Identify the structures and what the comparison must establish under their direct rules; use A.22 for `U.Structure` identity. Apply §4.8 only when the receiving question depends on the organization of actual subject crossings among several independently identified `BoundedModelUseStructure` values. A SenseCell Bridge, label, diagram, shared participant, or reference alone supplies neither structure selection nor a crossing. For a required crossing without a direct governor, return the A.6.RCD missing-governor stop.
8. **Cross-local semantic relation.** Resolve two F.17 `SchemeSenseCell` values from different semantic bounded contexts, declare the F.9 relation-semantic profile, and cite a Bridge only when its predicate obtains. Scheme difference, same spelling, a mapping witness, or two endpoint references alone establishes no Bridge.
9. **Proposed use of an obtaining Bridge.** Name action `u`, direction `d`, rule `r` and tolerated loss `t`. Under F.9 §4.2 give a warranted affirmative or negative C.2.1 claim or name the missing grounds. Apply A.10 for reliance and B.3 for a named assurance claim.
10. **Explanation or unresolved proposal.** Say plainly what remains unestablished. A candidate or negative card carries no positive occurrence reference.
11. **Claim that the use happened.** Name the actual receiving object and use the rule that defines the claim about that object; the use position inside the C.2.1 claim is not that object.

For A.6.9, **semantic bounded context** is a Plain practice name for the local interpretation basis recovered from one cell's `<ReferenceScheme, LocalSenseClaim>` projection. It supplies only that interpretation basis; each receiving object or relation remains governed by the applicable branch above. Representation transition, A.2.6 scope translation, F.9 local-sense Bridge, and direct structure crossing remain four independently governed moves.

#### A.6.9:4.0 - Trigger and endpoint recovery

Open the dispatch when **same**, **identical**, **equivalent**, **align**, **map**, **match**, **correspond**, *treat as*, *reuse*, *share*, *unify*, *canonical source*, *synced*, *normalized*, *one-to-one*, *same ID*, or *mirrors* could hide the current object or action. Apply equivalent triggers in any language.

If the dispatch leaves a semantic-correspondence question, resolve the local senses before deciding whether a Bridge is current. A shared semantic-context projection still exits through ordinary designation. Each candidate endpoint reference must be a `SenseCellAddressRef` resolving one F.17 `SchemeSenseCell`. Keep the cell distinct from each C.2.1 description episteme about it, each F.18 designator, and each address reference. A reference resolves the cell, a designator names it, and a description claims something about it; only the cell fills the Bridge endpoint. A string, system, table, class name, file, context label, card, or identifier may be the source expression or a neighboring evidence object from which that cell is recovered. If a token is metonymic — *the system*, *the model*, *the service*, *that table* — derive the possible referents from the passage and the conventions available to the intended reader. Trace each through its first use (§4). Identify the local expression and claim to the extent those grounds allow. If either endpoint remains unresolved, keep the sentence explanatory and return `unresolved SenseCell endpoint`.

Pin the endpoint reference-scheme and local-sense-claim editions, or an as-of basis, when the correspondence can change with a canon or model edition. `Γ_time` may be used as a compact card label for that basis. It is not a participant. It contributes to profile identity only when it states the profile's applicability or as-of basis.

Before testing a Bridge, check ontological strata. C.3.3 establishes only the `KindBridge` between source and target local kinds. For target classification, first check whether the target `KindSignature` edition admits this candidate and slice (C.3.2 §6). Only an admissible case receives a judgement. Reuse an applicable result or make the target judgement if it is still needed. The source classification and bridge alone leave target membership open. Use the pattern that defines the measurement claim for value normalization, A.2.1 for system-role assignment, A.13 and independent A.15.1 admission for actual Work, with F.6 only for precise assignment-bound attribution, E.24.PUB for publication occurrence, form, and carrier, and A.6.3.RT for representation transition. F.9 can supply a semantic premise needed by one of those claims; each neighboring claim obtains only under its named subject pattern.

#### A.6.9:4.1 - Stable lens: relation, use claim, reliance, and receiving object

Keep these objects distinct:

1. **Bridge occurrence.** The direct relation has exactly two F.17 cell participants and obtains under one F.9 profile.
2. **BridgePredicateProfile.** It contains only Bridge kind, kind-defined symmetry or orientation, endpoint-sense readings, relation-specific correspondence or difference condition, applicability and as-of basis, Boolean truth condition, and stop dependencies.
3. **Bounded-use claim.** An ordinary C.2.1 claim says whether the obtaining Bridge is suitable for `<u,d,r,t>`. Its EntityOfConcern is the Bridge; its ClaimGraph designates the use, direction, rule, tolerance, and polarity; its effective scheme interprets them.
4. **Optional Bridge Card.** It packages claims and evidence when durable reuse pays. It neither creates the relation nor grants the use.
5. **Separately governed receiving object.** If the use happened, its Work, assertion, publication, direct relation, operation application, or other object keeps its own participants, obtaining or performance condition, and identity.

```text
Bridge(SourceSenseCell, ReceivingSenseCell; BridgePredicateProfile)
```

Use that notation only after the F.9 predicate passes. For a proposal, write `candidate Bridge(...)` or use a candidate card with no positive occurrence reference.

Changing `u`, `d`, `r`, or `t` changes the bounded-use claim, not the Bridge. Changing evidence, an independently established relation cited by the A.10 path, the local `RelianceDisposition`, or a B.3 claim, record, or disposition reopens reliance without reidentifying the Bridge or the bounded-use claim. A changed endpoint or relation-semantic profile identifies another Bridge candidate.

#### A.6.9:4.2 - Claim skeleton

Use this table for the semantic branch. The action, direction, rule, and tolerance rows apply only to a proposed use of an obtaining Bridge.

| Item | When required | Meaning and stop |
| --- | ---: | --- |
| `SourceSenseCellRef`, `ReceivingSenseCellRef` | every Bridge candidate | F.17 addresses; unresolved endpoints stop the semantic branch. |
| semantic-context projections | every Bridge candidate | Derived `<ReferenceScheme, LocalSenseClaim>` pairs; they must differ for F.9. |
| `BridgePredicateProfile` | every Bridge candidate | By-value relation semantics only; a label or id is insufficient. |
| `BridgeKind` and relation orientation | profile and readable explanation | What semantic correspondence or difference is claimed; not a use licence. |
| applicability / `Γ_time`, truth condition, dependencies | profile | When and how the direct predicate is tested; missing dependencies stop without inventing an occurrence. |
| action `u` | every proposed use | What the reader proposes to compare, substitute, translate, publish, or otherwise do. |
| direction `d` | every proposed use | Use-source to use-receiving order; relation symmetry supplies no direction by implication. |
| rule `r` | every proposed use | The correspondence rule the action will follow. |
| tolerance `t` | every proposed use | Which semantic loss is acceptable for this action; observed loss remains evidence. |
| polarity and effective ReferenceScheme | every bounded-use claim | Whether the claim is affirmative or negative and how its designations are interpreted. |
| Reliance on the claim | proposed reliance on this use | Recover the A.10 provenance path and the direct relations it cites. For ordinary reliance on this use require `pass`. For a named assurance claim require B.3 `supported-for-use` for that use. Neither a narrower result nor `assurance-needed` suffices. |
| permission result | only when permission is required | Cite the A.2.8.PER result the use needs: an obtaining strong grant, weak non-prohibition finding, exercise relation, or conflict result. Policy and predicates supply grounds; they are not that result. |
| receiving-object ref | only when the use is said to have happened | Work, assertion, publication, relation, application, or other object under its subject pattern. |
| `ClaimMode` and card EntityOfConcern | only when a card pays | Actual card concerns the obtaining Bridge; candidate or negative card concerns the admitted F.9 Bridge relation kind and carries proposed endpoints and profile in its ClaimGraph. |

Only the two endpoint cells fill the direct relation's participant slots. Use content is ClaimGraph content, not another relation participant or profile component.

#### A.6.9:4.3 - Judgement and change

For a membership comparison, find what each definition classifies. Can both apply to the same subject? Establish the range on which you can test both. If the subjects are merely related, identify that relation before drawing any inference from one classification to the other (§5.1). On a common range, work from the two definitions. Can a case meet both, only the first, only the second? Try satisfying one definition while breaking a condition of the other. To rule a combination out, show why it is impossible throughout that range. Use the actual profile condition for any further claim about meaning. State the F.9 kind warranted by the correspondence or difference at issue: `Equivalence`, `Narrower-than`, `Broader-than`, `Partial-overlap`, `Disjoint`, or one declared cross-family relation kind. The kind settles relation semantics only.

If a Bridge obtains and a use is proposed, judge that use separately:

* `Partial-overlap` can support an affirmative label-use claim when its rule preserves the named differences; the Bridge does not grant that use automatically.
* `Disjoint` can support a contrastive explanation. A substitution that requires shared meaning receives negative polarity; other proposed uses still need their own rule and tolerance.
* `Equivalence` is symmetric, but `A -> B` and `B -> A` are different use claims.
* For inclusion, try two cases the broader rule treats alike. One may meet a narrower condition that the other fails. Membership in the narrower class entails membership in the broader. Established exclusion from the broader excludes from the narrower. Missing evidence establishes neither. Use the direction that preserves the inference the action needs, then check the rule, tolerance and reliance for that use.
* For a broader-to-narrower use, establish the target conditions required by that use. This may require fresh classification, a bounded use restricted to qualifying cases, or refined cells with a separately tested Bridge. Merely changing a profile cannot make an unsupported use safe.
* Type-structure reuse requires a separate claim naming the structural rule and loss tolerance. For each relation you use, check whether its counterpart must hold in the other account. For an operation, compare translating the source result with applying the receiving operation to the translated inputs. Establish that both routes are defined throughout the range claimed. To show that each possible source result remains possible, find a receiving counterpart for each within tolerance. To transfer a guarantee by this comparison, start instead with any result the receiving operation can give. Match it to a covered source result and show that the permitted difference preserves the guarantee. For equivalence of possibilities check both directions. Where a participant must select the result, also show how to secure it on the information available at the choice (§4.1 of A.6.S). For a subtype link, identify what corresponds to each kind and compare the conditions for membership on both sides. Would each instance the receiving subtype admits also meet the receiving supertype's conditions? Check any additional laws that the proposed inference needs. A `CL` number cannot settle this.

`CL` may remain optional evidence shorthand: `0` contradicted, `1` weakly comparable, `2` bounded support with counterexamples, `3` matched stated invariants with no current material counterexample. It is neither profile identity nor a suitability threshold.

Narrate changes by the object that changed:

1. when an endpoint changes, identify the new source or receiving cell;
2. replace the Bridge profile when its relation-semantic content changes;
3. revise the bounded-use claim when `u`, `d`, `r`, `t`, effective scheme, or polarity changes;
4. retest the fixed Bridge predicate when endpoint facts or dependencies change;
5. reassess reliance when evidence, currentness, a direct relation cited by the A.10 path, the local `RelianceDisposition`, or a B.3 claim, record, or disposition changes;
6. revise the Bridge Card when its package content changes;
7. when reporting a publication occurrence, identify the published Bridge Card edition; and
8. identify the actual receiving object when the use is claimed to have happened.

An inverse asymmetric relation and any direct A-to-C relation require their own profiles and tests. Two chained Bridges do not entail a third.

#### A.6.9:4.4 - Lexical guardrails

When normative or decision-carrying wording leaves its meaning unresolved, expose the action and any necessary stop:

| Intended meaning | Plain action | Follow-through |
| --- | --- | --- |
| ordinary same-context designation | “Both expressions designate this local sense.” | Make the common interpretation recoverable; use F.18 only for durable naming. No Bridge is needed. |
| cross-family semantic interpretation | “Use A to explain B by rule R.” | Test the cross-family Bridge and the separate explanation-use claim. State a non-use restriction only when its independently grounded contrast changes this use. |
| naming convenience | “Use a common heading for the comparison. Keep the original criteria and judgements distinguishable (§5.1).” | For a cross-context semantic use, establish the Bridge and state the direction, label rule and tolerated loss in a C.2.1 claim. |
| directional substitution | “For calculation X, read A as B by rule R within tolerance T.” | Obtaining Bridge, affirmative claim for `<X,A->B,R,T>`, and current A.10 `pass` or, for a named assurance claim, B.3 `supported-for-use` for X. A proposed reverse use requires its own claim. |
| type-structure reuse | “Use this row to infer membership of the broader kind only where the receiving rules warrant inclusion and any loss stays within T (§4.3).” | Obtaining Bridge plus a separately warranted structural-use claim. |
| contrast | “These senses differ in this stated way.” | An obtaining Disjoint or Partial-overlap Bridge can support the contrast. Judge any proposed substitution separately under its rule and tolerance; contrast alone supplies no blanket prohibition. |
| unresolved proposal | “The mapping is available, but the semantic relation is not established.” | Candidate card or plain stop naming the missing endpoint, predicate fact, or dependency. |

Keep clear same, align or map wording, including in technical prose. Add a non-inference only when the rejected reading has independent local grounds, a plausible intended reader could take it here, and the distinction changes truth, understanding or action. Use the smallest sufficient correction under F.19:4.

#### A.6.9:4.5 - Disambiguation guide

| Trigger | First question | Default route | Stop |
| --- | --- | --- | --- |
| “A is the same as B” | What are you identifying or proposing to use in place of what (§4)? | check the relevant identity or designation rule, then use F.9 for a remaining question about distinct cross-context senses | unresolved senses stop that semantic comparison |
| “Align A and B” | Shared label, comparison, substitution, or structure use? | name the proposed action; test F.9 only if a semantic-correspondence claim remains | mapping score alone establishes neither relation nor use |
| “Map A to B” | Semantic reading or operational transformation? | operational only: use its defining operation rule, with Work only when performance is claimed; semantic as well: keep code or ETL as potential evidence and test F.9 | code direction is not use suitability |
| “Same ID/key/one-to-one” | What is equal or one-to-one: identifiers, index targets, a mapping, or local senses? | apply that relation's rule; use A.6.6 when its relation or participants are hidden, and F.9 only for a remaining cross-local semantic claim | collision-free ids do not establish sense identity |
| “B is a view/projection of A” | View membership, representation, or sense reuse? | E.17.0 for View membership; the applicable representation pattern for construction; C.29 for an unresolved mathematical-lens choice, correspondence, or transfer question | try satisfying the retained conditions while breaking an omitted one. If possible, check whether the loss affects the intended inference or exceeds tolerance. Then limit the affected use or restore what it needs |
| “Equivalent” | Which local senses and relation predicate; if a use is proposed, what action, direction, rule, and tolerance? | test the claimed relation directly; assess another F.9 kind when the receiving question needs it | symmetry alone grants no use |

#### A.6.9:4.6 - Mapping witnesses are not Bridges

A lookup table, aligner model, transformation function, API or ETL step may implement or represent a mapping. Its content may express claims or supply grounds for a Bridge or a bounded-use judgment; its mere presence or successful execution does not establish either. Code may run A → B while the semantic relation is symmetric, oriented the other way or absent. Even an obtaining Bridge needs a separate judgment for the operation's rule and tolerated loss.

Assess a mapping witness's content and grounds against the F.9 predicate. Recover an A.10 account when provenance, currentness or reliance must remain replayable; use a Card when reusable packaging is warranted. For a proposed use follow item 9 in §4, including when suitability remains open.

#### A.6.9:4.7 - Coordination boundaries

- **Naming and endpoint objects:** F.18 selects designators; F.17 governs scheme-based cells and rows. A `SchemeSenseCell`, C.2.1 description episteme, designator, and resolving reference remain distinct; none creates a Bridge.
- **Reference scheme and scope:** C.2.1 is the pattern for the effective interpretation rules (`ReferenceScheme`); A.2.6 is the pattern for `U.ClaimScope`, changes of extent, `refit` and `translate`. For `translate`, use the Bridge and affirmative bounded-use claim required by A.2.6 §7.5. Check representation Work or structure crossing separately when claimed.
- **Grounding:** C.2.1 alone supplies an `EpistemeEmpiricalGroundingRelation`. Its grounding holon is the participant against which covered empirical claims are grounded; it is not assumed identical to the episteme's EntityOfConcern.
- **Time:** the qualification window is part of the temporal or subject predicate and assertion. F.9 profile applicability or `Γ_time` does not become a generic context or time participant for another claim.
- **Project wording:** keep an ordinary project label or plan under its own meaning. When an actual composite project Work is deliberately asserted, use A.13, independent A.15.1 admission, and A.15.6 with work parthood. A label, plan or Bridge alone establishes no such occurrence.
- **Viewpoint:** E.17.0 governs the direct `EpistemeViewpointConformanceRelation`; one `U.ViewpointRef` resolves viewpoint episteme P. The viewpoint, its reference, candidate/View episteme, and evaluator remain distinct.
- **Evidence and assurance:** A.10 is the pattern for evidence provenance and local reliance; B.3 is the pattern for assurance claims, records, and explicit dispositions.
- **Representations and publications:** E.17.0 governs conformance-dependent View membership and E.24.PUB publication occurrence/form/carrier. Apply the direct representation rule; use C.29 for an unresolved mathematical-lens choice, correspondence, or transfer question. A.6.3.RT starts an ordinary same-concern representation move with content to survive, source comparison, material loss and supported use. Add a source-return condition and destination when return is needed for that use. Its triggered construction independently identifies `X`, `Y`, and `v`; actual representation-transformation Work is required only for the six-participant occurrence.
- **Kinds and classifications:** C.3.3 establishes the `KindBridge` between source and target local kinds. Check applicability under the target kind, `KindSignature` edition and slice (C.3.2 §6). Only an admissible request receives a judgement of `true`, `false` or `unknown`. F.9 supplies only local-sense correspondence needed by that use.
- **Structures:** identify the structures under their defining rules and use A.22 for `U.Structure` identity. Ordinary comparison uses the criterion needed by the receiving question. When §4.8's crossing-organization question is current, A.1.1/A.22 independently establish each participating `BoundedModelUseStructure`; the conditional cross-structure rule additionally requires governed crossings and all four structure discriminators. A SenseCell Bridge cannot substitute for that architecture.
- **Direct subject relations, Work, and system-role claims:** a world-side relation obtains under its own predicate and participant conditions, independently of whether an assertion describes it. A.2.1 governs assignment. Actual Work requires A.13 and independent A.15.1 admission; F.6 applies only for precise assignment-bound attribution, and A.15.6 for the separately claimed composite Work. A semantic relation or use claim establishes none of those occurrences by itself.
- **Permission:** apply A.2.8.PER and cite the result the proposed use needs—an obtaining strong grant, weak non-prohibition finding, exercise relation, or conflict result. Policy and direct predicates supply conditions or grounds but are not the permission result. Any required authority relation remains separate.

#### A.6.9:4.8 - Structure comparison and conditional cross-structure selection

Use this branch only when the receiving question depends on the organization of actual subject crossings among several bounded model-use structures. First recover every participating `BoundedModelUseStructure` independently under A.1.1/A.22: one model episteme, its admitted model-use holons, the obtaining applicability, actual-use, and fixed-content model-expression-coherence occurrences, the applied constraint claims, and one named bounded-model-use frame. A shared system, model, episteme, scope, or other participant does not merge two selected structures and proves neither overlap nor parthood.

To find candidate crossings, follow an input, decision or update needed in one use back to what would supply or constrain it in another. Check the reverse dependencies too. Next enumerate every obtaining subject-crossing occurrence selected for the proposed organization. For each one, name its participants, relation kind and predicate, direction when asymmetric, applicability, obtaining result, occurrence identity, and recurrence rule, and test them against the pattern that defines those relation rules. An F.9 Bridge relates local senses only. Context labels, edge labels, Cards, registry rows, references, Views, diagrams, and common participants may help locate the proposed crossing's objects or evidence; only an occurrence satisfying its direct governor establishes that crossing. If no current pattern defines a required crossing, stop through A.6.RCD at the missing-governor question; do not replace it with a vague edge family.

Only then apply A.22's conditional cross-structure rule for one named receiving or crossing-analysis use. Declare the substrate as the independently selected `BoundedModelUseStructure` values; the selected relation organization as the obtaining crossing occurrences; the applied constraints and invariants; and the use frame as the question, admissible conclusion or action and necessary use boundary. Those are the four A.22 discriminators. Include an explanatory forbidden reading only under the F.19:4 guard test. The A.22-local label `CrossContextRelationStructure` serves only as a retrieval aid under that rule; A.6.9 gives it no public-vocabulary use. The resulting `U.Structure` is the dependent organization identified by those four discriminators. Container or holon identity, context grouping, and the crossing occurrences remain governed separately. Any `U.View`, Context Map, diagram, Card, or publication that depicts, packages, or carries the organization retains its own identity and relation to it.

A selected structure can be described by its four discriminators without inventing a dated selection Work. If the claim concerns an actual selection judgment, identify that judgment and result under its own rule; preserve a C.2.1 result episteme with the structure as EntityOfConcern when persistence is needed. If a particular dated selection Work is deliberately asserted, establish its A.13 basis and independent A.15.1 admission, with F.6 only for precise assignment-bound attribution; identify the system, Method and participation or A.6.1 bindings required by that Work claim. An accountable decision additionally needs its own decision rule. These objects remain separate from the structure's four discriminators; every selected crossing still needs its direct governor.

### A.6.9:5 - Archetypal Grounding

#### A.6.9:5.1 - Shared heading for IAM User and CRM Customer

The ambiguous sentence is: “An IAM User is the same as a CRM Customer.”

Treat this as a schematic hypothetical illustration. The abbreviated endpoint readings are:

- `SenseCell(IAMRoleReferenceScheme-v3, User-human-or-service-account-role)`;
- `SenseCell(CRMRoleReferenceScheme-v5, Customer-commercial-party-role)`.

These sketches name the intended scheme editions and sense readings. A full case must still resolve each `<ReferenceScheme by value, LocalExpression, LocalSenseClaim>` value, with `User` and `Customer` as the respective local expressions.

First find out what each scheme classifies. If one classifies accounts and the other commercial parties, an account linked to a party does not show common membership. For the heading comparison below, assume both rules classify parties on the same range by eligibility to hold the respective roles. Assume the rules admit some parties under both, some under the first alone and some under the second alone. These premises do not follow from the ambiguous sentence. Profile `P-IAM-CRM-OVERLAP-v2` states the symmetric `Partial-overlap` relation, endpoint readings, overlap and difference conditions, edition basis, truth condition, and required membership evidence. The example additionally stipulates that the profile applies and its predicate is true, and therefore uses `b-iam-crm` as an obtaining Bridge. The profile description lists what a full test needs; it does not supply that test or its evidence.

Now state the use separately. Dashboard team proposes `u-actor-label`: render IAM users as “actors” in a CRM-oriented comparison. Direction `d-iam-crm` is IAM-to-CRM dashboard reading. Rule `r-actor` changes the heading alone. Both eligibility columns keep their own values, including unknowns, and the display still identifies which scheme and criterion each column uses. Tolerance `t-actor` allows the shared label but no eligibility, assignment, workflow, or Work inference. The reader can therefore recover both judgements without inferring either from the other. The C.2.1 claim about `b-iam-crm` is affirmative for `<u-actor-label,d-iam-crm,r-actor,t-actor>`.

Reliance on that claim remains conditional on the descriptive A.10 evidence-provenance path, the independently established direct relations it cites, and `RelianceDisposition=pass` for the named dashboard comparison. A hypothetical passing result would be an additional example premise, not a result recovered from the endpoint sketches. It would not authorize data processing, create a system-role assignment, or prove that a dashboard publication occurred. Reverse label reuse is another bounded-use claim even though the Bridge relation is symmetric.

An optional actual card may package the Bridge claim, this bounded-use claim, observed counterexamples, the A.10 path and disposition, currentness and any independently grounded use restriction that passes the F.19:4 test. Its EntityOfConcern is `b-iam-crm`; the card neither creates the relation nor performs the dashboard work.

If a later workflow isolates `HumanVerifiedUser` and `VerifiedCustomer`, distinguish a restriction to qualifying cases from a change to the local-sense readings. For a case restriction, retain the existing endpoints and establish the target conditions and bounded-use claim. If a reading changes, identify the changed endpoint and test the resulting Bridge candidate. A stronger use claim over the broad cells cannot make a false relation predicate true or establish an unsupported use.

#### A.6.9:5.2 - Unresolved inclusion of Person in two knowledge-graph schemes

The sentence is: “Person in KG-A is equivalent to Person in KG-B.” The named readings are `Person-including-fictional` under KG-A v4 and `Person-real-with-external-id` under KG-B v7. Sherlock Holmes illustrates the fictional-person distinction; the external-id rule adds another membership condition. These cues establish neither `Partial-overlap` nor inclusion.

To test `Partial-overlap`, recover the membership definitions and a common admissible case, an A-only case and a B-only case. To test inclusion, establish the chosen proper-inclusion predicate from those definitions and case facts; the short labels do not supply it. Until then, stop and name the missing membership definition or case fact. No overlap Bridge is asserted by this sketch.

The two proposed uses remain conditional illustrations. If a Bridge obtains, a glossary comparison that labels both rows “Person” while displaying the fiction and external-id differences can receive affirmative polarity only for a stated direction, correspondence rule and loss tolerance, with a warranted A.10 result when relied on. Reject a merge in a specified direction if its rule loses more membership distinctions than the tolerance permits. Those rule and case premises still have to be supplied.

When their basis is supplied, both claims concern the same obtaining Bridge; neither changes its identity. Refining KG-A into `RealPerson` and `FictionalPerson` changes an endpoint and opens a new Bridge test.

#### A.6.9:5.3 - Published NAICS language and a `Conformist` cue

Consider a hypothetical application with the following independently identified objects. C.2.1 identifies the model episteme edition `NAICS-2022-ClassificationEpisteme` by its ClaimGraph, EntityOfConcern, and effective ReferenceScheme; A.1 independently identifies `IndustryClassificationApplication-7 : U.System`. If availability matters, E.24.PUB separately tests `EpistemePublicationRelation(NAICS-2022-ClassificationEpisteme, ClassificationAudienceDeclaration-2, ClassificationUseDeclaration-5, NAICS-2022-TableExpression, NAICS-2022-PDFCarrier)` together with its expression and expression-bearing occurrences. Identify NAICS-2022-TableExpression independently as the keyed typed classification table, and test its conformance to reusable NAICS-2022-TableForm when that form matters. The episteme, publication occurrence, expression, form, carrier, declarations, and application system keep different identities. Publication establishes availability to the audience and use declarations. Access, adoption, applicability, actual use, performed Work, and any application-side parthood remain claims under their own predicates and facts.

Recover the use branch before selecting structure. The [2022 US NAICS manual](https://www.census.gov/naics/reference_files_tools/2022_NAICS_Manual.pdf#page=21), p. 19, classifies establishments by primary activity. A company can run establishments in different industries. Suppose here that `ClassifiedOrganization-42` is a single establishment. Establish the A.13 basis and independent A.15.1 admission of ClassificationWork-4. This model-use claim additionally consumes assignment-bound attribution: require `HolderSystem(ClassificationAssignment-3)=IndustryClassificationApplication-7`, F.6 `performedUnderAssignment(ClassificationWork-4, ClassificationAssignment-3)`, and the application's actual use of the selected NAICS content during that Work concerning `ClassifiedOrganization-42`; only then may `ModelUseRelation(ClassificationAssignment-3, NAICS-2022-ClassificationEpisteme, ClassificationWork-4, ClassifiedOrganization-42)` obtain. A positive `NAICSClassificationModelUseStructure` additionally requires `ModelApplicabilityRelation(NAICS-2022-ClassificationEpisteme, ClassifiedOrganization-42, ClassificationClaimScope)`, fixed-content coherence with the classification-expression episteme under a declared predicate and ReferenceScheme, applied constraint claims naming the edition and classification distinctions to preserve, and `NAICSClassificationFrame`: “Which NAICS edition and distinctions govern the classification of `ClassifiedOrganization-42` as a single establishment?” Model use comes from the actual-use facts above; any application-system parthood claim requires its own predicate and facts. Without the complete A.1.1/A.22 basis, stop at publication availability or the direct relation that does obtain.

Treat DDD *Conformist* only as a Plain cue to a proposed directed subject dependency. Preserve the proposed source, target, direction, adoption condition, dependency predicate, update authority, required preserved meaning, permitted loss, claim scope, and standard-edition basis. A positive occurrence would additionally require participant meanings and fillers, its direct relation kind and predicate, obtaining and applicability conditions, occurrence identity and recurrence, all supplied by one compatible direct subject governor. The label, published-language status, table edge, and selected structure may cue or represent the proposal; only a compatible direct subject governor supplies its predicate and occurrence rules. When no such governor is current, return `missing CROSS-LOCALITY-BRIDGE governor`.

An F.9 Bridge may separately obtain between NAICS-side and application-side `SchemeSenseCell` values and may support one bounded interpretation claim. Adoption, dependency, update authority, preservation of application meaning, and a subject-crossing occurrence remain separately governed claims. A later NAICS edition is a distinct C.2.1 episteme. For the new edition establish applicability, actual use and coherence again before selecting `NAICSClassificationModelUseStructure` under the constraints and frame above. For a question about the organization of crossings, then test each crossing and its preservation and loss conditions under §4.8. Republishing unchanged claims in another form or carrier changes the publication objects only; it does not establish the application's use of another episteme edition.

### A.6.9:6 - Bias-Annotation

This pattern is biased toward:

* **Explicit action over fluent ambiguity.** Expand a phrase where the readings still open lead to different claims, grounds or choices (§4).
* **Relation-use separation.** One Bridge can support several independently tested uses without becoming a licence.
* **Locality of meaning.** Scheme and local-sense claims provide the interpretation basis without a reified context bearer.
* **Evidence humility.** Scores, counterexamples, and invariants inform claims and reliance but do not manufacture relation truth or permission.

The dispatch stays cheap: same-context designation and other directly governed cases stop before F.9. Use the F.9 branch when the current question needs a cross-local semantic relation. A proposed use opens a further question, which can remain unresolved.

### A.6.9:7 - Conformance Checklist

A repaired sentence or boundary statement conforms iff:

1. **Concrete action.** Use the wording and available conventions to identify the object and any intended comparison, substitution, translation, publication or other action. If different readings still fit, check what each warrants at the first use (§4).
2. **Use the applicable subject rule.** Recover only the reference-scheme, scope, grounding, time, project, viewpoint, representation, structure, subject-relation, identifier, system-role or Work claim actually made. A clear ordinary statement does not require all those neighboring objects.
3. **Endpoints.** Every Bridge candidate uses two F.17 cell addresses resolving values.
4. **No context proxy.** Semantic bounded context is the Plain local interpretation basis recovered from the endpoint projection; it is not a project situation, model-use structure, scope, grounding, time, viewpoint, identity, or direct relation participant.
5. **Direct Bridge truth.** A positive occurrence appears only after the profile applies, its predicate is true, and dependencies are present.
6. **Profile boundary.** Profile identity contains relation semantics only, with no use, tolerance, polarity, reliance, authorization, or receiving object.
7. **Separate use claim.** For each proposed use of an established Bridge, name `u`, `d`, `r`, `t`. A C.2.1 verdict on suitability states its polarity and effective scheme. Where neither polarity follows, name what is missing.
8. **Evidence honesty.** Mapping artifacts may carry claims and grounds; evaluate their contribution under the applicable evidence rule. Keep observed loss separate from the permitted loss in the bounded-use claim. CL grants nothing.
9. **Reliance branch.** Recover A.10 provenance and the applicable disposition under §4.2. For a named assurance claim B.3 supplies the result. Check authorization separately.
10. **Receiving-object boundary.** Any claim that the use happened names the actual object and states the concrete claim using the rule that defines its predicate.
11. **Card boundary.** Actual, candidate, and negative cards use the correct EntityOfConcern and never create a Bridge or receiving occurrence.
12. **Change honesty.** Endpoint, profile, use claim, reliance, card, publication, and receiving-object changes remain distinct.
13. **No inferred inverse or composition.** An asymmetric inverse, opposite use direction, or direct A-to-C Bridge gets its own judgement.
14. **Practical result.** The final sentence conveys the useful action and any necessary stop or reopen condition. An explanatory non-inference passes the independent-ground, plausible-reader and contribution tests in §4.4.
15. **Same-locality route.** With the same projection, use ordinary designation. For a change in the scope expression, check both inclusions under A.2.6 §7.6. Neither a refit nor a change in extent alone establishes an F.9 Bridge.
16. **RT boundary.** An ordinary A.6.3.RT note states the same concern, preserved content, representation delta, material loss and supported use. It includes a source-return condition and destination when return is needed for that use. A triggered construction adds `X`, `Y`, and `v`; actual representation-transformation Work enters only when the six-participant occurrence is asserted. None is scope translation or a Bridge.
17. **Structure boundary.** When §4.8's crossing-organization branch is current, each participating `BoundedModelUseStructure` is independently selected; every selected subject crossing satisfies the predicate and obtaining condition defined for that relation, with its participants and occurrence identity explicit; and the conditional A.22 cross-structure selection names substrate, relation organization, applied constraints and invariants, and receiving-use frame. Recover a separately claimed selection judgment or dated selection Work under §4.8; identify a result episteme when persistence is needed and a governed decision when an accountable choice is claimed. Missing relation law returns the A.6.RCD missing-governor stop; shared participants or artifact presence alone establish none of these facts; their content may supply claims or grounds under the applicable rule.
18. **Grounding and endpoint distinctions.** Grounding holon and EntityOfConcern are not assumed identical; every SenseCell, description episteme, designator, and reference remains distinct.
19. **Published-model crossing stop.** For each published model identify its episteme edition and application system. Separate publication occurrence, form and carrier (E.24.PUB). Establish applicability, actual use and coherence for each participating structure independently. For the organization of crossings (§4.8), establish each crossing under its rule and assess preservation and loss. A proposed *Conformist* arrangement still needs these grounds. A positive adoption, dependency, or update-authority crossing requires a current pattern that defines its predicate, obtaining condition, and identity rule; an F.9 Bridge or publication evidence may support but does not supply that governor.

### A.6.9:8 - Common Anti-Patterns and How to Avoid Them

| ID | Anti-pattern | Failure | Repair |
| --- | --- | --- | --- |
| `AP-XCTX-1` | Bridge by adjective | *Same* or *aligned* hides relation and action. | Name the action; dispatch it; test F.9 only if semantic correspondence remains. |
| `AP-XCTX-2` | Scheme difference becomes relation | Two schemes differ, so a Bridge is presumed. | Treat difference as a trigger only; establish the direct predicate. |
| `AP-XCTX-3` | Profile as use licence | Use direction, use rule, or tolerated loss is embedded in profile identity. | Move it to the separate C.2.1 bounded-use claim. Keep the relation’s own orientation and truth condition in the profile. |
| `AP-XCTX-4` | Bridge-alone substitution | An obtaining Bridge is cited as sufficient for a use. | Require the affirmative bounded-use claim and reliance for the same use under §4.2. |
| `AP-XCTX-5` | Mapping artifact treated as sufficient proof | A lookup, score or successful ETL run is treated as proving the semantic relation or proposed use without the applicable rule. | Assess its content and grounds; test the Bridge predicate and bounded-use claim separately. |
| `AP-XCTX-6` | String or id becomes endpoint | A word, file, id, or system fills a SenseCell slot. | Resolve the F.17 cell; apply the identifier rule to id claims, using A.6.6 only when the relation or participants remain hidden. |
| `AP-XCTX-7` | Symmetry grants two use directions | One symmetric occurrence is read as two licences. | State each direction in its own use claim. |
| `AP-XCTX-8` | Loss note becomes tolerance | An observed difference is assumed acceptable. | Keep it in evidence and name accepted loss as `t`. |
| `AP-XCTX-9` | Confidence laundering | Higher `CL` or reviewer approval grants a use. | Treat `CL` as evidence shorthand and recover claim polarity plus reliance. |
| `AP-XCTX-10` | Suitability becomes permission | An affirmative semantic claim is read as authorization. | Apply A.2.8.PER and cite the needed grant, non-prohibition, exercise, or conflict result; if it is absent or unresolved, state that result. |
| `AP-XCTX-11` | Named use becomes occurrence | “Publication use” is treated as a publication. | Recover the publication occurrence under E.24.PUB, or recover another receiving object and cite the pattern that defines it. |
| `AP-XCTX-12` | Chain upgrade | A-to-B and B-to-C become direct A-to-C equivalence. | Test a direct A-to-C Bridge and composite use independently. |
| `AP-XCTX-13` | Timeless or facetless claim | Edition or compared facet stays hidden. | State applicability and make the endpoint readings and compared facet explicit; change a reading only when its intended meaning changes. |
| `AP-XCTX-14` | Kernel promotion | A strong Bridge is used to admit one global U-kind. | Apply E.24.UK and A.11 independently. |

### A.6.9:9 - Consequences

* **Pros**

  * Turns ambiguous sameness into a visible relation question and a visible action question.
  * Lets one Bridge remain stable while use direction, tolerance, evidence, and polarity change.
  * Prevents scores, cards, assurance, and publications from becoming hidden permission or occurrence.
  * Gives authors local stops instead of a vague “not equivalent”.

* **Cons**

  * A positive use normally needs two sentences instead of one adjective.
  * Reviewers must inspect the correspondence rule, tolerated loss, and evidence for the named action.
  * Many “same” claims become only an explanatory comparison or a negative use claim.

**Adoption test (PRAG).** Take one sentence containing *same*, *equivalent*, *align*, or *map*. With the recipient’s conventions, trace each supported reading to the action, the applicable branch and the result it warrants. If they differ, retain the distinction or identify the missing grounds. To assess a practitioner’s own use of this method, check their work for that reasoning and result. A non-semantic result uses its concrete predicate or constraint and exits before F.9.

For a semantic-correspondence question, resolve the local senses and decide whether the F.9 branch applies. If it does, recover the cells and profile and say whether the Bridge obtains. Distinguish a false predicate result or an inapplicable case from missing facts or a missing governor. Give separate grounds for each bounded-use claim and any reliance on it. Leave an unsettled proposal open. Name any required authorization or claimed receiving occurrence that remains missing. If the wording prevents recovery, keep it explanatory and name the missing meaning; a complete false test is not missing information.

### A.6.9:10 - Rationale

Cross-context sameness wording is not one predicate. A.6.9 first restores the question and states designation, lane, id, scope, representation, structure, system-role-kind, assignment, and Work claims in ordinary language using their concrete rules. Add C.2.1 assertion and `ClaimGraph` identity only when a later use must carry or compare one of those claims independently. Only a remaining cross-local semantic question uses the F.9 Bridge predicate.

For that branch, cells and a relation-only profile make correspondence falsifiable. A separate C.2.1 claim makes the proposed use equally explicit without reidentifying the Bridge. A.10 or B.3 can reopen reliance without changing either object. Authorization and the actual receiving object remain visible rather than hiding inside *suitable*, *aligned*, or *mapped*.

**What can I do with the match?** Identify the action and its objects. Use F.9 for semantic correspondence across contexts. Judge each proposed use of an obtaining Bridge separately and check reliance for it. Check permission when required or claimed, performance when claimed.

### A.6.9:11 - SoTA-Echoing

(informative; post-2015 alignment)

| SoTA practice | Primary source | What A.6.9 echoes | What A.6.9 adds | Stance |
| --- | --- | --- | --- | --- |
| Correspondences between viewpoints | ISO/IEC/IEEE 42010:2022 | Correspondence is not identity and retains intent and constraints. | Separates the direct semantic relation from each proposed use and actual publication or view object. | **Adopt + specialise** |
| Declarative validation shapes | W3C SHACL (2017) | Make implicit conditions testable. | Uses a profile for relation truth, a claim for bounded-use suitability, and a card only for packaging. | **Adapt** |
| Scored entity alignment with error analysis | BootEA (Sun et al., 2018) | Alignment evidence is graded and fallible. | Keeps scores and counterexamples as evidence rather than relation identity or a use licence. | **Adapt** |
| Textual entity matching | BERT-INT (Tang et al., 2020); Ditto (Li et al., 2021) | Matchers yield conditional, error-prone correspondences. | For a semantic-correspondence claim, resolves endpoint readings and tests the Bridge predicate; a proposed use receives its separate bounded-use claim. | **Adopt conceptually** |
| Heterogeneous schema matching | SMAT (Zhang et al., 2021) | “Match” covers several relation types. | Distinguishes relation kind, relation orientation, proposed-use direction, rule, and tolerance. | **Adapt** |
| Deep learning for entity matching | Mudgal et al., [SIGMOD 2018](https://pages.cs.wisc.edu/~anhai/papers1/deepmatcher-sigmod18.pdf) | Benefits and limits of learned matching depend on the problem and data type. | Tests the semantic relation and any proposed bounded use under their own conditions; matcher performance alone establishes neither. | **Adapt** |

### A.6.9:12 - Relations

* **Specialises:** A.6.P by restoring the concrete object and action hidden by cross-context sameness wording.
* **Uses:** F.17 `SchemeSenseCell` identity; F.9 Bridge participants, relation-only profile, obtaining, occurrence identity, bounded-use boundary, and card boundary; C.2.1 claim identity and polarity; A.10 for local reliance and B.3 for named assurance claims.
* **Coordinates with:** F.18 and F.5 for designators; A.6.6 for an identification or indexing relation whose meaning or participants remain hidden; C.2.1 for effective reference scheme, episteme edition, and empirical grounding; A.2.6 for scope operations; A.15.6/A.15.1 for composite project Work; the patterns that define the temporal and direct predicates for their qualification windows; E.17.0 for viewpoint conformance and View membership; E.24.PUB for publication occurrence, form, and carrier; C.29 for an unresolved mathematical-lens choice, correspondence, or transfer question; A.6.3.RT for the ordinary same-concern representation note, triggered construction, and occurrence only when actual Work is current; C.3.3 for the cross-local `KindBridge` and C.3.2 for the judgment grounded under the target kind definition; A.1.1/A.22 and the pattern that defines each selected structure crossing; A.2.8.PER for the permission result and any direct pattern needed for a separate authority relation.
* **Constrains:** proposals for using an obtaining Bridge. Separate the proposed use from any warranted C.2.1 claim about its suitability, evidence for reliance and claims about actual receiving objects under their own predicates.

### A.6.9:End
