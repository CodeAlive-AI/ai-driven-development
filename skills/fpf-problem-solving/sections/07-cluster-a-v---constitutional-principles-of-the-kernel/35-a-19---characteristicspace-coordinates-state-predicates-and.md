## A.19 - CharacteristicSpace: Coordinates, State Predicates and Dynamics Hook (A.CHR‑SPACE)

> **Type:** Kernel characteristic-space and dynamics-typing pattern
> **Status:** Stable

**Use this when.** Use this pattern when you have to decide which characteristics to record together or which combinations of their values satisfy a reusable condition. A `CharacteristicSpace` declares what each coordinate means, its scale and its admissible values. A `CharacteristicSpacePredicate` states a condition on those coordinates. The decision you must support determines which distinctions, shared constraints and qualifications on partial observations the account needs.

**What goes wrong if missed.** Teams compare raw numbers from different scales, treat dashboards or scores as the space, hide thresholds inside state labels, silently change a predicate use's scope or evaluation window, smuggle method sequences into checklists, or give consumer patterns private space and predicate kinds.

**What this buys.** One declared space and one recoverable predicate form that make state, threshold, comparability, normalization, and dynamics-typing claims inspectable while leaving each evaluation, result, evidence use, gate, and selection occurrence with its subject pattern.

### A.19:0 - First use: choose the coordinates and decide whether to add a state predicate

Begin with the conclusion or action for which someone needs the space. Identify the subject. Which facts does the rule or argument for that conclusion or action depend on? If the grounds are unclear, trace the conclusion back through its premises or the action to what must make it possible and appropriate. Use the applicable rules, design or records of the work. If the action itself is still open, which effects must it secure, which contributions could produce them and where could they fail? Use [A.15.7 §4.2](22-a-15-7---situation-responsive-work-steering-and-next-action.md#a15742---run-the-seven-step-steering-method) during ongoing work and [C.39.INV §4.4.1](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv441---what-would-a-new-operation-have-to-do) to develop a missing response. When the needed grounds lie with a practitioner, ask how they would justify the step and check those grounds. For a joint result, trace the required contributions, transfers and shared constraints in the design or the work (C.39.SA §4). Try changing what the conditions of use leave open. Which differences could change the answer or its grounds? Propose characteristics that would reveal them (A.17). When the question concerns a whole, a part, or their interaction, decide which of those subjects each proposed Characteristic describes. A total can answer a question about the whole while leaving the distribution among its parts undetermined. If the question relates several kinds of holon, choose the relevant span of parts and wholes for each kind. Decide what the model at each scale must distinguish. To explain a relation between scales or a joint result, identify what connects the models and which conditions must hold across them. A model of each part can suffice for a local decision while omitting a condition on their joint operation.

**Choose the coordinates.** For each proposed slot, try leaving it out. If the user already compares or calculates something, try doing it with the remaining coordinates. For a new use, walk through the work with that slot hidden. Vary its value as far as the remaining facts allow and trace what the user could still establish or do (A.3.1 §4.1). If you can do without that slot, try the remaining set before dropping another. Two readings may each supply the same missing fact. For an exact answer from the coordinates alone, look for two possible configurations that agree on every coordinate yet require different answers or different grounds the recipient must recover. Such a pair rules out that use. Find a property or relation that distinguishes them and test the revised account, or narrow the use. An applicable rule may establish sufficiency directly.

**Must someone choose an action?** Group cases by the readings that could reach the chooser together and everything else they can tell in time. For a guarantee, work out which actions could secure the result in each case. Can the chooser find and carry out one action for the whole group? Different pairs may each allow a different one. To discover what else to measure, take a group with no common action. For each action open to the chooser find a case in the group that defeats it. Suppose the proposed measurement only supplies information. Could all those cases still look alike to the chooser after the measurement? Include how the reading is reported, silence and any other information the chooser could use by then. If so, the measurement cannot guarantee a choice. [A.3.3.CC §4.3.1](../05-part-a---kernel-architecture-cluster/33-a-3-3-cc---construct-a-configuration-description-under-const.md#a33cc431---which-readings-would-let-us-act-without-knowing-the-whole-configuration) shows how to choose readings and regroup. If one case rules out every action, more detail alone cannot suffice. Consider changing the means of acting (C.43 §4.2).

**Declare the space.** Specify each chosen Characteristic, its subject or input roles, its Scale and admissible values. Shared constraints can make combinations of individually admissible values unreachable.

**Does the user have to tell whether a state qualifies?** Recording the values may be enough. To compare two states, choose a rule for comparing them (A.19.CPM). To tell which states qualify individually, write a predicate. A *predicate* here assigns a truth value to each state in its declared domain (§5.1.8). Suppose `true` means that the configuration qualifies. If a rule already states which configurations qualify for this use, work from that rule. Otherwise follow the work to a step that depends on the configuration. Try that step with different settings or arrangements. Compare what would let the user proceed with what could prevent it. Propose a way to tell the two apart and check it against the work. State the range over which you can justify the distinction.

For each way of qualifying, work out what the recipient would have to get or be able to do. Where a rule settles qualification, use the tests it specifies. Where you propose a test, show what passing it would establish for the recipient. For each limit show where it comes from and whether equality counts. Apply the tests together to the same configuration. Use `and` within each way and `or` across ways. If you need to identify the way, show how to recover the distinctions it needs. If you need only the final verdict, configurations giving the same state may qualify in different ways. Do they agree on the verdict? A mixed group rules out an exact verdict from that state alone. [§5.1.8](35-a-19---characteristicspace-coordinates-state-predicates-and.md#a19518---characteristicspacepredicate-by-value) shows which states can still certify qualification and what a refusal leaves open.

**What should we measure next?** For a verdict on the actual configuration, keep the configurations still consistent with the evidence. If none fit, revisit the evidence and assumptions. If some qualify and others do not, trace the disagreement to the inputs of the tests that differ. Consider readings you can obtain in time, singly or together. For a short list take one qualifying and one unqualified configuration. If both could give you the same readings and still look alike on all your other evidence, you still need another distinction. Try changing which property you measure, how accurately, or when. [Include any silence the instruments allow](../05-part-a---kernel-architecture-cluster/33-a-3-3-cc---construct-a-configuration-description-under-const.md#a33cc431---which-readings-would-let-us-act-without-knowing-the-whole-configuration). Could you measure a difference the original coordinates omit? For each possible result of those observations, check whether the configurations still compatible with it agree on qualification. Where they disagree, repeat the search with the remaining possibilities and the time left. To guarantee a verdict, plan for every result the first measurement could give. Try the continuations together. At each choice, which earlier results will the decision maker still be able to use? Keep one instruction for all cases still indistinguishable then (A.15.10 §4.1). If a result could leave you stuck, try a different first measurement. If measuring changes the configuration, which one does the reading tell you about? If no further observation or argument settles the question, report what is still open. A separate instruction to take a measurement can apply even when you already know the verdict.

Check that every configuration covered by your rule in this use maps to a state in the predicate’s domain. For an exact verdict, look for a configuration that qualifies on the original grounds but fails the predicate, then one the predicate admits but the rule excludes. To claim agreement, rule out both discrepancies. If a pass only certifies qualification, rule out false passes. Refusal can leave qualification open. To claim the most permissive certificate on these coordinates, also show why each attainable state you refuse could come from an unqualified configuration. Establish separately what action, if any, the observations warrant. Add order, topology, distance or a map when the use calls for it.

**Applying a declared space.** Trace a reported verdict to the tests and inputs used. Check the subject, observation points and period. Could the observations hold separately but never together? For partial readings, check whether any state fits them jointly. If so, check that the predicate applies throughout and gives the same answer before reporting a single verdict (§5.1.8). For an action, what further prerequisites can vary at that verdict (§5.5)? Use the full information available to the chooser to find a feasible response, including a workable continuation if more decisions follow (A.15.7 §4.2).

**Add only what the next use needs.**

- If the Characteristic, Scale, or measurement chain is not sound yet, start with A.17, A.18, or C.16.
- Use A.19.UNM for normalization, A.19.UINDM for indicator choice, A.19.USCM for scoring, A.19.ULSAM for scale aggregation, A.19.CPM for comparison, and A.19.SelectorMechanism for selection. Use B.1 for a separate holonic-composition claim. G.0 checks whether the numeric operation is admissible.
- Use A.3.3 when the space types a dynamics model.
- Use A.19.CHR when a characterization task needs shared suite contracts; add A.15.3 for typed planned fillings of independently declared positions, and E.18 when the selected flow structure is needed. Use E.20 when an FPF change introduces or revises mechanism or suite semantics or their governing definitions.
- Use the evaluation, gate, evidence, or assurance pattern for that separate use.

If none of those questions is current, stop with the space and any predicate you chose to add.

**Boundary.** A.19 defines the space and reusable predicate. A subject binding, partial observation, evaluation, result, comparison, gate, evidence use, view, or publication remains a separate value or occurrence under its pattern.

### A.19:1 - Intent & Scope (Normative)

**Intent.** Establish two composable A.19 values. `U.CharacteristicSpace` is the declared space of characteristics, scales, Scale value sets, Coordinate positions and groups, optional overlays, comparability boundaries, normalization boundaries, and typing hooks. `CharacteristicSpacePredicate` is a typed unary Boolean predicate over declared Coordinates in one such space. Partial observations and their absence statuses remain consumer inputs. For dynamics, `U.Dynamics.stateSpace` points to the declared space so a holon's change can be described as a trajectory in typed Coordinates. For epistemes, state remains governed by ESG; F-G-R are assurance coordinates, not an episteme state space.

`U.CharacteristicSpace` names the declared space in this notation. For a typed argument use `DeclaredCharacteristicSpace` (§5.1.1.1). The spelling alone establishes no additional universal kind (E.24.UK). `CharacteristicSpacePredicate` is a reusable predicate by value. Distinguish it from its wording, evaluation and result.

**Scope.** Pattern A.19 defines:
- the declared `U.CharacteristicSpace` value as a finite product of slot value sets under A.18;
- the slot construct that binds one Characteristic to one selected scale and value set;
- the typed unary `CharacteristicSpacePredicate` over declared Coordinates, including its input variable, domain and coordinate projection, Scale meanings, any A.19.UNM normalization used to obtain its inputs, Boolean expression, cut or band, composition, and polarity;
- optional order, topology, and distance overlays that downstream patterns may use when declared; and
- the typing hook `U.Dynamics.stateSpace : CharacteristicSpace`.

A.19 stops after the space, predicate, optional overlays, and dynamics typing hook. Use A.19.UNM for normalization, A.19.CPM for comparison, A.19.SelectorMechanism for selection, C.16 and A.10 for measurement and evidence, and A.3.3 for dynamics.

**Space-and-predicate versus consumer boundary.** A consumer reference such as `...SpaceRef` designates one declared space. A consumer use of a predicate separately identifies its subject/input and, when an evaluation is claimed, its operation and result. It binds the `U.ClaimScope`, relevant A.2.6 `U.ContextSlice` membership, effective reference scheme and reference plane, application or evaluation window, and partial-input conditions required for interpretation, applicability or reliance, or by the receiving pattern. Those bindings are not fields of the space or predicate. They may change while the predicate remains the same; changing the predicate's input domain or coordinate projection, Scale meaning, normalization, Boolean expression, cut or band, composition, or polarity creates a different predicate. Any obtaining semantic Bridge, its bounded-use claim and reliance, and any applicable plane relation are separately identified for the consumer use; none identifies the predicate. A.19.CPM separately governs comparison relations, comparator applications, and their results.

`A.19.ECS` constructs an evaluation `CharacteristicSpace` for an object kind under improvement. `E.21`, `E.9.DA`, `E.2.DA`, and other evaluation patterns consume declared spaces and predicates for their own evaluated objects. A.19 supplies the reusable values; those patterns supply object-specific applicability, evaluation, result, evidence-use, stop, and receiving-work semantics.
### A.19:2 - Context (Informative)

FPF already standardizes what is characterized through A.17 and how one characteristic is scaled through A.18. Dynamics, evaluation, and comparison additionally need a declared common value space in which several characteristics coexist without losing scale, arity, or meaning. They also need reusable predicates whose semantic components remain recoverable independently of a criterion description, one evaluation occurrence, or one result. A.19 supplies those two values without inventing a generic semantic-locality container or duplicating consumer scope, time, evidence, and result relations.

### A.19:3 - Problem (Informative)

- **P1 - Feature-vector drift.** A list of values with implicit units, scales, subject/input arity, or partial-input handling cannot support a sound state or comparison claim.
- **P2 - Hidden change conditions.** Stage labels can conceal the state differences and allowed returns needed by the current model. Declare those meanings and transitions when the use relies on them.
- **P3 - Semantic-locality collapse.** Different claim scopes, context slices, reference schemes, or reference planes may use different coordinate sets or meanings. Treating one umbrella context label as their common identity makes projection and comparison unverifiable.
- **P4 - Relational characteristics.** A multi-entity characteristic loses arity and direction when flattened into an intrinsic scalar.
- **P5 - Hidden predicate semantics.** A test of a state may hide a relation between several participants or the choice of how to operate the system. A threshold label or criterion-description edition can conceal the input variable, Coordinate projection, Scale, Boolean operator, cut, polarity, and normalization or coordinate-mapping basis.
- **P6 - Geometry by implication.** An undeclared order, topology, distance, scalarization, or aggregation can silently decide a comparison or selection.

### A.19:4 - Forces (Informative)

- **F1 - Scale integrity at product size.** Every Coordinate retains its own Characteristic, Scale, any applicable unit, and admissible domain, while an observation's missing or censored status remains separate.
- **F2 - Transdisciplinarity with lexical clarity.** Quantitative, qualitative, intrinsic, and relational characteristics must compose without replacing the canonical A.17-A.18 vocabulary.
- **F3 - Minimal core with explicit overlays.** Order, topology, distance, normalization, scalarization, and aggregation are available only when declared under their subject patterns.
- **F4 - Predicate reuse without consumer collapse.** One semantic predicate should be reusable across state, comparison, acceptance, selection, and improvement uses, while each use retains the scope, slice, plane, window, evaluation, result and evidence relations that it requires.
- **F5 - Composition.** Projection, embedding, product, and declared coordinate transport must preserve coordinate and scale meaning and make losses explicit. Any semantic Bridge or plane relation remains separate from coordinate transport and is cited only by a consumer that needs it.
- **F6 - Ordinary usability.** An engineer should be able to state a space and criterion without first creating a publication record, evaluation occurrence, or generic result relation.

### A.19:5 - Solution

#### A.19:5.1 - `U.CharacteristicSpace`

##### A.19:5.1.1 - Type signature

Each slot `i` names one Characteristic and one chosen `Scale`:

> `slot_i = (Characteristic_i, Scale_i)`.

The Characteristic supplies its subject/input signature: the entity kinds and roles required when it is assigned a value. For a relation Characteristic the signature also gives the role order, or states that the relation is symmetric. A use of the slot binds that participant tuple separately. The tuple is not the Coordinate; the Coordinate is a value on the chosen Scale. C.16 uses the same separation between measurand or subject tuple and measured Coordinate.

The **CharacteristicSpace** is the Cartesian product of the slots' Scale value sets:

> `CS = product_i ValueSet(Scale_i)`.

A point `x` in `CS` supplies one Coordinate `x(i)` from `ValueSet(Scale_i)` for every slot. Using that point for a subject separately binds a conforming subject/input tuple `b_i` and states or evaluates the characteristic assignment between `b_i` and `x(i)`. For example, the distance Characteristic may bind `(Machine-A, Machine-B)` while its Coordinate is `3.5 m`.

A complete state is total over the selected basis. An observation or evaluation input may instead be partial: it supplies Coordinates only for a subset of slots and records `missing`, `censored`, `unknown`, or another observation status separately. A consumer applies its own applicability and tri-state or error rule before treating such input as a state. `not-applicable` is normally an applicability fact, not a Scale value; a domain may use it as a value only when the Scale explicitly defines that meaning.

Any `U.Dynamics.stateSpace` refers to a declared `CharacteristicSpace`. The dynamics model states the constraints selecting its admitted states within that product, and its trajectories use points satisfying the applicable state constraints. A.3.3.CC constructs the configuration description; A.3.3 supplies additional state information, the dynamic law, time base, observation relation and prediction-use conditions.

###### A.19:5.1.1.1 - Identity, classification and resolution of a declared space

A declared CharacteristicSpace is an abstract mathematical entity individuated by a finite ordered basis of interpreted Characteristic/Scale pairs, the product of those Scales, and any declared structural overlays with their domains. Its description expresses these components; the description is not the space. The empty ordered basis is permitted and has the singleton product containing the empty tuple. It is not a missing declaration. A point in the product, a partial observation and a dashboard displaying observations are also distinct from the space.

`DeclaredCharacteristicSpace` is a C.3 kind individual over independently identified abstract spaces. Its membership criterion requires the finite ordered Characteristic/Scale basis, the product structure, and an interpretation of any structural overlays on declared domains. A mathematical space without such a basis is a non-member. An unlabelled tuple, document or partial observation is outside this candidate space-entity domain. When the components needed to decide the criterion have not been recovered, membership remains unknown. This content-fixed criterion concerns the declared structure, not whether an observation is complete, a threshold is met or an action is eligible. Pin its declaration edition and the C.3.2 evaluation slice with explicit versions and temporal selector; applicability requires the A.17/A.18 interpretation of its components. An out-of-domain candidate or interpretation gives not-applicable; missing knowledge for an admitted classification gives unknown.

The space satisfies A.1's entity criterion through this individuation and the identity-preserving transformations of its construction; `DeclaredCharacteristicSpace` is consequently a C.3 subkind of `U.Entity`. Changing a basis position, Scale interpretation or constitutive overlay changes the space; changing the notation or description edition can preserve it when those components are preserved. Adding a Characteristic/Scale position yields a different space, not a new membership criterion. The kind continues while its candidate domain and membership distinction remain unchanged. Neither this local classification nor the word “space” establishes admission of another universal kind.

A `CharacteristicSpaceRef` resolves to exactly one such space under its declared effective reference scheme. Any version or temporal qualifier that selects the target is part of the reference's designation, not an ambient setting that may change its referent. Selecting another space requires an explicit new reference value; a path's current contents never silently retarget the old one. A returned document may help recover the space it describes, but cannot replace that space. After resolution, check the receiver's required basis positions, Scale semantics, projection and other operation conditions. Membership alone does not make two spaces interchangeable.

When the use depends on one defining or describing episteme, carry `characteristicSpaceDescriptionRef: U.EpistemeRef` separately. Its referent is that C.2.1 episteme; neither the space nor `CharacteristicSpaceRef` has an edition property. Resolve both references and establish that the relied-on defining components describe the same selected space. Missing or multiple targets, unavailable resolution grounds, or a mismatch between that description and the selected space leave the dependent use unresolved; do not choose an implicit latest description or substitute a document for the space. A description reference is required only by a use that relies on it, including the explicit pin requirements of UNM and UINDM. Ordinary use of a space construction requires no additional description record.

A construction can be used without a separate classification declaration. When replacing a space, preserve the previous space, its selected description and the results obtained on that basis. Identify what changed, resolve the new positions, and establish the correspondence or re-obtain the affected observations and predicates required by the receiving use; a retained number alone cannot establish the new position meaning. For example, adding a substantive explanatory claim can give another description episteme of the same Celsius/kelvin space. Reversing its ordered positions instead gives another space, as in A.19.UINDM:5.4. Changing only the displayed layout establishes neither change. Keep C.16's measurement grounds and A.6.1's bindings available for the uses that need them.

##### A.19:5.1.2 - Slot discipline (invariants)

To ensure consistency and comparability, a CharacteristicSpace must obey the following invariants:

-   **A19-CS-1 (Exactly one per slot).** Each slot **binds exactly one** Characteristic to **exactly one** Scale (including its scale type and, when applicable, its Unit with the quantity-kind and conversion semantics governed by C.16). This mirrors the CSLC clause of “one aspect – one scale”: there are no ambiguous or compound mappings in a single slot. (If a Characteristic can be measured on multiple Scales, choose one Scale for each slot; another Scale for that Characteristic requires a separate slot in this space or a slot in another space.)

- **A19-CS-2 (Named basis).** A CharacteristicSpace declaration contains an ordered basis of slots. Each slot has a stable technical name and makes its Characteristic, Scale, position, and the Characteristic's subject/input signature recoverable. Plain-language aliases may aid recognition but do not change the basis.

- **A19-CS-3 (Stable meaning).** Do not silently change a slot's Characteristic, Scale, or position while claiming the same space. Declare the changed space. Add an explicit mapping from the earlier space when the receiving use needs to relate their values. Call that mapping an embedding only when it is point-injective and preserves every named structure; use a lossy normalization or projection for deliberate coarse-graining.

- **A19-CS-4 (Arity preservation).** A slot for an entity Characteristic binds one subject. A slot for a relation Characteristic binds the subject/input tuple required by that Characteristic. Its declared role order, direction and symmetry govern interpretation. In either case the Coordinate remains one value on the declared Scale; the participant tuple never substitutes for it.

- **A19-CS-5 (No hidden normalization, preference, or aggregation).** A `CharacteristicSpace` carries no implicit normalization, polarity preference, threshold, formula, or aggregation. A `CharacteristicSpacePredicate` may declare polarity, operator semantics, and a cut or band over that space. Normalizing, indicatorizing, scoring, folding, comparing, and selecting remain explicit operations under their subject patterns. A.19.UNM governs normalization semantics and admissibility; C.16 governs relied-on measurement and calibration claims.
- **A19-CS-6 (Value and absence discipline).** Each slot declares its admissible Scale domain. Missing, censored, unknown, and inapplicable input states stay with the observation, record, or evaluation use rather than entering the ontic Scale value set. `not-applicable` is a Scale value only when that domain explicitly gives it a subject-side meaning.

- **A19-CS-7 (Space-versus-consumer boundary).** A `CharacteristicSpace` declaration contains only its basis, optional overlays, and typing hooks. A consumer separately declares references to the space, relation positions, source use, views, publication details, applicability, partial-input handling, and evaluation results.

##### A.19:5.1.3 - Minimal structure hooks (optional overlays)

A CharacteristicSpace has no default order, topology, or distance. Pick the operation the user needs. Suppose a finite nonempty list of readings describes each setting. Compare corresponding readings on scales where numerical differences and their ratios to tolerances have meaning. Here equality at the tolerance counts as a pass. For each reading divide the absolute difference by its fixed positive tolerance. Take the largest of these ratios as the distance between the two full tuples of numerical readings. A value at most one means that every limit is met, since even the largest fraction of a tolerance used is at most one. If you only need to rank two readings of one quantity, the Scale's order may suffice. Declare only the structure that a use needs:

- **Order overlay.** `OrderOverlay = (D, preceq, laws, applicability)`, where `D` is a stated subset of `CS`, `preceq` is a typed binary relation on `D`, and `laws` say whether it is a preorder, partial order, or another named order. The declaration explains how the relation respects each participating Scale.
- **Topology overlay.** `TopologyOverlay = (D, tau, construction, applicability)`, where `tau` is a topology on `D`. The construction may cite a product topology or give another basis; the name alone supplies no continuity claim.
- **Distance overlay.** `DistanceOverlay = (D, d, distanceLaws, parameters, applicability)`, where `d : D x D -> nonnegative values`. `distanceLaws` states exactly which separation, symmetry, direction, and triangle conditions hold; parameters include any weights, units, normalization basis, and validity conditions.

The declaration of every overlay is optional. Once a consumer relies on one, however, it names the overlay and stays within its domain and applicability conditions; any claimed order preservation, continuity, convergence, sensitivity, robustness, or stability must satisfy the laws of that overlay. An overlay adds analysis structure and cannot redefine a slot's Characteristic, Scale, admissible operations, or Coordinate meaning.

Here **distance** means a mathematical distance function, not a performance measure or a C.16 measurement method. Use a measurement specification under C.16:5.2 for the measurement definition and its `DHCMethodRef` for reference resolution.

##### A.19:5.1.4 - Dynamics hook (typing only)

A `U.Dynamics.stateSpace` **SHALL** refer to a `CharacteristicSpace` that types its state values. The dynamics model declares the subset admitted by its constraints; when these depend on time or external conditions, that dependence remains part of the model. States and trajectories use points of the CharacteristicSpace satisfying those applicable constraints. Thus the product supplies coordinate meanings and the model supplies compatibility and change. A.3.3.CC constructs the configuration description, including implicit constraints or a parametrization. A.3.3 determines the additional information and transition law required for the prediction. A.19 supplies the space and applicable overlays without choosing that law or time base.

##### A.19:5.1.5 - Lexical discipline (Normative)

Use **Characteristic**, **Scale**, **Level**, **Coordinate**, **CharacteristicSpace**, **slot**, and **basis** for the objects defined here. Use “slot” or “basis element” for one component of the declared basis, and “Characteristic” for the measured or evaluated aspect. An explanatory alias must preserve that meaning. Mathematical uses of “axis” or “dimension” remain available when they denote their own declared mathematical objects rather than substitute ambiguously for a Characteristic or slot. A point in this CharacteristicSpace is a tuple of Coordinates. In a single Scale, point may instead name one Coordinate; keep the selected space recoverable.

##### A.19:5.1.6 - Normalized values, classes and representative choice

**Subject-pattern note.** A.19.UNM governs the directed transformation, optional equality-of-output relation `≡_UNM` and `NormalizationFix`. Cite the selected method instance, domain, target, preservation/loss basis and validity conditions when state-space reasoning uses that result.

For an equality, join, acceptance predicate or comparison, state which distinctions its answer requires. A directed normalization suffices when its declared preservation basis supports that answer. A many-to-one normalization requires the receiving query to be constant on its classes; otherwise retain the original distinction, refine the normalization or return the missing basis. Forming the set of classes does not prove an operation on them well defined.

If a state-space operation is inherited by classes, require compatible outputs and, for a partial operation, representative-independent availability under A.19.UNM. Cite a `NormalizationFix` only when an established class use needs a representative; choosing one does not restore the original state. Keep equality of labels separate from the claimed state or value equality.

##### A.19:5.1.7 - Overlay use, sensitivity, and calibration (Normative)

Use the weakest declared overlay that the argument needs. Declaring an order or distance does not make every predicate monotone, every map non-expansive, or either property necessary or sufficient for acceptance. Bands, target regions, and Boolean cuts are valid even when they are not isotone or continuous.

When a consumer makes a sensitivity, robustness, continuity, stability, or prediction-use claim, that consumer states:

1. the function, predicate evaluation, or transition map and the overlay it uses;
2. the domain, codomain, applicability conditions, and claimed property;
3. any bound, margin, approximation, uncertainty, or error allowance required by the consumer's policy; and
4. the evidence or argument needed for that use.

A useful bound need not be `Lipschitz <= 1`; its admissible value comes from the named use and policy. Claim isotonicity only when the use depends on order preservation. Claim commutation with normalization only when that composition matters. C.16 governs relied-on measurement and calibration claims. A.3.3 governs prediction error, horizon, and model applicability; A.20, A.21, G.4, and the authority pattern govern their own constraint, gate, criterion, and decision consequences. Non-expansiveness or commutation alone grants no gate, release, assurance, or work authority.

##### A.19:5.1.8 - `CharacteristicSpacePredicate` (by-value)

**What do we want to know about the subject?** Before writing `P(x)`, state the judgement in the practitioner’s words. Whose work calls for this judgement? For a system, which behaviour matters in use? For an explanation, which conclusion should the reader be able to justify, and from what? Keep the same proposed test and change its grounds. Does failure rule out the use, prevent acceptance under an agreement or leave us without grounds for a conclusion? What else could settle that question? For a claim about an interaction, what must one participant supply for another to act? What rule, calculation or observation could establish that relation? If the condition concerns several participants, identify which can vary together and which must stay the same across the argument. One state as input can describe a relation among several participants. The use must still tell us whose properties went into the calculation and what the result says about them (§5.2.3).

**Derive the test on the coordinates.** Consider the configurations possible in the intended use. Establish where the original criterion applies. For now suppose that it gives a definite answer on each configuration in question. Try to express each required condition in the chosen coordinates. If only the final decision matters, try combining the conditions on the configurations first. Different provisions can meet the same need. For each attainable state collect all configurations that give it. Where all qualify, mark the state as a pass. Where none qualifies, mark it as a failure. If no group is mixed, these marks reproduce the decision. This constructs a table for a finite list. For other domains derive a rule giving the common answer. A mixed group rules out **any** exact test on these coordinates alone. Recover a distinction the calculation lost, or change the question explicitly.

**What can we still certify?** With the same grounds, accept only the states for which all the corresponding configurations qualify. This is the most permissive test on the attainable states that never accepts an unqualified configuration. Adding any other attainable state admits at least one such configuration. A refusal tells us that we lack a guarantee. The actual configuration may still qualify. To establish that qualification is impossible, show that **none** of the corresponding configurations qualifies. Where the original judgement itself can be inapplicable, settle applicability first (§5.3).

**Who must supply the means?** Suppose a configuration qualifies when there is a way to operate it to the required standard. Even a pass for every configuration of a state can leave the operator without a way to proceed. Different ways may be needed in circumstances the operator cannot distinguish. If the job is to tell the operator what to do, first find the ways that meet the standard in each circumstance. For a choice due now, retain only those that work throughout each group the operator cannot tell apart in time. Can the operator carry out those choices with the controls and information available (§0)? The result can change when an observation becomes available before the choice. The test of the original configuration can stay exactly the same.

**Declare the resulting test.** A `CharacteristicSpacePredicate` is a typed unary predicate over one declared space:

> `P : D_P -> Boolean`, where `D_P` is a declared subset of `CS`.

Its input variable denotes one state. The predicate declares which coordinates it reads and any projection used to obtain them. Its complete by-value meaning contains:

- the `CharacteristicSpace`, input variable and domain;
- each read Coordinate's Scale and value interpretation;
- any coordinate projection or A.19.UNM normalization instance used to obtain those inputs;
- the operators, cuts, bands, regions, or unary subpredicates used in its Boolean expression; and
- the polarity that says which outcome satisfies the predicate.

Conditions defined by thresholds, bands, and regions are unary predicates of this kind. Compose predicates with logical operators only after their input bindings and domains are aligned; otherwise give the composition an explicit binding that makes the conversion visible. A dominance or other comparison between two states is instead a typed binary comparison relation such as `R : D_left x D_right -> Boolean`, governed by A.19.CPM or another comparison pattern. Its comparator application and result are not components of a unary `CharacteristicSpacePredicate`. Use an n-ary predicate only when its full variable roles, domains, projections, and result type are declared.

An arbitrary condition relation is not automatically a state or Coordinate. A use binds either a direct characteristic assignment or an explicit governed projection from its subject/input tuple to the predicate input. When the affected entity differs from the condition participants, the consumer also states that relation. An F.9 Bridge relates two local senses; it is not this subject-to-input binding.

The predicate carries no applicability, assessment, observation, evidence, or evaluation window. A consumer separately identifies the available input and any evaluation operation and result it claims, with the `U.ClaimScope`, relevant `U.ContextSlice` membership, effective reference scheme and plane, application or evaluation window, and partial-input conditions required by that use. **Can partial readings settle the question?** Establish that an admissible completion exists. A Boolean conclusion follows if the predicate applies to every such completion and the answer cannot vary. Bounds can prove this without filling the missing slots. Keep `unknown`, `not-applicable` and `error` distinct under the consumer’s rules. None adds a Boolean or Scale value. When asserting a performed evaluation as `U.Work`, establish its A.13 basis and then its independent A.15.1 admission; keep its operation application and result separate from the predicate.

Predicate identity changes when one of these semantic components changes. Wording, notation, carrier, publication, identifier, or description-edition changes alone do not create another predicate. A consumer may evaluate the same predicate in another scope or window, but may not silently change its space, projection, Scale, normalization, expression, cut, band, composition, or polarity. An obtaining semantic Bridge or plane relation may be cited by one consumer use without becoming part of predicate identity.

**Minimally viable case.** In a pump space with `batteryVoltage` on the volt Scale, `batteryReady(x) := x.batteryVoltage >= 24 V` is a unary predicate with Boolean result. A maintenance check separately binds Pump #37, its current measured input and window, and the evaluation result. Comparing two pumps by voltage would be a separate binary comparison relation, not a second reading of `batteryReady`.

#### A.19:5.2 - State Spaces & Comparability

> **Memory hook:** Compare only values already in the same declared space or carried into one common space through a declared mapping exact for the comparison at hand. Reusing a predicate also requires the same semantic predicate. If the use also claims a relation between two F.17 local senses, cite an F.9 Bridge only after its predicate obtains and state the bounded-use claim and reliance separately. If the ReferencePlane changes, cite the applicable plane relation. Scope and window remain separate in either case.

This section supplies space projection, embedding, product, and two coordinate-comparability regimes. It does not perform a CPM comparison or a SelectorMechanism selection. A consumer that names a state or category cites the declared space and any predicate required by that use, then keeps its own scope, evaluation, result, evidence, and work relations.

A CharacteristicSpace may be written abstractly as `CS = ⟨I, basis⟩`, where `I` indexes slots and `basis` is the ordered set of `(Characteristic, Scale)` bindings. A consumer-specific label for a space does not create another A.19 kind; the consumer instead states the use or relation position, entity and any predicate required by that use, with the claim scope, context-slice membership, effective reference scheme and plane required by that use.

##### A.19:5.2.1 - CS Operators (notation-neutral, reference-scheme-local)

To enable model composition, define operations on CharacteristicSpaces independently of notation. State any effective reference scheme or reference plane on which interpretation or use of the operation depends. Those values locate the operation but create no correspondence. When a use relates two F.17 local senses, test the F.9 predicate and cite the Bridge only when it obtains; state the bounded-use claim and any reliance separately. A ReferencePlane crossing cites its applicable plane relation. A scheme or plane difference alone establishes neither relation.

###### A.19:5.2.1.1 - Subspace — projection

For a space `CS_I` with basis `I` and a subset `S`, the projection `pi_S^I : CS_I -> CS_S` keeps the Coordinates in `S` and discards the others. The type-correct laws are `pi_I^I = identity_CS_I` and, for `T subseteq S subseteq I`, `pi_T^S after pi_S^I = pi_T^I`. A projection preserves an order, topology, or other structure only when that fact follows from the named overlays; projection alone makes no such promise.

###### A.19:5.2.1.2 - Embedding and lossy mapping

An embedding `iota : CS_1 -> CS_2` is point-injective and preserves every structure named by its declaration. It gives an injective slot correspondence and an injective value map for each corresponding slot. Identity maps and exact, reversible unit conversions can support an embedding when they preserve the declared Scale meaning. The declaration states its domain, image, preserved structures, and any A.19.UNM instances used.

A mapping that loses distinctions on its declared domain is not an embedding. State the preserved and lost distinctions, and let each consumer decide whether that loss is admissible for its comparison, prediction, gate, or assurance use. Dropping a Coordinate is a projection; on a restricted domain it may still be point-injective if the retained Coordinates determine the dropped value. An embedding claim additionally requires the declared slot correspondence and preservation of every named structure. When the use relates two F.17 local senses and the F.9 predicate obtains, cite that Bridge and a separate bounded-use claim. A ReferencePlane change instead cites its applicable plane relation. The coordinate mapping, semantic relation, plane relation, and C.16 calibration or measurement backing remain separate.

**Which comparisons survive?** Take the permitted pairs of source states. Hold both mapped states fixed. Could two compatible source pairs give different comparisons? Include changes from a strict order to a tie or to incomparability. Any disagreement prevents recovering the full relation from those two images. Otherwise use the common answer on each attainable pair. To use the target space’s own order for this, show that it gives that answer too. You may still be able to answer a narrower question. A report can tell us whether each state lies within a stated limit yet leave us unable to tell which state provides more margin ([A.19.UNM §4.4](42-a-19-unm---normalize-coordinate-values-under-declared-invari.md#a19unm44---select-the-result-needed-by-the-receiver)).

###### A.19:5.2.1.3 - Product – **Combination** `CS₁ ⊗ CS₂ = CS⊗`.

The **product** of two spaces CS₁ and CS₂ is a new space **CS⊗** whose basis is the disjoint union of both bases, so even same-named slots retain their source identity. Its state is a pair `(x₁, x₂)`. For example, a product can combine internal capability Coordinates with external-condition Coordinates for a readiness use. The product does not aggregate them: any cross-slot scale aggregation uses a declared `Gamma` fold under A.19.ULSAM and any needed A.19.UNM normalization. Use B.1 when a separate holonic-composition claim is made.

##### A.19:5.2.2 - Comparability of **States** (two admissible regimes)

A label such as `Ready`, `Authorized`, or `Degraded` is a consumer-side category, not a space or comparison result. Its subject pattern states the predicate and evaluation use. Comparing two coordinate states depends on the declared spaces, mappings, scales, and comparison scope; A.19 permits only the following two coordinate regimes.

###### A.19:5.2.2.1 - Coordinatewise comparability (`≼_coord`)

Two states can be compared **coordinatewise** only under the conditions below. Essentially, we require the states to be expressed in the **same measurement space**, with the **same applicable units and scales**, and using the **same state definitions**. Formally, coordinatewise comparison is allowed **only if all of the following hold**:

-   **Same space.** Both coordinate values lie in the same `CharacteristicSpace` by value. Similar names, shared storage, or a common model-use label are insufficient.

-   **Scale congruence.** For each slot being compared, the scale type, any applicable unit, and polarity orientation are **identical**. For example, if comparing temperature values, both must be on the same scale (say, °C on an interval scale with “higher = hotter” orientation). No unit mismatches or differing interpretations can be present.

-   **Predicate and use congruence.** When comparison depends on a category predicate, both values use the same `CharacteristicSpacePredicate` by value. CPM still states the comparison scope, comparator, reference plane, and evaluation window; A.19 does not infer them from matching labels.

**Compare states.** For example, choose the relevant ordered slots and a preferred direction for each (A.18 §4.2). With higher values preferred after orientation, write `x ≼_coord y` exactly when `a(x) ≤ a(y)` for every chosen slot `a`. This is a preorder. Distinct states can agree on all chosen slots. Under this Pareto rule, `y` strictly dominates `x` when `x ≼_coord y` and `y` is better in at least one chosen slot. Changing the preference can change which state wins while leaving the readings intact.

**Compare conditions.** Here the operands are regions of the space. `Region(P) ⊆ Region(Q)` means every point satisfying P also satisfies Q. For example, on the same scales, speed > 120 and accuracy > 95% imply speed > 100 and accuracy > 90%. This inclusion tells us nothing about which of two states satisfying P to prefer.

By default, **no comparability** is assumed unless proven. If any of the above congruence conditions fails, one must **not** fall back to ad-hoc comparisons (like matching by name or normalizing without declaration). Use an admissible normalization-based regime or return the missing comparison basis. Declare states incomparable under the declared preorder only when neither direction holds; missing support alone establishes no such result.

###### A.19:5.2.2.2 - Normalization‑based comparability (`≼_normalization`)

When two state vectors do not meet the conditions for coordinatewise comparison (e.g. they come from different spaces, or the “same” Characteristics are measured on different scales or units), the only sanctioned way to compare them is: **normalize, then compare**.

Concretely: if we have state _x_ in CS₁ and state _y_ in CS₂, a normalization‑based comparison is permitted only if the model can cite a set of `NormalizationMethodInstanceId`(s) under a chosen **UNM** (per **A.19.UNM**) that lands the relevant coordinates of _x_ into CS₂ (or lands both into a declared common target space). The base results are **NCVs** with their preserved/lost distinctions. Use an `≡_UNM` class only when the receiving query is recoverable from that class; an inherited operation needs its separate compatibility and availability argument under A.19.UNM.

**Comparability rule (normalize-then-compare).** We say _x_ $≼_{\mathrm{normalization}}$ _y_ only if, after applying the cited normalization instances to produce a representation of _x_ in CS₂ (or a common target), the image of _x_ stands in `≼_coord` to _y_ (or to the image of _y_). To infer how the originals compare, check §5.2.1.2 as well. In other words, we never compare raw _x_ and _y_; we compare *after mapping into a common, well-typed space*.

If a normalization use also spans different reference schemes or planes, keep the decisions separate. The A.19.UNM instance supplies the coordinate mapping. Cite an F.9 Bridge only when the use relates two F.17 local senses and its predicate obtains; state the bounded-use claim and reliance separately, with `CL` only as optional evidence shorthand. A ReferencePlane crossing cites its applicable plane relation. CPM supplies the comparison scope and evaluation window, and B.3 enters only for an assurance use. None of these relations or consequences follows from the scheme or plane difference alone.

**Inspectability.** Each normalization instance used for comparison is recoverable through its A.19.UNM declaration. C.16 governs measurement and calibration backing. When values differ in scale, reference scheme, or plane, keep the normalization, any independently obtaining semantic Bridge with its separate use claim, any applicable plane relation, and their limitations explicit.

> **Mnemonic:** Compare in one space. If you mapped the values, could the same images hide a different answer about the originals (§5.2.1.2)? Check the predicate, scope, plane and window separately, even when the labels match.

##### A.19:5.2.3 - Predicate-use and state-assertion boundary

A.19 defines the space and `CharacteristicSpacePredicate`; it does not define a state assertion, applicability relation, dated evaluation work, gate, evidence relation, assurance result, or permission to act.

A consumer use recovers the subject or input, any direct characteristic assignment or projection from that subject, the A.19 space, and any predicate required by that use. It supplies the set-valued `U.ClaimScope`, relevant A.2.6 `U.ContextSlice` membership, effective reference scheme and reference plane, and application or evaluation window required for interpretation, applicability or reliance, or by the receiving pattern. When the use needs an obtaining F.9 Bridge, identify it with its separate bounded-use claim and reliance; identify any applicable plane relation separately. When an evaluation is claimed, identify the evaluation-operation application and its typed result under the applicable evaluation or assertion rule. A.10 provenance, G.11 currentness, measurement backing, assurance, and receiving-work disposition remain separate.

For the `ready` claim in §5.5, A.19 supplies the two declared coordinates, scales, normalization or coordinate-mapping basis, operators, cuts, polarity and conjunction. The temperature must lie within the closed band and the pressure must reach at least the stated minimum. The state assertion binds the pump, inputs and result, with the scope, slice, evaluation interval and evidence use required to interpret or support that assertion. Any semantic Bridge or plane relation needed by that use remains separate. Moving the evaluation interval leaves the predicate unchanged. Altering either temperature limit or the pressure minimum changes the rule.

Transporting a predicate into another space or transporting an assertion across spaces requires the exact Coordinate correspondence. Use an embedding only for point-injective structure-preserving transport; use a declared lossy mapping or projection when normalization discards distinctions. If the use relates two F.17 local senses and the F.9 predicate obtains, cite that Bridge and its separate bounded-use claim. If the ReferencePlane changes, cite the applicable plane relation. A scheme or plane difference alone establishes neither relation. If the required correspondence is absent, return the unsupported comparison or evaluation with its missing basis. Approximate use needs its own stated relation, tolerances and warrant.

##### A.19:5.2.4 - Cross-reference-scheme and cross-plane comparability

A comparison across reference schemes or planes follows the relations the case needs. When it relates two F.17 local senses and the F.9 predicate obtains, cite that Bridge and a separate bounded-use claim; `CL` is optional evidence shorthand. A plane crossing cites its applicable plane relation. Keep the coordinate mapping and A.19.UNM instances explicit. A context, scheme, or plane difference alone establishes no Bridge or comparison admissibility, and a reverse comparison needs its own justified direction.

A comparison may reuse a predicate only when its complete by-value meaning is unchanged. When a coordinate mapping is needed, it must preserve every predicate component required by this use. If the reuse also relates two local senses through an obtaining Bridge, a separate bounded-use claim states that semantic use and any required reliance passes. CPM separately binds comparison scope, comparator, input values, effective reference plane, and evaluation window. The Bridge alone copies neither predicate content, scope, nor time, and a common label establishes none of them.

C.16 governs measurement uncertainty and calibration limits; A.3.3 governs prediction error and model applicability. Use B.3 or the assurance pattern when the use makes an assurance claim. Return the comparison as unsupported for the intended use when a critical coordinate lacks an admissible normalization or coordinate mapping; a separately needed semantic Bridge, bounded-use claim or plane relation is absent; required reliance does not pass; or the required predicate, plane, scope or window cannot be held fixed. Keep that missing basis distinct from comparator-established incomparability.

##### A.19:5.2.5 - Characteristic-Space Reference Chain

When evaluating a checklist, StateAssertion, gate, assurance argument, or decision through a declared `CharacteristicSpace`, keep the space-related references distinct:

`declared Coordinates -> [normalization or quotient, when used] -> [indicator choice, when used] -> [order, topology, or distance overlay, when used] -> neighboring predicate evaluation, assertion, gate, assurance, or decision claim`

Only the branches used are present. A.19 supplies the declared space and any named mapping, quotient, or overlay; the consumer supplies applicability, operation, result, and consequence. Co-implementation in software or records does not collapse these values.

#### A.19:5.3 - Operator library (notation‑neutral)

**Space operations:** `Sub` (projection), `Emb` (embedding), `Prod` (product), `Quot` (quotient by declared equivalence). **Representative choice:** `NormalizationFix` chooses a representative for an established normalization-class use under A.19.UNM.

**Predicate and assertion transport:** For a declared embedding or lossy map `f:X → Y`, `Pull` gives `Q(f(x))` wherever `f(x)` lies in Q’s domain. To recover an X predicate from `f(x)`, the admissible inputs giving that value must agree on applicability and, where applicable, the answer (§5.1.6). `Push` transports an assertion only with the support and conditions required by its subject pattern; a permitted narrower use states its changed or lost meaning. **Indicatorization and aggregation:** `Indicatorize` applies an `IndicatorChoicePolicy`; `Fold_Gamma` performs admissible aggregation under its subject pattern. **Semantic-relation mnemonic:** `Align_B` is not a space operator: when retained as a consumer mnemonic, it names only an already obtaining F.9 Bridge between two F.17 local senses. A ReferencePlane relation remains separate.

**OP-1 (Normative).** Use `Align_B` only after the F.9 predicate obtains. The consumer cites that Bridge, a separate bounded-use claim, and the reliance required for the named gate, comparison, or assurance use; `CL` remains optional evidence shorthand. A ReferencePlane crossing cites its applicable plane relation and does not use `Align_B` unless an independently obtaining semantic Bridge is also current. The consumer separately binds scope, evaluation window, and result; any assurance consequence requires a separately current B.3 assurance result.

#### A.19:5.4 - Set-view, comparison, and selection boundary

A view, comparison result, selection, portfolio, distance-based neighborhood, or transition-sensitive interpretation is a consumer value. It may cite an A.19 space, predicate, order, distance, or transition relation, but its identity and result remain with the view, comparison, selection, or transition pattern.

#### A.19:5.5 - Further worked uses

**Applying a declared space.** For example, a pump team has already chosen two slots for `PumpOperatingSpace`.

| Slot | Characteristic and subject | Scale |
| --- | --- | --- |
| `coolantTemperature` | coolant temperature at the designated outlet of one Pump | degrees Celsius, `0..120` |
| `dischargePressure` | discharge pressure of one Pump | kilopascals, `0..1000` |

For Pump #37, the available tuple of Coordinates is `(72 °C, 315 kPa)`. The reusable condition is:

> `ready(x) := 60 °C <= x.coolantTemperature <= 80 °C and x.dischargePressure >= 300 kPa`.

Both limits on temperature hold and 315 exceeds 300, so the predicate is true in the declared space. The verdict alone leaves the exact readings open. Before using a display marked `ready` to infer the inequalities, trace the label to the tests it actually runs and the signals they read. Use the instrument assignments for that run to check the pump, the measuring points and the period each signal covers. A sensor on the casing can read 72 °C even when the coolant at the outlet is outside the band. Separate readings taken on either side of a restart may never have held together. Suppose the operating decision also requires a minimum flow and two allowed configurations at those temperatures and pressures give flows on opposite sides of that minimum. The tuple cannot settle whether the flow is sufficient. If every other prerequisite is met and the operating rule says to run the pump exactly when `ready` is true and the flow meets the minimum, the two configurations call for different actions. The team can retain a flow coordinate or supply a relation that settles the flow condition for this use. The original temperature and pressure test stays usable for the question it answers. With partial readings, try the same test on the states that could have produced them. A confirmed pressure of 295 kPa rules out `ready` even if the temperature is unknown. At 315 kPa a temperature of 72 °C would qualify and 81 °C would not. If both are possible, the pressure alone cannot settle the claim. If no state could give the readings together, check the readings and the model before reporting a verdict.

**More coordinates.** For each additional slot declare its Characteristic, subject/input signature, Scale and value domain. To keep testing the original condition on a richer description, project onto the original slots (§§5.2.1.1, 5.3). If the condition itself now depends on vibration or calibration, state the additional test and how it changes which pump states qualify.

**Episteme evaluation.** A method-description review uses clarity, evidence recoverability, source currentness, and relation precision coordinates. A.19 supplies the declared characteristic space; the evaluation pattern contains the defining content for the stop condition, rating interpretation, and improvement decision. If a reviewer needs to check a particular claim, hold the ratings fixed and try changing which claim the cited evidence supports. If that changes what the reviewer can establish, retain the claim-to-evidence link or limit the rating to the question it answers.

**Cross-scheme comparison.** A built-asset team compares readiness values expressed under different measurement conventions. It first names an admissible normalization into one declared target space. If the use also relates two F.17 local senses, it tests the F.9 predicate and cites the Bridge only when it obtains, with a separate bounded-use claim and reliance. If the ReferencePlane changes, it cites the applicable plane relation. A separate A.19.CPM application then binds the compared states, comparator, scope, window, and result.

### A.19:5.6 - Bias-Annotation

A.19 corrects feature-vector bias: a list of numbers, labels, or dashboard fields is not yet a `CharacteristicSpace`. The space exists only when each slot binds a Characteristic to a Scale and Scale value set with declared meaning and optional overlays. Partial-observation and applicability statuses remain with the consumer.

It also corrects consumer-pattern bias. A.19 is the pattern for the reusable space and semantic predicate values. Each gate, evaluation, comparison, selection, assurance, dashboard, or portfolio claim retains the application, scope, window, result, evidence use and publication consequences required by that use or the applicable pattern; consuming the A.19 values creates no private space or predicate kind.

### A.19:6 - Conformance checks

Start with the use for which the space was chosen. When a space is commissioned to support a decision or explanation, establish which distinctions the coordinates and relations must preserve. Can the recipient recover the required answer and grounds within the intended domain? For a guaranteed action, check the choice for each group still indistinguishable on the available readings and other timely information (§0). A sufficient bound can justify the answer for every reachable configuration even if the exact set of possibilities is unknown. A claimed exception requires a configuration that can occur under the stated conditions. If the commission supplies the space and asks only for an evaluation, apply its declared predicate and conditions.

**Base declaration**

1. The ordered basis names every slot's Characteristic, Scale, admissible value set, position, and subject/input signature.
2. A complete point contains one Coordinate from each Scale. Missing, censored, unknown, and inapplicable inputs remain separate observation or evaluation statuses.
3. No order, topology, distance, normalization, indicator, aggregation, or comparison is implied. Any one that is present is named explicitly.
4. When a `CharacteristicSpacePredicate` is present, its input variable, domain, Coordinate projection, Boolean expression, cut or band, composition, and polarity are recoverable. A binary comparison remains separate. When commissioning the test for a use, establish which relation it answers there. If it certifies only a guarantee, what follows from a refusal? If someone must act on a pass, how can they choose a way in time (§5.1.8)?
5. The declaration contains no hidden evaluation result, gate decision, evidence relation, publication object, or permission to act.

**Triggered additions**

Apply a row only when its trigger is present.

| Trigger | Additional check |
| --- | --- |
| Subspace or product | List the carried slots and Scale meanings. Projection uses the type-correct composition law; a product performs no aggregation. |
| Embedding or lossy mapping | An embedding is point-injective and preserves every named structure. State loss for a many-to-one mapping or coarse-graining. A dropped Coordinate is a projection and may remain point-injective on a stated restricted domain; any embedding claim still meets all its slot and structure conditions. |
| Normalization, quotient, equality, or join across spaces | Cite the admissible A.19.UNM instance, Scale conditions, domain, and validity window. Compare in one declared target space. Check preservation of the equality/join question; a class-level use needs query constancy and any inherited operation needs compatibility. Retain lost inputs, refine the transformation or return the unsupported comparison. |
| Same-space state comparison | Compare Coordinates directly only when both states use the same declared space, slot meanings, Scale metadata, and state definition. A.19.CPM separately binds the comparator, scope, plane, window, application, and result. |
| Indicator use | Cite the `IndicatorChoicePolicy`; a normalized value is not automatically an indicator. |
| Cross-reference-scheme or cross-plane use | Cite an F.9 Bridge only for two F.17 local senses when its predicate obtains, and state the bounded-use claim separately; `CL` is optional. Cite the applicable plane relation separately. Name matching, context/scheme/plane difference, and an expired mapping establish neither relation nor admissibility. |
| Predicate evaluation or state assertion | Bind the subject/input tuple and available Coordinates or governed projection. The consumer identifies any evaluation operation and typed result it claims, together with the scope, relevant slice, reference scheme and plane, applicability or evaluation window, and partial-input rule required to interpret or support the use or required by the receiving pattern. For a partial input, does a completion exist? Does the predicate apply and give the same answer throughout (§5.1.8)? |
| Changed predicate, mapping, or overlay | Keep earlier assertions tied to the earlier values. A new declaration does not retroactively rewrite a historical assertion or result. |
| Sensitivity, robustness, continuity, stability, or order-preservation claim | Name the function or predicate use, overlay, domain, assumptions, and bound or law required by the consumer's policy. Add C.16 uncertainty and calibration limits when measured Coordinates are relied on. |
| Dynamics prediction used in comparison or gating | Apply A.3.3 and the consumer's policy for model edition, domain, horizon, currentness, error or uncertainty, observation, sensitivity, stability, and normalization-composition conditions. No one regularity property grants authority. |
| Gate, permission, evidence, or assurance use | Use the gate, authority, evidence, and assurance patterns for their applications and results. A.19 contributes only the cited space, predicate, mapping, or overlay and requires no persistence identifier or log by itself. |

Choose the needed expression form through C.2.3. Automation or assurance can require more explicit identifiers and records under their patterns, but it does not enlarge the base A.19 declaration.

### A.19:7 - Common Anti-Patterns and How to Avoid Them

_The following are common modeling mistakes (“anti-patterns”) related to measurement spaces, and how to correct them:_

-   **“Same label ⇒ comparable.”**
    ✗ Assuming two `Ready` labels or two same-named coordinates are comparable across different reference schemes or planes.
  ✓ Recover what each label means and the inputs it uses. For the same test, check the complete predicate (§5.1.8). Compare directly if §5.2.2.1 applies. Otherwise establish a common space by normalization and check which comparisons survive (§5.2.1.2), or state what basis is missing. Cite an F.9 Bridge only when its predicate obtains between two F.17 local senses, state the bounded-use claim and reliance separately, and cite the applicable plane relation for a ReferencePlane crossing. Let CPM state the comparison scope, comparator, plane, and window.

-   **“Compare before common-space mapping.”**
    ✗ Comparing values directly across different scales, e.g. _Drift\_A = 5°C vs Drift\_B = 5°F_ as if they were the same.
  ✓ **Identify what was measured before converting.** Choose a mapping for that Characteristic and check that it preserves the comparison you need (§5.2.1.2). For drift expressed as a temperature difference, use ΔT_C = ΔT_F × 5/9. For absolute temperature values, apply the Fahrenheit-to-Celsius **NormalizationMethod** _m_(T_F) = (T_F - 32) × 5/9. Then compare the converted values of the same declared Characteristic.

- **“Checklist = method sequence.”**
  - Wrong: `Ready` means “do Step 1, then Step 2.”
  - Repair: let the checklist state the conditions that must hold. Put the way of reaching them in a separate Method or MethodDescription, planned occurrences in a WorkPlan, and what happened in Work. Evidence separately supports an assertion or evaluation result; it is not the condition itself.

-   **“Retro-fix past assertions.”**
    ✗ Going back to edit or reinterpret old StateAssertions after changing a threshold or NormalizationMethod (e.g. “We updated the criteria, let’s ‘fix’ last quarter’s records to match”).
    ✓ **Preserve the historical assertion and its basis.** For a current use under new criteria, establish the required evaluation and any applicable NormalizationMethod, UNM declaration or checklist. Correct or retract an assertion you are authorized to maintain. Preserve what was asserted, when and under which criteria. If another party controls it, revise your own reliance as warranted and bring the changed basis to that party when the affected use calls for correction.

**C.27 temporal-claim relation.**

- C.27 may flag: a rate or rate-change claim that needs base characteristic, scale and unit, time base or sampling window, transformation or finite-difference method, evidence, and admissible use.
- A.19 governs CharacteristicSpace and Coordinate discipline; C.16 governs measurement construction and backing.
- Non-admissible use: words such as velocity, acceleration, throughput, cadence, or recovery speed do not by themselves establish a Characteristic, Scale, or measurement method.
- Use boundary: when the interpretation governs the claim, cite `baseCharacteristicRef`, the relevant measure reference, sampling window, the method used to derive the rate or its change, and the C.16 measurement or construction relation reference. For a discipline-health reading, use `DHCMethodRef` for its measurement specification (C.16 §5.2, C.21); C.27 does not define a parallel measurement system.

**A.19.ECS object-under-improvement evaluation construction relation.**

- A.19 defines `CharacteristicSpace` as an ontological structure: slots, characteristics, scales, value sets, overlays, and comparability boundaries.
- A.19.ECS governs the construction of one object-under-improvement evaluation `CharacteristicSpace` for an object being improved. It is used before `E.22` and `E.23` when no adequate object-under-improvement evaluation exists.
- Existing object-under-improvement evaluation patterns such as `E.21`, `E.9.DA`, `E.2.DA`, and the naming vector inside `F.18` are examples of this construction shape for object kinds under improvement. They keep their own coordinate, value-meaning, and stop-condition definitions.

### A.19:8 - Consequences

| Consequence | Benefit | Cost or boundary |
| --- | --- | --- |
| Coordinate and observation claims become inspectable | A reader can recover the subject/input tuple, slot, Characteristic, Scale, value set, Coordinate, partial-input status, window, and mapping references. | Declaring the space and its use takes more work than naming a feature vector or dashboard column. |
| Predicate meaning remains reusable | A criterion survives description, evaluation, scope, and window changes when its semantic components are unchanged. | Authors must name coordinates, scales, operator, cut or band, polarity, and normalization or coordinate-mapping basis. Any semantic Bridge and plane relation are cited separately by the consumer; the bounded-use claim and reliance remain separate from both. |
| Consumer patterns stay bounded | Gates, evaluations, comparisons, selectors, assurance claims, and dashboards use declared spaces and predicates without redefining them. | Each consumer declares the scope, slice, plane, window, result and evidence use required by that use or its governing pattern. |
| Dynamics has a typed state space | A dynamics model can say which space its state belongs to without letting A.19 define the dynamic law or time base. | Dynamic laws, evidence, and work consequences must still be governed elsewhere. |

### A.19:9 - Rationale

A characteristic space is the minimal object that keeps multi-characteristic claims from becoming loose feature lists. The pattern binds each characteristic to a scale and value set, then lets neighboring patterns consume the declared space for state predicates, thresholds, comparisons, gates, evaluations, assurance, dashboards, and dynamics models.

The separation matters because a threshold or region is not the space, yet its semantic predicate is reusable before and after any one evaluation. A.19 is the pattern for that by-value predicate; comparison, acceptance, selection, assertion, evidence-use, publication, and decision occurrences and results require their own current claims under the applicable patterns.

### A.19:10 - SoTA-Echoing

FPF's characteristic and measurement patterns require explicit variable definitions, subject/input roles, Scales, applicable units, value ranges, partial-input treatment, normalization when used, and comparability for multi-criteria comparison. A.19 applies A.17, A.18, C.16 and A.19.UNM by treating the CharacteristicSpace and its Coordinate values as the declared ontic object, while observation absence, scoring, indicator choice, normalization use, and assurance remain with their patterns.

FPF's dynamics construction distinguishes the declared state space from the law and time base, any observation model, and any intervention on the modeled subject. A.19 supplies the space and typing hook; A.3.3 governs the state-law account and its conditional returns for other uses. This boundary lets characteristic-space declarations be reused across system, episteme, evaluation, and architecture work, with consumer semantics retained in their patterns.

### A.19:13 - Relations - Ontic Relations and Consumer Boundary

- **Builds on:** `E.24` for ontic-head discipline, `A.17` and `A.18` for characteristic and scale discipline, `A.2.6` for `U.ClaimScope` membership over `U.ContextSlice` values, and `C.16` for measurement and coordinate claims.
- **Coordinates with:** `A.19.CPM` for comparator and comparison scope; `A.19.SelectorMechanism` for explicit selection conditions; `G.4` and other consumers for typed predicate evaluation; `F.9` when a receiving use needs a semantic correspondence or difference between two F.17 local senses; the applicable plane pattern for a plane relation; `A.10` and G.11 for provenance and currentness; and `C.2.1` when a predicate description or evaluation assertion is itself an episteme.
- **Does not replace:** a consumer's evaluation, comparison, selection, evidence use, gate, assurance, view, or publication.

#### A.19:12.1 - C.29 mathematical-lens use relation

> If topology, order, distance, product, subspace, or embedding is only a `CharacteristicSpace` overlay or operation, stay in A.19. When using that mathematical structure to explain, predict, assure, compare across reference schemes or planes, relate independently governed values, or carry a reusable explanation leaves a representation or transfer question unresolved, use C.29 to establish the needed construction, correspondence and limits for that inference. An adequate local equation, algorithm or domain model needs no separate C.29 result when no such question remains. C.29 does not replace the A.19 space or predicate declaration.

### A.19:End
