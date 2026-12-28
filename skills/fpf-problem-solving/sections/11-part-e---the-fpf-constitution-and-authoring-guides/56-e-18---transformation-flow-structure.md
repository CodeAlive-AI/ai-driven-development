## E.18 - Transformation Flow Structure

> **Tech-name:** **TransformationFlowStructure** (pattern label)
> **Plain-name:** Transformation flow structure
> **Type:** Structural pattern for ontic relations (E)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### E.18:1 - Intent

E.18 helps a practitioner understand the organization of a situation in which a result is produced or used. Ask which independently identified things participate, which relations connect them in this case, which values the use in question assigns, and which dependent decisions must be reconsidered after a change. A TransformationFlowStructure is one selected A.22 structure under the flow-use conditions in this pattern. Its constituents and relations retain their own kinds and identity rules.

For a method of batch production, say which submethods it includes and when each is called for (B.1.5). For a **creation flow**, name the systems whose work produced or changed the result. When the way of working matters, identify the methods they applied. A toolmaker finished a mandrel and a storekeeper accepted it into stock. The assembly order was cancelled before the mandrel was issued. The stores receipt can settle the question of transfer. To establish actual use, identify an operation that used the mandrel and what it did. A plan for a future job can specify where the mandrel could be used and what must be available then. Section 5.1 follows an actual transfer and use in a filling plant.

**Use E.18 when** a question or decision requires that selected organization, several valuations of it, a revisitable internal portion, or a path, crossing or refresh scope whose connection to the real participants matters. Begin with the practical question about production, transfer or use and who needs the answer. For a claim of use, identify the actual source of the result and the operation that used it. A readable note can be sufficient: “Both checks used the value calculated from this sensor reading with calibration C. The corrected calibration changes the value. Reconsider each check against its own threshold, then the decision that uses both results.” Use A.6.1 to establish an actual operation binding and A.21 for a gate decision when those are the questions. A note need not first become a TFS or a complete record.

**First useful structure result.** When the organization itself is needed, identify its constituents and obtaining relation occurrences, the constraints applied in selecting them, and what the user must establish or do. Say when the answer suffices. Then locate the participant or connection the current question uses. Section 5.1 shows how to resolve the position. Add a valuation and path under 5.2 only when needed. The result lets the practitioner distinguish another view or valuation of the same organization from a changed selected occurrence or another independently identified structure.

Several valuations remain in E.18 only while the same A.22 identity is retained. A detailed portion remains a parent-relative SubflowRef while its positions and included relation occurrences resolve inside that parent. Independently identified TFS values connected across their boundaries use E.18.NET.

Actual Work, Transformation, production, source use and physical transfer each require the predicate and facts supplied by the pattern or declaration that defines them; membership in the organization does not establish them.

GateCrossings account for changed CtxState bindings at an OperationalGate. Publication, comparison and refresh retain the pins and conditions consumed by their actual use. An F.9 Bridge is added for an independently established correspondence between distinct recovered local senses. E.18.2 describes the selected subject mathematically; C.29 governs a claim that the mathematical lens is adequate for the proposed use. Neither the drawing nor its path creates the represented relations.

**Structure ontology.** E.18 keeps these distinctions primary:

| Construct | What it carries | Boundary |
|---|---|---|
| `TransformationFlowStructure` | one selected A.22 organization identified by O/R/C/F, with participant and connection positions resolved under 5.1 | a description and its valuations retain their own meanings; actual Work and Transformation require their direct grounds |
| transformation locus | an E.18 locus, path, path slice, substructure, or valuation used to express, constrain, or locate one independently identified actual bounded `U.Transformation` | actual only after the `A.3.4` occurrence basis is grounded; placement, adjacency, shared work, or a common affected referent establishes neither actuality nor composition |
| functional behavior in a flow | a required-behavior claim positioned in the selected structure, or an actual functioning claim whose bounded change is independently grounded as one `U.Transformation`, with any selected flow position, path, slice, crossing, or valuation named by value | required behavior is not actual change. A selected functional structure, its `ArchitectureStructuralView` and `FunctionalElementClaim` epistemes, an actual transformation, the transformer system, a module allocation, a method, and a Work occurrence remain distinct; C.30.ASV links view use by reference rather than merging them into one functional-element individual |
| slot-filler locus | a structure-positioned signature, mechanism, work plan, performed work, check, structural reinterpretation, publication, evidence, independently identified result entity or relation occurrence, refresh, or other identified value | not a transformation or a result merely by structure membership. Before calling it a result, say what it is a result of or for and point to the fact or binding that makes that reading true. If either is missing, withhold the result claim. |
| flow valuation | a typed partial mapping on the connection/cut domain in 5.2, with its declared channels, regime and interpretation basis | a new value or assessment does not replace a participant or selected relation occurrence |
| `FlowPositionRef` | the pair `<transformationFlowStructureRef, localFlowPositionId>` locating one structural position in one TFS | a valuation, path, slice, filling, `DesignRunTag`, value kind, or reference mode may bind a use of the position but does not enter its identity |
| `SubflowRef` | one parent-relative internal portion identified by the parent, included positions, selected internal relation occurrences and boundary positions | complete participants resolve in the parent; the reference adds no generic containment relation |
| GateCrossing | one structure-local transition between identified source and receiving positions with their `CtxState` bindings, selected at one `OperationalGate(profile)` | not an F.9 semantic Bridge, scope-membership fact, plane conversion, edition change, A.6.4 arrow or use claim, gate decision, permission, penalty, or publication merely by being drawn or named; each changed binding states its from/to values and establishing basis, while any rule application, gate decision, and permission claim remain separate |
| MVPK face | publication of selected structure, path, or crossing material | not the structure semantics and not evidence by itself |
| refresh locus | a position, connection, crossing or face addressed by one of the slices covering actual dependency closure under 5.13 | the first detected slice does not bound the closure; independent uses remain available |

**Result-claim assurance.** Use this fuller account only after the Plain test above identifies what the value is a result of or for. For each elementary result claim, select the form that matches its direct basis. A conclusion may need several such grounds together or follow from any one of several sufficient grounds. The available forms are

* an obtaining relation occurrence, with its predicate and occurrence-identity rule plus the participants of that occurrence, applicability, and case facts;
* an `A.6.1` operation-application binding, with operation, application, and argument or result binding; or
* an `A.6.RCD` local `C.2.1` claim, with polarity, substrate or constructor, base predicates and the patterns or declarations that define them, participants, case facts, and any support required by the receiving use.

When a sentence says that a system performs an actual functional transformation at one point in a flow, E.18 carries only the selected flow structure, locus, path, slice, crossing, valuation, and pins. The independently identified bounded transformation, transformer or candidate bearer, affected referent, input and output boundary, functional-port boundary, functioning relation, method or algorithm, mechanism, and performed work are recovered through `A.3.4`, `A.6.F`, `C.30.ASV`, `A.6.M`, `A.6.1`, and the A.15 family as applicable.

An intended state, plan or depiction leaves open whether the change occurred. A grounded observation can establish the resulting state. If the same final state is compatible with different histories, identify the observation or effective act that distinguishes the transition in question. A publication or transfer may itself change access rights or custody when the applicable rule gives that act this effect. To attribute the transition to a particular performer, establish that further claim.

When dated work is claimed to cause or realize the change, use the current predicate and case facts under A.6.RCD disposition 1, or—only when no direct predicate expresses the compound claim and admitted base-predicate semantics support it—one local C.2.1 claim under disposition 2. Keep the Work, Transformation, and claim separate.

When production-work participation, entity-identity inception, or production completion is claimed, cite the separate local `A.15.PROD` claim; E.18 does not derive it from structure membership. A computational algorithm may fill `MethodRef?` or `MethodDescriptionRef?`; a physical-world way of transforming may fill `U.Method`; neither is inferred from E.18 structure membership.

**Not this pattern when.** Use `A.20` for internal step validity, `A.21` for gate decisions, `E.20` for mechanism-governing-definition placement, `A.3.4` for bounded transformation under conditions, `E.18.2` for mathematical descriptions of the selected structure, `C.27.TA` for temporal aspects, `C.27` for temporal-claim adequacy or supported-use claims, the A.15 family for work planning, performed work, or work-entry readiness (`A.15.5`), `E.17` for publication faces, and `E.10` for wording-use repair when the current EntityOfConcern is not the selected structure, path, crossing, or flow valuation.

**What goes wrong.** A practitioner may treat a reference flow, a wording-use cue such as `transition`, or a tool pipeline as a new graph kind or a hidden prescribed procedure, then lose comparability and crossing evidence and lose track of which uses the change reopens and which it leaves unaffected.

**Practical gain.** E.18 keeps selected structure, publication pins, crossings, the separation of internal constraint results from GateFit results, and refresh locality in one structure pattern. This avoids turning every path into its own flow doctrine or every mathematical graph description into the selected structure.

### E.18:2 - Problem frame

One selected `TransformationFlowStructure` can carry many **well-typed flow valuations** only while every valuation resolves to that same structure, its identified positions, and the same selected relation occurrences.

Under one function-oriented viewpoint P selected through a `U.ViewpointRef`, those valuations may concern transformations of one already identified target holon, for example in a qualified holder-ability claim under A.2.2 or a transformation claim; `VP.Functional`, when used, is only P's ordinary designator. That target remains distinct from the selected structure and does not become a context object merely because an engineering description concerns it; the E.18 `EntityOfConcern` is the selected structure over transformations and adjacent identified positions.

`E.18.1 P2W Problem-to-Work Carry-Through` begins with an accepted `ProblemCard@Context` claim and carries it into whichever method, plan, dated Work, transformation, evaluation, decision, entity, relation occurrence, interpretation, stop, branch, or local return becomes current. For each continuation, state the question now at issue and use the available answer or the methods needed to obtain it. Before calling one of those values a result, say what it is a result of or for and cite the fact, relation, or binding that makes that reading true; otherwise withhold that claim.

Apply the adjacent result-claim assurance check only when a named reliance use needs it, and never mistake the flow position for assurance.

A first-principles specialization may traverse a path such as `U.Signature(profile=FormalSubstrate) -> U.PrincipleFrame -> U.Mechanism -> U.ContextNormalization (UNM) -> selector relation -> one U.WorkPlan, optionally with declaration-local A.15.3 planned-filling rows -> one Work occurrence admitted under U.Work -> evaluation or currentness relation`. That is one possible transformation-flow path, not the definition or prescribed order of P2W: a P2W use may skip, branch, split, stop, return, or reopen.

Without a common **structure discipline**:

* flows look ad-hoc and **non-comparable**;
* structural crossings fail to name the changed state binding, its from/to values and establishing basis, any applicable rule and current application, or the separate gate decision;
* MVPK faces carry **hidden arithmetic** or present their own version of the governing input and output declarations;
* set‑returning selection is silently replaced by **single scores**;
* cycles run without a **budget** and refresh happens **out of band**.

MVPK corrects publication drift at the **single-arrow** scope; E.18 applies those **publication and comparability rules** to the **selected transformation-flow structure as a whole**.

### E.18:3 - Problem

1. **Confusing a mathematical description with the selected structure.** A catalog of morphism-scoped, transformation-scoped, mechanism-scoped, work-scoped, or refresh-scoped patterns does not, by itself, explain **how the whole selected structure is built, constrained, and audited**.
2. **Flow proliferation.** Multiple “reference flows” can be declared; practitioners need **one structure discipline** that keeps their flow relations typed and comparable **without privileging any single flow**.
3. **Unsafe publication.** A face can silently change a signature's terms, hide scalarization, omit required edition or plane pins, or present a Bridge Card, `CL` value, UTS row or policy id as evidence that a GateCrossing or gate decision is current.
4. **Cycles without norms.** Selection↔Planning loops run without an explicit **budget (Γ_time)**, an identified stale-measurement finding and any separately identified refresh plan it triggers, or **slice-scoped** refresh. A pre-run gate decision is mistaken for actual launch bindings, or a `FinalizeLaunchValues` record is written before a Work occurrence and its independently obtaining bindings exist.

### E.18:4 - Forces

| Force                                            | Tension                                                                                                                                                                    |
| ------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Universality vs specialization**               | One architecture covers supply chains, water networks, ML functionals, general P2W problem-to-work carry-through, and a first-principles P2W specialization, without requiring any one morphism set. |
| **Publication neutrality vs auditability** | Keep faces notation-neutral and non-mechanistic while requiring the `CrossingRef`, per-binding accounts, gate-decision refs, and publication pins used by the named downstream reliance. |
| **Set-return discipline vs business pressure for totals** | Preserve **return sets and declared partial orders** ↔ stakeholders demand single numbers.                                                                                     |
| **Cross-locus, plane, edition, or selected-structure reuse vs safety** | Enable bounded reuse while naming the changed `U.ContextSlice`, plane, edition, design/run tag, or retargeted subject and separating its from/to values, establishing basis, any applicable declaration or rule, and any current rule application; invoke F.9 only for a separately established cross-semantic Bridge and bounded-use claim. |
| **Agility vs reproducibility** | Evolving CG-Spec, UNM and Comparator editions require exact pins and reconsideration of uses whose premises change; republication follows the affected result or an applicable currentness requirement. |
| **Cycles vs convergence**                        | Allow Selection↔Planning iteration ↔ impose **budget** and **slice‑scoped** refresh to prevent thrash.                                                                     |

### E.18:5 - Solution - Transformation-flow structure model and relation disciplines
**Ordinary uses.** Five uses are central in E.18: name one selected transformation-flow structure; distinguish the selected structure from a flow valuation and from its mathematical descriptions; identify the action each gate governs; preserve the comparison’s required common basis, normalize when needed, and retain declared set returns; and keep cycles under budget plus `PathSlice` refresh.

Use a GateCrossing for a governed change of binding and a LaunchGate for a governed work-entry question. A local gate can govern another action. Its verdict creates no future Work or launch values. Use S12 when engineering or publication work calls for a viewpoint mapping.

#### E.18:5.1 - S1 - Selected Structure (conceptual)

Start with the result the recipient must obtain or explain. Trace each needed contribution to the participant that makes or uses it. If the scope is open, use C.39.SA to select the parts and connections the use requires. Follow them only as far as a different arrangement could change the answer or its grounds. Distinguish a required operation, an actual performance and a report of the result. Which performance produced the result used here? To design a repeatable arrangement, specify how the operation can be performed under the allowed conditions. A restriction shared by two contributions belongs in the account whenever their separate descriptions leave their joint use undecided.

When a result from one independently identified flow is used in another, [E.18.NET:4.7](60-e-18-net---network-of-transformation-flow-structures.md#e18net47---keep-descriptions-demonstrations-architecture-and-work-outside-identity) shows how to follow that connection through the performers and the methods they use.

Select S under A.22 by four discriminators:

- O: the independently identified constituents;
- R: the selected obtaining relation occurrences, with their direct predicates, participant meanings and occurrence-identity rules;
- C: the semantic constraint claims applied in selecting the organization; and
- F: the named use question, admissible action and stop or return condition.

This selection identifies an organization; it does not create its participants or make a proposed relation obtain. Include the complete participants of each selected occurrence, including participants that a compact drawing leaves off its main line.

An occurrence may itself be a constituent participating in another relation. An exact scope or budget contributes to S through C when it is an applied selection constraint; a record, diagram, selecting system or valuation is not an extra identity discriminator.

**Which method is part of which?** [Read the construction rule for the whole](../08-part-b---trans-disciplinary-reasoning-cluster/06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1541---recover-parts-before-composition). Does it require this method or admit it as one way of making a required contribution? In either case it is a part if the contribution participates in the whole method’s reusable action. Merely using a result that could come from elsewhere leaves that question open. Where can you find the instructions? To explain a particular transformation, establish which alternative was used, who or what supplied the contribution, what changed, and what the next operation received. What remained available for another use? Establish the condition and means of the performer for that use ([§6](56-e-18---transformation-flow-structure.md#e186---archetypal-grounding)).

A.6.1:4.5 supplies actual application and declaration-local argument/result bindings. Use the subject's direct rules for physical transfer, Work, actual Transformation, production, causation, source use or other participation. A local compound claim can state what follows from established base relations without becoming an additional relation occurrence in R.

**Follow the transformation the question concerns.** Trace the input the performer actually received, how it was interpreted, which action followed and what effect reached the next participant. When a description also directs action, identify the revision in use. To predict the effect of editing it, compare the actions the two revisions would select under the same starting conditions. Follow each through the responses it would provoke, including [feedback](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality). A later correction can restore the final result while changing the work it took to obtain it.

**Where did a result actually pass from one operation to another?** Separate contributions can reach one result in parallel. Establish a transfer by following what one supplied and another used. Where material returns, trace its path in the operating mode of interest, using the connections actually in service.

An expression can describe a transformation, supply an input to it or do both. To isolate a change in command, compare how each revision interprets the same input and chooses the action. To establish a change in the result, follow the action through the response under comparable external conditions. Could an independent limit give both courses the same outcome? See [§6](56-e-18---transformation-flow-structure.md#e186---archetypal-grounding) for dosing and [E.18.2 §4.3](58-e-18-2---transformation-flow-mathematical-description.md#e18243---five-way-subject-description-lens-and-publication-discriminator) for a mathematical description of the selected flow.

If the required governor is absent, return missing-governor; if a deciding fact is unavailable, return missing-information; if sufficient facts fail the positive test, return factually unsupported. A negative conclusion requires its own applicable non-obtaining criterion. A proposed arrangement can remain useful as a description or model while the stronger selected-structure claim is unresolved.

**Locate the selected participants and relations.** Let Pos_S be the set of participant positions, with beta(p) resolving each position to its constituent x in O. A localFlowPositionId designates that position within S and must not silently be rebound to another constituent. Several visible copies may designate the same position. Participant roles are distinguished by their incidences.

Let Conn_S contain exactly one connection position q = <S, r> for each selected occurrence r in R. The resolution rho(q) = r is one-to-one. An incidence <q, participantDesignator> resolves to the position of that participant of r, preserving the role meaning, required order and repeated participation of the same object under different meanings. Where the predicate uses an unordered participant distinction, retain that distinction; a display order does not add semantics. Even if a drawing shows three lines for one ternary relation, it represents one q and one r.

Pos_S, Conn_S and incidences are local addresses in a representation of the selected organization, not new FPF kinds or additional subject relations. In the complete incidence representation, use a participant node for each position and a relation node for each q. If r is itself in O, its participant position and its relation node resolve to the same occurrence and are identified in the path representation. This connection lets a path pass from an operation to its result-binding occurrence and on to an operation that actually uses that occurrence. It creates no extra transfer relation.

Keep three bindings distinct: beta resolves a structural position; an A.6.1 operation-application binding establishes actual participation or return; a CtxState binding assigns the independently established values for one position-use. A stored reference or compatible type does not establish the actual operation binding.

S remains the same only while O/R/C/F remain the same. A new valuation, alias, path, description or publication can preserve that identity. A new actual application or selected relation occurrence must first pass its own identity rule and then A.22; calling it another valuation does not preserve S. A changed use annotation or policy does not change C unless its content is applied in selecting the structure.

**Scope and use.** Gamma_time supplies the budget or horizon used by the relevant application, PublicationScope constrains the selected publication use under E.17/A.2.6, and PathSlice identifies portions used in telemetry and refresh. Section 5.13 defines how all dependent portions are covered.

 **CtxState (bindings for one use; closed slots):** `CtxState = ⟨L, P, E⃗, D⟩` contains independently established bindings for one position-use. `P` here denotes the plane/units declaration; `Pos_S` above denotes participant positions. PublicationScope constrains applicability and publication of that use; it does not choose these bindings. A scope containing two slices chooses neither as L, and even a singleton scope supplies no unique plane, edition vector or design/run tag. Resolve each binding under the rules below, then check the applicable A.2.6/E.17 membership and publication conditions.
 **Slot definitions and changed-binding account boundary (normative):**
  - `L := Locus` — one `U.ContextSlice` value identified under `A.2.6`; any scope-membership or translated-scope claim remains with A.2.6 and its current F.9/C.2.1/A.10-or-B.3 premises when semantic translation is required.
  - `P := ReferencePlane` — a ref-only binding to the plane and units declaration used by the current case. E.18 supplies no generic plane conversion. Cite the current declaration and applicable conversion rule by value. Return `missing-governor` only when no current conversion predicate or rule can state the attempted crossing; return `missing-information` when the needed declaration or case values are unavailable; when the rule and facts are current, state its positive, negative, or inapplicable result rather than a generic blocker.
  - `E⃗ := Edition vector` — a partial map `edition_key ↦ EditionId` whose members cite each versioned value, its exact edition, and the registry or declaration that assigns that edition; `G.11` defines the edition-bump and refresh records, while `E.17` defines publication of the refs.
  - `D := DesignRunTag` — `design(T^D)` or `run(T^R)` only as consumed by the `A.21` gate and, at work entry, the `A.15.5` readiness claim; the tag does not identify or create Work.

**Invariants.** A raw connection step preserves `CtxState` (`⟨L,P,E⃗,D⟩`). A changed use binding has an explicit from/to account and the basis required for that change. When an applicable A.21 profile governs the transition, represent it as a GateCrossing at `OperationalGate(profile)`. Retain every required check and action consequence; the gate decision remains separate from the facts identifying either binding, a Work occurrence or an obtaining relation.

**Extension discipline.** Register extra slots beyond ⟨L,P,E⃗,D⟩ in E.18’s **CtxState Extension Registry**. Publish the definitions needed for interpretation under E.17.

**Data-shape location.** E.18 defines the connection/cut valuation domain, `PathId`, `PathSliceId`, Gamma pins and crossing references. `A.20` supplies current internal-constraint claims, `G.6` evidence-provenance path visibility and `G.11` the currentness and dependency rules used by 5.13. Their references retain their own subject meanings.

**Locus markers.** Transformation, Signature, Mechanism, WorkPlanning, Work, Check and StructuralReinterpretation name common uses of independently identified values. They are not a closed taxonomy of permitted constituents. An additional position states its direct kind, definition and identity basis; an actual application, binding or result value uses A.6.1 and its own declaration. The following common bindings use the definitions of their respective patterns. E.18 introduces no local types for them:

  - `Transformation` **≡** **A.3.4** `U.Transformation` only when the structure locus binds one independently identified actual bounded change with its exact changed referent, extent or ordering boundary, boundary conditions, actual change facts, and continuity or reidentification rule. Desired, intended, planned, modeled, selected, described, evaluated, published, or transferred change content remains under the definition or test for that exact claim; it is not a `Transformation` binding merely because it occupies the selected structure.

    At the current resolution, identifying the change establishes neither finer parts nor partlessness. A positive transformation-composition, `TransformationPartOfRelation`, composite-transformation identity, or transformation-holonhood claim stops under D14.16 with the exact A.6.RCD result: `TC-MWH missing-governor` only when no current predicate, applicability condition, or occurrence rule states the required contribution, compatibility, parthood, or whole-identity claim; `TC-MWH factually unsupported` when the governor exists and the available case basis is sufficient to apply its positive test but that test fails; and `TC-MWH missing-information` when a fact needed to decide the test is unavailable.

    A negative conclusion needs its own applicable non-obtaining criterion or complete closure basis and satisfying facts. E.18 retains the independently identified transformations and supplies no provisional contribution, compatibility, parthood, or whole-change architecture; it does not preselect whether a later settlement uses a generic derived relation, subject-specific relations, local compound claims, or non-admission.
  - `Signature` **≡** **A.6.0** `U.Signature` (universal, law-governed declaration).
  - `Mechanism` **≡** **A.6.1** `U.Mechanism` (law-governed application over a SubjectKind and RangedValueKind), with placement and stabilization relations in `E.20` when current.
  - `WorkPlanning` **≡** one **A.15.2** `U.WorkPlan` when that plan occupies the structure position. Declaration-local A.15.3 `SlotFillingsPlanItem` rows remain content inside that WorkPlan and do not occupy a locus or identify a relation independently.
  - `Work` **≡** a dated Work individual admitted under **A.15.1 `U.Work`**. A structure locus may point to that occurrence after it exists; before execution it points only to a `U.WorkPlan`, A.15.5 readiness relation, or another identified work-entry claim. No second enactment kind is introduced.
  - `Check` identifies the applicable check or gate. An internal-constraint check under A.20 can stand alone.
  - `StructuralReinterpretation` is only the E.18 position of an independently identified A.6.4 arrow r, bounded-use assertion q, and current-case judgement; it is not a new retargeting kind. E.18 records r and q, the case basis and judgement result needed by this placement, and path-slice locality. q's ClaimGraph carries the invariant, visible loss, named receiving use, conditions, and affirmative or negative polarity; the judgement separately reports `satisfies`, `fails`, or `cannot decide`. A `cannot decide` result names the missing fact and reopen condition. F.9 is additional only when the same case asserts a semantic relation between two exact F.17 local senses and its predicate obtains; its bounded-use claim, optional `CL`, evidence, and reliance remain separate.

When a gate decision is due, `OperationalGate(profile)` uses A.21. Keep the profile application, each independent check result or its absence, the `GateDecisionResult` and its rationale. Add a `DecisionLog` for audit, history, replay or reuse as needed.

For a supported structural reinterpretation, E.18 adds a structure-local placement rule: retain the independently identified A.6.4 arrow r, affirmative q, current-case judgement of `satisfies`, their basis and `PathSliceId`. With unchanged `CtxState`, this placement is not a GateCrossing. For a changed binding, state its from/to values, establishing basis and any applicable declaration, rule and current application; add a GateCrossing when an applicable gate profile governs that transition. A Bridge, card, UTS row, optional `CL`, witness publication, gate decision or permission claim supplies neither r, q’s polarity nor the case judgement.
> **MVPK integration (import).** Every locus with an external publication face is published via **MVPK** faces (`PlainView`, `TechCard`, `AssuranceLane`, `InteropCard`) under a declared **PublicationScope** (E.17). E.18 reuses MVPK's source-reference, pin, declared-order, and no-new-claim rules. The optional morphism profile keeps the signature authoritative and checks the claimed publication composition under E.17:6. E.18 adds the structure-scope constraints in S3 and **CC-E18-09 and CC-E18-10**; it does not define a second publication semantics.

**GateCrossing (normative)**

**Definition.** A `GateCrossing` is E.18's structure-local transition from an identified source `<FlowPositionRef, CtxState>` binding to an identified receiving binding at one identified `OperationalGate(profile)`. It is selected when at least one `CtxState` binding changes and an applicable gate profile governs that transition. It is not a `U.Relation`, an F.9 `Bridge`, a gate decision, a plane conversion, an A.6.4 arrow or use assertion, a penalty, or a publication occurrence.

**Per-binding account.** For an ordinary binding change, one sentence or table row is enough: name the changed binding, its from and to values, the facts or claims that establish those values for this case, and any declaration or rule whose application is current. When a named downstream use needs replay, the same distinctions may be packaged in this local E.18 block:

```text
ChangedBindingAccount:  # local replay block, not an FPF kind or relation
  changedBindingId
  fromValueRef
  toValueRef
  establishingFactRefs[]?
  establishingClaimEpistemeRefs[]?
  applicableDeclarationRefs[]?
  applicableRuleRefs[]?
  ruleApplicationRefs[]?
  honestStop?
```

Facts or claims establish the case values. A declaration or rule supplies only the meaning, admissibility condition, or constraint it states; `ruleApplicationRefs` is present only when the current case depends on that rule applying to these values.

A gate decision evaluates the crossing under A.21 and does not establish the underlying facts or apply a rule by itself. A permission claim is separate under A.2.8.PER and is cited only when authorization is current. None of those items entails another.

When a value changes units, keep both values and the conversion basis. Establish the case values and the applicable rule separately. Apply a gate only when the current profile requires it. Check any separate authorization on its own grounds (§6).

| Changed binding or separately placed retargeting | Basis to distinguish, or honest stop |
| --- | --- |
| `L : U.ContextSlice` | From/to slice values; exact A.2.6 slice identity and current scope-membership facts or claims; the applicable membership predicate and its application only when that use depends on them. |
| `P : ReferencePlane` or units | From/to plane or unit values; their exact declarations; the applicable conversion rule and its current application when conversion is claimed. If the needed declaration, rule, application, or case fact is absent, name that missing item and stop. |
| member of `E⃗` | From/to versioned values and editions; any currentness or refresh claim under G.11. E.17 contributes only a separate publication relation when the ref is published. |
| `D : DesignRunTag` | From/to tag values and the facts that establish them. Keep the A.21 gate decision and any A.15.5 prospective work-entry result as separate values. |
| EntityOfConcern retargeting (outside `ChangedBindingIds`) | Exact endpoint epistemes and EntitiesOfConcern, one A.6.4 arrow r, separate q, current case facts, and a separate current-case judgement. Retargeting is not a `CtxState` binding and creates no GateCrossing; any crossing in the same case rests on a changed `L`, `P`, `E⃗`, or `D` binding. Any operation application, applicable rule, and Work remain separate. A kind difference alone only reopens the C.2.1 identity test. |

`A.20` may supply an exact current constraint-validity result and witness or reason; `A.21` supplies the gate profile, retained check results, mapping, aggregate decision and rationale, with an optional decision log. Neither supplies a changed locality, plane, edition, tag, retargeting fact, rule application, or permission claim.

**Canonical reference.** `CrossingRef := ⟨TFSRef, GateId, FromPositionRef, ToPositionRef, FromCtxStateRef, ToCtxStateRef, ChangedBindingIds, PathSliceId⟩`. A DecisionLog or downstream use that depends on the crossing cites this ref and the required per-binding accounts.

**CrossingBundle publication block.** Materialize a CrossingBundle only when a named selector, acceptance, audit, replay, or other downstream use relies on durable crossing evidence. The bundle is publication packaging under `E.17`, not a constituent of the crossing or gate decision.

The bundle contains the `CrossingRef`, `ChangedBindingAccountRefs[]`, `GateId`, the current `profileApplicationRef` and `GateDecisionResultRef` when a gate decision exists, an optional current `DecisionLogRef`, optional separately current `PermissionClaimEpistemeRefs[]`, `PublicationScopeId`, `PathSliceId`, and any current witness refs.
When that downstream use also relies on cross-semantic correspondence, add a separate F.9 block: the two `SchemeSenseCell` endpoints, the obtaining Bridge and its profile, the C.2.1 claim that says whether the Bridge suits this named structural use in the named direction under its rule and tolerance, and the current A.10 or B.3 reliance branch if reliance is claimed. A Bridge Card remains optional packaging and `CL` remains optional evidence shorthand; neither makes the structural crossing obtain, makes the gate pass, or grants the use.

A penalty appears only when one current policy applies to this crossing and its rule application to the crossing facts supports that penalty. Cite the policy and `PolicyIdRef`; when the claim also depends on who may issue or enforce it, cite the separately obtaining direct authority relation and its actual participants.

E.18 derives no penalty from `CL`, plane difference, edition difference, or Bridge publication. If the policy, applicability, rule application, or any separately required authority fact is absent, make no penalty claim and infer no default.

**Term separation.** An internal connection is the position q of a selected relation occurrence. A subject-specific transfer has its own predicate and episode rule when that claim is needed. Here transport refers to the named Phi conversion policies and registries (`TransportRegistry^Phi` under UNM); citing them does not establish an additional subject relation.

#### E.18:5.2 - S2 - Flows as valuations, paths and admissible uses

A flow valuation assigns declared values to connection positions and named cuts of one selected S. Its exact domain is:

```text
Dom_nu(S, B) =
  { connection(q) : q in Conn_S }
  disjoint-union
  { cut(k) : k in B }
```

For each cut k, name S, the path family being cut, its entry and exit boundaries, and the crossing incidences with their boundary sides. Retain every full q to which an incidence belongs.

The cut must intersect every entry-to-exit path of that family. An empty family permits an empty cut; an incidence cut cannot interrupt a zero-length path between coincident boundaries. Minimality is required only when the declared use asks for it. These are cuts of a representation, not additional world-side relations or wholes.

nu is a typed partial mapping from this tagged domain to declared value channels under a named regime. State each consumed channel's ValueKind, units and Scale when applicable, any observation or assessment window required by that channel or receiving use, and interpretation basis.

Distinguish actual observation, model estimate and counterfactual. A returned value, a rate, an uncertainty assessment and a source reference need different channel meanings. An unknown value belongs only to a result domain that declares it; unresolved input, out-of-range value, inapplicability, notRun and error keep their different conditions.

A value on connection(q) concerns rho(q). It can report the value returned by a result binding or assess the present suitability of relying on that binding. It does not replace any participant of the occurrence. A counterfactual 42 assigned for a model calculation does not change a historical return of 40. A new assessment can be another valuation of the same S; replacing a selected actual result binding reopens R and S.

A cut value has its own rule. A role-indexed tuple may preserve all incident values and their multiplicity. A sum, minimum, probability or total physical flow requires its applicable aggregation law, including shared participants, dependence, duplicate counting and the empty case. Several drawn arms of one q are not several independent inputs.

**Construct a path.** A path is a finite sequence of compatible oriented incidence steps through the complete representation in 5.1. Use the direct predicate or use rule for a dependency direction. At every visited q retain the full occurrence and all required participants, including side inputs. A relation used as a participant retains the node identification stated in 5.1. Repeating a visit to q records another visit to the same place, not another actual episode.

Mathematical path composition concatenates sequences with matching endpoints and compatible interface designations. The empty path is an identity and concatenation is associative. These laws do not establish causal transitivity, actual Work order or composition of Transformations. E.18.2 may use another formalism with an explicit mapping and its own laws.

**Decide whether the path is admissible for this use.** Resolve and type the complete path. Check all required n-ary inputs, compatible channels, regimes, units and source editions, the applicable comparison and aggregation conditions, and the budget or cycle rule.

The conditions of a concatenation must be checked even if its two paths were individually admissible. A join that requires A and B cannot be enabled by a path from A with B omitted. Their applicable joint rule, rather than two binary arrows, determines the continuation.

For a joint performance, check the shared capacity, commitments and conditions at the times the connected actions need them. A sufficient upper bound on their joint demand can establish compliance with a limit. To promise a particular configuration, establish one compatible assignment of modes, resources and times that the intended performers can use. Retain common evidence as a shared premise wherever two branches depend on it. E.18.2 gives a worked case where combining the separate descriptions preserves a limit and introduces an unattainable mode.

For each relevant position-use, recover CtxState sigma = <L, P, Evec, D> under 5.1. A raw connection step preserves these use bindings; it does not assert equality of the physical states of all participants. Account explicitly for each changed binding. Where an applicable profile governs the transition, represent it at one OperationalGate by its GateCrossing. Retain SquareLaw evidence when the crossing rule requires it, Gamma pins on compare and launch faces, and any applicable LaunchGate condition for design/run changes. StructuralReinterpretation retains the separately established r, q and current-case judgement under CC-E18-06-EX.

A FlowValuation use therefore names S, the declared domain and value channels, nu and its regime, the relevant position-use bindings and any admissible path used by the claim. PublicationScopeId and PathSliceId are included when publication or slice-addressed use requires them.

A PathSlice is a selected portion of a path; it does not become performed Work or an execution interval. Published slice uses pin PathSliceId; a changed relied-on premise or applicable sentinel trigger reopens the affected uses under 5.13.

Re-emit faces whose current claim or required publication status changes; retain supported historical and unaffected uses. Section 5.13 extends the set of addressed slices to cover the complete actual dependency closure.

**Several valuations, a subflow or a network.** State, regime, path, slice and local tag differences alone do not reidentify S. Verify its four A.22 discriminators before treating nominal-load and emergency-load values as valuations of one organization. A parent-relative internal portion uses 5.2b. When separately identified TFS members and an obtaining cross-boundary relation are needed, preserve their identities and use E.18.NET; a connection position q is not a universal cross-member relation.

**What “flow = valuation” contributes.** This Eulerian account assigns a quantity or object to a declared place in an identified organization under a given regime. Before comparing valuations, establish compatible positions, regimes, units and interpretation for the question. Revaluation creates no new event in the plant.

When the question instead depends on a particular delivery, receipt, displacement, possession or causal episode, retain the domain's complete transfer predicate, participants, applicability, extent and recurrence rule in R. Equal payloads can belong to different episodes; two descriptions can concern one episode. For an operation's actual use of an earlier result, the A.6.1 bindings can already provide the needed distinction. The arrow style establishes neither a transfer episode nor an operation’s use of a result.


#### E.18:5.2a - Split-and-join structure discipline

Use split and join only as selected-structure relations inside one `TransformationFlowStructure`. A split separates one source locus, variant set, problem-side cue, or candidate family into several identified loci or flow valuations. A join relates several identified loci, selected sets, gates, measurements, or refresh returns back to one current structure position. Neither operation creates a new FPF kind, a new pattern, or a prescribed work procedure.

Minimum split-and-join use names the selected `TransformationFlowStructure`, the actual split or join predicate and its complete participants, any applicable membership-change policy, the selector-facing outcome when selection is at issue and the actual result binding when a selector has returned a value, the selected-set result declaration when current, the publication relation when that value is published, and all slices needed for the actual dependency closure when currentness changes (5.13).

Apply the definitions and tests in `A.19.CPM`, `A.19.SelectorMechanism`, `C.18`, `C.19`, and `G.5` when comparator, selector, archive, pool, or result-declaration claims are current; use `E.17` for a source-backed publication face and return to source, `E.24.PUB` for the publication occurrence, form, carrier, audience, bounded use, and availability, `A.21` for a gate claim, and `G.11` for a refresh claim.

Which positions can the same selected structure contain? Identify the contributions that the question requires, including the actual use and revision of results where these affect the answer (§6).

E.18 defines the selected organization, its position and occurrence resolution, crossings, valuations, pins and dependency-addressed refresh.

Apply the definitions and tests in `C.18`, `C.19`, and `G.5` when archive, pool, or selected-set result-declaration claims are current; use `E.17` for a source-backed publication face and return to source, `E.24.PUB` for the publication occurrence, form, carrier, audience, bounded use, and availability, `C.11` and `C.30` for their decision and architecture-candidate claims, the A.15 family for planning and performed Work, and `G.11` for refresh.

#### E.18:5.2b - Position and parent-relative subflow references

Use a `FlowPositionRef` to point to one structural position inside one TFS:

```text
FlowPositionRef := <
  transformationFlowStructureRef,
  localFlowPositionId
>
```

The pair is the complete position-reference identity. If the TFS is reidentified, the same local id resolves to a different position. A `FlowValuation`, `PathId`, `PathSliceId`, actual filling, `DesignRunTag`, value kind, and reference mode may qualify or bind a use of that position; none of them enters its identity. These use annotations do not override A.22: replacing a selected constituent or relation occurrence requires reidentification before reusing the reference.

Use a `SubflowRef` when the practitioner needs to select and revisit a detailed internal portion of one parent TFS without treating the portion as a separately identified structure:

```text
SubflowRef := <
  parentTransformationFlowStructureRef,
  exactIncludedFlowPositionRefs[],
  exactIncludedInternalRelationOccurrenceRefs[],
  exactBoundaryFlowPositionRefs[]
>
```

Every included and boundary position must resolve through `FlowPositionRef` in the same parent S. Each included occurrence is selected in that parent's R and resolves through its q without losing participant meanings or arity. A participant outside the included internal portion remains explicitly resolved at its parent boundary. If the required participants cannot resolve in that parent, the proposed portion is not an internal subflow. This parent-relative selection adds no world-side parthood, containment or membership relation.

The tuple is the complete `SubflowRef` identity. Replacing the parent, an included position, an included internal relation occurrence, or a boundary position gives another reference; reidentifying the parent invalidates the old resolution. Changing only a valuation, path or slice, tag, actual filling, graph, mathematical description, publication, or demonstrative view leaves the reference unchanged while the tuple still resolves. Branching, joining, or cycling inside the portion does not make it a network.

**Is a network needed?** Has another structure been identified with its own boundary and a relation connecting it to this one? Use E.18.NET for that connection. Keep a reference to a portion inside its own parent (§6).

#### E.18:5.3 - S3 - Publication discipline (faces)

E.18 imports E.17 in full and associates MVPK faces with `PublicationScope` (USM).
**MVPK remains the source for:**
* the set of face designators (`PlainView`, `TechCard`, `InteropCard`, `AssuranceLane`),
* pin discipline and Publication Characteristics (PC),
* source fidelity, one authoritative signature for inputs and outputs in the optional morphism profile, and separation of publication morphisms from the resource use of performed Work.

E.18 adds only the following **structure-scope obligations** to those rules for faces published over transformation-flow paths:

1. **Crossings on faces.** When a face publishes a GateCrossing, it cites the `CrossingRef`, `ChangedBindingAccountRefs[]`, `GateId`, and any current `GateDecisionResult`, optional `DecisionLog`, policy-application, or permission-claim refs. An F.9 Bridge block appears only for a separately established cross-semantic use; its optional card and `CL` do not replace those refs.
2. **Edition refs on faces.** A face that cites `CG-Spec`, `ComparatorSet`, `UNM.TransportRegistryPhi`, or another versioned value cites that value and its edition. Edition citation alone requires no Bridge Card, UTS row, or semantic Bridge.
3. **Comparison and selection on a face.** Identify the editions of any `ComparatorSet` and `SetSemanticsRef` the path uses. For a source contrast, report what the comparison establishes under its criteria. If a selection or ordering is published, preserve its actual result, declared order and any supported scalarization. Reconsider affected uses when a relied-on premise changes and re-emit a face when the result or an applicable publication rule requires it.
4. **Gamma_time on compare and launch faces.** Every current compare or launch publication face on an E.18 path pins `Gamma_time`; implicit *latest* is not admissible. A.21 cites the current profile application and qualification window. **CHR avoids acceptance thresholds** (*NoThresholdsInCHR*); gate and threshold claims are carried by A.21 and Part G, while actual performed facts are established through independently obtaining relations involving exact Work occurrences under A.15.1. A source `unknown`, `notRun`, or error remains explicit before the current profile rule maps it to a gate decision.

> MVPK supplies the "signature" naming rule, the optional morphism profile's input-output rule, arithmetic-visibility rules, and material numeric-pin requirements (E.17 §5.4-5.5). E.18 **does not weaken** those rules; `CC-E18-09` states the additional constraints on faces published along transformation-flow paths.

The recipient may read the needed input or output declarations in the identified signature edition through a timely authorized route, including a checked offline copy. When no such route is available and the face is to support that decision, include the operative declarations on the face, attribute them to the signature edition and retain the material pins. Check the accessible expression against the source.

**Lean publish-mode (AssuranceLane-Lite).** Lean changes publication faces only, not policy or checks. A current face cites the `profileApplicationRef`, identified `GateCheckApplicationResult` refs, and `GateDecisionResultRef`; it cites a `DecisionLogRef` only when an audit, history, replay, or reuse record is current. The underlying check-application results remain unchanged.

**Decision stability and idempotency (gate-local).** When an input named by A.21 changes, reconsider the affected conclusion under the effective profile. One established blocking check may settle whether work can proceed for every admissible outcome of another check. Preserve each actual check state and any outstanding restrictions. A new gate application still has to be performed when the profile or commission requires it. An assertion of reuse, cacheability or stability needs a witness covering the conditions on which that assertion depends. An optional `DecisionLog` may cite it. Use G.6 for evidence-provenance visibility and G.11 for refresh implications.

**Retargeting and semantic-Bridge boundary.**

An `EntityOfConcernRef` change is not established by a UTS row, mapping label, card, `CL`, or GateCrossing; a kind change alone only reopens the C.2.1 identity test.

First recover the A.6.4 arrow r from its endpoints, arrow rule or designator, and formal equivalence. Separately recover q, whose ClaimGraph states the invariant, visible loss, named receiving use, conditions, and affirmative or negative polarity. Compare the current case facts with q and keep the current-case judgement separate: `satisfies`, `fails`, or `cannot decide`; for `cannot decide`, name the missing fact and reopen condition. Preserve failed or unresolved judgements and negative assertions separately. To support the placement require affirmative q and `satisfies`. Account separately for any accompanying binding change.

Any application occurrence and Work remain separate. If the use also needs a semantic relation between two exact local senses, apply F.9 separately and keep its own bounded-use claim, optional `CL`, evidence, and reliance separate.

#### E.18:5.4 - S4 - Assurance operations on connection positions

The four declarative assurance operations act on the annotation of connection(q) for a single flow use. rho resolves q to the selected occurrence. When the assertion concerns a participant, name that subject as well. The operations preserve CtxState and the identity of r.

| Operation | Useful action | Required subject basis |
| --- | --- | --- |
| ConstrainTo(q, rule) | Restrict the admissible region or policy for this use of the connection | Resolve the rule, applicability and restriction operation. An empty region is a possible result. Recompare S under A.22 only if the new content changes a constraint applied in selecting S |
| CalibrateTo(q, calibrationRef, target) | Cite the calibration edition used by the claim about the named measurement, instrument or output | Recover the target, calibration and direct calibration predicate. Attaching the reference does not calibrate an instrument or replace a returned value |
| CiteEvidence(q, evidenceRef, claim) | Cite identified evidence for the specified claim about r or a participant | Retain the direct evidence-use relation and bounded use; the citation does not itself establish truth, warrant or a gate result |
| AttributeTo(q, provenanceRef, subject) | Cite the provenance of the specified result, source or other subject | Retain the actual provenance predicate or the justified compound claim and its base relations; equal values or adjacent records do not establish provenance |

For a cut, identify the affected q values or state a separately governed aggregate-claim rule. The cut identifies part of the representation. It does not by itself establish another subject relation. Declaration-change labels from A.6.6 may describe an edited assertion; they neither replace these operations nor establish their subject relations.

CalibrateTo may cite an edition already compatible with the current Evec binding. A change from C3 to C4 that changes that binding needs its from/to basis and a GateCrossing when an applicable profile governs the transition. The same rule applies to a changed plane, units declaration or locality; the assurance operation preserves the explicit changed-binding account. If the conversion governor is absent, return missing-governor; if required declarations or case values are unavailable, return missing-information; otherwise report the applicable rule’s positive, negative or inapplicable result.

A penalty requires an applicable current policy and its rule application. Cite PolicyIdRef and any separately needed authority relation and participants, and publish the result only in the assurance lane named by that policy. Calibration, a registry entry or CL alone supplies no penalty or gate decision.


#### E.18:5.5 - S5 - Comparability and aggregation

Use the following conditions to decide whether the comparison is admissible:

* Compare on an already adequate common basis. Apply A.19.UNM before comparison when the CN-Spec, applicable protocol or receiving use requires re-expression. UNM admits different normalization methods. Retain the method used for this case, its invariants and edition, and any transport rule used. The comparison and aggregation still require their applicable rule, admissible operands and evidence. A missing compatible basis remains a comparison gap; a normalization label does not supply it.
* A comparison can settle a relation between two candidates under the stated criteria. Preserve a partial or total order when the comparator actually defines it. For a shortlist, joint-use set or archive, report the result returned by the selected procedure under its declared semantics. Identify any scalarization and its basis.
* If a claim is **ordinal-only**, publish comparison results under its declared order. Arithmetic transforms such as means and z-scores require a separately governed scoring method and Scale that support them under C.16; naming a comparator or downstream policy does not supply that justification.

Edition-aware publication records for sets or archives (e.g., QD archives) pin `DescriptorMapRef.edition`, `DistanceDefRef.edition`, and the `CharacteristicSpaceRef` with its separate `characteristicSpaceDescriptionRef: U.EpistemeRef` under A.19:5.1.1.1 when applicable; refresh covers all actual dependent uses under 5.13.

For current selector, archive, pool, selected-set result-declaration, comparator, or refresh claims, apply the definitions and tests in `A.19.SelectorMechanism`, `C.18`, `C.19`, `G.5`, `G.9`, and `G.11`. For actual publication, use `E.17` for a source-backed face and return to source and `E.24.PUB` for the occurrence, form, carrier, audience, bounded use, and availability.

#### E.18:5.6 - S6 - Cycle discipline (Selection ↔ Planning)

* The selected structure may center a loop between the `SelectionAndTuning` locus, whose relation satisfies the named selector and comparator definitions or tests, and the `WorkPlanning` locus, which binds one `A.15.2 U.WorkPlan`. Any A.15.3 planned-filling row remains declaration-local content inside that WorkPlan.
* Declare the local **budget and max_iter** in `Γ_time`. At expiry report the outcome supported under G.5:4.4b–4.4e. An admitted selection may have returned a set, including an empty shortlist under its criteria. Missing required grounds can justify abstention, and the declared handoff or escalation requires its own grounds. A search stopped by the budget establishes optimality only with a proof or adequate coverage of the stated domain. For a result over explored candidates, give that extent. If further tuning is needed, identify a separate `U.WorkPlan` with any A.15.3 declaration-local planned-filling rows, or a configuration or policy that passes its applicable rule. Carry it into the next `PathSlice` through its planning, configuration, policy or refresh relation.
* **Establish the comparison basis before the loop.** Use it directly when adequate; apply UNM when normalization is required. If the applicable measurement, currentness or UNM check finds missing or stale measurements, retain that finding. A request for fresh measurements does not by itself establish a refresh plan.

  If the receiving use plans measurement refresh, A.15.2 identifies the WorkPlan; when a reusable declaration member must be pinned, A.15.3 adds only a declaration-local row inside that WorkPlan. For later dated refresh Work, recover each actual performer through A.13 and let A.15.1 independently admit the occurrence. Add F.6 only when the receiving use also consumes precise assignment-bound attribution; F.6 neither discovers the performer nor supplies classification, and its failure alone leaves independently admitted Work intact. Keep the later measurement and calibration separate. A `RefreshReport@Context` is likewise separate from the request, plan, Work, measurement, and calibration.

  A publication that states a calibration target cites the calibration reference and any applicable transport-conversion rule. A penalty requires its own current policy, applicability, rule application, and any authority relation actually used; calibration, conversion, registry publication, or a report supplies no penalty by itself.
* **Work-entry claim and actual Work stay distinct.** `workEntryClaimRef` designates one `U.WorkPlan`, A.15.5 readiness relation, or other prospective claim consumed by `LaunchGate`. If Work later occurs, each actual launch value is established only through an independently obtaining direct relation or A.6.1 application binding of that Work individual. A separate `FinalizeLaunchValues` episteme may then designate the Work occurrence and those facts; it neither performs Work nor fills slots in the occurrence.
> **Refresh orchestration.** Scope telemetry and publication claims to the relevant Work occurrence and slice. Keep earlier editions associated with the Work they describe. Update pins that the current use requires and reissue an affected face when its claim or required publication status changes, through a publisher with authority to issue it. Telemetry remains a separate episteme.

#### E.18:5.7 - S7 - Selector semantics (G.5) and parity harness (G.9)
For a selector-facing outcome, keep the selection, its result binding when one exists, the declared outcome and any exploration archive identifiable along the path. Use `A.19.SelectorMechanism`, `C.18`, `C.19`, `G.5`, `G.9` and `G.11` for their selector, archive, dominance, comparison and refresh rules.

* **Apply set semantics to set returns.** For an admitted Select, preserve the actual `CandidateSet` and its binding. For abstention, preserve the failed or unknown condition. The default **DominanceRegime** is `ParetoOnly`. **IlluminationSummary**, coverage and regret remain report-only telemetry unless a CAL policy identifies them as dominance inputs (policy id in SCR).

`PortfolioMode=Archive` retains exploration evidence under G.5:4.4e and CC-G5.23. It neither activates QD nor names the emitted selector outcome. When an actual selector relation constructs or returns a QD archive, retain that archive under its C.18 and ArchiveConfig basis; a G.5 outcome is declared separately under G.5:4.4b–4.4e.

When generation is in scope, pairs `{environment, method}` are managed under declared **EnvironmentValidityRegion** and **TransferRulesRef**; parity records and `PathSliceId` are pinned on publication.

For current selector, archive, pool, selected-set result-declaration, comparator, or refresh claims, apply the definitions and tests in `A.19.SelectorMechanism`, `C.18`, `C.19`, `G.5`, `G.9`, and `G.11`. For actual publication, use `E.17` for a source-backed face and return to source and `E.24.PUB` for the occurrence, form, carrier, audience, bounded use, and availability.

#### E.18:5.8 - S8 - Guard aggregation assignment and handling (USM §1.2)
* **USM.CompareGuard** and **USM.LaunchGuard** publish the guard-gate aggregation assignment field `GuardOwnerGateId`. The legacy field designates the gate assigned to aggregate failures. It does not establish an owner relation. Guard failures are **events** aggregated by the declared gate (not GateChecks).
* **Aggregation-assignment rules:** (i) `USM.LaunchGuard.aggregationGate = LaunchGateId(workEntryClaimRef)`, where the ref resolves to the prospective claim consumed by the gate and never to a not-yet-existing Work occurrence; (ii) inside a Subflow, `USM.CompareGuard.aggregationGate = OperationalGate(InSentinel)`; join loci cannot be assigned as guard-pin aggregation gates.

**Profile-application boundary (cross-reference).** A.21 distinguishes a `GateProfile` description from the current fact that applies it to one gate, subject, action, scope, and window. E.18 cites that application only where a current gate or crossing needs it; a profile name, matrix, branch, or `PathSlice` supplies no application or authority by itself.

**Scope-translation guards (cross-reference).** `A.2.6` defines and tests exact slice and scope membership and any actual translated-scope application. When that translation relies on different local senses, it additionally requires an obtaining F.9 Bridge, a separate affirmative C.2.1 bounded-use claim, and current A.10 or B.3 reliance. Use `A.21` for gate aggregation; no `CL` value or Bridge Card decides the guard.

**Error, timeout, or unknown (profile-bound).** Keep each source error, timeout, `unknown`, and `notRun` result explicit. The current profile application cites the rule and edition that maps that result to `abstain`, `pass`, `degrade`, or `block`. A profile name alone supplies no fixed fold, and no missing or unrun required result maps to `pass` or neutral `abstain`. The `GateDecisionResult` retains the mapping and rationale.

#### E.18:5.9 - S9 - Transport and crossings

* A GateCrossing records one selected-structure transition between identified source and receiving positions with their `CtxState` bindings at one gate whose profile and decision test come from A.21. Cite A.2.6 for locality and scope membership, the current plane or units declaration and conversion rule, each versioned value and its edition plus G.11 when refresh is current, A.21 for `DesignRunTag` and the gate decision, and A.15.5 for a prospective work-entry boundary. If no current predicate, applicability condition, occurrence rule, conversion rule, or decision test can state a claim on which the crossing depends, return `missing-governor`. If the governor exists and the available case basis is sufficient to apply its positive test but that test fails, return `factually unsupported`; if a fact or declaration needed to decide the test is unavailable, return `missing-information`. State a negative crossing only under an applicable non-obtaining criterion or complete closure basis and satisfying facts.
* A semantic F.9 Bridge is additional, not constitutive. Use it only when the case identifies two F.17 `SchemeSenseCell` values from different semantic contexts and the Bridge predicate obtains. Keep the proposed structural use in a separate C.2.1 claim, recover current A.10 or B.3 reliance when relied on, and keep any Bridge Card or `CL` optional and non-constitutive.
* An EntityOfConcern change remains with A.6.4. E.18 may place the independently identified r, q, and current-case judgement; it creates none of them, records no operation application by implication, and supplies no `KindBridge` or mandatory `CL`. `T^D↔T^R` is handled at the exact A.21 gate with `DesignRunTagFrom` and `DesignRunTagTo` and the current A.15.5 or publication locus, without implying Work occurred.

#### E.18:5.10 - S10 - Non‑mechanism boundary

* Within E.17's optional morphism profile, publication uses typed projections that carry no Γ-semantics. Ordinary publication uses E.24.PUB's form, carrier and publication relations. Building, rendering or uploading is separate work on carriers; a claimed dated Work occurrence still needs its A.15.1 basis.

#### E.18:5.11 - S11 - Coordination wording labels (when current)
Coordination wording may be published as **LexicalView** labels over a P2W carry-through flow valuation; it is orientation-only unless an exact structural crossing, work relation, semantic Bridge, or gate decision is independently current. The wording adds no current structure locus kind, check, or mechanism. A published crossing cites `CrossingRef` and `ChangedBindingAccountRefs[]`, with gate-decision and permission-claim refs separate when current; an F.9 block is added only for a separately established semantic Bridge and bounded use.

#### E.18:5.12 - S12 - Exact viewpoint references to E.18 constructs

**Use S12 only when** a current claim maps one identified viewpoint episteme to the E.18 constructs used. Ordinary work with a selected transformation-flow structure, valuation, path slice, or crossing does not open S12, and one mapping may stop after one row.

**Imported interface.** E.17.0 defines viewpoint membership and episteme–viewpoint conformance. E.17.1 defines local catalogue declarations and `U.ViewpointRef` members. E.17.2 provides the project-local TEVB authoring template; it ships no catalogue, reference, or viewpoint episteme value. S12 uses those results and does not copy their catalogue or conformance procedure. E.24.PUB defines publication, and C.29 defines any separately current representation or correspondence.

**First useful move.** Resolve one `viewpointRef : U.ViewpointRef` under the effective reference scheme to the named viewpoint episteme. Start with a claim the viewpoint calls for. Trace the positions and bindings needed to establish it. Name only the E.18 participant positions, selected internal relation occurrences r, resolved connection positions q, gates, crossings, paths or valuations consumed by the mapping. A relation reference names r under its direct predicate; a connection reference names q with rho(q)=r.

The viewpoint reference is not a relation, the viewpoint episteme is not a template position, and the mapping establishes neither the selected subject relations nor episteme–viewpoint conformance.

Stop there unless the current claim separately needs candidate-view conformance, whole-family coverage, retargeting, cross-context meaning, publication, representation, or actual Work. Follow the defining pattern for that claim rather than reproducing it here. A token such as `VP.Functional` may remain P's ordinary reader-facing designator after resolution; it is not a viewpoint id, reference, family member, or conformance result.

| Project-local TEVB position | Exact reference resolution | E.18-specific mapping contribution |
|---|---|---|
| function-oriented | `r_functional : U.ViewpointRef` resolves `P_functional` under the effective scheme | Name the transformation-flow structure, valuation, transformation or capability-facing loci, gates, crossings, paths, and current comparator or publication pins that the mapping consumes. Any actual Work and its performer are independently established through A.13 and A.15.1. Add F.6 only when the mapping also consumes precise assignment-bound attribution; missing or failed F.6 alone leaves independently admitted Work intact, with any invalidated A.13/A.15.1 premise and dependent conclusion rechecked. |
| procedure-oriented | `r_procedural : U.ViewpointRef` resolves `P_procedural` under the effective scheme | Name the references used by the mapping to `U.WorkPlan`, dated Work, state, selected internal relation occurrences r, resolved connection positions q, gates, paths or valuations. A gate may decide attempted entry; it creates no Work occurrence. |
| allocation-responsibility | `r_allocation : U.ViewpointRef` resolves `P_allocation` under the effective scheme | Identify only the E.18 interfaces, participant positions, selected internal relation occurrences r, resolved connection positions q, gates, crossings or valuations consumed by the mapping. Local system-role kinds, C.3.2 classification judgments, A.2.1 assignments, supervision, and responsibility or authority relations remain separate claims under their defining patterns. |
| module interface | `r_module : U.ViewpointRef` resolves `P_module` under the effective scheme | Name the Signature and Mechanism loci, selected internal relation occurrences r, resolved connection positions q, gates, crossings, paths or valuations used by the module-interface mapping. A different described subject needs A.6.4 retargeting; a changed `CtxState` binding uses the E.18 crossing rule. |

The four rows use one grammar: a specified reference resolves to the identified P, and a separately current mapping claim names the E.18 constructs it uses. A project may use one row without materializing the other three. Four rows are required only by a separately identified whole-family coverage claim under E.17.1/E.17.2.

**Conditional map row.** Persist `UTS.ViewpointMap` only when the mapping claim is made or consumed:

```text
UTS.ViewpointMapRow:
  EffectiveReferenceSchemeRef:
  ViewpointRef: exact U.ViewpointRef
  ResolvedViewpointEpistemeRef: exact P
  PrimaryE18ConstructRefs[]:
  MappingClaimEpistemeRef?: when the mapping claim is persisted separately
  CandidateEpistemeRef?: only with an obtaining E/P conformance relation
  EpistemeViewpointConformanceRelationRef?: only with CandidateEpistemeRef
  CrossingRefs[]?: only crossings consumed by the mapping
  GateRefs[]?: only gates consumed by the mapping
  PublicationUseRef?: only an independently current E.24.PUB use
  RepresentationRelationRef?: only an independently current C.29 relation
```

The optional branches carry references to independently established results. They do not repeat the classification, assignment, responsibility, Work, publication, representation, Bridge, or retargeting tests. If a semantic-context comparison is current, use the exact F.17/F.9 path and bounded-use claim; catalogue provenance or equal labels supply none of them.

**S12-scoped checks, only when `UTS.ViewpointMap` is current.**

1. `ViewpointRef` resolves P under the stated effective scheme. The row never calls the reference a relation or P a position.
2. Every `PrimaryE18ConstructRef`, crossing, and gate resolves the E.18 value or occurrence consumed by the mapping; the row creates none of them.
3. Candidate-view, whole-family, publication, representation, cross-context, retargeting, and Work branches appear only when that separate claim is current and cite its defining pattern's result.
4. One-viewpoint use needs one row. Familiar labels or four unbound template names establish no whole-family coverage.

#### E.18:5.13 - Refresh every actual dependent use

Start with the exact changed source, binding, calibration edition, rule or result. Recover the argument-use, premise-use, source-use or other relations that establish which continuations rely on it. The incidence representation helps locate them; graph reachability alone does not establish a dependency.

Apply G.11 to obtain the least closed set containing those direct uses and every further use whose result or admissibility depends on them. Include both dependent branches and their join, and further gate or publication uses.

For a full n-ary application, establish every operand the applicable rule requires. An independently supported operand may be reused. For an inquiry about its outcome, a known operand may determine the answer for every admissible value of the remaining inputs. Report that finding with any outstanding checks or conditions. Follow each unresolved dependency that could change the required conclusion or performance.

Use PathSlice identifiers to address the work, and extend the set of addressed slices until it covers that closure. A changed source shared by two slices reopens both and their join. A cross-member dependency follows the exact E.18.NET relation and retains each member's local state. “Slice-local” means that each action is addressed to the affected portion; it does not confine refresh to the slice that first detected the change.

For each affected use, decide whether its direct rule permits current reliance on the old result, requires a new assessment, requires a new application, or stops continuation. A finding that the outcome is fixed does not itself supply the new application.

A stale judgement does not erase an actual historical occurrence. A new application has its own bindings; selecting those instead of the old occurrences reopens A.22 identity. Reconsidering a use does not always require rerunning it.

Join the refreshed branches only when all the inputs required by the join rule are available and compatible, including their relevant editions. When the profile or commission requires a new gate application, establish its own inputs, check states and A.21 result. An authorized publisher reissues the face when the current claim or an applicable publication obligation requires it. Preserve unaffected results and independently supported uses.


### E.18:6 - Archetypal Grounding

**Worked case: one measured result, two checks and their joint decision.** A practitioner is considering a welding job. Its separately identified WorkScope admits humidity below 60%, current from 35 to 45 A, ER70S-6 wire, and an FW-2.1 controller. The job has the stated wire/controller and humidity 55%; current must be obtained from the measurement. Qualification is checked separately. This is a constructed case.

The sensor-read declaration identifies an application by its actual acquisition cycle on sensor S7. Each calculation declaration identifies an application by the controller invocation from accepted arguments to return. The A.6.1 binding rules apply within those extents. Equal argument values in another invocation do not make it the same application.

The argument sourceResult has a **declaration-local range of result-binding occurrences**: a member must be an actual binding under the sensor-read result declaration, resolve to its independently identified application on S7 in the applicable sample window, and bind a value in that declaration's raw-count range. The range is the ValueKind. Below, rM17 is one argument value.

A/B result arguments used by the join have their own local range: actual result bindings under the respective check declarations, with the declared current-assessment and recognition-result meanings. No universal result-binding kind or common input/output range is introduced.

| Application | Actual arguments and operation | Return |
| --- | --- | --- |
| M17 | Acquire sensor S7's raw indication in its independently identified sample cycle 17 | 40 counts, through result binding rM17 |
| A17 | Bind sourceResult to rM17, calibration to C3 and criterion to RA. Read rM17's returned count, apply C3, then test corrected current in [35,45] A | (40 A, true), through rA17 |
| B17 | Bind sourceResult to the same rM17, calibration to C3 and criterion to RB. Apply C3, then test corrected current <= 43 A | (40 A, true), through rB17 |
| J17 | Bind leftResult to rA17, rightResult to rB17 and joinRule to JP1. Require both recognition results true and one applicable calibration edition for both | true, through rJ17 |

C3's independently established calibration rule supplies 1 A/count for S7 and this window. Its applicability and calibration facts are part of the case, not consequences of citing C3.

The numeric current channel contains numeric quantities. A declaration may return a recognition judgement unknown when an identified, admissible input lacks a deciding value; that does not insert unknown into the numeric range. An unresolved argument, a notRun application and an evaluation error remain different cases.

bA-source(A17,rM17) and bB-source(B17,rM17) obtain because the result-binding occurrence participates under the declared argument meaning. A stored “40” or an unused reference fails that test. bA-cal(A17,C3) and bB-cal(B17,C3) separately establish both calibration uses. The claim that A17 used M17's result follows from those actual bindings and the operation semantics; it does not require another transfer occurrence.

J17's declaration-local ApplicationPredicate has the complete participants <controller, leftResult, rightResult, joinRule, returnedValue>. It obtains when one completed invocation consumes those two result bindings, applies JP1 and returns that value. Its occurrence identity follows the invocation and its call/return extent. j17 denotes that same application occurrence; rJ17 is its distinct result binding. Two incoming lines in a drawing do not replace the five participants.

OperationalGate G17 separately applies GP1 to J17's check result and the independently identified qualification result Q17. GP1 maps true and qualification pass to pass; it maps false or qualification failure to block. Its explicit rule also maps a required unknown, error, missing or notRun result to block while retaining that source outcome and the condition for reconsideration. Here the check and qualification pass. The resulting GateDecisionResult does not establish later Work or an actual change to a weld; those use A.15.1 and A.3.4.

**Select and use the organization.** S17's constituents are the named applications, sensor/controller, calibration and rule values, their actual arguments and returns, the result bindings used as arguments, and the gate/check-result participants. R contains the four operations' declared actual argument/result bindings, j17 and the independently established GP1 check-consumption relations. Selecting every mandatory binding of those declarations fixes the participant closure; Q17's internal performance need not be selected.

C requires exact source-result identity, complete arity, both calibration-dependent branches, their joint basis and separation of check results from gate decision. F asks which results of episode 17 support current launch reliance and which uses must reopen when that basis changes; it stops a stronger continuation at unresolved participants, relations or incomplete join input.

beta(pA)=A17 and beta(pJ)=J17. rho(qA-source)=bA-source and rho(qA-result)=rA17. rA17 is also an argument of J17, so its participant node and result-binding relation node are identified as specified in 5.1. The complete source-use walk is pM17 → qM-result=p-rM17 → qA-source → pA17 → qA-result=p-rA17 → qJ=pJ. Each step follows the corresponding application, sourceResult or leftResult incidence. At qJ retain rB17, JP1, the controller and returnedValue as well. The path shows actual source use; it imposes no order between A17 and B17. Concurrent execution also requires compatible timing and available resources.

For a concrete cut at J, choose the entry boundary `{p-rA17, p-rB17, p-JP1, p-controller}` and exit boundary `{qJ=pJ}`. The path family contains exactly the four one-incidence paths from those entries to qJ under j17's argument/application meanings. The cut kJ consists of its leftResult, rightResult, joinRule and controller incidences. It intersects each named path. Preserve the full qJ, including its returnedValue incidence, even though that incidence is not in this cut. A cut valuation may return the role-indexed tuple <left:rA17, right:rB17, rule:JP1, controller:the identified controller>; it is not a count of independent measurements.

nu0 reports the historical returns on their connection positions and has a separate channel for present reliance suitability. It retains that A and B used the same sample and calibration. sigma3 uses L with current 40 A, one ReferencePlane P with declared raw-count and corrected-current channels, historicalCalibration:C3 and currentCalibration:C3 in Evec, and the design tag consumed by this work-entry use. A/B perform their declared calibration arithmetic; a raw connection carries rM17 under the unchanged channel declaration. PublicationScope constrains use of L and supplies none of these bindings.

ConstrainTo at qA-result applies the named current-region rule. CalibrateTo cites C3 for the identified measurement claim. CiteEvidence retains the measurement evidence and the claim it supports. AttributeTo cites the actual result/argument chain supporting the provenance claim. The four annotations preserve sigma3 and the historical occurrences; an ordinary sentence can carry them when no durable replay record is needed.

**Change the shared basis and complete the join.** Suppose independently grounded C4 applies to the same raw sample and window with 1.1 A/count, and the currentness rule now requires C4 for continued use. First nu1 can reassess reliance on the unchanged S17: its historical return is still (40 A,true), while both dependent uses and their joint result require reconsideration. Preserve historicalCalibration:C3; change currentCalibration to C4 with its from/to account and, here, a GateCrossing under the stipulated calibration-change profile. Establish a changed L when the corrected current is obtained. These use changes do not rewrite bA-cal or bB-cal.

The actual dependence closure contains A, B, J, the consuming gate use and dependent publication faces. It excludes new acquisition of the unchanged raw sample and rerunning independently supported Q17.

If recalculation is chosen, new A18/B18 use rM17 and C4. Their returns are (44 A,true) and (44 A,false). J18 consumes those result bindings and returns false; the new GP1 application returns block. Selecting the new occurrences yields another S18 under A.22, not a rewritten episode 17.

Mixed rA18/rB17 with known different calibration editions yields false under JP1 even if both individual recognition values are true. With admissible identified arguments but an unavailable deciding value, JP1 returns unknown; with an unresolved required argument, the application is not yet established. GP1 retains that distinction while blocking continuation. Refreshing only the first detected slice cannot produce the required joint result.

A useful short note is enough for immediate coordination:

> C4 now governs current reliance on sample M17. Reconsider both current checks and their JP1/GP1 decision; retain the raw sample and independent qualification. The corrected current is 44 A: the work region admits it, but the 43 A limit does not. Retain the old episode's results and if recalculation is performed, cite its new application and result bindings.

For replay, retain the exact source/result bindings, C3/C4, rules, application extents, both refreshed results, joint decision and affected faces. The note and record report the grounds; they do not create the occurrences.

A second acquisition M18 may return the same 40 counts with another rM18; equality does not change which result A17 used. In a continuing stream application, two equal-value episodes are distinct only when its declaration and facts establish separate maximal binding extents; two log rows during one continuous binding do not.

A new uncertainty or suitability valuation may preserve S; substituting a selected occurrence reopens it. Corrected 42 A remains inside the original WorkScope, while 46 A falls outside it without changing that scope's extension. A publication scope containing two admissible slices still selects no unique L or P/Evec/D. These variations apply the same identity, valuation and dependency rules.


*One first-principles P2W specialization.* A first-principles-to-work path is one path through a selected transformation-flow structure, not P2W as a whole: `U.Signature(profile=FormalSubstrate)` declaration, principle frame, mechanism, normalization, selection, planning, pre-run work-entry claim, later Work occurrence when one exists, and current evaluation or currentness relations occupy identified positions. `E.18.1` separately carries the accepted problem-side claim through whichever of those relations becomes current.

*Cooling-loop first use.* Did the loop stabilize under the emergency load, or is the reviewer asking how the team plans to test it? For the planned test, follow the WorkPlan to the specified load, measurements and setting changes. For the outcome of an actual run, find which load the loop experienced, how stabilization was defined and which observations establish whether it occurred. If the question is what brought about stabilization, trace the control-law mechanism through the commands actually applied and the response. Establish the work-to-change relation under its direct predicate or the local claim route stated in the Intent. A response also compatible with a fall in load leaves the cause open. Use the relations supported for the question to select the structure under §5.1. Locate the needed path or slice. Stop at that first useful selection when no crossing, launch, publication, comparison, cycle, refresh or assurance claim is current. An emergency-load model valuation can reuse S only while its selected constituents and obtaining relations remain unchanged.

*Supply chain.* To decide whether a delivered lot can enter stock, follow that lot from receipt to its applicable incoming-inspection condition. Identify what arrived, what was checked and which result the receiving decision uses. Receipt is dated `U.Work`; the receipt record can help identify the lot. An inspection made after delivery can inform a later supplier choice if its findings apply to the supplies then being compared. To explain the choice for the order already placed, look for the information available when that choice was made. If revised quality data change a comparison or plan, follow their actual uses and update the affected publication faces.

Suppose the receipt profile requires a gate for transfer to internal QC. When an incoming lot moves from the supplier-receipt position to the internal-QC position and its locality binding changes, record the crossing with `CrossingRef`, the A.2.6 locality fact, the rule that permits the change, and the A.21 gate. If the two labels also use different local senses, identify their F.17 cells and test the F.9 Bridge, the C.2.1 bounded-use claim, and current reliance separately.

A penalty appears only when a current policy is cited through `PolicyIdRef`, the policy applies, its rule supports the penalty, and any separately needed authority relation and participants are established. Comparators remain pinned to the named `CG-Spec` value and edition.

*Neural-net functional structure.* Loci: `U.Signature(profile=FormalSubstrate)` declaration (typed tensor-operation declaration) -> mechanism (combinator algebra) -> UNM (dataset normalization; **TransportRegistry^Phi**) -> selection (architecture and hyperparameter set; Pareto set over accuracy@ratio and FLOPs@ratio) <-> planning (compute budget horizon) -> Work (training-run occurrences admitted under `U.Work`; any Delta is stated in a separate record) -> refresh (parity inserts; covering the actual dependency closure in 5.13). Faces pin **DescriptorMapRef.edition** and **DistanceDefRef.edition** when QD telemetry values are shown; illumination remains **report-only telemetry** by default. Changing the normalization of test data reopens the dependent scores and Pareto comparison. Retraining need not follow if training was independent of those data and scores.

*Developed product, then application - network case.* Development, later application, and further use keep separately identified TFS values when they have their own identified objects, Work occurrences, local position bindings, `DesignRunTag` boundaries, and change boundaries. A tool may be made, then used to make a chair, then the chair may be used while a person writes a text. Apply `E.18.NET` to select those TFS members and cite each exact production, use, participation, or other cross-member relation with its defining predicate and occurrence rule. The cross-member claim uses that direct occurrence, not an internal connection position from one member. If its required predicate or occurrence rule is absent, return `missing-governor`.

*FPF pattern development and use - network case.* Pattern development, application to an `EntityOfConcern`, and use-found evaluation keep separately identified TFS values when each has its own identified object, Work, positions, and local state. Apply `E.18.NET` and cite the exact use, evaluation, evidence-return, or repair-trigger relation that connects their positions, together with the pattern or declaration that defines its predicate and occurrence identity; if no such rule is available, return `missing-governor`.

E.18 defines each member's internal structure; its 5.13 refresh rule covers every dependent use through the needed PathSlices. A reader-facing *role* label remains ordinary wording until E.10.ROLE recovers its meaning; neither that label nor a feedback arrow makes the members one TFS or supplies the cross-member relation.

**Cross-pattern boundary slice (QD archive).** A QD selector returns an archive. Under `E.18`, the selector occurrence and returned archive may occupy positions on one `PathSlice`; the archive is returned by the selector relation, not by the slice, and remains a set or archive rather than a hidden scalar. Under `A.20`, an archive insertion or update step may have exact constraint-validity results and a complete required-set summary; no acceptance is inferred. Under `A.21`, a comparability gate or `LaunchGate` uses the profile to account for the declared checks, including missing results, and gives a decision and consequences only as far as warranted. Under `E.20`, a newly introduced selector-mechanism definition remains the meaning locus. These are four identified loci, not one prescribed work order.

**What entered this batch (§5.1)?** The plant’s blend-preparation method includes a mass-dosing submethod for adding syrup to the mixing vessel. That is a relation between two methods and can be specified before a batch is run. In the creation flow, the record for Tuesday’s batch identifies the dosing unit that applied the submethod and delivered the measured syrup into the vessel. The mixer combined it with the other ingredient. The filler then used the resulting blend to fill bottles. The constituent relation tells the designer where to look for dosing instructions. Read the target mass and stop rule in the recipe and dosing procedure. Delivery, mixing and filling explain what the participating systems actually did to the material and where the result went. The dosing unit can remain the same unit and retain its dosing capability after the transfer. To rely on it for a later lot, establish its condition, available time and supply for that lot.

In a filling plant, metering, blending and filling can be grouped by what they contribute to the batch. To establish that one group supplied the next, trace which material or result passed between them. Two dosing pumps can supply the same blend without either waiting for the other. Where liquid recirculates, trace the return in the operating mode of interest. For the batch under investigation, follow the material through the connections actually used.

The same plant can transform representations. A flowmeter produces pulse readings, a counter converts them to a volume, and a display presents that volume. To investigate an early valve closure, find which value the controller actually used, which rule selected the close command and whether the valve responded (C.43:4.1.1). Changing a display caption can correct the operator’s reading. If a process controller interprets a function-block diagram, the conversion factor in the loaded revision can change when the valve closes and how much syrup enters the vessel. To attribute a change to that setting, compare command selection at the two settings for the same input, holding other relevant conditions fixed. Link the actual command to the running revision and the batch observations. To attribute a difference in amount, follow both settings through valve response and feedback under comparable external conditions. A separate cutoff could end both deliveries at the same point. E.18.2 describes a selected flow mathematically when that is the result needed.

**Which change requires approval (§5.1)?** An analytical use can change its unit binding from metres to centimetres using the applicable conversion and the actual source values. Retain those from/to values and the conversion basis. A gate is needed only if a current profile governs that change. A regulated calibration change before launch retains its applicable gate, required checks and any separate authorization. An unavailable case value remains missing information. If no governing rule states the conversion, return missing-governor.

**Positions in a search (§5.2a).** For evolutionary-engineering work, the same selected structure may contain loci for variant generation, retention, archive or front treatment, comparison, selected-set result declaration, actual publication, architecture-candidate movement, planning, performed work, effect measurement, residual triage, and refresh.

**One structure or two (§5.2b)?** Grinding, dosing, and wetting may be shown as a coffee-preparation subflow while their positions, internal relation occurrences, entry, and exit all remain in one coffee-brewing TFS. If heating instead has its own TFS identity and boundary and an identified relation connects it to preparation, use `E.18.NET` for that connection. The network members are heating and brewing. Locate preparation within brewing by `SubflowRef`.

### E.18:6.1 - Bias-Annotation

* **Acyclic-bias risk.** Tooling accustomed to DAGs may discourage admissible feedback loops. E.18 permits loops with budget and sentinel controls (CC-E18-13, -18).
* **Scalarization-bias risk.** Cultural defaults to single-score rankings can suppress Pareto fronts and QD archives; E.18 keeps declared order relations and return sets visible (CC-E18-10, CC-E18-12).
* **Interop-dominance risk.** File and format ecosystems (CWL, RO-Crate, and lineage) can be mistaken for semantic sources; E.18 places them in **InteropCard** and keeps the applicable semantic definitions and tests explicit at the loci and gates.
* **Over-formalization risk.** Category-theoretic formalisms can obscure operational guard-rails; ordinary E.18 states each crossing in readable prose, while replay-facing use keeps exact positions, per-binding accounts, one separate A.21 gate decision, and `CrossingRef` (CC-E18-11, -23).
* **Retrospective rewrite risk.** Keep historical occurrences and edition pins intact. Reassess their current uses through the dependency closure in 5.13 and CC-E18-18; a new actual execution has its own identity.

**Mitigations.** Select checks from the current use before applying a profile. Require edition pins when a current comparison or publication depends on them, inspect the `GateDecisionResult` for a current decision and an optional `DecisionLog` only when audit, history, replay, or reuse depends on it, and cover every dependent branch, join and consuming face through the required PathSlices (5.13).

### E.18:7 - Conformance Checklist — **Unified checklist (normative)**

**Conformance use.** The branches in use determine which checklist rows and clauses apply. Start with the ordinary selected-structure core: one selected structure, independently grounded locus values, selected obtaining relations with complete position resolution, and the current position, path, path slice, or valuation only when the use needs it.

Apply a row only to the Solution use named by its requirement. If that use is absent, the row—or the branch-specific clause within a mixed row—is not applicable.

**Activate branches from the current use.** Add crossing and gate tests only for a current `GateCrossing`, `OperationalGate`, `StructuralReinterpretation`, or work-entry boundary. Add launch tests only for a current `LaunchGate` or launch claim. Add publication tests only for a current MVPK face or publication claim.

Add comparison and selection tests only for a current comparator, selector, comparison, or returned set or archive. Add cycle and refresh tests only for a current loop, freshness question, edition change, or refresh use. Add assurance, guard, decision-log, evidence-lane, or replay tests only when that claim or downstream reliance is current.

Choose a profile after identifying the active branches. It can strengthen checks inside an active branch but cannot activate another branch or require its absent objects.

The whole table remains available when a use combines many branches. Where one CC row contains clauses from more than one branch—for example path composition and publication functoriality, or compare and launch pins—apply only the clauses for the branches that are current.

| ID | Requirement | Practical test |
|----|-------------|----------------|
| **CC-E18-01 — Selected relations and complete resolution** | S has the four A.22 discriminators. Every q resolves to one selected obtaining r, retaining all participants, meanings and occurrence identity. Every changed CtxState binding has its own from/to basis and, when an applicable profile governs it, a GateCrossing at one OperationalGate; unchanged-state A.6.4 reinterpretation retains CC-E18-06-EX. | Resolve q to its subject predicate and facts. A diagram-only edge or lost n-ary participant fails the selected-structure claim; a changed use binding resolves through its account and any required crossing. |
| **CC-E18-02 — Positions resolve independently identified values** | Each participant position resolves through beta to its independently identified constituent and direct kind. Common markers include Transformation (A.3.4), Signature (A.6.0), Mechanism (A.6.1/E.20), WorkPlanning (A.15.2), Work (A.15.1), Check (the actual A.20/A.21 value) and StructuralReinterpretation (A.6.4). They are illustrative, not a closed range for all constituents. Applications, bindings and result values retain their own declarations and ranges. | Recover each constituent's definition and identity. Transformation actuality and any work-to-change, composition or A.15.PROD claim require their own predicates and facts; neither proximity nor a locus marker supplies them. A morphism remains a mathematical representation when used. |
| **CC-E18-03 — Identity, composition and functorial faces** | The mathematical path representation has empty-path identities and associative concatenation. Admissibility of the complete concatenation is checked separately under 5.2, including required side inputs, source editions and budget. For a compositional publication claim using E.17's morphism profile, Emit_s(t2∘t1)=Emit_s(t2)∘Emit_s(t1). | Verify the declared representation laws, then the full use conditions. Composition of two admissible pieces alone proves no admissible join or actual Work order. For a publication claim about these two arrows, compare the two emissions. For a domain-wide functoriality claim, apply E.17:6 to the identities and compositions throughout the declared domain. |
| **CC-E18-04 — Structure and use account** | Recover O/R/C/F, Pos_S/beta and Conn_S/rho with complete incidences. State position and relation typing (tau_L and tau_R), and the Gamma policy, CrossingRefs and transport-registry references consumed by the use. | The account distinguishes structure identity from its representation, valuation and current-use conditions; a registry reference supplies no Bridge or penalty. |
| **CC-E18-05 — Independently established CtxState bindings** | Recover <L,P,Evec,D> for each relevant position-use under 5.1. PublicationScope constrains use; it does not select these values. Raw connection steps preserve them. | A two-slice PublicationScope selects neither L; missing plane or edition data remains missing. Check unchanged bindings on each raw step and the explicit from/to account and any required crossing for each changed binding. |
| **CC-E18-06 — Applicable operational gates** | A changed `CtxState` binding retains its from/to basis. When an applicable gate profile governs the transition, its `OperationalGate` and GateCrossing are required, including at a design-to-run work entry governed by that profile. A current A.21 `GateDecisionResult` cites the profile application and independently identified check results; an optional `DecisionLog` is separate. | Diff CtxState, resolve each changed binding’s basis and apply every governing gate rule. Independently verify any later Work occurrence under A.15.1; the gate neither creates that occurrence nor writes values into it. |
| **CC-E18-06-EX — Retargeting without a structural crossing** | A `StructuralReinterpretation` is recorded without `OperationalGate` when an exact A.6.4 arrow r, affirmative bounded-use assertion q, and current-case judgement of `satisfies` are current, `CtxState` is unchanged, and the use is `PathSliceId`-local. A changed binding additionally follows CC-E18-06. Apply A.20 only when q also raises a current internal-constraint check. A semantic Bridge, if current, is tested separately under F.9 and its own bounded-use claim; neither a card, UTS row, optional `CL`, nor publication supplies q's polarity or the case judgement. | Resolve r's endpoints and identity, q's proposition, the exact current facts and `satisfies` result, unchanged `CtxState`, and path-slice locality. Keep any optional A.20 result, operation application, Work, Bridge, evidence, reliance, or gate decision separate. |
| **CC-E18‑07 — Independent gate-check results** | Every applicable check result remains independently recoverable. An unsatisfied or incomplete A.20 input affects the A.21 aggregate under the current gate rule but does not make another applicable check inapplicable. Deferred required checks remain `notRun`. | Trace the required checks, including any simultaneous violation, success or unknown. Keep all source results visible and apply the gate rule. |
| **CC-E18-08 — LaunchGate discipline (when current)** | When the selected structure assigns a `LaunchGate` to one prospective `workEntryClaimRef` consumed by `USM.LaunchGuard`, the gate decision concerns that attempted entry, not a future Work individual. Its current profile application selects the required checks and mappings. `FreshnessUpToDate`, `DesignRunTagConsistency`, and an ingress A.20 summary appear only when their own current claims and rules require them. If that profile maps a non-satisfied required ingress summary to a pre-run barrier, the result is `block`; every independently available result remains visible and every deferred required check remains `notRun`. | Resolve the prospective claim, assigned gate, current profile application, complete required set, mappings, and action consequence. Do not infer a later Work or any absent freshness, tag, ingress, crossing, or SquareLaw check. |
| **CC-E18-09 — MVPK publication discipline** | Every published locus uses MVPK. Faces carry `PublicationScopeId` and the source references, presence pins and edition ids required by the selected face and use. Compare and launch faces also pin `Gamma_time`. Preserve the source claims and make arithmetic visible. In the optional morphism profile keep the signature-side declarations authoritative. `Signature` names an actual signature. Face labels use `TechName` or `PlainName`. | Check the terms and material pins supplied on the face or available to its reader in time. An offline face can quote the identified source edition. Check its meaning and any mathematical expression against that source. |
| **CC-E18‑10 — Comparison basis and returns** | Retain the comparison rule and applicable `CG-Spec`/`ComparatorSetRef`. Cite UNM and transport editions when normalization is used. Ordinal claims are compare-only. State the actual comparison or selection outcome and preserve its declared order and any scalarization. Edition-aware set or archive publications pin `DescriptorMapRef.edition` and `DistanceDefRef.edition`. When the use depends on the space definition, resolve `CharacteristicSpaceRef` and `characteristicSpaceDescriptionRef: U.EpistemeRef` under A.19:5.1.1.1. Edition citation alone requires no Bridge Card or UTS row. | Follow the criterion to the conclusion. Check set semantics for an actual set, pin the comparators used and verify each published numeric claim against its source. |
| **CC-E18-11 — Structural crossings grounded** | Every GateCrossing resolves its source and receiving positions, one per-binding account for each changed `CtxState` binding, one A.21 `OperationalGate(profile)`, and `CrossingRef`. The `GateDecisionResult`, optional `DecisionLog`, permission claim, semantic F.9 Bridge and bounded-use claim, reliance, optional card, optional `CL`, and any independent penalty policy remain separate. | Resolve each account's binding id, from/to values, establishing facts or claims, and any applicable declaration, rule, and current application. If a required item is missing, name that item and stop; do not substitute a gate decision, permission, Bridge/card/CL, or policy publication. |
| **CC-E18‑12 — Set‑returning selection** | When a selector relation returns a set or archive, cite the selector and comparator definitions, the returned value and its declared order or archive policy (`ParetoOnly` by default for dominance). State the policy for any scalarization. | Resolve the obtaining selector relation, result binding, actual returned value and applicable policy id. For a G.5 abstention, recover its grounds and keep the Select result binding absent. |
| **CC-E18‑13 — Budgeted Selection↔Planning loop** | The loop declares its budget and iteration limit. At expiry report the justified outcome, the extent of any optimality claim and the basis for a handoff, abstention or escalation when applicable. Any further tuning belongs to a separately identified `U.WorkPlan` with any declaration-local A.15.3 planned-filling rows, or to a configuration or policy satisfying its own rule. | Resolve the stop and outcome. Distinguish an empty set actually returned from an unperformed selection. A publication cites its value and edition. A next `PathSlice` cites the rule that continues the work. |
| **CC-E18-14 — Comparison basis and freshness request planning** | The selection uses an adequate common basis; UNM precedes it when normalization is required. Retain any missing-or-stale-measurement finding from the applicable check. A plain freshness request asserts no plan. When refresh planning is current, G.11 and A.15.2 separately identify `RefreshPlan@Context` as one `U.WorkPlan`; any A.15.3 planned-filling rows remain declaration-local content inside it. Later dated Work, measurement, calibration, and any G.11 `RefreshReport@Context` remain separate. | The comparison basis and any applicable finding resolve; when current, the refresh request, plan, later Work, measurement, calibration, and report resolve separately. No request label, ticket, plan, performed-work record, refresh report, or publication is treated as another one of those objects or as the returned world-side result. |
| **CC-E18-15 — Actual launch facts and finalization witness** | A gate or plan never fills launch-value slots in Work. After one Work occurrence exists, actual launch values are established only by independently obtaining direct relations or A.6.1 bindings. A separate `FinalizeLaunchValues` episteme may designate the Work occurrence and those facts; it is a witness, not an act performed by Work and not a field bundle inside it. | Pre-run attempts to claim actual values block; the later witness cites the Work occurrence and every obtaining relation or binding used, and remains a separate episteme. |
| **CC-E18-16 — Guard aggregation assignment and semantics** | `USM.CompareGuard` and `USM.LaunchGuard` publish the gate assigned to aggregate guard failures; guards are events, not check applications. When the current profile application consumes a failure, the identified event, mapping, and consequence remain in the A.21 result and rationale; an optional `DecisionLog` may cite them. | Guard pins show the assigned gate; any consumed `GuardFail` resolves to its check application and mapping without becoming the check result itself. |
| **CC-E18-17 — Assurance operations on connections** | ConstrainTo, CalibrateTo, CiteEvidence and AttributeTo annotate connection(q) for its declared use under 5.4. Resolve q to r and name a participant subject when required. They preserve CtxState and r. | Recover the distinct rule, calibration, evidence or provenance basis; an annotation cannot hide a CtxState change or substitute for a gate decision. |
| **CC-E18-17a — Assurance operation meanings** | ConstrainTo restricts the declared use region/policy; CalibrateTo cites the applicable calibration and target; CiteEvidence cites identified evidence for the claim; AttributeTo cites the provenance of its subject. A cut requires named affected q values or a separate aggregate rule. A penalty requires its applicable policy, rule application and any authority relation consumed. | Verify those arguments and direct bases. An empty constrained region is allowed. A changed applied selection constraint reopens S; a changed plane, units, edition or locality binding retains its from/to basis and any required crossing. CL alone supplies no penalty. |
| **CC-E18-18 — Valuation identity and complete dependent refresh** | nu has the declared tagged connection/cut domain, channels and regime of 5.2. Several valuations share S only while O/R/C/F remain unchanged. Apply 5.13 to every actual dependent use, branch, join and consuming face; address all needed PathSlices and re-emit a dependent face when its current claim or required publication status changes. | Reconsider the outcome on its available grounds and preserve any separately required fresh application. A changed assessment is distinct from a replaced actual occurrence. A shared calibration reopens both branches and their join, even across slices; independent uses remain available. Independently identified members and cross-boundary occurrences use E.18.NET. |
| **CC-E18-18a — Position and subflow identity** | FlowPositionRef is <TFS ref, local position id>. SubflowRef names that parent, included positions, selected internal relation occurrences and boundary positions. All occurrence participants remain resolved in the parent. A valuation or drawing adds no identity field, but changing a selected constituent or occurrence first reopens A.22 identity. | Resolve every address and participant. Keep an internal portion parent-relative. Use E.18.NET for independently identified members with established relations across their boundaries (§5.2b). |
| **CC-E18-19 — Γ_time on compare and launch** | Every current compare or launch publication face pins `Γ_time`; no implicit *latest*. | Face audit shows the pin. A stale result changes the gate only through the applicable check and current profile mapping. |
| **CC-E18-19a — Γ_time pin shape (normative)** | The `Γ_time` pin is `snapshot(t)`, closed `interval[t1,t2]`, or `policy(Γ_timeRuleId)` resolved to one of those. An A.20 result records its evaluation window; when A.21 consumes it, the `GateDecisionResult` cites that result and the resolved gate time without widening either. A current publication or optional `DecisionLog` cites the same values. | Resolve the A.20 evaluation window and gate-time reference; reject missing, implicit, or widened time. |
| **CC-E18‑20 — Lean publish‑mode ≠ weaken** | `AssuranceLane‑Lite` changes publication faces only; required GateChecks for the active profile remain intact. | Gate in Lean or Core shows minimal pins; GateChecks list unchanged. |
| **CC-E18-21 — Decision stability and optional equivalence witness** | Reconsider the affected conclusion under A.21 when a relied-on input changes. A known result can still determine the answer. Carry out a fresh gate application when the profile or commission calls for it. A reuse, cacheability or stability claim needs a witness for the conditions on which it relies. | Vary a required check result under a profile in which another established result already blocks continuation. The inquiry about proceeding still has an answer. A claim about a newly completed application requires its own occurrence, check states, rationale and outcome. |
| **CC-E18-21a — Decision join** | A.21 takes the worst mapped value under `abstain <= pass <= degrade <= block`. Require at least one completion consistent with the facts and profile and agreement on that value across all such completions. An established `block` suffices. Keep outstanding checks and duties. If restrictions can still differ, act only within what all remaining cases allow under the rule. Applicability, `notRun`, `unknown`, error, and source-result failure remain distinguishable before mapping. The `GateDecisionResult` carries the aggregate, rationale, and action consequence; an optional `GateDecisionExplanation` carries no decision value. | Review a gate with multiple checks: every source result and applied mapping is recoverable, the aggregate matches the order-independent join, and no missing or unrun required result disappears as `abstain`. |
| **CC-E18-22 — Source uncertainty maps under the applied rule** | Error, timeout, `unknown`, and `notRun` remain explicit source states. The current profile application cites the mapping rule and edition for each applicable result; profile labels provide no fixed fold. | For a changed rule or edition, establish whether the mapping or outcome changes and whether a new application or issuance is due. Keep every unknown or unrun required result visible under its prescribed mapping. |
| **CC-E18-23 — SquareLaw when required by the crossing rule** | For a GateCrossing whose current rule requires the commuting-square condition, test `gate_out o transfer = transfer' o gate_in`. A `LaunchGate` does not activate this check unless it is also that governed crossing case. | Resolve the crossing rule and its application. When it requires SquareLaw, a mismatch maps under the current profile rule; otherwise no SquareLaw check or witness is added. |
| **CC-E18-24 — Governing declaration and reference discipline** | Resolve `CG-Spec`, `ComparatorSet` and any consumed `UNM.TransportRegistryPhi` to their governing declarations and exact editions. A locus using those values cites them rather than redefining their meanings. A UNM declaration is required for the normalization used. | Each consumed value resolves to its governing declaration; an adequate direct comparison needs no unused normalization declaration. |
| **CC-E18-25 — Evidence lanes and optional audit records** | When an AssuranceLane publishes a gate decision, it cites the `profileApplicationRef`, identified check-application result refs, edition pins, and `GateDecisionResultRef`. Add `DecisionLogRef` only for a current audit, history, replay, or reuse record. When evidence is current, carriers are pinned through `SCR` and `RSCR` and value annotations use `VALATA (VA, LA, and TA)`. | Published refs resolve to the exact A.21 result and current profile application; absent audit or evidence claims create no empty log or evidence apparatus. |
> **Coupling note.** `CC-E18‑07` preserves the independent source results that `CC-E18‑21a` maps and joins. Evaluation order may save work, but it cannot change applicability or erase a deferred required check.
> **Scope of E.18.** Use the definitions, constraints, and tests named in this pattern's Relations for mechanism-specific checks and publication obligations. E.18 fixes only selected-structure obligations: selected obtaining relations and their resolved positions, gate crossings, typed valuations, publication pins, separation between internal constraint results and profile-fit results, and complete dependent refresh through addressed slices.

**Glossary (additions)**
* *Open-world locus uses* - positions for independently identified values with their own kinds, defining sources and identity rules, including domain-specific specializations. The common markers in 5.1 are examples, not required parent kinds. An A.6.1 application or result binding retains its declaration-local kind and identity.
* *Signature locus* - structure-positioned use of **A.6.0** `U.Signature` (universal block). It is an independently defined value bound into the selected structure, not a local kind and not a `C.3.2 KindSignature`.
* *KindSignature (C.3.2)* - declaration of a kind’s membership criterion and applicability, with an optional rule for listing members. Formality characterizes the declaration. A KindSignature is neither an E.18 locus kind nor a `genus`.
* *Species (domain-scoped)* — typed specialisations `speciesOf(kind=...)` that declare `KindDefinition=<pattern id for the current definition>` (e.g., `kind=Mechanism; KindDefinition=A.6.1`).
* *Semantic Bridge boundary* — F.9 defines and tests an obtaining semantic relation between two identified F.17 cells. A structural crossing or A.6.4 retargeting does not imply that relation; a Bridge Card and `CL` are optional episteme/evidence apparatus.
* *Eulerian interpretation* - a use assigns typed values on the connection/cut domain of 5.2 and applies the assurance operations of 5.4. Actual transport or receipt episodes retain their own direct predicates; valuation does not supply token-passing semantics.
* **GateCheckKind boundary.** `GateCheckKind` is a recognition label within one identified A.21 check application, not a structure locus kind and not enough to identify or merge results. No such label becomes an E.18 `Check` locus unless an `OperationalGate(profile)` locus is present.

* **GateCheckRef boundary.** Where a publication face over a selected structure carries a `GateCheckRef`, that value refers to one A.21 `GateCheckApplicationResult`. It must resolve the checked subject, criterion and edition, applicable rule application, case, scope, and window.
* **GateDecision, GateDecisionRationale, and GateDecisionExplanation (terminology).**
  - **GateDecision** - the lattice value inside one A.21 `GateDecisionResult`, derived from one identified profile application with required checks, missing results and applicable mappings handled under A.21.
  - **GateDecisionRationale** - the structured rationale inside that result: retained source outcomes, explicit mappings, aggregate, and action consequence. A current publication or optional `DecisionLog` may cite it; neither supplies the rationale or decision.
  - **GateDecisionExplanation** — an optional human-readable narrative derived from the rationale; it carries no decision value. It may explain any retained result and mapping, including why an A.20 input prevented passage; absence of a narrative does not make a check inapplicable.

* **GateFit (aspect, not an entity).** GateFit names the **aspect** of checks that evaluate **profile‑fit**; there is no separate GateFit entity. A result for this aspect alone settles the overall decision only under the profile and decision rule in CC-E18-21a.

* *VALATA (VA, LA, and TA)* — value-annotation scheme used on **AssuranceLane**; **carriers** are referenced via **SCR and RSCR**; detailed evidence obligations use the definitions and tests in `A.10` and the named evidence, publication, or crossing pattern for the current case.
* *Connection, transfer and transport* - a connection q resolves one selected subject relation r. An actual transfer requires its domain predicate and facts. TransportRegistry^Phi cites conversion rules and policies used by UNM; it neither creates a relation occurrence nor supplies a penalty.
* *GateCrossing* - an E.18 structure-local transition between identified source and receiving position/state bindings at one gate whose profile and decision test come from A.21; it is not a semantic Bridge or gate decision.
* *Admissible path* - a typed path obeying the GateCrossing discipline: no hidden crossings, every witness required by a current crossing rule is present, compare and launch publication faces are Gamma-pinned when present, and `T^D<->T^R` occurs only at `LaunchGate`; see **S2**.

### E.18:7.1 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Graph expression as selected structure | A mathematical graph, morphism chain, or tool pipeline is treated as the `TransformationFlowStructure` itself. | Separate selected structure from mathematical description; use `E.18.2` and `C.29` when lens adequacy is live. |
| Flow as performed work | A valuation or path is treated as a work occurrence or work procedure. | Keep work planning and performed work with the A.15 family. |
| Gate everywhere | Internal step validity, crossing, launch, and gate-decision publication are collapsed. | Use `A.20` for internal constraint validity, `A.21` for gate fit, aggregation, and decision, and `E.17` for publication. |
| Publication face as evidence | An MVPK face or dashboard view is treated as evidence, gate passage, release authorization, or deontic permission. | Use `E.17` for publication, `A.10` for evidence/currentness, `A.21` for gate effects, `A.2.9` for an issuing act, `A.2.8.PER` for strong/weak permission, exercise, non-violation, or conflict, `A.2.8` only for an actual duty/recommendation/prohibition commitment, and the actual release authority for release. |
| Whole-flow refresh | Any small edition or source-use change triggers a whole-structure rewrite, or the first detected slice is treated as the whole dependency scope. | Follow 5.13 through every actual dependent branch, join and consuming face; address the needed slices and preserve independent uses. |

### E.18:8 - Gating Profiles (applied to E.18)

Profiles set strictness only through a current application to one gate, subject, action, scope, and window.

A profile description or name does not by itself introduce a crossing, `LaunchGate`, publication face, comparator, selector, cycle, refresh, audit record, evidence lane, or Work occurrence. A.21 defines the profile-application, check-application, decision-result, and optional reuse-record boundaries.

| Profile | Effect inside an active branch | Boundary |
| --- | --- | --- |
| **Lean** | Use the least assurance needed for the active claims. For a current launch branch, keep only the freshness, design-run-tag, ingress, crossing, or other checks required by the current profile application and their own rules. For a current publication, keep its minimum pins. | The label activates no branch and supplies no fixed result mapping. |
| **Core** | Strengthen an active branch only as the current profile application says: retain independent A.20 and other check results for a current gate; use comparison pins, budget and refresh tests, guard aggregation, a governed SquareLaw check, or the UNM declaration-locus test only when its claim and rule are current. | The label activates no absent gate, crossing, publication, selector, cycle, refresh, guard, check, or assurance record. |
| **Safety-Critical or RegulatedX** | Add the applicable safety-envelope or regulator checks and use the stricter folds for the active gate, crossing, publication, or assurance branch. | The profile tightens an applicable check; it does not manufacture the subject of that check. |

**Profile selection and change.** Cite the current policy-application fact, including its rule and edition, applicability, gate and subject, scope, window, required set, mappings, and any separately required authority. A `PathSlice` only bounds changed data or currentness and may trigger reevaluation; it neither selects, inherits, overrides, nor weakens a profile. G.11 supplies refresh wiring only when refresh itself is current.

### E.18:9 - E.18 LEX Discipline (registration)
Register Tech tokens (ASCII) used by this pattern with twin labels: `TransformationFlowStructure`, `TransformationFlowValuation`, `StructuralReinterpretation`, `OperationalGate`, `GateCrossing`, `CrossingRef`, `CrossingBundle`, `GateProfile`, `GateCheckRef`, **`GateCheckKind`**, `DecisionLog`, `USM.CompareGuard`, `USM.LaunchGuard`, `FlowPositionRef`, `SubflowRef`, `FlowEmbed`, `SentinelId`, `PathSliceId`, `SliceRefresh`, `FinalizeLaunchValues`, `VALATA`. `Bridge`, `BridgeCard`, and `CL` retain their F.9/C.2.1 meanings and are not E.18 crossing tokens. Reference MVPK E.17 naming for faces.
**CtxState Extension Registry.** Register any extra CtxState slot beyond ⟨L,P,E⃗,D⟩ with: slot id, informal intent, order and combination rules where used (including any neutral or absorbing values), SquareLaw compatibility note, and the applicable change rule, including any required Gate profile. Absence of registration ⇒ **non‑conformant**.

### E.18:10 - Consequences

**Benefits.**

1. **Universality with discipline:** resolved subject relations and explicit gates keep actual participation distinct from work and method order and make cross-domain flows (ML, supply-chain, TAMP and MPC, scientific work structures) analyzable and auditable under the same rules.
2. **Comparability and replayability:** an adequate common basis, normalization when required, and edition-pinned comparison rules support declared return semantics and replay without covert scalarization.
3. **Locality of change:** actual dependency closure identifies all affected PathSlices while leaving independent uses intact; a selected structure persists through edition changes only while its constituting participants, relations, resolutions and other identity conditions hold.
4. **Clean work-entry boundary:** When a design-run-tag claim and applicable profile rule are current, a `LaunchGate` may consume the corresponding identified check result. The gate never establishes actual launch values. Those values obtain only through direct relations or A.6.1 application bindings involving one later Work occurrence; acceptance claims and telemetry records remain separate epistemes or relations that may designate that occurrence.
5. **Assurance visibility:** When publication or reuse is current, MVPK can make the exact profile application, gate-decision result, optional audit record, and any sufficient reuse witness locally checkable without making them mandatory for an ordinary local structure use.

**Trade‑offs.**
a) **Higher upfront modeling cost:** exact crossing positions, per-binding replay accounts, gate refs, and optional durable crossing bundles demand care. When no downstream reliance needs replay, readable prose can describe the ordinary local crossing without a bundle.
b) **Longer publication face sets:** Required path and publication refs can lengthen faces; lean face sets can be used for low-risk segments.
c) **Tooling alignment:** some incumbent DAG-only orchestrators conflict with budgeted cycles and set-return semantics; adapters project E.18 semantics to their interop boundary, while `E.18.2` carries the mathematical graph-description relation when that projection matters.

### E.18:11 - Rationale

E.18 governs the selected structure. The patterns below supply the definitions and tests for the relations that the current use requires:

* **What the selected structure is:** one A.22 selection O/R/C/F, with independently identified participants and obtaining relations resolved through Pos_S/beta and Conn_S/rho. Graph, morphism, tuple, category and algebra descriptions express this subject only for the mathematical use at hand.
* **How use bindings change:** identify the source and receiving positions, changed `CtxState` values and their per-binding bases. An applicable gate profile adds its `OperationalGate`, GateCrossing and `CrossingRef`; gate decisions and permission claims remain separate. A separately established cross-semantic use additionally retains its F.9 Bridge, bounded-use claim and applicable reliance basis.
* **How comparability works:** reuse an adequate common basis or establish the needed re-expression under A.19.UNM. Retain the applicable units, plane, transport rule and comparison editions. Current selector or archive cases preserve their declared set or archive returns and the conditions of `A.19.SelectorMechanism`, `C.18`, `C.19`, `G.5`, `G.9` and `G.11`.
* **How change propagates:** complete actual dependency closure under 5.13, addressed through the needed PathSlices; editions are monotone. When the selected structure contains a current `LaunchGate` relation for one prospective `workEntryClaimRef`, that gate is the pre-run decision locus for that claim. Actual launch values are established only through independently obtaining direct relations or A.6.1 bindings involving a later Work occurrence and may be cited by a separate finalization witness.

This arrangement gives checkable conditions for functorial publication on crossings and keeps inner constraint validity distinct from profile fit. A.21 can therefore aggregate mapped check results without evaluation order changing which independently established facts remain available.

### E.18:12 - SoTA-Echoing (post-2015, multi-Tradition)

> Each row connects a source idea to an E.18 invariant, its practitioner implication, and the shortcut it rejects. Vendor, tool, and literature terms are informative. The invariant and its implication explain the pattern.

| SoTA source idea | FPF invariant | Practitioner implication | Rejected shortcut |
|---|---|---|---|
| **Applied category theory and compositional open systems** (Fong and Spivak, *Seven Sketches in Compositionality*, Cambridge University Press 2019; arXiv [`1803.05316`](https://arxiv.org/abs/1803.05316) source draft; a historical mathematical anchor). | E.18 selects the subject organization under A.22 and preserves its complete relation incidences. E.18.2 may express mathematical composition of its paths; this supplies no actual transformation-composition claim. | Identify the selected relations and their resolved positions before using a graph or morphism. Check mathematical composition and complete-path admissibility separately. | Treating a mathematical description, tool pipeline, or work narrative as proof of obtaining subject relations or actual transformation composition. |
| **Operads, wiring diagrams, and hypergraph categories** (Spivak, *The operad of wiring diagrams*, arXiv [`1305.0297`](https://arxiv.org/abs/1305.0297); Baez and Fong, *A Compositional Framework for Passive Linear Networks*, arXiv [`1504.05625`](https://arxiv.org/abs/1504.05625)). | Typed ports and junctions motivate explicit source and receiving positions and commuting-square checks; the mathematics does not supply locality, plane, edition, gate, policy, or semantic-Bridge truth. | At a structural crossing, name each changed binding's from/to values and establishing basis, any applicable rule and current application, the separate gate decision, and `CrossingRef`; invoke F.9 only for separately tested local senses. | Treating a diagram, Bridge Card, UTS row, `CL`, gate result, permission, or policy label as sufficient crossing evidence. |
| **Open-graph and string-diagram rewriting** (Bonchi, Gadducci, Kissinger, Sobocinski, Zanasi, *Rewriting modulo symmetric monoidal structure*, arXiv [`1602.06771`](https://arxiv.org/abs/1602.06771); Patterson, Spivak, Vagner, *Wiring diagrams as normal forms for computing in symmetric monoidal categories*, arXiv [`2101.12046`](https://arxiv.org/abs/2101.12046)). | Rewrites preserve the applicable subject and representation conditions; changed relied-on premises reopen their actual dependent uses under 5.13. Retain any required edition or replay contract. | Identify the affected subflow or slices and preserve exact pins; re-emit faces whose claims or required publication status changed. | Treating a global rewrite as replay-safe because the diagram still looks equivalent. |
| **Research-package portability and RO-Crate-style research packaging** (Soiland-Reyes et al., *Packaging research artefacts with RO-Crate*, arXiv [`2108.06503`](https://arxiv.org/abs/2108.06503); RO-Crate 1.2 as format lineage). | Portable package descriptions belong in MVPK faces and InteropCards; packages and lineage metadata do not define selected-structure semantics. | Publish package, provenance, and source refs as publication references while keeping structure meaning in the locus/gate definitions. | Treating a crate, package, file bundle, or lineage record as the semantic authority for the selected structure. |
| **Reproducibility and content addressability** (Di Cosmo, Gruenpeter, Zacchiroli, *Referencing Source Code Artifacts: a Separate Concern in Software Citation*, arXiv [`2001.08647`](https://arxiv.org/abs/2001.08647)). | Stable identifiers become edition pins and entries in `E⃗`; they make references checkable but do not decide locus, gate, or mechanism meaning. | Pin the exact editions of code, comparator, transport registry, descriptor map, or distance definition used by a face or path. | Treating an identifier, hash, or content-addressed source ref as semantic authority. |
| **TAMP, dynamic planning, and control practice** (Zhao et al., *A Survey of Optimization-based Task and Motion Planning*, arXiv [`2404.02817`](https://arxiv.org/abs/2404.02817); Shen et al., *Motion Planning in Dynamic Environments*, arXiv [`2606.02677`](https://arxiv.org/abs/2606.02677), as current dynamic-motion survey context). | Here a Selection-Planning loop is budgeted with freshness checks; a pre-run gate consumes an intended work-entry claim, and actual launch values obtain only through direct relations or bindings of a later exact Work occurrence. | Declare the loop budget, freshness-request boundary, next `PathSlice`, exact work-entry claim, and later Work occurrence plus any separate finalization witness. | Turning E.18 into an ordered work-method narrative, an unbounded loop, a future-Work target, or pre-Work actual-value claim. |
| **Quality-Diversity and illumination search** (Mouret and Clune, *Illuminating search spaces by mapping elites*, arXiv [`1504.04909`](https://arxiv.org/abs/1504.04909), lineage; Chalumeau et al., *QDax*, arXiv [`2308.03665`](https://arxiv.org/abs/2308.03665); Ding et al., *QDHF*, arXiv [`2310.12103`](https://arxiv.org/abs/2310.12103); Bradley et al., *QDAIF*, arXiv [`2310.13032`](https://arxiv.org/abs/2310.13032) for feedback-guided cases). | Set and archive returns stay visible; E.18 treats covert scalarization to one winner as non-conformant while leaving selector, archive, dominance, and comparator semantics to the named definitions and tests. | Return the set or archive, pin comparator and descriptor or distance editions, and cite the selector and comparator definitions or tests for current cases. | Collapsing a partially ordered or archive-like result into a single best score. |
| **Profunctor optics and modular projection practice** (Pickering, Gibbons, Wu, *Profunctor Optics: Modular Data Accessors*, arXiv [`1703.10857`](https://arxiv.org/abs/1703.10857); Clarke et al., *Profunctor Optics, a Categorical Update*, arXiv [`2001.07488`](https://arxiv.org/abs/2001.07488), as later refinement). | A publication expression can convey a selected view episteme or mathematical description for one bounded use, follow reusable publication-form rules, and be borne by an independently identified carrier. Neither the expression nor the carrier is the view, selected structure, or represented object. | Publish the selected episteme through E.24.PUB expression, expression-bearing, and publication relations; retain selected form conformance and the same expression witness for combined form-mediated availability; use C.29 only for a separately obtaining mathematical-lens relation, while using their own definitions and tests for transformations and checks. | Treating a form, carrier, screen, representation, or explanation as a view, transformation, evidence result, or gate decision. |

### E.18:14 - Relations (explicit pattern-to-pattern relations)
* **E.18 -> coordinates with -> A.15.5 WorkEntryReadiness.** A selected structure may position a launch or work-boundary readiness locus only in relation to A.15.5. E.18 supplies the current path and slice, any crossing present in the case, and any applicable `LaunchGate` position or structure-local pins; A.15.5 defines and tests `FullKitCondition`, planned preparation references, commitment disposition, resource-readiness references, and whether intended work is ready to enter performed-work execution.
* **E.18 -> coordinates with -> C.32.P2S ProblemToStructureArchitecturingFlow.** P2S may cite a selected transformation-flow structure, path, crossing, or valuation as architecture content or uncertainty. When Plain wording calls that value a method handoff, work handoff, or feedback input, C.32.P2S must identify the receiving entity or relation occurrence independently, including its participants, obtaining condition, and the pattern content that defines or tests it; those labels supply none of them. E.18 still defines the transformation-flow structure and does not become the whole architecturing flow.
* **E.18 -> coordinates with -> C.33, C.34, and C.35 structural-information patterns.** When a transformation-flow carrier, path, generated map, or independently identified changed entity or relation occurrence that carries or describes structure needs architecture-specific capture, preservation, or discovery adequacy, use `C.33`, `C.34`, or `C.35` for that architecture use.

  Before a selected structure is returned to a named architecture use, cite the selector or selection relation, or another relation occurrence, that returns it; name that relation's predicate, participants, obtaining condition, occurrence identity, and the content that defines or tests it.

  Also cite the exact source-to-use relation and the pattern that defines or constrains the receiving architecture claim. `C.33`, `C.34`, and `C.35` supply definitions or tests; they are not participants in those relations. E.18 keeps the selected transformation-flow structure, path, crossing, valuation, and any exact slice-local subject relation cited by that architecture use visible; it supplies no generic result, return, or receiving relation.
* **E.18 -> coordinates with -> A.22.CGUS through E.18.3 when transformation-flow unfolding is current.** Under E.18, independently identify the one-TFS or parent-relative internal-subflow substrate; use E.18.NET for an independently identified network substrate. `E.18.3` qualifies one separate A.22-selected CGUS only when that CGUS uses exact substrate positions, bindings, and already-obtaining occurrences under current applied-condition claims, any E.18 `GuardFail` events with their gate-assignment facts, and any independently defined guard-relation occurrences. The substrate ref does not resolve to `selectedCGUSRef`. Neighboring values and stronger claims remain independently identified and connect through exact supporting relations, predicate-definition content, and current facts. Ordinary E.18 use is not automatically substrate for a CGUS, and narrative, abductive, typing-grounding, improvement, evidence, refresh, and first-entry seed structures do not become E.18 structures by route-shaped wording alone.

> Relation rows use the named relation kinds **builds_on**, **constrains**, **coordinates**, **specializes**, **publishes_on**, **requires**, and **provides_checks_for**.

**Foundations**
* **E.18 -> builds_on -> E.17 MVPK (for publications of selected-structure content).** Faces, pins, lanes, functorial publication, Lean, Core, and Regulated profiles.
* **E.18 -> builds_on -> A.6.0 U.Signature and A.6.1 U.Mechanism.** Locus kinds and governing-definition content boundaries.
* **E.18 -> builds_on -> A.7 Strict Distinction (EntityOfConcern, Description episteme, Description episteme admitted for specification use, and publication and carrier separation).** No new claims on faces; publication faces project selected structure, crossing, or flow-valuation information without becoming the selected structure, Description episteme, specification use, evidence, gate decision, work occurrence, or carrier.

**Flow semantics and checks**
* **E.18 -> coordinates -> A.20 Flow Constraint Validity.** A.20 reports exact internal-constraint results for transformations, operation applications, or A.6.4 retargeting uses when those constraints are current. E.18 supplies no constraint truth, plane or unit declaration, gate consequence, or acceptance.
  **Terminology discipline (A.20 boundary).** Preserve A.20 applicability, evaluation state, outcome, summary, and witness or reason. `GateDecisionRationale` and `GateDecisionExplanation` remain A.21 terms.
* **E.18 -> coordinates -> A.21 Gate decisions.** When an `OperationalGate(profile)` decision is current, it consumes independently identified check-application results under one profile application. An unsatisfied or incomplete A.20 input affects the aggregate under that current rule without making another applicable check inapplicable; each deferred required check remains `notRun`. A.21 defines check-application identity, mappings, aggregation, result and rationale, and optional publication or reuse records.
* **E.18 -> uses -> USM.CompareGuard and USM.LaunchGuard.** Guards publish scope and responsible gate; guard failures are handled by the declared gate.
* **E.18 -> coordinates with -> F.9 and F.17 only for a current cross-semantic use.** Use E.18 for the structural `GateCrossing`; F.17 identifies the two exact local sense cells and F.9 alone decides whether a semantic Bridge obtains. The proposed structural use, reliance, optional Bridge Card, optional `CL`, actual gate decision, and any policy-based penalty remain separately identified.
* **Operational interpretation (default): Eulerian.** A flow valuation uses the typed connection/cut domain of 5.2. Declarative assurance operations annotate the resolved subject under 5.4; an actual transfer, receipt or displacement requires its direct predicate and facts.

**UNM and comparability**
* **E.18 -> uses -> A.19.UNM when normalization is required.** Reuse an adequate common basis directly. Otherwise establish the normalization and its applicable declarations under UNM; publish the `CG-Spec`, `ComparatorSet` and `UNM.TransportRegistryPhi` values consumed.
* **E.18 -> constrains -> G.5 SelectionAndTuning.** Source-backed outcomes, edition-pinned comparators when used, and explicit scalarization; cite the selector-declared set, handoff, abstain, or escalation outcome. Any next-step tuning remains in its separately identified `U.WorkPlan` with any declaration-local A.15.3 planned-filling rows, or in a separately identified configuration or policy that passes its own applicable rule, with no launch-value slot filling.
* **E.18 -> constrains -> G.11 EvaluatingAndRefreshing.** EditionBumpProposal, any applicable two-phase update through the normalization declaration, and dependency-closed refresh through addressed slices. When current, identify `RefreshPlan@Context`, dated Work, later measurement and calibration, and `RefreshReport@Context` separately; no request, plan, record, audit artefact, or publication substitutes for another or becomes the returned world-side result by label.

**Work boundary**
* **E.18 -> coordinates with -> A.15.1 Work occurrences and A.15.5 work-entry readiness.** When a current `LaunchGate` relation consumes one prospective `workEntryClaimRef`, its current profile application selects any required freshness, tag, ingress, or other checks and maps their results to the attempted-entry consequence. If Work occurs, A.15.1 defines and tests the exact Work individual and requires the relevant world-side relations involving it to obtain independently; a separate `FinalizeLaunchValues` witness, telemetry record, or acceptance claim may designate the occurrence but is not that occurrence.
* **E.18 -> coordinates with -> A.3.4, A.15.1, and A.15.PROD at actual-change and production boundaries.** A `Transformation` locus points to one independently identified actual change under `A.3.4`; an adjacent `Work` locus points to a dated occurrence under `A.15.1`. A work-causes-change assertion uses A.6.RCD disposition 1 when its predicate and case facts are current; disposition 2 supplies only one local C.2.1 compound claim when no direct predicate expresses it and admitted base-predicate semantics support this receiving use. Work, Transformation, and that claim remain separate. Production-work participation, entity-identity inception, and historically indexed production completion cite separate local `A.15.PROD` claims; E.18 neither derives them from proximity nor introduces replacement relation kinds.

**Structure and reuse**
* **E.18 -> provides selected-structure base for transformation-flow families.** Flow patterns such as P2W and EvaluatingAndRefreshing use E.18 for selected structure, valuation, crossings, guards, MVPK faces, and slice-local refresh. `A.3.4` defines and tests each independently identified actual bounded `U.Transformation`; E.18 defines the selected compound structure over transformations and adjacent identified loci without asserting transformation composition; and the named neighboring patterns define or test method, work, mechanism, work-to-change, production, evidence, publication, gate, decision, and refresh claims when those claims are current.
* **E.18 -> coordinates with -> E.18.NET Network of Transformation-Flow Structures.** Use E.18 for one TFS, its `FlowPositionRef`, parent-relative `SubflowRef`, valuations, paths, slices, local state, and selected internal relation occurrences. E.18.NET starts only when independently identified TFS or nested-network members are selected with identified cross-member relation occurrences; it does not replace a detailed internal portion or several valuations of one TFS.
* **E.18 -> coordinates with -> architecture transformation-flow relation patterns.** When a selected transformation-flow structure is used in an architecture-flow relation, the architecture transformation-flow relation pattern records the relation between `TransformationFlowStructure` and `ArchitectureOf@Context`; E.18 keeps selected structure, crossing, and flow-valuation discipline.
* **E.18 -> publishes_on -> E.17 MVPK views** (`PlainView`, `TechCard`, `InteropCard`, `AssuranceLane`) when selected relation occurrences, resolved connection positions or participant uses are published; Lean mode applies only as per profile.

### E.18:15 - Conformance Use Checks

Choose tests from the current use, then apply the selected profile to those tests. The full CC-E18 table is available for combined or high-assurance uses; it is not an instruction to run every row for every selected structure.

1. **Ordinary selected-structure check:** verify the selected structure, independently grounded locus values, selected obtaining relations with complete position resolution, and the position, path, path slice or valuation the question uses. Follow the selected relations back to the receiving use. Which conclusion do they support about the organization, and which part of the requested explanation or design still needs other grounds? An ordinary first use can close here when it asserts no crossing, launch, publication, comparison or selection, cycle or refresh, or assurance branch; missing faces, `LaunchGate`, selector, `DecisionLog`, and SquareLaw are then not defects.
2. **Crossing or launch check, when current:** for a `GateCrossing`, apply its crossing and gate rows, including the exact positions and changed-binding account; add launch rows only for a current `LaunchGate` or work-entry claim. Do not infer a Work occurrence from either gate.
3. **Publication or assurance check, when current:** for a published face, apply the MVPK, pin, and no-new-claim rows. Inspect `DecisionLog`, evidence-lane, replay, or SquareLaw material only when the current decision, crossing, publication, or named downstream reliance needs it.
4. **Comparison, selection, cycle, or refresh check, when current:** check the comparison criterion, the actual outcome, and set semantics for an actual set return; apply budget, sentinel, edition, and slice-local replay tests to a current cycle or refresh. Hold editions fixed only for a replay claim, and test an edition bump only for a current refresh use.
5. **Structural reinterpretation check, when current:** confirm one A.6.4 arrow r, an affirmative q, a separate current-case judgement of `satisfies`, and `PathSliceId` locality for a supported placement. Preserve other judgements separately. For any `CtxState` change also check the changed binding and any governed crossing. Apply A.20 only when q also raises a current internal constraint. Test an independent F.9 Bridge and its bounded-use claim only when cross-semantic correspondence is also claimed; keep optional `CL`, evidence, reliance, any application, and Work separate.

[20]: https://webstore.ansi.org/preview-pages/ISO/preview_ISO%2B23247-1-2021.pdf?srsltid=AfmBOooAUXpg38IpkTlUFtcCpaMVOjivkewJWDIUd1VemIJO91abNEkG "INTERNATIONAL STANDARD ISO 23247-1"

For an independently identified value at a locus, use its defining pattern for the subject claim. A locus binding does not fill slots in another pattern.

### E.18:15a - E.18.1 P2W Child-Pattern Relation

`E.18.1` is a child pattern for problem-to-work carry-through. It describes the practitioner carry-through practice and, when durable replay is needed, defines its optional C.2.1 note or stop-description claim content. It introduces no local P2W relation kind or occurrence.

Each next method, plan, dated Work, transformation, evaluation, decision, entity, or relation occurrence keeps its independent identity and uses the pattern that defines or constrains the current claim about it. A P2W application consumes this pattern's selected-structure discipline only when a named receiving decision or use relies on an explicit `TransformationFlowStructure`, path, flow valuation, selected relation occurrence, resolved connection position, crossing or gate position; when branches, joins, guards, or positions for the patterns that define or test their claims must be recoverable, `E.18.3` defines that fuller structure.

Under this division of work, `E.18.1` carries the accepted problem-side claim and local continuation, while `E.18` carries selected transformation-flow structure without making it mandatory for ordinary P2W use.

### E.18:15b - E.23 Improvement-Loop Boundary Relation

When a transformation-flow structure contains a cycle, budgeted retry path, monitor/escalate path, or slice-local refresh relation, `E.18` defines the selected structure: identified constituents and relations, resolved positions, path or slice, gate positions, pins, and the dependent refresh scope. The cycle becomes an `E.23` quality-improvement loop only when a named object version is changed and then re-evaluated by a declared object-under-improvement evaluation.

Otherwise it remains a transformation-flow structure, work-control cue, gate relation, or refresh relation; apply the pattern whose Solution answers that exact claim.

Agent-loop diagrams often contain both kinds. A monitor/retry/escalate loop over physical execution state may be a valid `TransformationFlowStructure` and may include an `A.21` gate, but it does not prove that the controlled object improved. If the harness itself is improved, use the E.23 object-version improvement definition and test; if the harness only runs work, use the A.15 family to identify and test the work occurrence.

### E.18:15c - E.18.3 Constraint-Governed Unfolding Relation

Open `E.18.3` when one A.22-selected CGUS is being qualified by its use of an independently identified E.18 substrate. Name `selectedCGUSRef` separately from the mutually exclusive one-TFS, parent-relative internal-`SubflowRef`, or E.18.NET substrate branch; then recover the transformed concern, exact substrate positions and bindings, selected obtaining relation occurrences with their direct predicates and resolved connection positions, paths or slices, crossings, applied-condition claims, any E.18 `GuardFail` events with their gate-assignment facts, any independently defined guard-relation occurrences, optional valuation, preserved and lost transformation structure, non-admissible overreads, and the ordinary stop or reconsideration question.

`E.18.3` can organize a transformation-flow slice inside P2W, P2S, work-control, architecture-feedback, evidence, narrative-publication, or refresh situations, but every stronger neighboring claim needs its independently identified value, exact supporting relation, applicable predicate-definition content, and current facts.

A path card, graph expression, route prose, workflow diagram, or demonstrative slice remains a description or teaching slice until both the A.22-selected CGUS and its independent E.18 substrate use are recoverable; the pattern reference adds no connection relation.

### E.18:End
