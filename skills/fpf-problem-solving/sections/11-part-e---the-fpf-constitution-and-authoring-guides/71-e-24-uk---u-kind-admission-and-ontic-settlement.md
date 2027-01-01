## E.24.UK - U-kind Admission and Ontic Settlement

> **Type:** Part E FPF authoring discipline pattern
> **Status:** Stable
> **Normativity:** Normative unless a section is marked informative

### E.24.UK:0 - Use This When

Use this pattern when a public FPF expression proposes a `U.*`, type, kind, or subkind and the author must decide its status. When the grounds support a decision, the four choices are to reuse an admitted durable kind, declare a bounded C.3.2 local kind, admit a new durable kind that the use needs, or recover a non-kind object under the rule that defines or tests it. A title, filename, ToC row, table, or source spelling raises that question without settling it.

Typical moments:

- a direct relation family has stable occurrence identity and patterns for the next questions need one common kind for those occurrences;
- a proposed `U.*` name appears in a pattern title, host filename, monolith heading, or ToC row;
- a current pattern uses type, kind, or subkind wording and the governed object is unclear;
- a structural name looks useful for search, but may advertise a false root kind;
- a `RelationSignature` SlotKind, an assertion or description field, a `C.29` representation element, or an `E.24.PUB` reusable form has acquired a `U.*` spelling;
- a single E.24 ontic settlement appears to govern one root U-kind plus several dependent durable U-kinds.

**Primary EntityOfConcern.** Identify the object the admission decision is about before filling the shared E.24-family decision: an already recoverable C.3 `U.Kind`, the proposal episteme for an unadmitted distinction, or the source-construct entity being translated.

Put the proposed criterion, candidate individuals, intended extent and non-member boundary, spelling, and dependent claims in the decision's ClaimGraph. If no decision subject is identifiable, keep the inquiry open. An extension, member list, rule bundle, title, or spelling cannot fill this position.

**Primary working reader.** The first reader is an FPF pattern author or reviewer deciding whether a public FPF name should remain `U.*`. The downstream reader is the practitioner who uses public pattern titles, headings, ToC rows, and names as orientation cues and needs those cues to point to the real governed object.

**First useful move.** Establish which distinction the practitioner needs and what turns on classifying the proposed individuals. Identify the local kind, proposal episteme or source construct to which the admission question applies. An inquiry with no identifiable subject remains open.

Then recover the proposed governed individuals, identity or membership rule, intended extent and non-member boundary, and the action-facing claim that needs the kind. Test whether existing U-kinds, direct relations, declaration SlotKinds, C.3 local kinds, or selected structures already preserve that distinction. Judge the public spelling only after the admission disposition is stable.

**What goes wrong if missed.** Treating a `U.*` spelling as admission creates a second ontology. A slot label is treated as a kind, a publication form as an ontic, and type and kind wording can compete with the settled ontology. A searchable title can survive even if it names the wrong object.

**What this buys.** Readers can trace an admitted public `U.*` name to its governing rule. A new public U-kind must pass the explicit test for its root or dependent form. If an existing rule covers the distinction, its PatternID serves only to locate that rule; no umbrella kind is introduced. If the grounds settle neither branch, the inquiry stays open.

**Not this pattern when.**

- If the question is whether FPF needs a durable ontic at all, use `E.24`.
- If the question is only detecting an ontic candidate before the durable decision, use `E.24.CD`.
- If the question is the difference among an ontic, its description episteme, publication, and publication form, use `E.24.PUB`.
- If the question is wording with no durable name pressure, use `F.19`; open `E.10`, `E.10.ARCH`, or the direct subject pattern only for meaning that remains unresolved.
- If the current governed object is already recovered and only its public label must be chosen, use `F.8`, `F.5`, `F.18`, or `F.17` according to the naming use.

### E.24.UK:1 - Problem Frame

FPF reserves `U.*` names for admitted durable U-kinds. Current source material and older corpus passages can still place that spelling on a declaration-local SlotKind, participant designation, selected structure, publication form, representation element, or unsettled candidate. The spelling is therefore evidence of admission pressure, not evidence of admission.

Section 4.2 separates exact accepted admission-result references from open prerequisites, blocked candidates, and non-admission exits. A public spelling, owner citation, or orientation row supplies no admission by itself. Existing root and same-individual-dependent kinds remain usable only through the accepted result reference recorded there. `U.Capability` is rejected for the recovered A.2.2 need because qualified holder-ability claims require no additional kind. An assertion cannot settle an unresolved prerequisite kind.

E.24.UK governs the following distinctions. A world-side relation participant keeps its independently governed kind. A `RelationSignature` SlotKind stays declaration-local. An assertion-side designation stays in its claim-bearing episteme. A publication form or C.29 representation keeps its direct use.

E.24.UK is an E.24 subpattern because kind admission and ontology disposition share one decision basis. A justified kind admission does not require an additional durable ontic; E.24 separately tests whether such coordination is needed. E.24 remains the head pattern for `U.Ontic` and ontic introduction. E.24.UK governs the detailed U-kind admission rules.

### E.24.UK:2 - Problem

Without this pattern:

1. **`U.*` spelling substitutes for admission.** A public name is retained because it looks like a kind.
2. **Unsettled type and kind wording competes with U-kind admission rules.** Type, kind, subkind, Concept-Set rows, U-kind names, and E.24 ontics become overlapping ontologies.
3. **A dependent distinction becomes an independent root.** A kind whose individuals retain root identity or depend on one root-kind individual is treated as if it had an independent root settlement.
4. **Structural names over-admit.** A title, filename, heading, ToC row, bounded-context label, system, team, subsystem, view, diagram, publication, or named use is treated as if it created a base `U.Structure` identity or specialization membership.
5. **Declaration and representation elements become U-kinds.** A participant meaning in a direct relation, a SlotKind in its reusable declaration, an assertion field, or a `C.29` representation element receives a `U.*` spelling even though its governing object is already known.
6. **Naming patterns are asked to do ontology.** F.5, F.8, F.18, or F.17 is used before the governed object has been recovered.

### E.24.UK:3 - Forces

| Force | Tension |
| --- | --- |
| Public mnemonic usefulness vs ontology truth | A `U.*` name can improve discovery; it can also advertise a false governed object. |
| Root stability vs dependent reuse | Some dependent distinctions deserve durable names but retain identity through one root settlement. |
| C.3 typed reasoning vs U-kind governance | `U.Kind` is an admitted meta-kind and C.3 kinds are its individuals; this does not give each such individual its own public `U.*` subject-kind name. `U.SubkindOf` is separately admitted as a same-individual dependent relation kind under `U.Relation`. Every other durable subject-kind proposal needs its own E.24.UK result. |
| Kernel parsimony vs expressive pattern language | FPF needs useful names, but new U-kinds are expensive and must not replace slots and relations. |
| Host and ToC structure vs prose nuance | A title, filename, heading or ToC row can present `U.*` as an admitted kind before the reader has access to a qualification in the prose. |

### E.24.UK:4 - Solution

Durable U-kind admission is a claim-bearing decision about one identified entity. The decision is neither a relation between a public name and a settlement nor a bundle of future members, rules, boundaries and uses. Select the decision's EntityOfConcern by the entry rule above; keep the proposed kind criterion, extent, spelling, and use-enabling claims in its ClaimGraph.

Record the decision in a DRR or another claim-bearing episteme under `E.9`. For formal admission, establish what made it effective under `E.24:4`. A separate project-side relation occurrence is identified under its own rule.

Use the one `E24FamilySettlementDecision` in `E.24:4.0a`. The table locates its U-kind fields. They belong to that decision and follow all its requirements.

| Practitioner question | Exact place in the shared decision |
| --- | --- |
| What is being decided, and under which scheme? | `DecisionEpistemeIdentity`, including the independently identified pre-judgment EntityOfConcern, its identity governor, and the effective ReferenceScheme |
| Which practical use needs a visible result? | `CandidateInputs.ReceivingUseAndVisibleResult` |
| What subject and identity rule are already current? | `PrimaryGovernedSubjectKind` and `SubjectIdentityConstitutionOrRecognitionRule` |
| What durable kind is proposed? | `ProposedDurableUKindIfAny`, including governed individuals, membership rule and scheme, intended extent and non-member boundary (a close non-member where available), plus the root-inclusion or exact identity-dependence rule when that branch needs one |
| What public spelling is proposed, if any? | `CandidatePublicSpellingIfAny`; it remains naming pressure, not admission evidence |
| What existing rule already covers the need? | `ExistingGovernorAndNonDuplicationResult` |
| Which relations and declarations does the receiving use consume? | `MinimalGovernedRelationSet`, `IdentityBearingDirectRelationIfSelected`, and `ReusableDeclarationsActuallyConsumed`; inactive entries are omitted only from the display, never from the underlying decision when they are required |
| Who will rely on the result, and where does it stop? | `NamedDependentPatternReliance`, `NonUseBoundary`, and `ReopenCondition` |
| What was decided? | `Outputs.UKindAdmissionResult`, including the result reference, one of the six dispositions, subject-pattern locator, positive membership-and-extent result when current, branch-specific result, and non-use/reopen boundary |
| Is additional durable ontic coordination needed? | `Outputs.OntologyDispositionResult` records direct use, bounded coordination, a durable ontic that the use needs, or an unresolved stop with its reason and missing grounds. `U-kind-only` may cite a needed accepted ontic or explicitly conclude that no additional ontic is needed; `atomic ontic-plus-U-kind` creates sibling outputs only when both are independently needed. |

A short view is valid only when every displayed answer resolves back to that one shared decision. An inactive field may disappear from the view; a required field may not disappear from the decision.

The `UKindAdmissionResultRef` identifies the result, not the decision episteme. In an atomic decision, both results remain provisional while a required branch is unresolved. Neither supplies evidence for the other.

The shared decision selects exactly one positive form—`root`, `same-individual-dependent`, or `identity-dependent`—or one non-admission exit—`reuse`, `local-kind`, or `reject`. Every positive result cites its durable membership rule and scheme. Same-individual dependence also states the root and the implication to root membership for the same individual. Identity dependence instead cites an already governed relation to a distinct root-kind individual plus every discriminator. The three non-admission exits cite the exact reused kind, local C.3.2 declaration, or recovered non-kind object.

A public Tech label follows the accepted result through F.18 and F.17. The spelling can serve as a search term but supplies neither membership nor extent. The decision, its output result, the proposed or admitted kind, and individuals classified by that kind remain different objects.

#### E.24.UK:4.1 - Positive Test For A Durable U-kind

Test a proposed new durable U-kind against these eight conditions. It may receive `root`, `same-individual-dependent`, or `identity-dependent` only if all eight hold:

1. **Governed individuals.** The candidate classifies independently identified governed individuals. Source expressions, declaration fields, table columns, reference suffixes, publication forms, and mathematical representation elements supply no such identity or kind admission merely by labeling or representing them.
2. **Stable identity or membership.** Cite an identity, grounding, recognition, or membership rule that reidentifies individuals and determines whether they enter the intended extent. The rule can stay fixed while an individual enters or leaves its extension as its state or the declared slice changes (C.3.2).
3. **Reviewable witness.** Cite the direct operational test. For a relation-kind candidate, cite the pattern passage that defines the relation; that passage must state participant meanings, obtaining, applicability, and occurrence identity. If no current direct relation closes the claim, an `A.6.RCD` application may record a derived or primitive candidate with a proposed direct subject settlement; its local-claim and predicate-definition exits are not kind witnesses. Every other candidate cites its direct constructive, classificatory, or membership test. A signature, row, declaration, or mathematical trace counts only when its declaration or defining rule states the correspondence to the governed individuals.
4. **Action-facing need.** FPF users need to state, compare, constrain, transform, or otherwise reason about those individuals under this kind; a wording preference alone does not qualify.
5. **Non-duplication.** Existing U-kinds, direct relations, declaration SlotKinds, local C.3 kinds, and selected structures cannot preserve the needed distinction without this durable kind.
6. **Defining locus.** One primary rule passage or accepted governed source set states the kind's identity or membership, intended extent, admissible use, and non-use boundary.
7. **Shared E.24-family settlement.** Fill `E.24:4.0a` with the subject kind and identity rule, a minimal set of governed relations sufficient for the named uses (§4 of E.24), any direct relation that the subject’s identity predicate selects as identity-bearing (including its defined participants and occurrence-identity rule), the declarations the receiving use reuses, direct defining or testing rules, receiving use, and non-use and reopen boundaries. Also cite the durable-membership rule and scheme, the same-individual inclusion law or identity-dependence relation when applicable, and the exact result references. Record whether the receiving use needs an additional durable ontic.

   If direct rules suffice, return the direct-use or bounded-coordination disposition and no new ontic result. Only when both new outputs are independently needed does an atomic co-decision return separate outputs on independent grounds. Both remain provisional while a required branch is unresolved.
8. **By-value dependence.** Current or selected downstream uses cite the kind by value rather than only repeating its label.

An unestablished required condition leaves positive admission unresolved. When the available basis establishes a non-admission exit, select `reuse` if an admitted durable kind already covers the distinction, `local-kind` if bounded C.3.2 classification is sufficient, or `reject` if no classification result is needed for the receiving use.

A failed positive test alone supplies none of those results. Recover the direct relation, declaration component, selected structure, episteme, publication form, representation element, or source wording that carries the current claim. Only after disposition is settled may an author apply F.8, F.5, and F.18 naming criteria and constitute any public F.17 row.

#### E.24.UK:4.2 - Six Admission Dispositions

The typed `AdmissionDisposition` has exactly six values:

1. **`root`.** The candidate classifies individuals identified by one cited identity or membership rule whose extent and recognition conditions are explicit.
2. **`same-individual-dependent`.** The candidate classifies individuals already admitted under one root U-kind. The root pattern keeps individual identity; the dependent pattern adds a stable membership condition and an action-facing use. The accepted settlement also states the implication: if that same individual satisfies the dependent condition, it is a member of the named root kind.
3. **`identity-dependent`.** The candidate classifies a distinct individual whose identity cannot be stated without one named root-kind individual. The exact dependence relation between those two individuals and every additional discriminator must already have a defining rule. A holder or root reference without that relation does not close admission.
4. **`reuse`.** The needed individuals and distinction are already covered by one admitted durable U-kind. Reuse that kind and its cited identity or membership rule; do not admit a duplicate root or dependent kind.
5. **`local-kind`.** Record this non-admission exit only with one current C.3.2 declaration through `LocalKindDeclarationRef`. The distinction remains local under the C.3 family and does not become a root or dependent durable U-kind; E.24.UK does not restate the declaration's internal mechanics.
6. **`reject`.** The receiving use requires no durable or local classification result. Keep the exact relation, declaration component, selected structure, episteme, publication object, representation element, or source wording that carries the claim. When the receiving use needs only a statement of participation, use Plain relation-defined wording. When it needs classification by that participation, test the C.3.2 local-kind route before considering durable admission.

Only `root`, `same-individual-dependent`, and `identity-dependent` admit the candidate as a durable U-kind. `reuse`, `local-kind`, and `reject` are distinct exits, not weakened dependent admissions.

Read kind, individual, dependence, and part separately:

- `U.WorkPlan` is a kind name. `MaintenancePlan_Q3` is one individual that may be classified by that kind. The name is not the plan individual, and neither is a declaration slot or record field.
- Same-individual dependence adds membership, not another object. C.2.1 first identifies `MaintenancePlan_Q3` as one `U.Episteme`; when A.15.2's plan-membership predicate holds, that same episteme is also a `U.WorkPlan`. No second plan individual and no parthood claim follow.
- Identity dependence concerns two distinct individuals joined by a governed relation that contributes to one individual's identity. A proposed capability individual distinct from its holder would need that relation and a receiving use that requires its continuity. A.2.2 instead states qualified ability about the holder; a holder reference in that assertion supplies no second individual.
- Dependence does not imply parthood. Even if a capability-to-holder dependence relation is governed later, that fact alone does not make the capability a part or characteristic of the holder system. A parthood conclusion needs its own direct part relation under A.1 and that relation's obtaining rule.

When the contrast is kind versus instance, say **kind**, **individual**, **instance**, or **concrete governed object**, not bare **value**. Reserve slot-filler wording for actual declaration slots and record-field wording for records.

##### E.24.UK:4.2a - Durable Membership and C.3 Projection

Durable U-kind membership and C.3 classification remain distinct; C.3 relies on an admitted meta-kind. `E24UK-AR-UKIND-R5-01` admits `U.Kind`; its individuals are reusable intensional classification distinctions recovered through candidate domain, operative membership condition, intended member/non-member boundary, and continuity rule. A `KindSignature`, source or practice label, scheme, extension, assertion, or publication is not that kind individual.

For an independently identified candidate `x`, membership in an admitted durable subject kind `K` follows the direct predicate `M_K` under the accepted settlement. A C.3 `U.Kind` individual may declare or reuse that predicate for typed reasoning without admitting another public `U.*` kind. Use that predicate to determine membership. A row can report that a candidate already met the criterion. If membership begins with an authorized registration, establish that act under the rule to decide whether the candidate is now a member.

`E24UK-AR-USUBKINDOF-R5-01` separately admits `U.SubkindOf` as a same-individual dependent kind under `U.Relation`. Its individuals are the same relation occurrences already admitted under `U.Relation` whose exact ordered kind participants satisfy C.3.1's criterion-entailment branch or exhaustive deliberately closed-domain branch within declared applicability.

Scheme and signature editions qualify the obtaining test and assertion; they are not participants or occurrence-identity discriminators.

For any other `same-individual-dependent` admission, the settlement states `M_Kd(x) -> M_Kr(x)` and the same individual keeps root identity. For `identity-dependent`, the cited rule defines or constrains a two-place dependence relation from the distinct dependent individual to one exact root-kind individual and supplies every additional discriminator. A root reference alone closes neither form.

The recovered A.2.2 capability need takes the `reject` exit in section 4.2c: ordinary holder-ability claims remain usable without a second kind or an invented dependence relation.

`U.Structure` follows the accepted A.22 architecture instead. A.22 identifies one context-independent selected organization from four and only four discriminators: exact independently identified constituents, exact selected obtaining relation occurrences, exact constraints as applied, and one named selection-use frame. `E24UK-AR-USTRUCTURE-R12-01` records the root admission.

`BoundedModelUseStructure` and A.22's conditional crossing-analysis specialization are same-individual dependent predicates over already identified `U.Structure` individuals. The same structure individual keeps its A.22 identity; satisfying the corresponding A.22:4.1c condition adds the specialization and implies `U.Structure` membership. The bounded-model-use name has a current F.17 row.

For crossing analysis, identify the same `U.Structure` under A.22:4.1c. Its exact constituents include several independently identified `BoundedModelUseStructure` individuals. Its selected relations include exact crossings among those constituents that obtain under their own predicates. Establish the applied constraints and the frame for the named crossing-analysis use. An obtaining crossing can supply one of the selected relations. Membership belongs to the structure meeting all these conditions. The supplier-to-billing proposal in §5.0 supplies no such witness. The proposed public name remains pending under F.17.

An A.2.6 claim-scope value or membership fact affects the selection only when an exact applied constraint refers to it; that applied constraint, not the bare scope or membership outcome, occupies the third discriminator.

The three A.1.1 relation-kind designations consumed by the bounded-model-use test are current through `UTS.ModelApplicabilityRelation.FPFCore.2026-07-25`, `UTS.ModelUseRelation.FPFCore.2026-07-25`, and `UTS.ModelExpressionCoherenceRelation.FPFCore.2026-07-25`. Those F.17 rows publish only the names. A.1.1 defines each relation; the corresponding passage states its predicate, participants, obtaining condition, and occurrence-identity rule. A row, NameCard, matching token, or appearance in this registry makes no occurrence obtain and grants no `BoundedModelUseStructure` membership.


A project that needs bounded quantification may use an admitted `U.Kind` individual through C.3.2. If the kind's membership criterion cites an already governed durable subject-kind predicate, that projection neither admits another durable kind nor creates an automatic `U.SubkindOf` fact. A project-specific kind remains an individual of `U.Kind` without acquiring its own public `U.*` label; proposing such a label reopens E.24.UK for that subject kind.

##### E.24.UK:4.2b - Accepted Admission-Result Registry

Each `E24UK-AR-*` reference identifies one accepted `UKindAdmissionResult`, not the decision episteme that produced it. The registry indexes these results. The two R5 admission references resolve to their exact membership results in sections 4.2.2 and 4.2.3. The U.Kind ontology disposition is separate from its retained root admission. The bootstrap resolves to `E24-CO-UONTIC-BOOT-01` and sibling result `E24-OS-UONTIC-BOOT-01`.

A row marked `RG` is a reconstructed by-value result whose exact subject-pattern passage and this row together state the disposition, membership test, reliance, and boundary. It records a reconstruction, without claiming that a new shared decision was made. No result reference gains a second result by appending a suffix.

Each R5 or bootstrap result is a C.2.1 episteme about the pre-judgment subject construct. Its own ClaimGraph states the exact shared decision reference, disposition, membership or identity basis, subject-pattern locator, branch result, reliance, and non-use/reopen boundary under `FPFCoreReferenceScheme`. An `RG` result instead uses the reconstructed basis stated above and carries no fabricated shared-decision or sibling-output reference. The decision episteme has its own ClaimGraph and identity. A consumer relies on the result reference and follows it to the decision when it needs common inputs or decision mode.

`RG` means reconstructed and grandfathered. Rely on the result identified by the reference. The row wording alone cannot support that reliance.

Reopen a row if its direct membership or identity predicate, intended extent or named reliance, nearest non-use boundary, or shared E.24 settlement law changes; carrier, layout, and spelling changes alone do not reopen it.

`E24-CO-UONTIC-BOOT-01` takes the E.24 source construct, shared settlement rule, receiving use, and non-use boundary without presupposing `U.Ontic`. It returns `E24-OS-UONTIC-BOOT-01` and `E24UK-AR-UONTIC-BOOT-01`; neither the schema, pattern, decision, nor kind thereby becomes an ontology-unit individual.

| Result | U-kind and disposition | Subject pattern and decisive test | Named reliance; nearest non-member |
| --- | --- | --- | --- |
| `E24UK-AR-UENTITY-RG-01` | `U.Entity`; `root`, RG | `A.1:4.1`; individuable and referenceable | all subject-pattern references; an individuable, referenceable label or row can itself be the entity under concern; its represented object requires independent identification |
| `E24UK-AR-UHOLON-RG-01` | `U.Holon`; `root`, RG | `A.1:4.2`; six-part constructive holon criterion | recognition of the four root holon kinds; a collection or part list is not a holon by form |
| `E24UK-AR-UONTIC-BOOT-01` | `U.Ontic`; `root`, bootstrap | `E.24:4` plus `E24-OS-UONTIC-BOOT-01`; connected action-facing ontology unit | E.24-family and dependent ontology reuse; a topic cluster, form, or registry row is not the unit |
| `E24UK-AR-USYSTEM-RG-01` | `U.System`; `root`, RG | `A.1:4.4`; constructively recognized acting holon | A.2 and A.15; a local system-role kind, system-role-assignment occurrence, relation-participant position, declaration or representation position, Method, capability record, work record, or ordinary organizational title is not a System by that fact alone |
| `E24UK-AR-UEPISTEME-RG-01` | `U.Episteme`; `root`, RG | `C.2.1:4.1`; ClaimGraph, EntityOfConcern, and scheme constitute one episteme | A.3.2, A.15.2, E.17.0, and this registry; carrier, publication, or view use adds no second identity |
| `E24UK-AR-USIGNATURE-RG-01` | `U.Signature`, `same-individual-dependent` under `U.Episteme`, RG | `A.6.0:4.1` applies to the same episteme. Its interpreted content declares subject and value kinds, reusable vocabulary, laws, applicability and required dependencies | A.6.0 profiles and A.6.1 reuse the declaration. A vocabulary list alone supplies no laws or applicability. |
| `E24UK-AR-UMECHANISM-RG-01` | `U.Mechanism`, `same-individual-dependent` under `U.Episteme` through `U.Signature`, RG | `A.6.1:4.1–4.3` requires that same signature to declare the operation family, typed arguments and results, application and binding rules, laws, admission conditions and applicability | A.6.7 and E.20 need operation semantics. A signature giving postulates alone lacks those semantics. |
| `E24UK-AR-UMETHOD-RG-01` | `U.Method`; `root`, RG | `A.3.1:4`; one semantic way of doing | method-description and enactment uses; a description, plan, or dated work occurrence is not the method |
| `E24UK-AR-UWORK-RG-01` | `U.Work`; `root`, RG | `A.15.1:4`; one dated performed occurrence | A.15 and P2W; a plan, log, result, delivery, or effect is not the Work occurrence |
| `E24UK-AR-UTRANSFORMATION-RG-01` | `U.Transformation`; `root`, RG | `A.3.4:4`; one grounded actual bounded change | transformation and production uses; a planned, modeled, asserted, or represented change is not actual change |
| `E24UK-AR-URELATION-R11-01` | `U.Relation`; `root`, reconstructed | `A.6.REL:4` plus the direct relation pattern; obtaining occurrence with identity rule | occurrence-bearing epistemes and relations; predicate, assertion, designator, tuple, or edge is not the occurrence |
| `E24UK-AR-UKIND-R5-01` | `U.Kind`; `root`, R5 | `C.3:4` and `C.3.1:4–6`; one reusable intensional classification distinction recovered through candidate domain, operative membership condition, intended member/non-member boundary and continuity rule; section 4.2.2 retains this admission independently of the additional-ontic question | C.3 typed reasoning and durable kind settlement; a `KindSignature`, locality, scheme, current extension, label, assertion or publication is not the kind individual |
| `E24UK-AR-USUBKINDOF-R5-01` | `U.SubkindOf`; `same-individual-dependent` under `U.Relation`, R5 | `C.3.1:4.1`, through atomic decision `E24-CO-USUBKINDOF-R5-01` and sibling ontic result `E24-OS-USUBKINDOF-R5-01`; for the ordered `U.Kind` participants, establish that the first criterion implies the second within common applicability or that every first-kind member in a deliberately closed finite domain also meets the second criterion | subkind comparison and typed compatibility; mutual inclusion establishes both directions within that scope and leaves kind identity separate. A hierarchy edge, sample, assertion, scheme/signature edition or source boundary alone establishes neither inclusion nor identity |
| `E24UK-AR-USTRUCTURE-R12-01` | `U.Structure`; `root`, R1.2 | `A.22:4.1`; one selected organization identified only by exact constituents, selected obtaining relation occurrences, applied constraints, and one named selection-use frame | selected-structure and specialization uses; context, label, system, team, subsystem, method, work, result, description, view, representation, publication, or use alone is not the structure |
| `E24UK-AR-BMUS-R12-01` | `BoundedModelUseStructure`; `same-individual-dependent` under `U.Structure`, R1.2 | `A.22:4.1c` with `A.1.1` and `A.2.6`; the same already identified structure is selected over one exact model episteme, exact admitted model-use holons, and the required obtaining A.1.1 relation occurrences under applied constraints for the named bounded-model-use frame | bounded model-use reasoning; a bounded-context or model-use label, model episteme, team, subsystem, scope, description, view, graph, table, or publication alone grants no membership |
| `E24UK-AR-A22-CROSSING-RULE-R12-01` | A.22 conditional crossing-analysis specialization, `same-individual-dependent` rule under `U.Structure`, R1.2, public term pending | `A.22:4.1c`. The same independently identified structure has several established bounded model-use structures as exact constituents, selected obtaining crossings among them, applied constraints and a frame for the named crossing-analysis use. | The supplier-to-billing proposal supplies no positive witness. A different qualifying structure can satisfy the rule. A context-map label, mapping Method or Work, view, diagram, publication, shared participant or selected use alone supplies none. A public name needs its own F.17 grounds. |
| `E24UK-AR-UABDUCTIVEPROMPT-QI-01` | `U.AbductivePrompt`; `same-individual-dependent` under `U.Episteme` | `B.5.2.0:4.2.1–4.2.2`; the same C.2.1 episteme concerns one recoverable explanatory question and records species, scope and motivating provenance while leaving rival answers open; membership implies `U.Episteme` for that individual. Decision `E24-CO-UABDUCTIVEPROMPT-QI-01` retains direct subject-pattern use without an additional ontic. | B.5.2 entry and return, A.16 next-use admission, and A.16.0 trajectory references; an unfilled form, unstable cue or settled-answer account fails membership. Historical membership supplies no current entry permission. |
| `E24UK-AR-UWORKPLAN-RG-01` | `U.WorkPlan`; `same-individual-dependent` under `U.Episteme`, RG | `A.15.2:4`; intended-work membership plus root inclusion | planning and readiness; a calendar image, possible work, method description, or performed Work is not a WorkPlan |
| `E24UK-AR-USYSTEMROLEASSIGNMENT-RPR-01` | `U.SystemRoleAssignment`; `same-individual-dependent` under `U.Relation`, RPR | `A.2.1:4`; the same identified relation occurrence has family membership through one declared assignment species. That species declares `HolderSystemSlot`, a declaration-local assigned-kind slot limited to one local system-role kind, its own predicate and applicability, maximal uninterrupted occurrence identity, and every commission, position, installation, or other participant on which its identity depends. Membership implies `U.Relation` for that same occurrence. | attribution and work-facing assignment use; the family has no permissive binary root signature, and a stronger species is not a generic holder-kind occurrence plus another occurrence. A holder-kind pair, interval, assertion, responsibility claim, or generic `U.Kind` domain is not an assignment occurrence. |
| `E24UK-AR-UMETHODDESCRIPTION-RG-01` | `U.MethodDescription`; `same-individual-dependent` under `U.Episteme`, RG | `A.3.2:4`; one admitted `U.Method` is the EntityOfConcern and at least one substantive claim concerns that method as a way of doing | method use and planning; mention, metadata, approval, publication, or representation is not membership |
| `E24UK-AR-UVIEWPOINT-RG-01` | `U.Viewpoint`; `same-individual-dependent` under `U.Episteme`, RG | `E.17.0:4`; fixed viewpoint-convention membership claims | E.17.0; an identifier, reference, describing use, selected viewpoint, carrier, or structure does not grant membership |
| `E24UK-AR-UVIEW-RG-01` | `U.View`; `same-individual-dependent` under `U.Episteme`, RG | `E.17.0:4`; `EpistemeViewpointConformanceRelation(E,P)` obtains | E.17.0 and A.6.3; authoring, rendering, query execution, or publication does not grant membership |

##### E.24.UK:4.2c - Open Prerequisites, Blocked Candidates, and Non-admission Results

When the shared decision encounters a public kind name without a resolvable accepted admission result, keep any reliance on durable membership open. Use a direct definition or an adequate C.3 classification where that suffices. A new admission cannot assume that the named kind has already been accepted.

C.2.1:4.1.1 explains how to obtain claim content in writing, recover its effective interpretation and compare exact values. That may suffice without classifying all possible constituents. For the receiving ranges stated there, C.2.1:4.1.2 supplies the positive C.3 declarations `EpistemeInterpretationScheme` and `NonemptyClaimContent`. C.2.1:4.2.6 supplies exact constituent designations and their resolution without admitting another RefKind.

A receiver needing a different membership or substitution distinction must state its candidate domain and criterion under C.3.2. A reusable typed relation declaration must supply the independently governed ValueKinds required by A.6.5. ByValue is a designation mode. It does not waive either condition when that condition applies to the use.

| Exact result or blocker reference | Current disposition | Exact missing or closing basis |
| --- | --- | --- |
| `E24UK-OPEN-UREFERENCESCHEME-01` | `U.ReferenceScheme` prerequisite unsettled | C.2.1 governs precise use and comparison of effective interpretation rules; its :4.1.2 `EpistemeInterpretationScheme` declaration supplies the bounded C.3 range used by the named relation and mechanism interfaces. F.18 uses the concrete `FPFCoreReferenceScheme`. A general public classification still needs a demonstrated receiving need, a defined candidate range with identity and membership criteria, member/non-member and non-use boundaries, and an accepted admission result. A document describing rules is not automatically an instance of that proposed kind. |
| `E24UK-OPEN-UCLAIMGRAPH-01` | `U.ClaimGraph` prerequisite unsettled | C.2.1 governs exact semantic content and distinguishes it from its graph expression and an episteme about it; its :4.1.2 `NonemptyClaimContent` declaration supplies the bounded C.3 range used by the R7/R8 predicates. General public typed reuse still needs a demonstrated classification need, a defined candidate range with identity and membership criteria, member/non-member and non-use boundaries, and a direct kind settlement with an accepted admission result. An endpoint episteme class supplies none of those constituent-kind grounds. |
| `E24UK-OPEN-UMEASURE-01` | `U.Measure` public-kind admission unsettled | C.16:5.5.1 supplies the positive C.3 `ReadingContent` range for USCM, ULSAM and CPM, distinguishing interpreted attribution, Coordinate, result episteme and actual measurement grounds. These uses need that range, not an additional universal kind. Any broader public-kind proposal still needs its own candidate domain, membership, identity, non-duplication grounds and accepted admission result. |
| `E24UK-OPEN-UCHARACTERISTICSPACE-01` | `U.CharacteristicSpace` public-kind admission unsettled | A.19:5.1.1.1 supplies independently identified spaces and the positive C.3 `DeclaredCharacteristicSpace` range for UNM/UINDM and receivers requiring that same criterion. Direct construction and this typed range remain usable. A public spelling or description edition supplies no further kind admission; a different receiving classification requires its own criterion and grounds. |
| `E24UK-NAR-LANGUAGE-01` | `U.Language`; `local-kind` | E.5.2.L:4.3 `LanguageKindDeclaration` classifies independently identified conventional systems by repertoire and formation conventions. E.5.2.L:4.1–4.2 supplies the direct rules and member identity. |
| `E24UK-NAR-REPRESENTATIONLANGUAGE-01` | `U.RepresentationLanguage`; `local-kind` | E.5.2.L:4.3 `RepresentationLanguageKindDeclaration` adds licensed readings for the same language. A.6.2 and C.16.Q use `U.EntityRef` values whose referents satisfy this criterion, retaining their binding, endpoint and selected-expression qualifications. |
| `E24UK-NAR-REFERENCELANGUAGE-01` | `U.ReferenceLanguage`; `local-kind` | E.5.2.L:4.3 `ReferenceLanguageKindDeclaration` adds complete-entry designation under resolution conventions. C.30.AD.BA may use these criteria when comparing languages or finish a one-code use from the needed rule and assignment by value. |
| `E24UK-NAR-U-CAPABILITY-01` | `U.Capability`; `reject` | A.2.2 planning, promise, fit and development uses require a holder System and qualified ability claims, not another individual or classificatory distinction. Use `U.System` and C.2.1 epistemes when an assertion needs an identified account. |
| `E24UK-NAR-LSMT-01` | `U.LanguageStateMoveTrajectory`; `reject` | A.16.0 needs an ordinary C.2.1 history account and an E.24.PUB expression/publication form. The recovered branch, loss, lineage and responsibility uses require no additional individual or durable classification. |
| `E24UK-NAR-AIPR-01` | `U.ActionInvitationPrecisionRestoration`; `reject` | A.6.A governs a precision-restoration move; the title admits no further kind, and any exact relation claim still needs its direct obtaining predicate and identity rule |
| `E24UK-NAR-EPUB-01` | `U.EpistemePublication`; `reject` | for an availability claim such as the one in §5.0, C.2.1 identity and the exact E.24.PUB participation claim suffice; no additional classification is needed. A receiving classification use is assessed separately under C.3.2 and the admission tree. |

These three language dispositions retain the same independently identified systems and formation, interpretation and reference predicates that the proposed public kinds would classify. The receiving comparisons use those identities and predicates; no further classification consequence is needed. Their ontology disposition is `subject-pattern-use`: apply E.5.2.L directly. No additional LanguageOntic or positive public-kind admission follows from these results.

E.24 may coordinate exact constitution and dependent relation rules in `EpistemeOntic` while the two constituent-kind proposals, `U.ReferenceScheme` and `U.ClaimGraph`, remain open. Its positive basis is the shared identity and the named cross-pattern dependencies, subject to E.24's participant-identification and predicate tests. That coordination admits neither proposed constituent kind and does not complete a typed interface whose required range is missing.

Generic `reuse` and `local-kind` are decision exits, not accepted example results. Close `reuse` only with a `ReusedUKindRef` that resolves to this registry; close `local-kind` only with one current C.3.2 `LocalKindDeclarationRef`. If either reference is absent, keep the candidate unsettled.

Use the disposition to decide how to repair each use of the name. Method-description claims retain `U.MethodDescription`; exact viewpoint and view claims retain `U.Viewpoint` and `U.View` only under E.17.0 membership.

For the availability-only use covered by `E24UK-NAR-EPUB-01`, recover the selected `U.Episteme`, obtaining `EpistemePublicationRelation` occurrence, particular expression, optional reusable form or independently identified carrier that the claim concerns. When a source use instead requires classification by publication participation, preserve that need and follow the admission tree in section 4.3.

Here `dependent` describes how admission and identity are related. It does not apply merely because something is named in a record, participates in a relation, or qualifies the interpretation of an episteme.

##### E.24.UK:4.2.1 - Accepted Root Settlement For `U.Relation`

FPF has already admitted `U.Relation`; project users do not repeat this ontology decision. The root kind classifies individuable obtaining relation occurrences. A direct relation can obtain before a system individuates, names, describes, or references one occurrence, but admission under this root requires the direct relation pattern to supply an occurrence-identity rule.

| Admission condition | `U.Relation` settlement by value |
|---|---|
| governed individuals | the extent contains exactly those obtaining relation occurrences for which a direct relation pattern supplies an occurrence-identity rule |
| stable identity or membership | A.6.REL supplies the common discipline, and each exact direct relation pattern states how one occurrence is reidentified and distinguished from another. Participant identity, maximal continuous obtaining, constituting work, or another domain discriminator is used only when that defining passage selects it. |
| reviewable witness | `A.6.REL` supplies the common occurrence discipline; the direct relation pattern supplies relation-participant meanings, the obtaining condition, and the relation-specific identity rule |
| action-facing need | comparisons, qualifications, change claims, nested relations, and receiving direct relations can depend on one occurrence being distinguishable from another |
| non-duplication | relation-kind-specific assertions do not provide one common kind for a relation occurrence used as the EntityOfConcern of an episteme or as a participant of another direct relation |
| direct governing locus | `A.6.REL` governs the root occurrence distinction and progressive individuation; each direct relation pattern defines or constrains whether its relation obtains and how its occurrences are identified |
| shared E.24-family settlement | `E24UK-AR-URELATION-R11-01` is the accepted reconstructed root result. This by-value settlement records primary subject kind `U.Relation`, A.6.REL plus each needed direct relation pattern as the minimal rule set, named receiving reliance, and the non-use boundary below. `IdentityBearingDirectRelationIfSelected = none`: admission invents no relation among the `U.Relation` kind, a relation kind, or another relation occurrence. Because this result predates separate output identifiers, the registry does not fabricate an `OnticSettlementResult` suffix. Reopen it using the current shared schema if a receiving use requires a separately identified ontic output. |
| by-value dependence | A.1 part-relation admission, relation-occurrence descriptions, and direct relations whose participant kind admits `U.Relation` rely on this root by value |

The admission does not force explicit materialization of every obtaining relation. Ordinary engineering prose can stop at the direct relation sentence. A system performs explicit-individuation work only when a named receiving episteme, direct relation, or operation-application assertion depends on occurrence identity. The accepted Tech label `U.Relation` is governed separately through its F.18 NameCard; the label does not establish the extent.

Apply the positive extent rule before classifying a nearby object. Predicate content is a rule. An assertion or occurrence description is a C.2.1 episteme. F.18 governs a designator or reference, and E.24.PUB governs a reusable form. A row, graph edge or diagram element retains its interpretation under the applicable subject-description or representation rule.

Use C.29 for an unresolved mathematical representation, transfer or reliance question and A.6.3.RT for a representation transition. The rule, episteme, designator, reference, form and representation remain distinct from the obtaining occurrence. Connect the object under consideration to the occurrence only through its explicit assertion, description, designation, reference, publication, or representation relation.

An individuable publication-relation occurrence is a `U.Relation` when E.24.PUB defines that relation and states its obtaining and identity conditions. A row that represents the occurrence remains a representation element. Reidentify the current object by the rule that defines or tests it instead of inferring membership from words such as relation, edge, link, record, or reference.

##### E.24.UK:4.2.2 - Accepted Root Settlement for `U.Kind`

`E24UK-AR-UKIND-R5-01` admits the root `U.Kind`. Its individuals are reusable intensional classification distinctions, identified through the C.3/C.3.1 candidate domain, operative membership condition, intended member/non-member boundary and continuity rule under `FPFCoreReferenceScheme`. A signature, source label, scheme, current extension, assertion or publication is not the kind individual. Existing individual subject kinds do not supply this cross-pattern meta-kind.

The root membership result is sufficient for recognizing such kind individuals. It does not require another durable ontology unit. C.3.1 comparison independently uses exact kind identities and the `U.SubkindOf` predicate; C.3.2 classification independently uses its admissibility and membership rules. Those receiving uses cite their direct rules without deriving them from an empty relation set. If several already defined claims must be read together for a bounded task, a C.2.1 episteme may coordinate them without becoming a durable ontic.

For these receiving uses, `E24-CO-UKIND-R19-01` selects `subject-pattern-use`: apply the direct rules above without an additional durable ontic.

For example, C.3.1 can establish `CoolingPumpKind` as a subkind of `PumpKind` when the aligned cooling-pump criterion entails the pump criterion. An extension sample alone cannot do so. C.3.2 can classify an admissible Pump #14 under its declaration and slice; a missing cooling-performance fact yields `unknown` if the other evidence leaves membership open, while an out-of-domain request is `not-applicable` before classification. Neither result needs a new ontology unit. A project-specific kind remains an individual of `U.Kind` without gaining its own durable public `U.*` name.

Reopen the additional-ontic question when a named dependent use requires persistent nonduplicative coordination beyond those direct rules and supplies a stable subject and positive contribution. Neither admitting the root nor adding `SubkindOf` merely because it is nearby establishes that need. E.24's positive `EpistemeOntic` case retains its independently justified constitution and neighboring-relation coordination.

##### E.24.UK:4.2.3 - Accepted Same-individual Dependent Settlement for `U.SubkindOf`

At the decision's entry, its subject was the unsettled C.3.1 proposal for an ordered kind-participant relation. The decision did not presuppose `U.SubkindOf`. The accepted relation occurrence keeps its `U.Relation` identity and gains the dependent membership only when C.3.1's obtaining rule holds.

| Shared field | Exact value |
| --- | --- |
| decision identity | `E24-CO-USUBKINDOF-R5-01`; C.2.1 identifies this decision episteme by its own ClaimGraph, EntityOfConcern, and scheme. Its EntityOfConcern is the exact pre-judgment source construct at C.3.1:4.1–6, identified before admission by that located passage and its participant, obtaining, applicability, and occurrence-identity content. The decision ClaimGraph is the common-input and output claims in this section; its scheme is `FPFCoreReferenceScheme`. |
| receiving use and visible result | typed compatibility, monotonic classification use, bridge order-preservation claims, and declaration constraints need an exact obtaining relation rather than a hierarchy edge or assertion |
| primary subject and rule | admitted root subject kind `U.Relation`; the ordered narrower and broader participants are exact `U.Kind` individuals admitted through `E24UK-AR-UKIND-R5-01`. C.3.1 defines criterion-entailment or exhaustive deliberately closed-domain obtaining, declared applicability, and participant-determined occurrence identity. |
| candidate public spelling | `U.SubkindOf`; this is naming pressure carried by the decision, not admission evidence |
| proposed durable kind | `U.SubkindOf`; governed individuals are the same obtaining relation occurrences already under `U.Relation`; membership uses the C.3.1 rule under `FPFCoreReferenceScheme`, and every positive member is that same root relation occurrence |
| existing coverage | root `U.Relation` supplies common occurrence identity but not the narrower/broader predicate; a hierarchy edge, implication expression, current extension, sample, assertion, scheme/signature edition, or `KindBridge` does not supply the obtaining occurrence |
| minimal relation set | direct kind candidate `U.SubkindOf`; participant meanings are exact narrower and broader `U.Kind` individuals; obtaining and occurrence identity are stated in C.3.1:4.1–6; direct governor C.3.1; enabled uses are the receiving uses above |
| other inputs | `IdentityBearingDirectRelationIfSelected = none`; the candidate relation is the governed subject, not an extra edge that identifies the ontology unit. No reusable `RelationSignature` is consumed. |
| reliance and boundary | C.3.1–C.3.4 rely on the exact occurrence; reopen when participant meanings, obtaining branch, applicability, occurrence identity, root inclusion, named reliance, or shared settlement law changes |
| ontology output | `E24-OS-USUBKINDOF-R5-01`, an `OnticSettlementResult` selecting the C.3.1 subkind-reasoning ontology unit through local exact ref `C3SubkindReasoningOntic.R5` (not a public Tech label), primary subject kind `U.Relation`, the C.3.1 direct rule, the one-relation minimal set above, named reliance, and the same non-use/reopen boundary |
| admission output | `E24UK-AR-USUBKINDOF-R5-01`, a `UKindAdmissionResult` with `AdmissionDisposition = same-individual-dependent`, `SubjectPatternLocator = C.3.1`, membership-and-extent result `C.3.1:4.1–6`, root inclusion through `E24UK-AR-URELATION-R11-01`, and `BranchSpecificResultRef = E24-OS-USUBKINDOF-R5-01` |
| decision mode | `atomic ontic-plus-U-kind`; both outputs are evaluated from these common inputs and accepted together |

The decision and its two outputs are three distinct C.2.1 epistemes. Each output has the same pre-judgment source construct as EntityOfConcern, its own ClaimGraph consisting of the applicable output claims above plus the exact decision reference, and `FPFCoreReferenceScheme`. The sibling ontic result is recorded for navigation, not used as prior evidence. Scheme and signature editions qualify interpretation, applicability, and assertions; they are neither participants nor occurrence-identity discriminators.

#### E.24.UK:4.3 - Practitioner-first Admission Tree

1. **Recover the candidates and criterion.** Begin with the question, decision or other work the classification is to support. Classification itself may be the requested result. If you are to devise a criterion, trace what the user expects membership to warrant back to the conditions needed for that conclusion. Try varying a condition to find where the conclusion would fail. Try the identified conditions together. Ask whether they would admit cases where the conclusion fails or exclude cases meant to qualify, including cases that warrant the same conclusion on different grounds. Revise the proposal and check it over the intended range. Keep it distinct from an established rule. Identify the decision subject, any individuals to classify and any further inference that depends on membership. An accepted criterion and suitable evidence can settle the classification before a future classifier is named. Establish who originated the criterion, who applied it or who admitted it when that contribution is at issue. If several classifications are used together, establish the relationship required by that inference. When the use needs classification, identify the candidate individuals, stable membership or identity rule, intended extent and non-member boundary. Where possible, retain a feature shared with members and violate a necessary condition within the candidate domain. Show what excludes that candidate. If every admissible candidate qualifies, establish this from the rule and say where the rule ceases to apply. Missing evidence can leave membership open. For a relation kind, use the rule that defines its participant meanings, obtaining, applicability, and occurrence identity, and cite the PatternID that locates that rule; an `A.6.RCD` application may record a derived or primitive candidate only with a proposed direct subject settlement. If the decision subject cannot be identified, keep the inquiry open. If classification is needed but its criterion is missing, the inquiry also stays open. A positively identified use that needs no classification can instead support `reject` under step 6.
2. **Try an admitted durable kind.** If one accepted result already preserves those individuals, the criterion, extent, boundary, and use, record `reuse` through that result and stop.
3. **Try bounded classification.** If bounded classification supplies the required judgement or quantification, identify or make the C.3.2 declaration that supplies its criterion and record `local-kind` for that use. When another practice needs to rely on it, establish whether that criterion applies there, or which correspondence permits the intended inference. Several practices can share a local criterion. Different criteria can also serve them when the relationship between the resulting judgements is sufficient. Hold the local classifications and permitted correspondences fixed. Could the requested judgement still differ? If so, identify the distinction they fail to carry and test whether a bounded repair would supply it. If the judgement follows throughout the required range, use that reasoning directly.
4. **Test the need for a new durable kind.** Proceed to positive admission only when repeated cross-pattern use needs one stable membership law that existing durable kinds and direct relations cannot preserve. Run the eight tests and name each downstream question, its defining or testing rule, and the PatternID that locates that rule.
5. **Choose the positive form.** First ask whether the added predicate applies to the very same individual of an admitted root. Use `root` for individuals with their own independent identity rule, `same-individual-dependent` when one root individual gains an additional stable membership predicate and inclusion law, or `identity-dependent` when a distinct individual has an already governed dependence relation to one root individual plus all discriminators.

   Fill the shared E.24-family decision and separately test the need for additional durable coordination. Direct-rule sufficiency permits positive kind admission with an explicit no-additional-ontic conclusion; use atomic co-decision only when both new outputs are needed.

   Apply A.11 and A.8 when kernel status is claimed. A fresh kernel proposal supplies A.8 with the independent candidate inputs of the shared decision; its projection finding contributes to that decision before step 6. An already admitted kind uses its applicable accepted result when its kernel placement is reconsidered.
6. **Close or leave unresolved, then name.** When the selected form passes every condition, record the supported disposition. For a claim of effective admission, use the decision and authority required under `E.24:4`. A missing branch law or fact leaves admission unresolved. Use `reject` only when no classification result is needed for the receiving use, and recover the non-kind object under the rule that defines or tests it. Only after one disposition and governed object are stable may F.8, F.5, F.18, or F.17 expose a public name.

The PatternID locates the applicable rule content. C.3 states the membership and continuity rules for kinds. A.6.REL states the common relation-occurrence discipline. Each direct relation pattern states participant meanings, obtaining, applicability, and occurrence identity. A.6.0/A.6.5 define reusable declarations. E.24 defines ontic-settlement predicates. F.8/F.5/F.18/F.17 constrain names after ontology is settled.

#### E.24.UK:4.4 - Source Ontology Conversion Guide

Use this conversion guide when a source ontology, schema, standard, class hierarchy, or top-level ontology uses words such as type, class, category, object type, entity type, kind, or subtype. BFO-style, ISO-style, OWL/RDF, database-schema, programming-language, and discipline-local type systems are source ontologies or representation regimes; they do not become FPF `U.*` names by translation.

First recover the source construct by value. Follow a use of the term through a source rule, query or worked case. Try changing one feature of a candidate in thought. If the source couples features, compare admissible combinations. Hold the others fixed only where the rules permit it. Trace whether the source would now exclude the candidate, reject an encoding or disallow an operation on it. Check that reading against the applicable source definitions and exceptions (F.0.1). Recover the following distinctions where they matter.

- source name and source ontology or schema;
- source identity rule, membership rule, extent rule, or recognition rule;
- source relations such as is-a, part-of, realizes, participates-in, depends-on, or equivalent local relations;
- intended source use: classification, query, modeling, exchange, validation, reasoning, implementation, or documentation.

Recover what the receiving practitioner must decide from those source distinctions. For a question about membership, identify the individuals compared and where both criteria apply. If membership here is meant to warrant membership there, take any qualifying individual here and show why it must satisfy the other criterion there. Look for one that fails it. Check the reverse separately when needed. Where an individual has several permitted counterparts, establish which must qualify for the intended inference. For a question about composition, establish which constituents form a whole of the specified kind. For a question about models at different levels of abstraction, fix the inquiry and identify what each model allows or rules out. A source hierarchy may combine several relations. Map each one used in the inference and give the grounds for any conclusion that crosses them. One local classification needs only its applicable criterion and facts.

Select the FPF object for each contribution the receiving work needs:

| Source construct use | FPF recovery |
| --- | --- |
| claim quantification, membership, extent, subkind, kind bridge, or bounded local classification | C.3 `U.Kind`, C.3.1 `U.SubkindOf`, and typed-reasoning rules; record `local-kind` only through one exact current C.3.2 declaration referenced by `LocalKindDeclarationRef` |
| public durable FPF kind needed across patterns | use E.24.UK with the shared E.24:4.0a decision; admit the kind on its direct membership/identity grounds and record whether a needed ontic is reused, both new outputs are independently needed, or direct rules suffice without an additional durable ontic |
| a reusable coordination of one primary governed subject kind, its identity rule, minimal independently governed relation set, optional identity-bearing direct relation selected by the exact subject predicate and occurrence-identity rule, declarations actually reused, and dependent-use reliance | use the `E.24:4.0a` ontic settlement; do not invent a universal core relation or a relation whose participants are kinds, patterns, declarations, or the ontic |
| imported formal symbol or declared range in a signature or mechanism | Recover the A.6.0:4.1 `U.Signature` or its A.6.1 operation specialization (admissions in §4.2b). Identify the symbol it binds, any Concept-Set row and the declared range separately. The range can use a bounded C.3 criterion or an admitted durable U-kind. |
| source-name alignment between exact F.17 cells | F.9 Bridge, F.17 term row, F.18 naming, and explicit loss notes |
| quoted source construct with no current FPF classificatory, ontic, naming-alignment, or implementation use | retain source wording with its exact local sense and quote-only or reduced-use boundary under E.10 and E.10.ARCH |
| implementation or serialization category | representation, publication form, record field, schema field, or direct implementation artifact handled under the rule that defines or tests its use |

A source "type" may become an FPF kind and may require an ontic, but only after these tests. If the source construct only supplies local classification or exchange syntax, keep it as C.3 typed reasoning, bridge material, representation material, or source wording. Do not create a rival FPF type layer beside durable U-kind governance and E.24 ontic settlement.

#### E.24.UK:4.5 - Structural Location Rule

A pattern title, host filename, monolith heading or ToC row may be consulted on its own. Compare the kind a `U.*` name designates there with the object governed by the passage. A qualification available only in the body cannot settle a choice made from that entry alone.

Use this rule:

- **Prose occurrence:** recover the local claim, the rule that defines or tests it, and that rule's PatternID locator.
- **Table row or record field:** recover whether it is one SlotSpec, one assertion or description field, one reusable-form element, or an already governed object.
- **Heading:** retain `U.*` when the governed object is that admitted kind or the heading directly references an admitted kind. For discussion of a candidate mark its status explicitly.
- **Pattern title or host filename:** retain `U.*` only when the pattern's primary EntityOfConcern is that root or dependent U-kind.
- **ToC row:** retain `U.*` only when the row points to the passage that carries the accepted settlement; otherwise name the direct governed object or repair the wording with E.10.

Do not keep a false `U.*` structural name for memory or search convenience. Use a Plain label, local heading, Name Card, Concept-Set row, relation name, record field, or quoted source wording when that is the actual object.

#### E.24.UK:4.6 - When positive U-kind admission fails

When positive admission fails, select a non-admission exit only when its own basis holds: `reuse` with one accepted result, `local-kind` with one C.3.2 declaration, or `reject` when no classification result is needed for the receiving use and the actual object is recovered under its defining or testing rule. If a missing law or fact prevents a truthful result, keep admission unresolved.

A participating entity keeps its intrinsic kind. A SlotSpec stays part of its A.6.5 relation declaration. Keep other components with the declarations that define them. A designation or claim field stays in its episteme. A structure stays under A.22, and a publication form stays under E.24.PUB. A representation stays under its applicable subject-description or representation rule, with C.29 supplying unresolved mathematical representation, transfer or reliance work. A measure or source expression stays with its measurement or wording-use rule. Public naming waits until that recovery is complete.

### E.24.UK:5 - Archetypal Grounding

#### E.24.UK:5.0 - Five Replays Through One Decision Sequence

Use the same five steps in every replay.

1. Identify the decision’s EntityOfConcern and named use.
2. Test an existing durable kind, direct relation, and bounded C.3 classification.
3. For a classificatory distinction, state the governed individuals, membership or identity, intended extent, and non-member boundary, giving a close non-member where available. If the use needs no classification, identify what carries its claim.
4. Test a proposed positive admission against all eight conditions. Use the shared E.24-family settlement and apply A.11/A.8 when the kernel question arises. A non-admission exit needs the grounds for that exit.
5. For a closed replay, record its result reference, naming outcome, non-use boundary, and reopen condition. For a stopped replay, identify the missing grounds and leave the admission result open.

A new candidate must complete this sequence before its public name is admitted.

In each closed replay, the `E24UK-*` reference identifies the admission-result episteme or reconstructed result. The five steps summarize that result and, when a current shared decision exists, point to its separate ClaimGraph; the effective reference scheme is `FPFCoreReferenceScheme`. A stopped replay identifies what prevents admission. It records no admission result.

**Reconstructed root — `U.Relation`.**

1. **Subject and use.** The EntityOfConcern is the A.6.REL source construct for the common kind of individuable obtaining relation occurrences. C.2.1 and receiving direct relations need to refer to one exact occurrence without turning an assertion, row, or graph edge into that occurrence.
2. **Coverage.** No other admitted durable kind covers all and only those occurrences. A bounded C.3 kind would not supply the cross-pattern root used by direct relation patterns.
3. **Membership.** An individual enters the extent only when its direct relation pattern establishes obtaining and supplies an occurrence-identity rule under A.6.REL. Predicate content, an assertion, description, designator, reference, tuple, or edge is the nearest non-member.
4. **Eight tests and settlement.** Governed individuals, stable occurrence identity, direct-pattern witness, action-facing occurrence use, non-duplication, A.6.REL plus the direct relation pattern, accepted result `E24UK-AR-URELATION-R11-01`, and by-value reliance are all present. A.11 retains one common root rather than duplicating it for every direct relation; A.8 does not promote relation-specific names into additional universal roots. This reconstructed result has no fabricated settlement suffix.
5. **Result and flip.** `E24UK-AR-URELATION-R11-01` records `root`; `NC-U-RELATION` retains the Tech label `U.Relation`. Reopen when the common occurrence criterion, direct identity discipline, dependent use, or settlement law changes. If an already admitted kind is found with the same individuals, stable membership criterion, boundary and use, the disposition changes to `reuse`.

**Same-individual dependent — `U.WorkPlan`.**

1. **Subject and use.** The EntityOfConcern is A.15.2's WorkPlan kind-source construct; `MaintenancePlan_Q3` will illustrate membership under the assumptions in step 3. Planning and readiness patterns need one durable way to recognize substantive intended-work epistemes.
2. **Coverage.** `U.Episteme` already supplies individual identity, but it does not by itself distinguish epistemes that substantively coordinate intended work. Test a bounded classification under C.3.2 before durable admission, even when several projects can use the one criterion.
3. **Membership.** Suppose C.2.1 identifies `MaintenancePlan_Q3` as one `U.Episteme` about the equipment. For the coming quarter it names an inspection, specifies the method and intended crew, and allocates the only test bench to that inspection for a stated window. A planner can tell which window to leave free of other bench work. That intended coordination qualifies the same episteme as a `U.WorkPlan` (A.15.2 §4.1). Whether the reservation took effect requires separate grounds. A calendar image or ticket title without substantive intended-work claims is the nearest non-member.
4. **Eight tests and settlement.** Identified epistemes, C.2.1 identity, the A.15.2 membership witness, planning use, non-duplication, A.15.2 as direct locus, accepted reconstructed result `E24UK-AR-UWORKPLAN-RG-01`, and by-value A.15 reliance are present. Under A.11's test, the result is a same-individual dependent kind rather than a second root or plan object; no new A.8 universal root is claimed. This replay does not invent a separate settlement identifier.
5. **Result and flip.** `E24UK-AR-UWORKPLAN-RG-01` records `same-individual-dependent`; the existing Tech label `U.WorkPlan` is retained and this replay mints no new name. Reopen when C.2.1 identity, A.15.2 membership, the planning use, or settlement law changes. If all required uses fit one bounded C.3.2 declaration and no shared durable law is needed, the disposition changes to `local-kind`.

**Same-individual structure specializations — `BoundedModelUseStructure` and the A.22 conditional crossing-analysis rule.**

1. **Subject and use.** The decision subjects are the A.22 source constructs for base `U.Structure` and its two model-use specializations. A.1.1 and crossing-analysis consumers need durable membership without turning a context, team, subsystem, description, or view into another structure individual.
2. **Coverage.** `U.Structure` supplies the one base identity. The two specialization conditions add stable action-facing membership to that same individual; neither needs an independent root or an identity-dependence relation to a context-like bearer.
3. **Membership and near-misses.** A.22 first identifies `PressControlUse_S` from exact constituents `PressControlModel-5`, `Press-3`, and `PressControllerCode-17`; selected obtaining `ModelApplicabilityRelation`, `ModelUseRelation`, and `ModelExpressionCoherenceRelation` occurrences; an exact applied safety-control constraint claim whose proposition refers to the claim scope used by that selection; and the named use “decide whether operating use and controller-code maintenance belong to one bounded model-use organization.” That claim may state a proposition about the scope or its A.2.6 membership predicate; neither the bare scope nor the membership outcome is the constraint claim. Only then may the same `PressControlUse_S` satisfy `BoundedModelUseStructure`.

   The supplier-to-billing proposal sets out `SupplierUse_S`, `BillingUse_S`, direction, required fit, permitted loss and claim scope. It supplies neither an applicable predicate and facts establishing the crossing `SupplierToBillingTranslation_R` nor a selection establishing `SupplierBillingCrossing_S` as the structure for this analysis. Withhold those two assertions in this case. To investigate an actual bill, trace an item to the supplier entry or entries that could have supplied it. To assess the proposal before use, obtain the billing rule and the proposed mapping. If either is missing, state which comparison it prevents. Where both are specified, find what distinguishes charges and compare the mapped entries for suppliers’ records that call for different charges. If the translation erases that distinction, identify who determines the charge and what other information could distinguish those entries for them in time. Without such information the proposed method cannot guarantee the right charge. To warrant the guarantee, show how to obtain it throughout the proposed range. Compare the rules used on both sides and look for evidence of the actual translation under those rules (A.1.1 §4.6). A manually entered item might give the same bill.

   If a crossing obtains, it can serve as a selected relation. To establish positive membership, identify the structure itself by all four A.22 discriminators and show that it meets §4.2a, including the several bounded model-use constituents. `PressControlTeam`, a `BillingContext` label, `ContextMap_v3` as a `U.View`, its diagram and its publication supply no such grounds on their own.
4. **Eight tests and settlement.** Governed base-structure and bounded-model-use individuals, A.22 identity and positive bounded-model-use membership witnesses, action-facing model-use needs, non-duplication, A.22 as direct locus, the relevant settlements, and by-value reliance are present.

   For the conditional crossing-analysis specialization, this replay establishes the rule and its action-facing need. The positive membership of the proposed supplier-to-billing structure remains unestablished, and the public naming decision remains pending.

   A.2.6 contributes only when an applied constraint refers to an exact claim scope. That constraint, not the bare scope, membership outcome, or its representation, occupies the third discriminator.
5. **Result and flip.** `E24UK-AR-USTRUCTURE-R12-01` records `root`; `E24UK-AR-BMUS-R12-01` records the current named `same-individual-dependent` specialization; `E24UK-AR-A22-CROSSING-RULE-R12-01` records only the conditional `same-individual-dependent` crossing-analysis rule without asserting a current member or public term. Each specialization implies `U.Structure` membership only for the same individual that satisfies its exact A.22 condition.

   If base identity is unestablished, retain the warranted description or representation. If the base structure is established, retain it and any supported specialization. Reject a specialization for this candidate when a necessary condition is known to fail. If the condition is unknown, leave membership open. To conclude that the whole domain has no members, show that its conditions are incompatible there or check a demonstrably complete population.

   Reopen only when the A.22 identity or specialization condition, the A.2.6 applied-scope interface, the named reliance, or the shared settlement law changes.

**Rejected near-miss — a separate `U.Capability` individual.**

1. **Subject and use.** The source construct proposes a separate individual named `Pump37MaintenanceCapability_2026`. Start from the capability the user needs. To plan throughput, establish what `Pump37` can pump under the operating conditions. To plan servicing, identify the workshop, contractor or other System expected to carry out the required maintenance, and what it can do with the available support. For a claim of self-maintenance, establish which operation the pump itself can perform.
2. **Coverage.** The holder retains `U.System` identity. An identified ability assertion uses C.2.1 `U.Episteme` identity. The proposition, its assertion, support and demand-fit result need no second capability individual; no additional local classification is needed for those uses.
3. **Discriminating cases.** New evidence can change support without performance change. A stricter throughput demand can change fit for the pumping question. A different maintenance operation or loss of access to the necessary equipment can change the workshop’s ability to carry out the service. Calibration can change actual performance with the paperwork unchanged. Loss and recovery change the qualified predicate at the stated times; replacing the holder changes the assertion's subject. None requires reidentifying a second individual.
4. **Tests and result.** No additional classificatory distinction survives recovery, so `E24UK-NAR-U-CAPABILITY-01` records `reject`. This rejects the new kind commitment, not the reality of the holder's ability. A holder-indexed tuple cannot substitute for an independently needed subject and identity rule.
5. **Reopening condition.** Reopen only when a concrete receiving use depends on continuity of a separate object and the available evidence supplies its required identity facts, including any obtaining dependence relation and its identity effect. A new record, evidence window, ability label or local-kind declaration alone does not supply that need.

**Rejected near-miss — `U.EpistemePublication`.**

1. **Subject and use.** The EntityOfConcern is the proposed kind source construct for an episteme made available to an audience; the use is to speak plainly about that availability.
2. **Coverage.** `U.Episteme` already identifies the episteme, while E.24.PUB defines the exact E/A/U/X/C publication occurrence, expression and bearing, with optional form conformance and separately quantified availability.
3. **Participation and classification.** The same episteme can participate in a publication occurrence at one time and cease participating later. A fixed criterion can classify it by that participation at the declared slice. An episteme outside the required publication relation at that slice fails the criterion. The present use asks only for the availability claim, so it needs no additional classification.
4. **Failed test and settlement.** Non-duplication fails for the proposed public kind: `E24-OS-EPISTEME-ONTIC-02` and the E.24.PUB rules already supply the objects and publication relation needed to state availability. A.11 returns that existing expression; the E.24.UK decision records `reject` for this proposal and use. No A.8 core-placement test or new name is needed.
5. **Result.** `E24UK-NAR-EPUB-01` records `reject`. Use Plain **published episteme** only in a claim that identifies or permits recovery of the obtaining `EpistemePublicationRelation`. This availability-only use needs no `U.EpistemePublication` kind or public name.

   Reopen when a receiving use needs classification by publication participation. For a project query over available epistemes, first establish the C.3.2 declaration, including its criterion and slice; return `local-kind` only with its `LocalKindDeclarationRef`. A proposed durable public kind has to meet all eight conditions.

#### E.24.UK:5.3 - Broad rule-content provision/support candidate

A proposal groups phrases such as "this pattern defines or constrains the result", "the framework supports the claim", and "service provision" under one public kind. The phrases do not identify common individuals: one locates defining claim content, another may describe evidence or source use, and the third may designate dated Work, a Method, promise content, or an operational bearer. They share neither an identity or membership rule nor a receiver that needs the proposed instances as one kind.

Recover each material occurrence first under C.2.1 and its exact subject relation. If the direct claims supply all the uses in question and none needs a further classification, return `reject` for the broad candidate. Leave a use whose subject or need is still unknown open (§4.6). Each result cites the corresponding assertion through `RejectedCandidateRecoveryRef`; it does not cite the shared word list or migration table.

Work, source, evidence, publication, authority, access, and direct-relation claims survive unchanged in their own meanings. An unrecovered occurrence stays unchanged. This rejection admits no `U.Provision`, `U.Support`, generic `SupportRelation`, governance occurrence, or rule-locus description kind.

#### E.24.UK:5.4 - Type And Kind Governance Passage

A passage that says a proposed type must pass A.8 or A.11 is a kernel-level U-kind admission question. A passage that says `U.Kind` and `U.SubkindOf` are used for typed reasoning remains under C.3 rules. A naming passage in F.5 or F.8 waits until the governed object and admission decision are stable.

#### E.24.UK:5.5 - Lower-level Heading

A lower-level heading containing `U.*` can name any of several objects. Its spelling alone cannot admit a U-kind. Recover whether the heading names an already admitted root or dependent U-kind, a declaration-local SlotKind, a claim-bearing `U.Episteme`, a relation-defined participant meaning, or a publication object. Keep the recovered object and the rule that defines or tests it; rename the heading when it advertises a different kind.

### E.24.UK:6 - Bias-Annotation

A `U.*` spelling, title, filename, table row, or imported type word is insufficient to establish a durable FPF kind. First recover the governed individuals, their identity or membership rule, and the PatternID that locates that rule.

If the candidate names participation in a relation, a SlotSpec, an assertion or description field, a selected `U.Structure`, an `E.24.PUB` form, or a `C.29` representation element, keep that object and its defining or testing rule. For a structure specialization, first identify the same base individual by A.22’s four discriminators, then test its specialization predicate. Only then decide whether a durable U-kind distinction remains.

### E.24.UK:7 - Conformance Checklist

| Check | Closure condition |
| --- | --- |
| `CC-E24UK-1` | Before the shared E.24-family decision is filled, one exact local kind, proposal episteme, or source-construct entity is selected as its EntityOfConcern; if none is identifiable, the work remains inquiry and stops before an admission disposition. |
| `CC-E24UK-1a` | The proposed criterion, governed individuals, intended extent and non-member boundary, public spelling, and dependent claims remain in the decision ClaimGraph. An extension, member list, rule bundle, title, or spelling never substitutes for the EntityOfConcern. |
| `CC-E24UK-2` | Durable membership follows the admitted kind's direct predicate and reference scheme; its extent contains exactly the independently identified candidates for which that predicate holds. |
| `CC-E24UK-2a` | A C.3 local projection cites the durable predicate in its own `KindSignature` criterion and creates neither durable admission nor an automatic `U.SubkindOf` edge. |
| `CC-E24UK-2b` | `E24UK-AR-UKIND-R5-01` retains U.Kind root admission through its C.3/C.3.1 candidate domain, operative membership condition, member/non-member boundary and continuity rule. E24-CO-UKIND-R19-01 independently returns direct subject-pattern use without an additional durable ontic; the original R5 decision remains provenance. Locality, spelling, scheme, declaration, extension, assertion and publication decide neither identity nor membership by themselves. |
| `CC-E24UK-2c` | `U.SubkindOf` is admitted only through atomic decision `E24-CO-USUBKINDOF-R5-01` and its separate outputs `E24-OS-USUBKINDOF-R5-01` and `E24UK-AR-USUBKINDOF-R5-01`. It is a same-individual dependent kind under `U.Relation`; its occurrence has exact ordered kind participants and obtains only by exact criterion entailment or exhaustive confirmation, on a deliberately closed finite domain, that every member of the first kind also belongs to the second under the aligned declarations. A hierarchy edge, sample, or assertion is not the occurrence. |
| `CC-E24UK-3` | Every positive result cites the kind's direct membership, extent and branch-specific law and all eight admission conditions. Its shared decision either cites an accepted ontic the use needs, supplies a separately justified new ontic, or records direct use or bounded coordination with no additional durable ontic. A reconstructed RG result keeps its exact admission reference and by-value basis; test any newly needed coordination instead of inventing a sibling identifier. |
| `CC-E24UK-3a` | Root `U.Relation` classifies only individuable obtaining relation occurrences. `A.6.REL` supplies the common discipline; each admitted direct or derived relation kind has a direct subject settlement for participant meanings, obtaining, applicability, and occurrence identity. An `A.6.RCD` local-claim or predicate-definition result does not count as kind admission; only a derived or primitive candidate that carries the proposed direct subject settlement can be tested by the E.24/E.24.UK admission rules. |
| `CC-E24UK-3b` | A resolved claim-bearing decision episteme records exactly one typed `AdmissionDisposition` value — `root`, `same-individual-dependent`, `identity-dependent`, `reuse`, `local-kind`, or `reject` — and only the detail fields conditional on that value; it creates no project-side relation occurrence, and naming begins only after disposition. |
| `CC-E24UK-3c` | The practitioner-first admission tree tests exact existing-kind coverage and bounded C.3 classification before new admission; a resolved non-admission closes as `reuse` with its accepted result, `local-kind` with one exact C.3.2 declaration, or `reject` with the actual object and direct governor recovered under section 4.6. A missing required law or fact leaves admission unresolved rather than supplying one of those results. |
| `CC-E24UK-3d` | Only when both a new ontic and a new public kind are independently needed does an atomic E24FamilySettlementDecision return separate results from common inputs, with neither used as prior evidence and both provisional while a required branch is unresolved. A justified no-additional-ontic conclusion uses U-kind-only and the existing direct-use or bounded-coordination disposition; it never admits an empty connected unit. |
| `CC-E24UK-4` | A same-individual dependent kind states its root kind, direct membership predicate, and the implication from dependent to root membership for the same individual. An identity-dependent kind states an already governed two-place dependence relation to one exact root-kind individual plus every additional discriminator; a root reference alone never closes either case. |
| `CC-E24UK-4a` | `U.MethodDescription` preserves C.2.1 identity and uses the stable A.3.2 membership condition: one admitted `U.Method` is the EntityOfConcern and at least one substantive claim concerns that method as a way of doing; mention-only content, use adequacy, representation, publication occurrence, expression, reusable form, carrier, approval, and work do not establish membership. `U.Viewpoint` and `U.View` likewise preserve C.2.1 identity and use the stable E.17.0 membership predicates; structure selection, bundle membership, a describing use or its selected viewpoint, direct authoring, A.6.3 construction, form, carrier, publication, query execution, evaluation, and work do not substitute for those predicates. |
| `CC-E24UK-4b` | `E24UK-NAR-EPUB-01` rejects `U.EpistemePublication` for the availability-only use as established in §4.2c and illustrated in §5.0. Plain `published episteme` states participation and identifies or permits recovery of the exact `EpistemePublicationRelation` occurrence; it is neither a reference nor a designator and does not resolve. A receiving classification use follows C.3.2 and the admission tree; changing membership alone does not decide admission. |
| `CC-E24UK-4c` | For positive admission follow the `E24UK-AR-*` reference to the direct test and grounds, including the subject passage for reconstructed results. Check `E24UK-NAR-*` for the stated non-admission and its limits. A missing prerequisite keeps the dependent claim open. Follow the ontic result where required. The U.Kind R5 root result stands independently of the additional-ontic decision. |
| `CC-E24UK-4d` | Under the effective reference scheme, `ViewpointId i` designates the viewpoint episteme P and resolving `U.ViewpointRef r` that uses i yields P; i, r, and P remain distinct, and neither designation nor resolution grants membership. Membership follows only from E.17.0's predicate. A named describing use may select P, but the use and selection remain separate from designation, reference resolution, conformance, and membership. |
| `CC-E24UK-4e` | Bootstrap co-decision `E24-CO-UONTIC-BOOT-01` returns distinct outputs `E24-OS-UONTIC-BOOT-01` and `E24UK-AR-UONTIC-BOOT-01` without presupposing an admitted `U.Ontic` or making the schema, pattern, decision episteme, or kind an ontology-unit instance. Any prerequisite kind without a resolvable accepted result remains in the open table. |
| `CC-E24UK-4f` | Base `U.Structure` identity is context-independent and comes only from the four A.22 discriminators. `BoundedModelUseStructure` and A.22's conditional crossing-analysis specialization are same-individual dependent predicates over an already identified structure and add no second root identity. Only the bounded-model-use name currently has an F.17 public row. An A.2.6 scope or membership outcome affects identity only through an exact applied constraint that refers to it; the bare value or outcome is not a discriminator. |
| `CC-E24UK-5` | Distinguish use of a settled name in the title, filename, heading or ToC from a heading that explicitly discusses a candidate (§4.5). Supply the applicable basis for retained names. |
| `CC-E24UK-6` | A world-side relation participant retains its independently governed kind. The cited direct relation pattern states what that participant means in the relation; a relation kind or occurrence does not own a ClaimGraph. |
| `CC-E24UK-6a` | A reusable participant declaration in a RelationSignature remains an A.6.5 SlotSpec. Its SlotKind does not become a U-kind. Other declaration components retain the meaning defined by their own rules. |
| `CC-E24UK-6b` | A participant designation or other assertion or description field remains inside the receiving `U.Episteme`. |
| `CC-E24UK-6c` | A selected structure remains under A.22 and a reusable publication form under E.24.PUB. A representation element retains its interpretation and subject correspondence under the applicable rule. Use C.29 for unresolved mathematical representation, transfer or reliance and A.6.3.RT for a representation transition. |
| `CC-E24UK-7` | F.8, F.5, F.18, and F.17 are used only after the governed object and admission decision are stable. |
| `CC-E24UK-8` | E.24 remains the head ontic pattern; use E.24.UK for detailed U-kind admission without duplicating that procedure back into E.24. |

### E.24.UK:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure | Repair |
| --- | --- | --- |
| **U-dot by punctuation.** A heading or filename contains `U.` and therefore survives as a kind. | Public spelling outruns admission. | Apply the durable U-kind test. Name the recovered object, or mark an unsettled proposal explicitly in a heading that discusses it (§4.5). |
| **Participation or SlotKind becomes kind.** An entity receives a new U-kind solely because it participates in a relation, or a `RelationSignature` SlotKind is read as a world-side kind. | Participation meaning and reusable declaration are collapsed. | Keep the entity's independently governed kind, state the direct relation, and keep the SlotKind only inside its A.6.5 SlotSpec. |
| **Source type import.** A BFO, ISO, OWL, database, or programming-language type is copied as an FPF U-kind. | Source ontology and FPF ontic admission rules become mixed. | Use the source conversion guide and name the FPF governed object. |
| **Searchable title wins.** A memorable heading remains public even though the body governs a record, publication form, relation structure, or local frame. | Discoverability replaces ontology. | Keep the searchable phrase in entry or retrieval material if useful, and put the governed object in the public pattern name. |
| **Dependent kind promoted.** A dependent distinction is admitted as an independent root U-kind, or a root reference is treated as proof of dependence. | FPF grows duplicate roots, hides the root-inclusion law, or claims an unidentified dependence. | For the same individual, state the dependent membership predicate and its implication to root membership. For a distinct individual, cite an already governed exact dependence relation and its discriminators; otherwise stop admission at the missing governor. |
| **Structure identified by its label.** A model-use label is treated as sufficient to identify a structure or its specialization. | The A.22 four-discriminator identity or the specialization predicate is bypassed. | Identify the exact `U.Structure` under A.22 first. Add `BoundedModelUseStructure` only when its A.22:4.1c condition holds; apply the conditional crossing-analysis rule only after independently governed crossings and all four base discriminators exist. Otherwise retain the independently identified object under its defining or testing rule. |
| **Participation alone decides admission.** A relation participant is given a durable U-kind without testing the receiving classification need, or classification is rejected because participation is temporary. | Membership at a slice, the criterion used to judge it, and the need for a public kind are conflated. | State the relation for a participation claim. Use C.3.2 for bounded classification by participation, and apply all eight conditions before admitting a durable public kind. For publication, apply the decision in §4.2c. Section 5.0 illustrates it. |

### E.24.UK:9 - Consequences

Positive consequences:

- public `U.*` names become reliable orientation signals;
- dependent durable U-kinds can be named without pretending to be independent roots;
- model-use structure specializations can be named while retaining A.22 base identity;
- type and kind wording is handled through C.3, E.24.UK, A.8, A.11, F.8, and F.5 rather than preserved as overlapping ontology;
- structural names are settled before they become misleading public names.

Costs:

- pattern authors must read the governed object before keeping a convenient `U.*` spelling;
- some familiar host filenames, headings, and ToC rows must be renamed;
- structural inventory work becomes part of U-kind governance.

### E.24.UK:10 - Rationale

FPF needs U-kind names to stay rare and load-bearing because they orient many patterns at once. Without a separate U-kind governance rule, ordinary type words, source-ontology classes, slot labels, filenames, and memorable headings create a second ontology beside E.24 ontic settlement and C.3 typed reasoning.

The admission rule keeps durable classification connected to direct ontology without making every local class public. E.24 and E.24.UK share one settlement; C.3 handles bounded classification. A same-individual dependent kind adds one membership predicate and root-inclusion law to an existing individual. An identity-dependent kind instead requires a governed relation to a distinct root-kind individual plus all discriminators. Missing branch evidence blocks admission, and no public name, reference field, or owner label substitutes for it.

### E.24.UK:11 - SoTA Decision for Durable Kind Admission

**When should a reusable distinction become a durable public kind, when is a local classifier or direct relation enough, and what identity commitment does each choice add?** Compare the alternatives for the work of repairing or authoring one FPF pattern. Adoption of a whole enterprise ontology falls outside that comparison.

| Current line | Strong contribution | Failure mode or extra effort for this question | FPF decision and receiving locus |
| --- | --- | --- | --- |
| [gUFO, March 2026](https://arxiv.org/html/2603.20948v1), an OWL implementation of UFO; [ISO/IEC PRF 21838-5](https://www.iso.org/standard/89915.html) concerns UFO and remains under development | Role and phase classifications can change while their bearers retain identity. The source also distinguishes qualities represented by properties from dependent individuals and permits minimal use with optional richer patterns. | The minimal route is a relevant alternative for a bounded modeling task. Its types still need mapping to the receiving FPF use; gUFO `Kind` is a specific metatype, not the whole FPF `U.Kind` category. | **Adapt** the same-individual/distinct-individual question and choose only the distinctions the use needs. Classify under C.3.2 when sufficient; test public admission separately. |
| Current [BFO 2020 artifacts](https://github.com/BFO-ontology/BFO-2020), maintained for the ISO 21838 top-level-ontology line | Formal separation of specific dependence, continuant parthood, process, role, and disposition. A BFO role is a dependent realizable individual; gUFO Role concerns a classification of bearers. | The existing relations can clarify a dependence claim. Selecting a durable FPF kind still requires its receiving use and admission grounds; the source establishes no comparative cost for that choice. | **Adopt** the separation of dependence and parthood and require an exact dependence rule when a distinct dependent individual is needed. Map each source meaning separately; BFO classification or official status supplies no FPF admission result. |
| Modular ontology-design-pattern work, including [MODL (2019)](https://arxiv.org/abs/1904.05405), and [LLM-assisted ontology engineering (2024)](https://arxiv.org/html/2411.09601v1) | Reusable, adaptable modules organize modeling. The LLM study explores task-relevant conceptual modules through bounded prompting experience and open research questions. | Pattern discovery and adaptation still cost work. The LLM paper establishes neither generally cheap, frequent ontology changes nor the superiority of these eight admission conditions. | **Adopt** existing-governor reuse and bounded modules in steps 2–4. Treat any future reduction in assisted-change cost as a reason to reconsider admission effort; this is an FPF forecast. |
| Current operational [OBO Foundry principles](https://obofoundry.org/principles/fp-000-summary.html) | Scope, versioning, membership-informing textual definitions, semantic relation reuse, identifiers, and term stability make shared ontologies maintainable. Term stability preserves meaning under an identifier while allowing newly recognized instances. | These principles contribute semantic as well as publication discipline. The choice between a local classifier and a durable FPF kind still needs the receiving use and the eight admission conditions. | **Adapt** scope, semantic reuse, version, and reopen boundaries in the decision and registry. Preserve the distinction between stable meaning and the members recognized under it. |
| [OWL 2 semantics](https://www.w3.org/TR/owl2-direct-semantics/) and [ISO 704:2022](https://www.iso.org/standard/79077.html) | OWL distinguishes class, individual, and property interpretations and permits classes defined by relation participation. Annotations, including labels, do not affect its Direct Semantics. ISO 704 distinguishes objects, concepts, definitions, and designations in terminology work. | These mature lineage baselines supply distinctions, not FPF's durable/local admission procedure. OWL labels retain human or application meaning; ISO 704 does not govern world-side admission. | **Adopt** the interpretation distinctions and same-individual inclusion. **Adapt** concept analysis before a final designation to FPF object recovery; ISO also permits starting the inquiry from existing designations. Apply the FPF admission tests before public naming. |

**Contribution to the FPF admission decision.** E.24.UK first tests reuse of an accepted kind and bounded C.3 classification, and recovers a direct relation or other non-kind object when no classification result is needed for the receiving use. A new durable kind requires repeated cross-pattern reliance and an exact membership or dependence rule. Where the simpler result already preserves the needed distinction, it avoids another ontology commitment while retaining identity, non-member, reliance, and reopen tests.

The shared E.24 decision is part of that gain. It prevents the ontic and public-kind questions from being answered by two incompatible cards.

The U.Kind case retains the independent root admission and returns direct rule use without an additional durable ontic; the separate U.SubkindOf settlement remains under its own direct relation and receiving-use grounds. In the capability case, recovery returns qualified holder-ability claims and rejects an unnecessary additional kind. In the WorkPlan case, the same episteme gains dependent membership without a second plan.

A role or phase near-miss stays with a direct relation or local kind. Public spelling waits for F.18 after the object is settled.

A source may model a pressure quality or an obligation-bearing relation as a separate dependent individual. FPF does so only when a direct rule identifies that individual and its exact dependence. A measurement value, assertion, participant pair, agreement document, or relation record cannot admit it by representation alone.

The progressive route can under-admit a distinction if a bounded use hides later cross-pattern reliance, or over-admit it if repeated wording is mistaken for stable membership. Reopen when a stronger current alternative offers the same identity assurance at lower effort, when an admitted kind loses its member/non-member or continuity test, or when a worked counterexample changes the same-individual, identity-dependent, local-kind, or non-kind decision.

### E.24.UK:12 - Relations

- **Shares settlement with:** `E.24` through the one `E24FamilySettlementDecision` schema in `E.24:4.0a`. E.24.UK records the `UKindAdmissionResult`; E.24 records the ontology disposition and an `OnticSettlementResult` only when a durable ontic is selected. An existing result may be reused, while a case needing both new outputs is one atomic co-decision with neither output used as prior evidence.
- **Uses for relation admission:** `A.6.REL` states the common occurrence discipline. Each direct relation pattern states participant meanings, obtaining, applicability, and occurrence identity. An `A.6.RCD` application may record a residual claim or a derived-or-primitive candidate with its proposed direct subject settlement; local-claim and predicate-definition results remain claim content and do not admit a relation kind.
- **Uses for neighboring objects:** `A.6.0` defines reusable signature identity; `A.6.5` defines `SlotSpec` declarations; `C.2.1` defines admission-decision, assertion, and description episteme identity; `F.18` supplies the naming rule for selected Tech labels and designators; subject-description patterns govern their correspondence claims, `A.6.3.RT` governs representation transition, and `C.29` supplies unresolved mathematical representation, transfer or reliance work.
- **Coordinates with:** `A.22` for admitted structure identity and dependent structure predicates; `A.1.1` for bounded model-use relations; `A.2.6` for claim-scope membership; `C.3`, `C.3.1`, and `C.3.2` for admitted `U.Kind` individuals, the admitted `U.SubkindOf` direct species, declaration, admissibility, and judgment; `E.24.CD` for candidate detection; `E.24.PUB` for publication distinctions; direct kind patterns for every other admission; and `E.10`, F.8, F.17, and F.18 for wording and naming after settlement.
- **Does not replace:** the rule that defines or constrains the classified individuals, their identity or membership, intended extent, and action-facing use, or the PatternID that locates that rule.

### E.24.UK:End
