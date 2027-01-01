## B.3.5 - Assurance Grounding for Working-Model Relation Claims (CT2R-LOG)
> **Status:** Stable
> **Type:** Pattern

**At a glance.** B.3.5 helps an author connect a readable relation claim to the grounds a recipient must be able to inspect. Its elected profile covers structural parthood, collection belonging and other permitted claims such as the use of a lemma in a proof.

**Use this when.** Start from what the reader needs to decide or explain about the relation. If the relation has been supplied, establish its participants, meaning and grounds for that use. If you must design the account, choose the relations that can distinguish the required answers. Find out which grounds the recipient needs to inspect. A request to explain a relation may be met by showing the argument. Check separately whether the commission, an agreement or a rule prescribes CT2R-LOG for this assertion. Where the choice is open, check whether someone entitled to decide, such as the publisher or the recipient, has selected this profile (§4). For each assertion covered, supply the grounding and `validationMode` for its branch.

**What goes wrong if missed.** The readable relation and its assurance account collapse: authors either lose usable relation sentences, treat collection belonging as parthood, prohibit separately grounded parthood by label, or make a trace look like the cause of the claim.

**What this buys.** Working-Model relations stay readable, while an elected assurance branch supplies the right inspectable account without changing the relation kind.

**Ordinary boundary.** Here an *elected profile* includes one prescribed by a rule, agreement or commission as well as one selected by someone authorised to choose. Check which assertions it covers. If no profile applies to the assertion, stop when the claim and its grounds answer the reader’s question. Use `C.13` to construct a trace, `A.14` to distinguish mereological relations, `B.2` to reidentify a whole and `E.24.UK` to consider durable U-kindhood.

> **Can we reuse a trial after a change?** Check whether the argument for the whole family still applies. For a prediction from one run, would the revised method warrant the same answer on every path the evidence permits ([§4.1](20-b-3-5---assurance-grounding-for-working-model-relation-claim.md#b3541---inspect-correspondence-to-a-target-kind-or-logical-representation))?

### B.3.5:1 - Intent

*Keep **Working-Model** relations readable and, when this profile is elected, connect each covered assertion to inspectable grounding and a declared validation posture.*

Engineers can keep using the same relation names, such as **ComponentOf**. For each covered assertion the reviewer can inspect the grounds through `tv:groundedBy` and see which kind of justification the author declares through `tv:validationMode`. The pattern that defines the relation decides when it obtains. An optional `tv:AliasOf` declaration resolves a local designation to its accepted Tech designation (§5).

### B.3.5:2 - Problem Frame

B.3.5 exists where a readable Working-Model relation must remain usable by practitioners while assurance readers need a grounding relation and declared validation stance. The pattern governs how a public relation claim connects to the support required by its selected assurance use.

### B.3.5:3 - Problem

Working-Model relations such as **ComponentOf** and an ordinary belongs-to sentence are easy to use but not self-justifying. Their declarations alone do not show which participants and occurrences obtain, which rule defines the relation, or what identifies the whole or collection. Conversely, exposing construction traces everywhere makes the graph unreadable to non-specialists.

Keep the statement usable on its own. For each covered claim make its grounds and the author’s justification recoverable.

### B.3.5:3.1 - Forces

* **Readable claims and inspectable support.** Practitioners need stable relation meanings; assurance readers need the facts and identity conditions supporting each claim.
* **Parsimony constraint.** The Kernel stays minimal; construction is **outside** the Kernel.
* **Unification inside FPF.** FPF unifies external vocabularies; the same discipline applies **internally** so patterns that publish structural claims can reuse one three-form construction-account discipline and one readable relation façade without making that account a second ontology.

### B.3.5:4 - Solution

The Working-Model and Assurance layers name E.14's presentation order: the claim first, its needed support accessible underneath. When two models are being compared for abstraction or refinement, use B.5.MR's comparison of their admitted answers.

To propose a relation, take a fact the recipient would have to establish. Which participants or objects does that fact concern? What must hold between them, when and under which rule? State that much. What could leave this statement true while changing the answer or its grounds? An item can move from a warehouse into an assembly without a change of registration. Responsibility for maintaining an unchanged assembly can pass to another operator. Follow the part relations of the system, the constituent operations of a Method or the parts of performed Work as far as their arrangement affects the requested answer. Establish links between these accounts by the facts they assert, such as who performed the installation and which installed equipment the record describes. A direct fact about one relation can already settle a request confined to that relation.

Choose the distinctions to publish from the same question. Can the reader reach the required decision, with its grounds, in all the arrangements the model describes alike? Keep a missing distinction in the statement or in a grounding account accessible when it is needed. If the commissioned conclusion uses several assertions together, establish their compatibility for the items, times and uses it covers. Supply the grounds the recipient needs in any case. For each assertion, check whether the commission, an agreement or an applicable rule prescribes a profile. Where a choice remains, establish who may make it and what they have chosen. If you are to choose, start with the names, rules and sources available to the reader. Trace each assertion to the grounds the reader can reach and derive what these establish about that relation or rule. Repeat with the proposed link and declared mode. Which step can the reader now perform or check, and what would still be missing? Apply CT2R-LOG wherever prescribed or actually selected by those entitled to choose (§9.2).

**Which occurrence does the claim concern?** Start from the rule that makes the relation obtain. Recover the participants and what begins, changes or ends the relation. A later occurrence with the same participants may establish that the relation holds now while leaving continuity open. To reconstruct a complete collection from events, account for every entry and exit that could change its membership during the interval in question. For continuity of one membership, check that occurrence for possible endings. For a claim about one date, a source covering that date and participant may already suffice.

**Where did the contribution enter?** Follow the receiving inference or operation to the result it used. Does the receiving argument include the derivation, use its conclusion as a premise, or just cite the source? To establish a contribution, identify the step it supplies. To show that the answer depends on it, establish what the available alternatives would yield without it.

CT2R-LOG distinguishes an optional link between relation designations from the grounding link and validation flag required for each covered assertion:

1. **Alias link (lexical).**
   **`tv:AliasOf`** may link a local relation designation to the accepted Tech designation of the same relation in that use. The definition in :5 fixes both endpoints and the conditions for using this alternative label. Cite the relation pattern to recover the relation’s meaning.

2. **Grounding link (assurance).**
   Each relation assertion covered by this elected profile carries `tv:groundedBy` according to its relation kind:

   * **ComponentOf, PortionOf, or AspectOf** requires one current C.2.1 construction-trace episteme in the applicable `sum` or `slice` form and `validationMode=axiomatic`. PortionOf uses the measured-portion profile in `C.13:4.1.1`; AspectOf uses the facet profile. Select the trace by the asserted relation. For a measured portion of text, use the portion profile even when a reader could also identify a facet.
   * **Collection belonging under the collection's own rule** requires one current C.2.1 `C.13 set` trace and `validationMode=axiomatic`. The trace reports the collection, the entity, the already established relation, the rule for belonging, and the identity conditions. It does not make the entity a constructive part, make belonging obtain, or prove that separately grounded parthood is impossible.
   * **Other epistemic or constitutive edges** use the support appropriate to their claim: an admissible evidence object for `postulate`, a followable argument for `inferential`, or a qualifying C.13 construction account for `axiomatic`. Constructive grounding is optional in this branch; select the mode from the basis used for this assertion.

3. **Validation flag (author intent).**
   For a covered aggregation rule, establish the model and dependencies (B.3 §§4.4, 5.2). Link the applicability claim to its evidence or derivation (S‑3.a–b). A separate construction claim keeps its own branch. For each covered relation or rule declare `tv:validationMode` as one of:
   * **`postulate`** — pragmatic working claim backed by observations;
   * **`inferential`** — reasoned consequence with a followable argument; or
   * **`axiomatic`** — one inspectable construction account is the declared assurance basis.

The applicable branch above selects the allowed modes and grounding targets. The mode declares the author's justification posture; B.3.3 judges what that support establishes for the receiving use.

Section 6 shows how the assertion, its support and the declared mode differ. Assess expression properties under C.2.3 when needed. A level is published only through an applicable justified profile. Declaring a mode does not alter formality or establish empirical adequacy.

#### B.3.5:4.1 - Inspect correspondence to a target kind or logical representation

When a constructive trace, Working-Model relation and target kind or logical representation must be used together, state the question and the direction of the inference. Trace a designation in the target back through the rule that produced it. Locate the participants, the event or relation recorded and the source of the entry. Compare the arrangements the source permits with what the target can distinguish. If the rule omits a detail, try varying it within those arrangements. If the target describes two arrangements alike, see whether that difference could change the required answer. A dated entry certifying the installation of a pump of an approved class can establish that class for the installation. If it omits the unit identifier, several individual pumps may still fit the entry. For a claim about that unit, find its binding to the installation or give the narrower conclusion. A difference lost in the mapping can be immaterial to another question. An argument covering the relevant arrangements settles whether the inference holds.

**Can the next developer reuse a trial after changing one operation?** For an argument covering a family of methods, establish that the revised method and trial conditions still qualify. For a prediction from a particular run, recover the histories that fit the observation. What led to the returned answer in each? Where that path and its inputs are preserved, [derive the answer from the unchanged operations](09-b-1-5-cm---construct-and-qualify-a-composite-method.md#b15cm41---find-and-combine-the-contributions-then-test-what-the-design-would-deliver). From the first possible departure, derive what the revised method would do, including any new requests and possible replies. Specify what can be held fixed across the change. For each earlier history in scope, check that applying the revision under these conditions gives at least one possible course. If the assumptions conflict, repair that comparison first. Include loss of an input, a blocked start or failure to return an answer when possible. If at least one history fits, the argument covers all continuations of every such history under the revision and all warrant the same conclusion, the evidence suffices for that prediction. If two predictions disagree, look for a fact that distinguishes their paths or a way to test the changed operation.

For equal earlier answers reached by different paths see the fallback comparison in §6.

**Back to the relation claim.** Inclusion in a collection, `methodPartOf` in a reusable Method (B.1.5) and participation in performed Work (A.15.1) can each answer a different question. A Method can include a submethod that a performer skips on a particular input. Even an invocation may leave the answer unaffected. A register of candidates (G.5) establishes only what its rule for inclusion warrants. Under this profile the collection’s `set` trace serves that inclusion claim. Keep submethods and their performances out of structural component trees (A.14).

The optional block records the correspondence and its limits. Use `A.22.CGUS` for a remaining question about potential continuations and their conditions.

```text
StructuralCT2RTypingGroundingUnfoldingStructureBlock:
  unfoldingStructureRef: independently selected A.22 structure, when needed
  workingModelOrConstructiveRepresentationRef:
  targetKindOrLogicalRepresentationRef:
  bridgeRef?:
  constructiveTraceRef?:
  preservedStructure:
  lostOrCollapsedStructure:
  CL_or_CLk?:
  admissibleReuse:
  blockedSubstitution?:
  evidenceOrProofLinkageRef?:
```

When the receiving use needs a selected A.22 structure, `unfoldingStructureRef` names it. Recover its constituents, obtaining relations, applied constraints and named selection/use frame under A.22.

`StructuralCT2RTypingGroundingUnfoldingStructure` is a local designator for that selected structure used to inspect this construction-to-typed/logical projection.

Any A.22.CGUS qualification is tested separately under its potential-continuation rule; a local name or record does not establish it. C.13 supplies constructive-trace content and C.3 the kind intent, extent and subkind content used.

When an inadequate working account requires general diagnostic recovery of the subject construction, use `A.7.1`. That return may stop at a relation, system-role assignment, state or capability, Work occurrence, holon recognition, or the pattern for another subject without opening this structural CT2R specialization.

`workingModelOrConstructiveRepresentationRef` names the relation, trace, model, or representation being carried. `targetKindOrLogicalRepresentationRef` names the typed or logical target. `bridgeRef` is required when this use claims or consumes an obtaining semantic Bridge under F.9 or a kind correspondence under C.3.3.

`CL_or_CLk` is required when the consumed assurance/calibration account requires that value. Entity, scheme, plane or notation changes alone establish no crossing; a same-sense unit conversion requires neither invented endpoints nor a Bridge. CL does not by itself authorize use.

In `preservedStructure`, name the relations or distinctions the recipient can recover from the new account. In `lostOrCollapsedStructure`, show what the source distinguished that this account leaves open. For instance, a record may still identify the installed class but no longer tell the maintenance crew which pump to service. Use the installation and replacement history to identify the unit present at the time of service. Check that the service history concerns that unit. A serial number can help if it distinguishes the units in question.

Evidence linkage remains with B.3 evidence and assurance subject patterns; proof linkage remains with the proof or mathematical subject pattern. The unfolding block only makes the structure of the passage inspectable.

### B.3.5:5 - Vocabulary & notation (normative)

* **Working-Model relations (front‑stage).**
 `ut:ComponentOf`, `ut:PortionOf`, and `ut:AspectOf` are publication-grade part relations under their A.14 rules. A collection uses the belongs-to predicate defined by the pattern for that collection; FPF has no public generic `ut:MemberOf` relation. Belonging is not a sub-property of `ut:PartOf`, `ut:StructPartOf`, or `ut:EpiPartOf`, but the same entities may separately stand in a constructive part relation when its own rule and six A.1 matters pass.

* **Alias declaration (lexical).**
  `a tv:AliasOf t` states that local designation **a** denotes the same relation as accepted Tech designation **t** in the stated use. Both endpoints are designations. Identify the source or practice, effective scheme and local meaning under E.10:6.2.1; preserve the relation’s applicability and the roles and order of its participants. The direction points from the local expression to the Tech designation used to recover its meaning. Cite the defining passage, such as A.14 for `ComponentOf`, as the semantic source.

  A glossary sentence can make this declaration once for its stated use. A clear Tech designation needs no additional alias. Apply F.17/F.18 when the naming task requires their records; an alias alone creates no need for a NameCard or SchemeSenseCell. E.10 separately governs the use of a Plain twin.

  To use an alias, recover the declared meaning and participant positions, then apply the relation’s rule to the assertion. Recheck the declaration when its meaning or use changes.

  A broader meaning, or an expression that reverses participant positions, needs its own account: for example, `hasComponent(whole, part)` expresses the inverse of `ComponentOf(part, whole)`. A bare alias declaration does not specify that reversal.

  When distinct local meanings require a semantic correspondence, use F.9; matching words alone leave that correspondence unresolved.

* **Grounding (per‑edge).**
 `tv:groundedBy` points from the assertion to the account required for its branch (§4, S‑3). A reviewer must be able to inspect the basis of this particular claim.

* **Trace family.**
  `Γ_m.sum`, `Γ_m.set`, and `Γ_m.slice` are the C.13 forms used by the covered branches. `sum` and `slice` report structural-parthood constructions; `set` reports an already grounded collection and the belongs-to occurrences established under its own rule. Temporal and workflow claims retain their own patterns.

* **Validation flag.**
 `tv:validationMode` states the author’s basis under §4. Only covered claims require it.

### B.3.5:6 - Archetypal Grounding - Running example

> An engineer wants to know whether PumpA is an installed component of Skid12. An auditor wants to inspect the grounds for that assertion. The refinery team publishes `:PumpA ut:ComponentOf :Skid12`. What does that relation assert, and what would let the auditor check that it holds?

**Optional local wording.** The team’s glossary uses “assembly component of” for A.14 `ComponentOf`, with the component first and its containing whole second. It can state “In this assembly glossary, ‘assembly component of’ is an alias of `ut:ComponentOf` as defined in A.14.” This one declaration lets readers recover the relation intended by “PumpA is an assembly component of Skid12.” Whether PumpA satisfies that rule is examined in the account below.

Suppose a later inventory glossary widens that phrase to include uninstalled spares reserved for a skid. The earlier alias no longer covers the widened meaning. Keep the assembly meaning explicit or use the inventory’s separately defined reservation relation. PumpA’s existing component claim can remain valid while it stays installed; the label change alone supplies no new assertion about a reserved spare.

* **Publication — Working-Model relation layer.**
  They publish one assertion using the **Working-Model** relation **ComponentOf**, with named participants and the relation interpreted under its declared semantics. Those are its relevant expression properties under C.2.3; a universal F rank is unnecessary. The public view presents the Working-Model relation; a reviewer can follow its grounding link.

* **Constructive grounding (Γₘ).**
  In the background, the published assertion links to `:trace_Γₘ_sum_456`, a C.2.1 episteme that names the pump and skid, the direct fastening, coupling, enclosure, terminal, flange, and seal occurrences that obtain, the applicable skid assembly rule, and the skid reidentification rule. An auditor replays that account to inspect the assertion's basis.

  The same listed parts under a different assembly can form another whole, while a permitted pump replacement can preserve Skid12; the relations and reidentification rule, not the trace or input list, decide. If both installed equipment and its next service are in question, identify the service obligation separately. Two configurations with the same installed pump can require different service under their operating conditions or agreements. Select the additional relation on which the service decision depends. A reference to the established pump-to-skid relation can suffice for a request confined to that installation.

* **Assurance stance & R-lane.**
Because the assertion is linked to the construction account required by its elected branch, authors set `tv:validationMode=axiomatic`. The account makes the relation's basis inspectable. B.3.3 considers the grounding and its currentness for the receiving claim and use.

* **Contrast (epistemic).**
The team also publishes `:MassFlowRepresentation RepresentationOf :FlowModel`. The diagram legend binds its arrow and displayed quantity to the mass-flow variable of this edition of `:FlowModel`. The reviewer can check that correspondence against the model. If the engineer also needs to know the accuracy of the displayed flow at a stated operating point, check both the installed meter’s calibration and the transformations from reading to display under those conditions. Record the applicable validation mode for each claim covered by the profile. A configuration change can reopen the measurement conclusion while the legend still expresses the same model variable.

For each covered assertion, readers can follow the reference to its grounds and see which justification the author declares.

**Collection case — Fleet North.** Consider a reader asking whether Vehicle 12 belongs to Fleet North. Under this fleet’s rule, the occurrence begins when the fleet accepts the vehicle’s registration, ends on withdrawal or transfer, and a later accepted registration begins another occurrence. State the membership supported for the date in question. That can finish the inquiry if the reader has the grounds they need and no applicable rule, agreement or publication decision calls for more.

Here the publisher chooses this profile for the fleet membership claim. The published account links the assertion to one current C.13 `Γ_m.set` trace that names Fleet North and its identity rule, Vehicle 12, the obtaining registration occurrence, the registration rule, and its ending and recurrence conditions; it declares `validationMode=axiomatic`.

An authoritative roster can establish membership on a given date when its meaning and coverage are known. To reconstruct membership from events, consider later accepted registrations as well as withdrawals and transfers. A question about the continuity of the original registration depends on its own ending conditions. A change involving another vehicle may affect a complete roster while leaving the grounds for Vehicle 12 sufficient. A replacement rule can preserve Vehicle 12’s eligibility or change it. If the use needs the full current roster, establish coverage of entries and exits under that rule. The elected trace must be current for the assertion it grounds. Preserve the earlier trace for the earlier state and establish any separately claimed component relation under its own rule.

**Epistemic constituent case.** In this proof, one of two consecutive integers is even, so their product contains a factor of two and is even. The premise about the even integer occurs in the inference to the conclusion. Inspection of this derivation establishes that the premise is a constituent of the argument. A reference to a separate proof of that premise establishes that the writer cited the proof. To identify the separate proof as a subargument, establish where its reasoning enters this derivation. With no elected B.3.5 profile, state the relation that holds. The recipient may still require access to the proof.

Suppose the commission lets the recipient choose the profile. If the recipient selects B.3.5 for this assertion and the basis is the followable argument, link the assertion through `tv:groundedBy` to that argument and choose `inferential`. If a qualifying C.13 account instead explains the proof's independently established constituent relations and assembly, it can supply an `axiomatic` basis.

A later proof that omits the lemma requires a content-part judgement; the earlier support remains about Proof P. Select and assess the support for the claim being used.

**Which path supplied the answer (§4.1)?** For example, both versions of a method prescribe a fallback on timeout. Only the fallback changes. Predict what the revised method would have returned on the old input with the same external replies and timing. The former trial returned 10. The primary service might have answered in time, or the old fallback might have supplied the same 10. One description of the old method and its family, even with the final answer, fits both histories. In the first, the answer carries over if the same request and timely reply still determine it. In the second, find what the new fallback would return. If the two histories lead to different predictions, seek the old timing and source. Protect the opportunity to test the new fallback if the present choice needs it (B.3.4:4). A new run alone cannot identify the earlier path.

### B.3.5:7 - Author Standard (at a glance)

Begin with what the recipient must learn from the relation account.

1. **State or choose the relation.** Work from the question to the relevant participants, their relation and its conditions. If you must choose, take a fact the reader needs and try stating what must hold between the participants. Could that statement stay true while the answer or its grounds change? Add the distinction the reader needs where they can inspect it (§4). Establish the asserted relation under its defining rule. For a broader conclusion, explain how the required assertions combine. When the supported readable claim completes the commission and the profile has not been elected, publish it directly.

2. **Attach `tv:groundedBy`** for each assertion covered by CT2R-LOG. Select the account by relation kind (§4, S‑3).
3. **Declare the selected `tv:validationMode`** for each such assertion.


> The public graph retains its relation vocabulary. For each assertion covered by the profile, a reviewer can follow the grounding reference to its construction account, argument or empirical evidence.

### B.3.5:8 - Compatibility & cross‑references

* **B.3 and the proof or mathematical pattern.** CT2R-LOG makes the relied-on construction or support account inspectable; B.3 judges its contribution to the assurance claim. State the logic and proof basis when a formal conclusion is used.
* **B.3.3 (Assurance subtypes and levels).** Assess what the cited grounds establish. To endorse an assurance level, justify the profile and show how the evidence meets its criteria. Reporting a past assignment requires its own grounds.
* **B.3.4 (Evidence ageing and currentness).** A relation assertion, its construction-trace episteme, and the warrants or evidence used for it retain their own editions and currentness. `validationMode=axiomatic` does not freeze a trace or make described world-side facts timeless; changed participants, relations, rules, or identity conditions require reinspection.

### B.3.5:9 - Rule‑set — CT2R‑LOG (conceptual, human‑first)

**Intent (one line).** Publish readable Working-Model relation claims, resolve a useful alternative designation through an optional alias, and supply the grounds the reader needs. Add B.3.5 grounding and a validation mode for each assertion for which the profile is prescribed or chosen by someone entitled to decide (§4).

#### B.3.5:9.1 - Vocabulary and meanings in this pattern

* **Working-Model relation.** Use a public relation name (§5) or an ordinary sentence such as “this edition belongs to this product series.” Its defining pattern supplies the meaning in either form.

* **Assurance Layer.** Within the branch requirements, an author may combine these grounding contributions:

  * **Constructive** grounding: an inspectable account in one of the three C.13 forms (`Γ_m.sum | Γ_m.set | Γ_m.slice`). It names independently grounded participants, direct relation occurrences, the applicable construction rule, and identity or reidentification conditions. No formal notation is required, and the account does not create the relation it reports.
  * **Logical** grounding: a *reasoned* chain (think KD‑CAL style arguments) that shows why the relation follows from stated premises.
  * **Mapping** grounding: support for interpreting a relation designation or for a claimed correspondence between meanings. E.10/F.18 govern a same-meaning alias; F.9 governs a required correspondence between distinct local meanings.
    Combine these contributions where needed. A mapping helps interpret the claim. Keep the grounds for the assertion itself (§4).

* **Empirical Validation.** Observations and calibration results support claims about the relation under the applicable conditions. Assess their contribution under B.3.

* **Grounding vocabulary (`tv:`).**

  * `tv:AliasOf` — links a local relation designation to the accepted Tech designation of that same relation under :5.
  * `tv:groundedBy` links the assertion to the account required in §4. A construction trace is a C.2.1 episteme with its own edition and currentness.
    The `tv:` namespace is part of the Core conceptual lexicon; it is **notation‑agnostic** and **tool‑agnostic**.

* **`tv:validationMode`** declares which basis the author uses (§4). The meanings of the three modes hold across notations and execution environments.

#### B.3.5:9.2 - Normative rules (MUST/SHALL clauses for thinking‑and‑writing)

**S‑1 (Working-Model first).**
Authors **SHALL** state each covered relation claim in Working-Model form. Assurance accounts remain below that public layer. Electing this profile adds branch-specific trace and mode obligations; it is not a precondition for using the relation.

**S‑2 (Alias declaration).**
When an alternative relation designation helps readers and carries the same meaning, the author **SHOULD** declare its `tv:AliasOf` link to the accepted Tech designation under :5. State the local use and cite the defining passage so readers can recover the intended relation. A claim using a clear Tech designation needs no alias.

**S‑3 (Grounding by mode).**
For every relation instance or aggregation rule covered by an elected B.3.5 profile, the author **MUST** set `validationMode` and follow the corresponding grounding stance:

* **S‑3.a `postulate`.** For a branch that permits it, state the working scope, link `tv:groundedBy` to an admissible evidence object, and give the empirical cues that would challenge the claim. No construction trace is required by this mode.

* **S‑3.b `inferential`.** For a branch that permits it, link `tv:groundedBy` to a reasoned chain from admitted statements that a peer can follow.

* **S‑3.c `axiomatic`.** The author links the assertion to the current C.2.1 trace episteme required by its branch. A competent peer can recover the participants, direct relation occurrence, applicable rule, and identity or reidentification conditions. The account makes those facts inspectable.

* **S‑3.d Structural parthood.** A covered `ComponentOf`, `PortionOf`, or `AspectOf` assertion requires `validationMode=axiomatic` and the applicable current C.13 construction account; `postulate` is not available.

* **S‑3.e Collection belonging.** A covered belongs-to assertion uses the rule defined for that collection and requires `validationMode=axiomatic` and one current C.13 `set` trace. The trace reports already established belonging and collection identity. A logical argument or evidence object may support the inclusion decision separately, but neither substitutes for the elected set trace, turns belonging into parthood, or prohibits a separately grounded part claim.

**S-4 (Relation-kind sense-making).**
Apply S‑3.d and S‑3.e according to the relation asserted. For other permitted epistemic or constitutive links a construction account is optional. Use the applicable basis in S‑3.a–c.

**S‑5 (Order and time do not establish parthood).**
Execution order, parallelism or interval inclusion alone **SHALL NOT** establish a part-whole relation. State Method composition under B.1.5 and temporal facts under C.27.TA. Use C.27 to judge what those facts support; use B.1.4 when those recovered relations must be aggregated. Independently established A.15.1 Work-part relations and A.14 proper-phase relations for unchanged non-Work carriers remain admissible under their own rules.

**S‑6 (Unidirectional dependence).**
CT2R‑LOG may *consume* Compose‑CAL and KD‑CAL conceptually; it **SHALL NOT** redefine them. Present the readable Working-Model claim before its needed assurance account. Assurance notation and record structure **SHALL NOT** dictate the public relation vocabulary. If support defeats or narrows the claim, revise it under its defining pattern and make the change visible, as E.14-P.2 requires.

**S‑7 (Register discipline).**
When naming relations in an alias declaration, authors **SHOULD** use the accepted Tech designation and, where available and permitted by E.10, its Plain twin. Obey the minimal-generality and rewrite rules (LEX-BUNDLE). Keep the declared local meaning and use recoverable when comparing labels across contexts.

**S‑8 (No tool talk).**
Core prose **MUST NOT** introduce CI/CD terms, file formats, APIs, or machine‑oriented notations in place of concepts. Give the grounds for the relation directly. If readers would have difficulty recognising or checking a step, illustrate that step ([E.7 §4.1](../11-part-e---the-fpf-constitution-and-authoring-guides/20-e-7---archetypal-grounding-show-how-a-practitioner-can-apply.md#e741---show-which-things-and-relations-instantiate-the-rule)).

#### B.3.5:9.3 - Scope & Non‑Goals

* **In scope.**
  Canonical publication of relations for humans; clarity of relation designations and their semantic sources; an accessible account of the grounds for each covered assertion; author‑declared *validationMode*; separation of structure vs order/time.

* **Out of scope.**
  Any machinery that *executes* checks; any binding to specific notations; any process/workflow mechanics; any discussion of file formats. (Those belong to tooling publications, pedagogy publications, and companion records; they SHALL NOT be imported by the Conceptual Core.)

* **Edge placements.**
  For an alias use E.10/F.18. For distinct local meanings use F.9. Choose the contributions in §9.1 while retaining the grounds required by S‑3, including the relevant trace for structural parthood or collection belonging.

#### B.3.5:9.4 - Author’s working moves

**M‑1.** Identify the question and state the relation needed to answer it in Working-Model form. If the choice is yours, vary how the participant belongs to a collection, fits an assembly or contributes to an action as relevant. Select the relations needed to distinguish the answers or establish their grounds (§4). When several relations matter, show how they support that answer together.
**M‑2.** Identify which assertions a rule, agreement, commission or authorised choice brings under CT2R-LOG (§4). For each of those assertions, select its grounds and mode together (§4, S‑3). Can a reviewer inspect the right occurrence, rule and participants? Use an adequate readable claim directly where no profile applies.

**M‑3.** When an alternative designation helps readers, link that designation through `tv:AliasOf` to the accepted Tech designation of the same relation. State its local use and cite the definition; apply :5 when the meaning or participant order differs.
**M‑4.** When the arrangement of work affects the claim, distinguish the operations prescribed by the Method from the performances that made up the actual job. If assembly used two parallel lines, establish how their work contributed to the assembly and which relations obtain between the assembled parts when the decision needs them.
**M‑5.** Return what the readable claim and any elected grounding establish for the recipient. A joint conclusion has grounds for the connections it needs. Keep an unsupported part open and state the narrower result the available grounds support.

### B.3.5:10 - Bias-Annotation

| Bias (name)                     | Symptom in the model                                                                                                          | Cognitive counter‑move (conceptual only)                                                                                                                                                                          | Where to check                                                       |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| **Formalism capture** | A trace, constructor expression, or `validationMode` is treated as the source of the relation or whole identity. | Recover the participants, direct relation occurrences, construction rule, and identity or reidentification rule first. Treat the trace as a current C.2.1 account and the mode as the author's assurance posture. | CC‑CT2R‑1, CC‑CT2R‑2, CC‑CT2R‑3; C.13 trace separation. |
| **Canonical inversion** | B.3.5 fields are demanded before using the relation, or one assurance branch is imposed on every relation. | Use the claim first. After election, use the applicable branch: structural parthood or collection belonging takes its required axiomatic trace; other permitted claims may use inferential or postulate support. | CC-CT2R-2, CC-CT2R-3, CC-CT2R-5. |
| **Order/time leakage** | Inferring parthood from sequence, parallelism or interval inclusion alone. | Could unrelated work occupy the very same interval? What makes this a part of the job? | B.1.5 and B.1.4 for composition, C.27.TA for timing and C.27 for what it supports. Use A.15.1 or A.14 for the part or phase claim. |
| **Notation lock-in** | Treating one diagram or syntax as sufficient grounds for the relation, or leaving its meaning unrecoverable outside that notation. | Keep the relation's meaning recoverable independently of one notation. Explain the interpretation and any reasoning or construction step carried by the expression under E.5.2. | E.5.2:4 and CC-NI.1–3. |
| **Unexamined mapping fit** | A composed claim relies on a mapping without inspecting preserved and lost distinctions. | State the mapping and where it applies. Follow it in the direction used. For an omitted detail, try changing it while keeping the target statement true (§4.1). State what is lost and how this affects the claim and its permitted use. Use a numeric reliability consequence only when the receiving model establishes its meaning and calculation; ordinal CL alone is insufficient. | B.3 and the mapping or representation pattern. |
| **Collection/composition swap** | A belongs-to predicate is used as `PartOf`, or a part claim is used as collection belonging, and reliability is carried over as if both were one construction. | State collection belonging and constructive parthood separately under A.14. For each covered claim keep its required trace, `set` for belonging, `sum` or `slice` for constructive parthood. | A.14 and C.13. |
| **Design/run conflation** | Conflating design and run claims or carrying support between them without the needed grounds. | Keep design and run claims, their evidence and conditions distinct; justify any contribution across those scopes. A design result alone does not establish successful performance. | B.3:4.8 and B.3.3:CC-B3.3.5. |

### B.3.5:11 - Conformance Checklist (normative, author-facing)

| ID                                              | Requirement                                                                                                                                                                                                                                   | Purpose                                                                   |
| ----------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------- |
| **CC-CT2R-1 (Canonical-first).**                | A relation published for readers **SHALL** be stated in Working-Model terms, such as `ut:ComponentOf` or an ordinary belongs-to sentence, as the canonical form; any constructive or logical justification is recorded as **grounding** (not as the definition).                                         | Preserve human-first canon and didactic primacy.                          |
| **CC‑CT2R‑2 (Mode declaration).**               | For every relation or rule covered by an elected B.3.5 profile, the author **SHALL** declare `tv:validationMode ∈ {postulate, inferential, axiomatic}` in prose. A relation outside the profile needs no B.3.5 mode. | Declare elected assurance intent without taxing ordinary use. |
| **CC‑CT2R‑3 (Structural axiomatic grounding).** | A covered structural parthood assertion uses `validationMode=axiomatic` and links to its applicable current C.2.1 `sum` or `slice` construction trace. The account reports independently grounded participants, occurrences, rule, and identity conditions. | Make elected structural assurance inspectable without turning it into a truth-maker. |
| **CC‑CT2R‑4 (No parthood from order/time alone).** | Authors **SHALL NOT** infer parthood from sequence, parallelism or temporal slicing alone. Any Work-part or proper-phase claim satisfies A.15.1 or A.14 independently; Method order and temporal relations use their patterns. | Preserve distinct relation meanings while allowing independently established temporal parts. |
| **CC‑CT2R‑5 (Collection vs part).** | Authors keep collection belonging under the collection's own rule distinct from every `PartOf` branch. For belonging, no profile fields are needed unless the election covers that assertion. A covered assertion of belonging requires `validationMode=axiomatic` and one current `C.13 set` trace. If constructive parthood also obtains, state and support that claim separately. | Prevent category errors without taxing ordinary belongs-to prose or prohibiting a stronger independently grounded claim. |
| **CC‑CT2R‑5a (Set trace reports).** | The elected set trace names the collection, the entity said to belong, the already established occurrence, the collection's own belongs-to rule, and the identity conditions. The set trace supplies no structural-composition reliability. | Keeps optional assurance from becoming ontology. |
| **CC‑CT2R‑6 (Mapping fit).** | Where a claim relies on a mapping or alignment, state its applicability and what follows in the direction used. Establish that distinctions lost in the mapping leave the receiving conclusion warranted, or recover the missing information. Any numerical adjustment requires a justified receiving model, compatible scale and calculation. | Make the reach of the inference inspectable. |
| **CC‑CT2R‑7 (Notational independence).**        | Core meaning **MUST NOT** hinge on any specific diagram or syntax; illustrative renderings, if present, are labelled *informative*.                                                                                                           | Ensure longevity and cross‑discipline portability.                        |
| **CC‑CT2R‑8 (Layer direction).**                | Present the readable Working-Model claim before its needed Mapping, Logical, Constructive or Empirical support. Authors **SHALL NOT** let assurance notation or record structure dictate the public vocabulary. If support defeats or narrows the claim, revise the claim under its defining pattern and expose the change.                                                  | Preserve unidirectional dependence of layers.                             |
| **CC‑CT2R‑9 (Claim and scope).** | State the relation claim and the use it serves. For an elected assurance profile, authors **SHALL** state the assurance claim and its scope. When tasked with choosing the relations, explain which distinctions the recipient needs and how the selected claims support the requested conclusion together. Identify the distinct subjects, evidence and conditions of any design and run claims used. | Connect the grounding of each assertion to the recipient’s use. |

### B.3.5:12 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What goes wrong | Repair |
| --- | --- | --- |
| Trace as relation or truth-maker | A `Gamma_m` trace is treated as the public relation or the source of whole identity, or its presence or notation is treated as proof that the relation obtains. | Keep the Working-Model relation canonical; recover the relation facts and reidentification rule independently; attach the trace only as their inspectable C.2.1 account. |
| Unchecked relation label or mode | A familiar label or an `axiomatic` flag is published as sufficient grounds for a relation or identity. | Establish the relation under its defining rule. When the profile is elected, add the required support and mode. Identify any missing fact and give the conclusion that the available grounds warrant for the receiving use. |
| Order/time leakage | Sequence, phase labels or parallel timing are treated as sufficient evidence of parthood. | Recover each relation separately: A.15.1 for Work parts, A.14 for a proper phase of an unchanged non-Work carrier, and B.1.4 for aggregation of recovered order or temporal relations. |
| Assurance by notation | A diagram, graph display, or data format is treated as if it made the relation true. | Use the display to present the relation claim and establish its grounds under the relation rule. When this profile is elected, state its grounding relation and validation mode. |

### B.3.5:13 - Consequences (benefits, trade-offs, mitigations)

**Benefits**

* **Readable claims.** Engineers can follow the relation without reconstructing every assurance argument. Reviewers can inspect the support for covered claims.
* **Distinct relation kinds.** One account can show collection belonging, parthood, Method composition and timing together. Each keeps its own grounds.
* **Mapping fit.** A lost distinction can limit or block a conclusion. Any quantitative effect needs a justified receiving model.

**Trade‑offs & mitigations**

* **Extra work for authors.** For each assertion covered by the elected profile, declare `validationMode` and supply the support its branch requires. For `axiomatic` support, link to a current C.13 account. Show which facts it reports and how the applicable rule warrants the relation.
* **Insufficient grounding for the receiving use.** An empirical or logical account can omit a premise or fail to satisfy the elected branch. Use B.3.3 to identify that gap and the worthwhile repair; retain sufficient support without demanding a more formal mode merely for its label.
* **Inspecting mapping limits costs effort.** Recover the correspondence, align units where lawful, and verify the links needed by the claim. Retain a qualitative limitation when no justified numerical reliability model is available.

### B.3.5:14 - Rationale (informative)

**14.1 Why canonical‑first?**
CT2R-LOG puts a readable, task-appropriate relation claim first in the published account because engineers and managers use it to reason, decide and communicate. The relation's defining pattern supplies its meaning. The selected assurance account makes the grounds needed for that use inspectable.

**14.2 Why distinguish the two `tv:` links?**
`tv:AliasOf` connects designations so a reader can recover which relation an expression names. `tv:groundedBy` connects a covered assertion to the account supporting that assertion. An agreed glossary meaning can remain stable while a component is removed and the earlier construction account ceases to support the current claim. Conversely, a changed glossary can require a new interpretation while the physical assembly stays unchanged. Keeping these subjects distinct tells the author what to re-examine. Both links can be expressed in prose or another suitable notation.

**14.3 Why a triad of `validationMode`?**
The three modes direct attention to different grounds. A sufficient calibration in a branch permitting `postulate` needs no promotion. A covered collection claim requires its current `set` trace even with strong empirical support. Strengthen a weak premise with the proof or observation it needs. Changing a mode alone leaves the relation and the strength of its support unchanged.

**14.4 Why recover parthood independently of order and time?**
Order and temporal coverage answer different questions from parthood. A chronology or diagram supplies no part relation by itself. A.15.1 can independently establish a Work temporal part, and A.14 a proper temporal phase of an unchanged non-Work carrier. Preserve those relations alongside the applicable Method and temporal claims; B.1.4 aggregates only the relations recovered.

**14.5 Why point to `Γ_m.sum | set | slice` (Compose‑CAL) for constructive grounding?**
The three C.13 forms—**sum, set, slice**—are sufficient to report the recurring construction accounts for integrated assemblies, collections, aspects and measured portions without expanding the kernel. They are not identity functions.

A truthful account carries participants, direct relation occurrences, the applicable rule, and identity or reidentification conditions: the same inputs under another assembly can form another whole, while a permitted replacement can preserve one whole.

**14.6 Why mental obligations rather than process mandates?**
A tool may construct or check the grounds. What does its result establish about the particular relation? A successful run might establish only that the account can be read. For covered assertions the author must still declare the applicable mode and supply the grounds required by that branch.

### B.3.5:14.7 - SoTA-Echoing

The assurance profile uses the following contributions. The W3C recommendations supply established semantic distinctions for the alias account; they do not define the FPF-specific predicate.

| Source line | Contribution and boundary | Application in B.3.5 |
| --- | --- | --- |
| A.14's constructional comparison | **Adopt** construction and identity before relation choice. **Reject** both a universal collection-membership predicate and any inference from belonging either to parthood or to the impossibility of parthood. | `S-3.d/e`, `CC-CT2R-3/5/5a`, and the Fleet North case keep collection belonging and a separately grounded part claim distinct. |
| [ISO/IEC/IEEE 15026-2:2022, *Assurance case*](https://www.iso.org/standard/80625.html) | **Adapt** its separate, maintained assurance-case structure: an elected support account stays inspectable and current beside the claim it supports. **Reject** a mandatory full assurance case for every Working-Model relation. The FPF-specific `validationMode` triad is only the author's declared posture; the standard is not cited as its source. | Election adds the profile’s grounding and declaration requirements. The relation claim still needs grounds for its use even outside the profile. |
| NIST's [Digital Thread for Manufacturing](https://www.nist.gov/programs-projects/digital-thread-manufacturing) programme | **Adapt** traceable model-based information, validation, and conformance across engineering, manufacturing, and quality. **Reject** a shared model, thread, exchange, or passing syntax check as proof of a world-side relation. | `tv:groundedBy`, the trace-family rule, and the two worked cases keep the support account versioned and inspectable while the relation and its own rule decide what obtains; a trace or evidence item creates neither the relation nor its identity. |
| [SKOS / SKOS-XL (W3C, 2009)](https://www.w3.org/TR/skos-reference/#xl-label-relations) and [OWL 2 Direct Semantics (W3C, 2012)](https://www.w3.org/TR/owl2-direct-semantics/#Object_Property_Expression_Axioms) | **Adopt** the distinction between labels, relations between labels, and the relations they designate. OWL distinguishes equal property extensions from inverse properties with reversed participants. **Adapt** a directed local alias under E.10; neither a generic SKOS-XL label relation nor property equivalence supplies that declaration’s complete meaning. | :5 defines designation endpoints, local use and participant positions. The assembly-glossary case shows why changing the label’s meaning and changing the assembly require different reconsideration. |

When participants, rules, traces or evidence change, reconsider the affected assertion under the applicable editions of the relation and assurance rules.

### B.3.5:15 - Relations

**Builds on**
- **A.14 Mereology** — supplies structural relations and the discipline for collection belonging under each collection's own rule and separately grounded parthood; B.3.5 adds only the assurance branch elected for the relation.
- **A.11 Ontological Parsimony (C‑5)** — constructive grounding lives in a calculus; the kernel remains minimal.
- **B.1 Universal Γ** — shared invariants and the placement of order/time in their respective Γ‑flavours.
- **Part E authoring rules** — canonical pattern template and notational independence, which CT2R‑LOG follows.

**Coordinates with**
- **Compose-CAL (`Γ_m`) and `C.13`** — supply current construction accounts for structural parthood and the `set` account for elected assurance of collection belonging. Each trace reports facts whose meanings and conditions come from the pattern that defines the relation.
- **A.22 / A.22.CGUS** — Use A.22 when the receiving question needs a selected structure. B.3.5:4.1 supplies an optional account of how a construction is expressed in types or logic and which distinctions about its participants and relations a reader can still recover or can no longer make. Use A.22.CGUS when potential continuations and their conditions are at issue; `A.7.1` supplies general diagnostic return to a subject construction.
- **KD‑CAL** — provides **inferential justification** when authors pick `validationMode = inferential`.
- **E.10 / Lang-CHR (F.18)** — govern relation designations, local aliases and register use; F.17 supplies naming records when needed.
- **Kind-CAL / F.9** — govern kind correspondences and correspondences between distinct local meanings. A same-meaning alias follows the naming rules above.

**Constrained by**
- **Notational Independence (E.5.2)** — CT2R‑LOG refuses to prescribe formats, keeping all obligations conceptual.

**Specialises / feeds**
- **B.3, B.3.3 and B.3.4** — state the relation and its grounds. Where the profile applies, make the support for that **relation kind** inspectable and declare **validationMode** (§4). Use **F** per C.2.3 where relevant. Assess adequacy and currentness separately for the intended use.

**Non‑relations**
**No introduction of order/time** — CT2R‑LOG does **not** define `SerialStepOf` / `ParallelFactorOf` / temporal **phases**; use `B.1.5` for Method-order claims, `A.14` and `B.1.4` for same-carrier temporal phases and their aggregation, and `A.15.1` for Work parts and occurrences.

### B.3.5:End
