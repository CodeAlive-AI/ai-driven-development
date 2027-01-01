## G.4 - CAL Authoring for a CG-Frame: Operators, Acceptance Clauses, Evidence Wiring

> **Status:** Stable

**Use this when.** Typed characteristics are available, and you need to publish reusable operators, acceptance clauses, and legal compositions before applying them to candidates. The working object is one design-time `CAL Pack@CG-Frame`, not an evaluation run, verdict, selector outcome, assurance case, or decision.

**First move.** Start with what the recipient needs to accomplish and any agreed terms of acceptance. When several results contribute, trace what has to pass between them and what they draw on together. Consider what one result must supply, apart from its use with the others. Try a replacement that still supplies that much and passes any checks on that result alone. Can the recipient still use it with the others? Distinguish a test on one named result, a test each result must pass and a test of what they deliver together (§4.0 C1). For each, declare the applicable subjects, scope, timing, operator and admissible inputs. Does the rule call for a measured property or a class assigned by a particular authority (§4.2)? Bind the actual results at use. The clause gives `pass | fail | unknown` under the stated rule and currentness conditions.

**Smallest viable CAL pack.** For the exact CG frame publish a charter, typed operator, acceptance clause with scope, applicable windows and behavior on failure or missing grounds, legal flow, evidence and currentness profile and proof or explicit gap. Include a worked declaration and the tests in C8. Add an editioned `TaskMap` when selection uses these gates (C9). Stop when the pack answers the task. Add extensions and policy pins as needed.

**What changes in practice.** Thresholds and failure behavior become inspectable, illegal arithmetic becomes an authoring defect, and runtime workers can cite stable declarations when applying an operator or clause.

**Not this pattern.** Use C.16 for the measurement result, A.19 for comparison or selection, A.13 to identify each performer, A.15.1 for independent admission of dated evaluation Work, and F.6 when the receiving claim needs to establish that this Work was performed under the same assignment, A.6.1 for actual bindings, C.2.1 for the verdict episteme, A.10 for provenance and G.6 for shared or required evidence paths, B.3.4 for currentness and G.11 for refresh, B.3 for assurance, and C.11 for a decision. If the immediate question is whether the clause was applied and what verdict that application returned, use §4.4a to distinguish the declaration from its execution.

### G.4:1 - Problem frame

CAL authoring starts from:

* one exact `CG‑Frame` with its `EntityOfConcern`, `ReferencePlane`, task, and assumption envelope,
* the applicable source rule or claims, including competing traditions when their differences affect this use, and
* the CHR types and guards for the measurements or classifications used.

When selection, comparison, aggregation or set formation depends on these declarations, publish an auditable **CAL Pack** that does the following.

1. defines *what operators exist* and what they are allowed to do over CHR types,
2. states what an evaluator must establish about which results before accepting them for the intended use, specifying for each test (a typed predicate) the exact `ClaimScope`, any evaluation window required by the test or the receiving use, and any separate qualification window that limits its use, and
3. binds these choices to an evidence wiring surface (lanes, provenance anchors, policy pins, and refresh triggers) so that downstream selection, logging, parity, and shipping can cite *stable ids* rather than re‑inventing semantics.

Use this kit to author and publish CAL declarations at design time. Use `G.Core` for shared Part G invariants, `CG‑Spec` for the comparison legality gate and `CN‑Spec` for governance.

### G.4:2 - Problem

A CAL Pack connects typed results to selection and evaluation. Ambiguity can produce:

* **Illicit operations** include treating an encoding as cardinal without grounds, using incompatible units as if they agreed, and applying arithmetic that assumes intervals to ordinal values.
* **Acceptance is scattered** (thresholds embedded in code or in CHR prose; predicates not typed; unknown handling inconsistent).
* **Evidence wiring is underspecified** (which provenance anchors matter, what policy ids are in force, what is plane‑scoped, what changes must trigger refresh).
* **Cross-sense or cross-plane imports are silent** (hidden reuse across distinct source-local meanings, ReferencePlanes, or editions without the relation this use relies on or the applicable crossing records and loss accounting).
* **Tooling artifacts become semantics** (vendor flags or implementation details substitute for a conceptual specification).

### G.4:3 - Forces

* **Expressiveness vs legality.** CAL must allow useful comparisons/aggregations while staying lawful under CHR typing and legality gates.
* **Pluralism vs comparability.** Multiple method traditions must coexist without forcing premature unification, yet remain cross‑citable and auditable.
* **Decision support vs auditability.** CAL must support selection and selected-set formation while preserving explicit, reviewable assumptions and proofs.
* **Exploration vs assurance.** CAL must support exploratory regimes (probing, novelty, open‑ended search) without letting un‑assured outputs silently become dominance claims.
* **Locality vs portability.** Each CAL clause stays bounded by its declared `ClaimScope`, any applicable temporal bounds, source meanings, and ReferencePlane; reuse beyond that boundary requires the exact relation and crossing records that the changed value calls for.

### G.4:4 - Solution — author the smallest lawful CAL pack

#### G.4:4.0 - Practitioner authoring path C1–C9

Complete these actions in order. Extend a step only when the task needs the additional input named there.

1. **C1 — Charter the scope.** Name the exact `CG‑Frame`, `EntityOfConcern`, `ReferencePlane`, task, `CNSpecRef.edition`, and `CGSpecRef.edition`. State the assumptions and their range in ordinary language. Work back from the result the recipient needs to assess. If the same observations about the parts could accompany different decisions about the whole, trace how the parts work together. Look for a handover, a shared dependency or an effect on the whole that the separate observations miss. Check whether an applicable rule or agreement settles what counts as acceptable and for whom. Reuse a governing criterion that already resolves the question.

   **If you must construct the criterion**, follow each result into the work it should enable ([A.19.ECS §4.2, step 9](../07-cluster-a-v---constitutional-principles-of-the-kernel/36-a-19-ecs---characteristicspace-construction-define-what-coun.md#a19ecs42---construction-moves)). Vary what is delivered and when. Identify which combinations let the recipient continue and which choices the recipient needs to retain. Compare these combinations with what any applicable terms of delivery promise. Keep a proposed criterion distinct from an agreed one. Try withdrawing one way of supplying the result. What can the recipient still do? Check proposed withdrawals together as well. If any one way will suffice, work out which differences the recipient can detect before choosing. Group the cases the recipient cannot yet distinguish. Rule out a choice if it leaves any case in the group without a feasible continuation. A guarantee requires at least one common choice for each group. At each later choice, regroup all histories still possible by what that person or system can tell then. Check that the choices together secure a continuation in every such history (C.43 §4.2). For the intended use keep the combinations that support it. Check separately which satisfy all simultaneous obligations. Where the work or the obligations depend on the same subject, occasion or resource, use that same one throughout. Check that the readings determine the answer.

   **Will one upper limit do?** For readings with a justified total order, apply the lower-limit test in A.19.ECS §4.2, step 9 with the order reversed. A rejected reading at or below an accepted one rules out an upper limit. For a finite list with both outcomes established and no undecided cases, the highest acceptance gives an inclusive limit if all rejections lie above it. If all attainable readings pass or all fail, state that result directly. On a real interval, first check that the same reading always gives the same decision. When both passes and failures occur, find the readings C1 accepts. For each option described by inequalities, solve them together. Keep the readings common to all the tests that must pass together. Where C1 allows any one of several ways to qualify, take the union of their accepted ranges. If accepted values extend arbitrarily far upwards, no upper limit can admit all of them and exclude any rejection. Otherwise try their least upper bound. Show that every attainable reading below it passes and every one above it fails. If equality is attainable, apply C1 at the boundary and include it exactly when C1 accepts it. If an unresolved case could change the conclusion, withhold that conclusion. With unordered categories, state the admissible categories directly.
2. **C2 — Declare one typed operator.** Start from what C1 requires you to establish. For each distinction in C1, find the measurement or classification results that could establish it. Look for a pair of cases that agree on those inputs and require different answers. If you find one, recover the missing distinction before proposing an operation (G.0 §4.5.1). For an existing proposal, trace the comparison or calculation back to the results it uses. Check the units, scale and permitted operations (G.3 §4.3 S4–S7). Give the operator a stable id, CHR-typed signature, preconditions, postconditions, result kind and a reference to the failure rule in this card or a shared policy. The card declares the operation under `A.6.1`. Evidence for an application comes from its execution (§4.4a).
3. **C3 — Declare one acceptance clause.** Name the exact Characteristic and the A.6.1 argument declaration for the relevant C.16 measurement result or scheme classification (§4.2). Use C1 to identify which combinations the recipient can accept. Before writing a test on the measurements or classifications, check that identical inputs cannot call for different verdicts. If they can, recover the missing distinction or limit the claim. For a finite list, assign each possible input the verdict that C1 gives all cases with that input. For a numerical scale, try the limit derived above. For a more general condition, [express each way to qualify](../07-cluster-a-v---constitutional-principles-of-the-kernel/35-a-19---characteristicspace-coordinates-state-predicates-and.md#a190---first-use-choose-the-coordinates-and-decide-whether-to-add-a-state-predicate) in terms of the available results and specify how the alternatives combine. Try cases just inside and outside a proposed limit where the scale allows them. Across the declared scope, check for a case the test admits but C1 excludes and one C1 admits but the test excludes. Compare the verdict with what the available evidence warrants in each case, including when that evidence leaves the answer open. Rule out both reversals and discrepancies involving `unknown` before claiming agreement. State the test (predicate or threshold), `ClaimScope`, any evaluation window required by the predicate or receiving use, any separate qualification window that limits use, unknown handling, and the stated stop, degrade, or abstain behavior. Keep the exact current result episteme for the later application. If the clause claims statistical risk or coverage control, also name the loss, target, calibration population and window, sampling or exchangeability assumptions, declared treatment of shift, and the exact policy that states the guarantee.
4. **C4 — Compose only a legal flow.** Cite the operators and gating clauses. Start with the kind of result each operation returns. Check what the next operation can accept. If it needs only part of the result, show how to obtain that part and keep the original result available. For each possible return, work out what the gating clauses would report and which action the policy calls for on that verdict. Where the flow continues, check that what reaches the next operation meets its preconditions and suffices for the use it makes of that input. Account for any stop or change of operation under the applicable rule. An admitted CPM comparison gives a set of relation tokens. If the next step needs one winner, show what authorises that selection and how it is made. Report the comparison and any selector’s own declared outcome separately. A directed acyclic graph (DAG) can describe a possible composition. Evidence of execution establishes which work ran.
5. **C5 — Name the minimum evidence/currentness need.** Cite the exact A.10 sources and provenance and the currentness conditions needed to judge the clause (B.3.4, with G.11 for refresh). Do not turn an evidence profile, citation, or graph membership into a verdict or actual reliance.
6. **C6 — Add an extension only when the task needs one.** Select its current subject pattern first, then pin only the descriptor, distance, insertion, exploration, branch, or path records that change the present CAL action. Otherwise omit the extension.
7. **C7 — Record proof or an explicit gap.** For every operator, flow, or clause, cite each required justification for legality, monotonicity or boundedness. If any required justification is missing, publish the gap and the consequent degrade/abstain behavior.
8. **C8 — Exercise declaration behavior.** Provide one worked authoring example and focused conformance tests for illegal operations, `pass | fail | unknown`, currentness conditions when they are part of admissibility, and failure behavior. The example and test remain declarations/test records unless separately grounded dated work is named.
9. **C9 — Publish and hand off.** Mint stable ids and continuity notes. When G.5 selection uses these gates, publish an immutable `TaskMap` edition. It cites the exact charter edition, the already constituted C.22 `TaskSignatureRef`, the task, and edition-bearing operator, flow, gating-clause, and evidence-profile refs; the cited evidence profiles carry the needed currentness pins. It neither constructs the TaskSignature nor copies clause thresholds. Use G.11 for change refs; G.4 defines no refresh rule or runtime occurrence or result.

The path is complete when a reader unfamiliar with the author's work can recover what the receiver requires, why the published acceptance conditions distinguish the relevant cases, and what must be established at runtime. Check a plausible result that would satisfy the component clauses yet fail a joint obligation, and a satisfactory result the proposed rule could exclude, when such cases are possible. If composition exposes a missing input or a mistaken scope, return to the affected declaration. The manifests, schemas, interfaces and optional extensions below make the same pack citable.

#### G.4:4.1 - G.Core linkage (normative)

**Builds on:** `G.Core` (Part-G core invariants)

**GCoreLinkageManifest (normative).** Canonical shape, Nil‑elision, and the Expansion rule are defined in `G.Core`.

```text
GCoreLinkageManifest := ⟨
CoreConformanceProfileIds := {
GCoreConformanceProfileId.PartG.AuthoringBase,
GCoreConformanceProfileId.PartG.TriStateGuard,
GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted,
GCoreConformanceProfileId.PartG.ShippingBoundary
},

CorePinSetIds := {
GCorePinSetId.PartG.AuthoringMinimal,
GCorePinSetId.PartG.CrossingVisibilityPins
},

CorePinsRequired := {
UTSRowId[],                 // CAL artefacts are public ids (Name Cards plus public-id continuity notes)
ΓFoldRef.edition?            // pin an actual numerical composition model/policy when used; otherwise cite the governing rule
},

// consumed iff no explicit `ΓFoldRef.edition` override is pinned
DefaultsConsumed := { DefaultId.GammaFoldForR_eff },

RSCRTriggerSetIds := { GCoreTriggerSetId.SoTAHarvestSynthesis },
RSCRTriggerKindIds := {      // deltas (Expansion rule applies)
  RSCRTriggerKindId.PenaltyPolicyEdit,
  RSCRTriggerKindId.DefaultGoverningDefinitionChange,
  RSCRTriggerKindId.BaselineBindingEdit
}
⟩
```

By the `G.Core` Expansion rule, the effective conformance ids / trigger kinds / pin obligations for `G.4` are the expansions of the referenced profiles/sets/pin‑sets plus the explicit deltas above.

Notes (normative intent, delegated semantics):

* Distinguish the clause verdict (`pass`, `fail`, `unknown`) from a guard decision (`pass`, `degrade`, `abstain`). Apply `G.Core` for the guard, penalty routing, set-return discipline, crossing visibility, the P2W split and typed RSCR causes. Its Default Governing Definition Index identifies the rule for each default.
* EvidenceGraph/Path pins, when used, are declared only via **`G.4:Ext.EvidenceGraphWiring`** in **G.4:4.5**.
* Method‑specific pins (e.g., QD descriptor/distance/insert policy pins; open‑ended transfer rules pins) MUST appear only in **Extensions** blocks (see **G.4:4.5**) and MUST NOT introduce competing defaults.

#### G.4:4.2 - `CAL Pack@CG-Frame` surface (kit governed by this pattern)

`CAL Pack@CG-Frame` is the CG‑Frame’s published CAL Pack. Minimally, it provides:

* `CAL.Charter` — identification and assumption basis for this CAL pack:

  * cites the exact `CGFrameId`, `EntityOfConcernRef`, and `ReferencePlane`,
  * cites the governance and legality records (`CNSpecRef`, `CGSpecRef`) by edition,
  * records the assumption envelope on which the acceptance predicates rely without minting another governance or legality record.
* `TaskMap` — the conditional G.4 handoff record to `G.5` when CAL gates are current; one exact edition names the task, cites the already constituted C.22 `TaskSignatureRef` and exact charter edition, and cites the acceptance-clause, operator, flow, and evidence-profile refs that selection consumes. It does not constitute the TaskSignature or contain threshold values.
* `CAL.Operator[]` — UTS‑published typed operation declarations governed by `A.6.1`; a card declares possible arguments, result kinds, and conditions but does not assert that an operation ran:

  * declared signature over CHR types,
  * declared preconditions and postconditions, including references to legality guard macros, a reference to the applicable failure rule,
  * provenance and evidence hooks identified by ids or pins independently of tool behavior.
* `CAL.Acceptance[]` — typed predicate declarations whose use is bounded by the declared `ClaimScope`, any evaluation window required by the predicate or receiving use, and any separate qualification window that limits use; a clause declares how an actual application is judged but is not itself a verdict:

  * binds to CHR characteristic ids and to exact A.6.1 argument declarations for admissible result epistemes (and, when inducing numeric comparison or aggregation, to `CG‑Spec.characteristic` ids),
  * keeps the exact current result episteme in the later application binding rather than in the reusable clause,
  * exposes unknown handling and failure behavior via policy pins.

Each `resultInputDeclarationRef` resolves an A.6.1 `ArgumentDeclaration`. For a measurement, require the C.16 result episteme. For a classification required by contract (C.23), name the classification Characteristic and bind the assigned class as its value. Identify the scheme, edition, authority, subject, class meanings and validity. For “at least” use the scheme’s order. Known incomparability fails that test. An unresolved comparison follows the clause’s uncertainty rule. Admit the episteme stating that assignment only for the inference it supports. Establish a measurement separately if the clause also requires one. The declaration states the ValueKind and binding designation rule and requires a result for the named Characteristic with the admissible shape. A one-off clause may also cite an already existing episteme in `fixedResultEpistemeRefs[]?`; mark that clause one-off instead of presenting it as reusable.
* `CAL.Flow[]` — legality‑checked declarations of possible operator composition; a declared DAG is not performed work:

  * declares the operator’s result kind, including a set of relation tokens for an admitted CPM comparison or the selected candidates for a set-returning selection. A scalar result requires a lawful operator,
  * records which acceptance clauses gate which flows.
* `CAL.EvidenceProfiles` — evidence wiring surface:

  * lane tags under their declared regime / provenance anchors / policy pins needed for `SCR` and audit surfaces,
  * currentness conditions needed by the receiving use, with freshness-window and decay/Γ_time policy refs pinned only when those mechanisms are used.
  * explicit `ReferencePlane` and any used penalty-policy refs (`Φ(CL)`, `Ψ(CL^k)`, `Φ_plane`); the ProofLedger supplies the receiving quantity, scale, input meanings, assumptions, and derivation or calibration. Monotonicity and boundedness alone do not justify a numerical loss.
* **Optional** `CAL.NQD[]` — QD/OEE‑related calculus surfaces when declared:

  * descriptor/distance/insertion artifacts are pinned by ids/editions,
  * method-specific patterns such as `C.18` and `C.19` define the semantics used by CAL.

A CAL clause that consumes G.7 calibration states its exact receiving use and premises. A locally justified CL threshold is an additional policy condition; the ProofLedger and named authority must support that condition. It does not replace the bounded-use claim, target classification or reliance result. A policy waiver changes only the authorized policy condition.

* `CAL.ProofLedger` — a proof/justification ledger:

  * links operator/flow/clause ids to their needed legality and soundness results; a numerical support fold includes the B.3/C.2.2 receiving model, compatible scales and inputs, dependence assumptions, and boundary behavior.
* Publication artifacts:

  * UTS Name Cards under F.17/F.18 for all public ids,
  * ids for RSCR tests and worked examples,
  * deprecation notices and edition bump notes as public-id continuity records.

Boundary discipline (normative):

* **No shadow specs**: CAL artefacts cite `CN‑Spec`/`CG‑Spec` and do not introduce competing “local specs” (delegated; see `CC‑GCORE‑CN‑CG‑1` via **CC‑G4‑CoreRef**).
* **Shipping boundary:** `G.10` governs shipping; see `CC‑GCORE‑SKP‑1` via **CC‑G4‑CoreRef**.
* **Refresh boundary:** CAL publishes pins/payload for refresh; `G.11` governs refresh orchestration.

**Minimal schema fragments (notation‑independent; fields for citation, not an implementation schema):**

```
CAL.Charter :=
  ⟨ charterId, charterEdition, cgFrameId, entityOfConcernRef, referencePlaneRef,
    CNSpecRef.edition, CGSpecRef.edition, assumptionEnvelope ⟩
CALCharterRef := <charterId, charterEdition>

TaskMap :=
  ⟨ taskMapId, taskMapEdition, charterRef := CALCharterRef,
    taskRef, taskSignatureRef := TaskSignatureRef,
    acceptanceClauseRefs[], operatorRefs[], flowRefs[], evidenceProfileRefs[] ⟩
TaskMapRef := <taskMapId, taskMapEdition>

CAL.Pack@CG-Frame :=
 ⟨ calPackId, charterRef, taskMapRef?, operatorIds[], acceptanceClauseIds[], flowIds[],
 evidenceProfileIds[], proofLedgerId, nqdIds[]?,
    utsRowIds[], workedExampleIds[], rscrTestIds[], publicIdContinuityNoteIds[] ⟩

CAL.Operator :=
  ⟨ operatorId(UTS), signature(CHR-typed), preconditions[], postconditions[],
  evidenceProfileRefs[]?, failureBehaviorRef, crossingRefs[]? ⟩

CAL.Acceptance :=
  ⟨ clauseId(UTS), characteristicRefs[], resultInputDeclarationRefs[],
    fixedResultEpistemeRefs[]?,              // deliberately one-off clause only
    cgSpecCharacteristicRefs[]?, predicateRef, claimScopeRef,
    evaluationWindow?, qualificationWindow?, unknownHandlingRef,
    failureBehaviorRef, evidenceProfileRefs[]?, crossingRefs[]? ⟩

CAL.Flow :=
  ⟨ flowId(UTS), dag(operatorIds, edges), gateClauses(acceptanceClauseIds),
    resultKind, decisionAidPolicyRef? ⟩

CAL.EvidenceProfile :=
  ⟨ evidenceProfileId(UTS), lanes(declared tags), anchors(A.10)[],
    freshnessPolicyPins[]?, penaltyPolicyPins[]?, ΓFoldRef.edition? ⟩
```

`lanes` carries the tags and meanings of the declared evidence-lane regime; when a CHR charter supplies that regime, retain its tags and meanings. The assurance claim, receiving use and selected contributions follow `B.3`/`B.3.3`. Keep any consumed `C.2.2:4.1` tuple, with its exact claim and `F`, `G` and `R_eff` values, separately recoverable from the lane tags.

`CALCharterRef` and `TaskMapRef` each resolve one immutable edition. A changed charter, task, TaskSignature edition, clause, operator, flow, evidence profile, or edition-bearing cited list creates a new `taskMapEdition`; an old `TaskMapRef` continues to resolve its old values. The C.22 TaskSignature remains a separately constituted episteme. The map relates that exact signature to the CAL declarations used by selection but neither derives the signature nor duplicates their thresholds.

When CAL authoring relies on SoTA coverage, consume G.2's pack `CoverageJudgementRef` with its HarvestPolicy basis and receiving question. Preserve the distinction between family coverage and lineage/material-entry plurality. A CAL clause does not turn a combined method/generator count into method-only coverage.

#### G.4:4.4 - Interfaces (minimal I/O surface)

| Interface                 | Consumes                                            | Produces                                                                                  |
| ------------------------- | --------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| `G.4-1 Charter`           | exact `CGFrameId`, `EntityOfConcernRef`, `ReferencePlane`, `CNSpecRef.edition`, `CGSpecRef.edition`, assumption envelope, SoTA inputs, `CHR Pack@CG-Frame` | one immutable `CAL.Charter` edition and its `CALCharterRef` |
| `G.4-2 Operators`         | CHR typing + SoTA operator inventory                | `CAL.Operator[]` (UTS ids; typed signatures; refs to evidence profiles, guards and failure behavior)  |
| `G.4-3 Acceptance`        | task intent, exact Characteristic and A.6.1 result-input argument declarations, `ClaimScope`, any evaluation window required by the predicate or receiving use, any separate qualification window that limits use, policy pins, and CHR characteristics; exact result-episteme refs only for a clause explicitly marked one-off | `CAL.Acceptance[]` (typed predicate or threshold; admissible result-input declarations; scope; applicable evaluation and qualification windows; currentness pins when used; unknown and failure behavior refs) |
| `G.4-4 Flows`             | Operator cards + admissible aggregators             | `CAL.Flow[]` (legality‑checked compositions; declared result kind)                        |
| `G.4-5 NQD Surface`       | Task intent + policy pins + (optional) QD/OEE inputs | `CAL.NQD[]` (descriptor/distance/insertion refs + edition pins; optional)  |
| `G.4-6 Publish` | The declarations, proofs or explicit gaps, tests and examples. For selector gates include the task and matching C.22 `TaskSignatureRef`. | Versioned `CAL Pack@CG-Frame`, exact `CALCharterRef`, UTS entries, RSCR tests, Worked-Examples and public-id continuity notes. For selector gates include `TaskMap` and `TaskMapRef` as in C9. |

#### G.4:4.4a - Declaration-to-runtime evaluation boundary (normative)

A CAL pack declares reusable operations and clauses. Its stored references describe how to evaluate. For a question about an existing verdict, first establish whether the verdict covers the subject, clause, inputs and use in question. Follow the account back to what the evaluator received, the rule in force and the result they returned. An authoritative record can establish the earlier verdict even when the inputs cannot be recovered. A fresh test supplies its own verdict. To report what happened earlier, retain only what the records or other evidence support. A commission for a fresh application calls for that work even if the earlier verdict is known. To establish or perform an application, recover the following runtime chain:

1. Name one exact `EvaluationMethod` (`U.Method`). Its `U.MethodDescription` may state generic participants, parameters, effects, and evaluation conditions, but it carries no actual-participant slots and no intrinsic claim that a test, proof, or acceptance event occurred.
2. Cite the exact `CAL.Operator`, `CAL.Flow`, and `CAL.Acceptance` declarations as `A.6.1` operation semantics. Resolve the clause's `resultInputDeclarationRef`, then bind the exact current result episteme for the measurement or classification required in this application and test it against the declaration's Characteristic and admissible result shape. Use the exact `A.6.1` declaration and application bindings; do not infer them from a compatible signature, `TaskMap`, or stored reference.
3. For an actual application, use A.15.1 to establish the dated evaluation Work or Work occurrences on which the verdict depends, including the enacted Method, temporal extent, performance history and containing-System relation. When results of separate evaluations jointly support the verdict, explain that connection. Apply A.13 at the scale of each performance claim. A service can have evaluated a batch while the operator of a particular instrument remains unknown. To attribute a contribution under a particular assignment, establish that contribution and the obtaining assignment under F.6. Recover the relevant subject, resources, direct participation and A.6.1 application bindings. Retain the grounds consumed by the receiving claim. This Work account applies when evaluation is claimed as `U.Work`.
4. State the local result under its direct predicate and pattern. A `CAL.Acceptance` application yields its exact `pass | fail | unknown` verdict; use A.19 for comparison and selection results, C.16 for measurement results, and C.11 for a decision result. No generic evaluation-result or work-result field substitutes for these objects.

   **What follows with incomplete readings?** For a claim that must hold across the admitted possibilities, first establish that at least one combination fits the evidence. If none fits, revisit the assumptions and the readings. Use one value of each common unknown throughout a combination. Can any such combination violate the criterion? Can any meet it? Excluding violations establishes satisfaction. Excluding satisfaction establishes a shortfall. With both possible, the evidence leaves the underlying outcome open. A loose bound crossing the threshold alone establishes neither possibility. Apply the declared policy for this state of knowledge. The policy can require withholding approval even when no violation has been established.
5. When a durable assertion is needed, constitute one `C.2.1` result episteme whose ClaimGraph states that local result, evaluated subject, interpretation basis, polarity or domain status, and uncertainty when current. The episteme is not the domain result and does not create it.
6. Use A.10 for source recovery and provenance, adding G.6 for a shared or required path. Check currentness for this use under B.3.4 and apply G.11 for refresh. State the A.10 evidence-provenance account and local `RelianceDisposition` for the bounded use, citing the direct rule for any reliance relation. Enter B.3 when an actual named assurance claim is current; a consequential use without one retains its direct governing rule. A citation, ledger edge, evidence profile, disposition, or assurance record does not establish the work, participant, application, or local result it describes.
7. A later selector, acceptance action, or decision is another governed occurrence. It relies on the result episteme through an exact premise, reference, decision-use, or operation-argument relation; mere storage, citation, or graph membership does not establish actual use.

This chain keeps declaration, execution, local result, result episteme, provenance, bounded reliance, currentness, acceptance, and decision independently recoverable.

#### G.4:4.5 - Extensions (pattern‑scoped; non‑core)

`G.4` supports method‑family and discipline‑specific calculus variations exclusively via pattern‑scoped extensions.

**GPatternExtension block: `G.4:Ext.EvidenceGraphWiring`**
- **PatternScopeId:** `G.4:Ext.EvidenceGraphWiring`
- **GPatternExtensionId:** `EvidenceGraphWiring`
- **GPatternExtensionKind:** `InteropSpecific`
- **GoverningPatternId:** `G.6`
- **Entry:** use when this CAL pack needs to cite an addressable G.6 path or slice, whether one receiving use requires it or several consumers share it.
- **Stop:** omit the block when a local A.10 source-to-use account is sufficient; remove it when no current clause, proof, or example cites the path.
- **Uses:** `{G.6}`
- **⊑/⊑⁺:** `∅`
- **RequiredPins/EditionPins/PolicyPins (minimum):**
  - `EvidenceGraphId?`
  - `PathId[]/PathSliceId[]`
  - `UTSRowId[]` (for cited artifacts)
- **RSCRTriggerSetIds:** `∅`
- **RSCRTriggerKindIds:** `{RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange}`
- **Notes:** CAL proofs and examples may cite G.6 evidence paths by these ids.

**GPatternExtension block: `G.4:Ext.NQD`**
- **PatternScopeId:** `G.4:Ext.NQD`
- **GPatternExtensionId:** `NQD`
- **GPatternExtensionKind:** `MethodSpecific`
- **GoverningPatternId:** `C.18`
- **Entry:** use only when the current task applies a C.18 quality-diversity/archive method and its descriptor, distance, insertion, or archive policy must be pinned for CAL use.
- **Stop:** omit or retire the block when the task has no current archive/QD clause or when those refs no longer change a CAL action.
- **Uses:** `{C.18}`
- **⊑/⊑⁺:** `∅`
- **RequiredPins/EditionPins/PolicyPins (minimum):**
  - `DescriptorMapRef.edition`
  - `DistanceDefRef.edition`
  - `InsertionPolicyRef`
  - `ArchiveRef?`
  - `TaskSignatureRef?` (if activation is TaskSignature‑bound)
- **RSCRTriggerSetIds:** `∅`
- **RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent}`
- **Notes:** C.18 defines QD semantics. CAL pins the descriptor, distance and insertion records needed to reproduce archive behavior. Any archive/illumination summaries (e.g., coverage / QD‑score / occupancyEntropy / filledCells) are published as report‑only outputs unless an explicit CAL acceptance clause/policy authorizes promotion.

**GPatternExtension block: `G.4:Ext.EELog`**
- **PatternScopeId:** `G.4:Ext.EELog`
- **GPatternExtensionId:** `EELog`
- **GPatternExtensionKind:** `MethodSpecific`
- **GoverningPatternId:** `C.19`
- **Entry:** use only when the current task has a C.19-governed exploration/exploitation budget or probe-accounting rule that changes a CAL clause or failure branch.
- **Stop:** omit or retire the block when no current CAL action consumes those C.19 refs.
- **Uses:** `{C.19}`
- **⊑/⊑⁺:** `∅`
- **RequiredPins/EditionPins/PolicyPins (minimum):**
  - `ExploreExploitBudgetPolicyRef`
  - `ProbeAccountingRef?`
  - `FailureBehaviorRef?` (if probe/sandbox is policy‑bound)
- **RSCRTriggerSetIds:** `∅`
- **RSCRTriggerKindIds:** `{RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta, RSCRTriggerKindId.FreshnessOrDecayEvent}`

**GPatternExtension block: `G.4:Ext.SoSLogBranches`**
- **PatternScopeId:** `G.4:Ext.SoSLogBranches`
- **GPatternExtensionId:** `SoSLogBranches`
- **GPatternExtensionKind:** `MethodSpecific`
- **GoverningPatternId:** `C.23`
- **Entry:** use only when C.23-governed SoS-LOG branches currently explain a CAL degrade/abstain path.
- **Stop:** omit or retire the block when those branch/rule ids no longer change a current CAL clause, flow, or explanation.
- **Uses:** `{C.23}`
- **⊑/⊑⁺:** `∅`
- **RequiredPins/EditionPins/PolicyPins (minimum):**
  - `SoSLogRuleId[]`
  - `SoSLogBranchId[]`
  - `FailureBehaviorPolicyId`
- **RSCRTriggerSetIds:** `∅`
- **RSCRTriggerKindIds:** `{RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.TelemetryDelta}`
- **Notes:** The pinned C.23 branches and rules explain the clause's degrade/abstain behavior.

### G.4:5 - Archetypal Grounding

A team working within a CG‑Frame must choose and justify a set of candidate methods (possibly a selected set or a set retained in an archive) under explicit legality, evidence, and scope constraints. CHR provides the typed measurement basis; CAL declares auditable predicates and flows that separately grounded runtime work may apply.

**Declarations for choosing a set of research methods.**
Each chosen method must be safe. Together the methods must fit the research budget. The charter fixes the CG frame, EntityOfConcern and ReferencePlane. Use a separate `ClaimScope` for each test with its evaluation window. CHR defines `SafetyClass(ord↑)`, `CostUSD_2026(ratio↓)` and `Readiness(nominal)`.

* `CAL.Operator: DominatesPareto`
  Each feasible nonempty set here has a least safety class on the common scale. The team prefers lower total cost and a higher minimum class. Require a strict improvement on at least one and no loss on either. Check the CHR guards first. `Readiness` supplies no order here.
* `CAL.AcceptanceClause: AC_SafetyGate`
  Apply the safety threshold to each method. `SafetyResultArgument-D1` admits C.16 results for `SafetyClass` under A.6.1.
* `CAL.AcceptanceClause: AC_Budget`
  Compare `CostUSD_2026` for the proposed set (`SetCostArgument-D1`) with the budget. Include joint costs and count shared expenses once. Both clauses specify thresholds, scope, window and tri-state policy. Bind actual results on application.
* `CAL.Flow: Flow_ParetoPortfolio`
  Identify from the research task what the team needs to establish. Check which nonempty sets of methods can supply the observations and inferences needed together. Among those sets passing both gates, return the non-dominated ones under the declared rule. An unaffordable set may consist entirely of safe, individually non-dominated methods.
* `CAL.EvidenceProfile: EP_SafetyEvidence`
  This profile and `EP_SetCost` give the evidence anchors and currentness pins for the two tests.

`TaskMapRef=<SafetySelectionMap, E4>` cites the task, `CALCharterRef=<SafetyCALCharter, E2>`, `TaskSignatureRef=SafetyPortfolioTaskSignature-E4`, `AC_SafetyGate-E2`, `AC_Budget-E1`, `Flow_ParetoPortfolio-E2`, `DominatesPareto-E3`, `EP_SafetyEvidence-E4` and `EP_SetCost-E1`. G.5 resolves the declarations and verifies the signature. Keep edition E3 available for replay. Its omission of the budget clause prevents using that map to establish affordability.

**When a result uses a different meaning or reference plane.**
A `SafetyClass` result uses an expression with a different F.17 source-local meaning or comes from another ReferencePlane. To use a class in one scheme as evidence for a class in the other, cite the exact F.17 cells and the F.9 relation relied on. Establish that the inference holds in the required direction under the stated conditions. A clause testing the two classes independently can use each in its own scheme. Cite the applicable plane or edition crossing records. The clause keeps its declared `ClaimScope` and window; the import does not silently widen either.

**What establishes that a particular evaluation was carried out?**

A reusable acceptance clause declares what to test. To report that an evaluation took place, establish the evaluator, the work performed and the application of that clause to the inputs in question. To report its verdict, recover the result of that application. In this example, before the candidate action is admitted as Work, A.13 recovers `SafetyEvaluatorSystem-17 : U.System` for exact action `SafetyAcceptanceEvaluationAction-17`. Its admitted `SafetyEvaluatorBoundary-17` contains the evaluation controller, its active decision state, and the input/output channels through which it applies the clause; it excludes the CAL declarations, measurement-result episteme, candidate, assignment, and containing team System. The action's scope is `SafetyAcceptanceClaimScope-17`, its working situation is `SafetyGateEvaluationSituation-17`, and its window is `2026-07-30T09:00:00Z` through `2026-07-30T09:20:00Z`. It is directed by `SafetyAcceptanceDecisionNorm-17`: apply the current clause to admissible current inputs, return `unknown` when supported possibilities fall on both sides of the acceptance test, and reject an input whose declared result shape is incompatible. The relevant conditions are clause edition, result-shape admissibility, measurement currentness, and uncertainty relative to the threshold.

The local kind `SafetyAcceptanceEvaluatorSystemRole` is declared under A.2. Its membership criterion requires the stable work-facing contribution of safety-acceptance evaluation and goal-directed, condition-sensitive regulation under `SafetyAcceptanceDecisionNorm-17`: the holder must bind admissible inputs, choose the clause-defined verdict, and abstain or return `unknown` when the declared conditions require it. `SafetyEvaluatorDecisionTrace-17` shows `SafetyEvaluatorSystem-17` rejecting an incompatible result shape and returning `unknown` when admissible results include both an accepted and a rejected class; the system-boundary and runtime records show that those actions occurred within `SafetyEvaluatorBoundary-17`. The cited decision-trace, system-boundary and runtime records support the criterion facts under A.2's membership rule; A.10 makes that source-to-use account recoverable. The case independently classifies `SafetyEvaluatorSystem-17` under `SafetyAcceptanceEvaluatorSystemRole`. Neither the candidate Work nor the assignment supplies that classification. No Grade, autonomy result, characteristic profile, or stronger assurance claim is consumed here.

Here `SafetyEvaluatorSystem-17` had the assignment to evaluate candidate `C-17` in the role `SafetyAcceptanceEvaluatorSystemRole` under the applicable clause. The assignment remained in force without a break throughout the stated window. Check what kept that appointment in force and what could have ended it, including expiry, a change of participant or an intervening release. Verify coverage of the whole window. Reinstating the same system would begin another assignment (A.2.1 §4.3). A gap in the records alone would leave continuity open.

In the A.13 account, `SafetyAcceptanceEvaluationAssignment` is a species declared directly under `U.SystemRoleAssignment` (A.2.1). Its predicate states when the holder is assigned to evaluate that candidate in that role under the clause, for the stated scope, situation and window. In `SafetyAcceptanceEvaluationAssignment-17` the holder, assigned kind and candidate are the system, role and candidate named above. The full uninterrupted interval for which the assignment holds for those participants covers the evaluation window.

Only after that A.13 core is established does A.15.1 independently admit `EvalWork-2026-07-30-17 : U.Work` from its exact performance history, enacted `SafetyAcceptanceMethod`, temporal extent, and obtaining containing-System relation to independently admitted `SafetyEvaluationTeamSystem-17`. The actual A.6.1 application `SafetyAcceptanceApplication-17` binds candidate `C-17` separately from its binding of current C.16 measurement-result episteme `SafetyMeasureResult-E17` to `SafetyResultArgument-D1` while using unchanged reusable clause `AC_SafetyGate`. The assignment is part of the A.13 basis for admitting this Work. Admission does not depend on the F.6 attribution.

Because this worked case states that the Work was performed under an assignment, F.6 afterward establishes `performedUnderAssignment(EvalWork-2026-07-30-17, SafetyAcceptanceEvaluationAssignment-17)` through the same obtaining A.13 assignment. The direct case fact links the named Work and assignment, the holder is the performer, and the assignment interval covers the Work. A different overlapping assignment held by the same performer would not establish this attribution.

`SafetyMeasureResult-E17` states the measured safety characteristic, scale, attributed value, uncertainty, model, calibration, and measurement Work. Distinguish this result from the raw detector output and the acceptance verdict. The clause application obtains `unknown` because both a class meeting the threshold and one below it remain possible under the evidence and the stated rule. A later `SafetyMeasureResult-E18` can bind through separately identified `SafetyAcceptanceApplication-18` while `AC_SafetyGate` remains unchanged. A C.16 result for `CostUSD_2026`, a result with an incompatible declared shape, or raw detector output fails `SafetyResultArgument-D1` before the predicate runs. That failure does not cause a new reusable clause edition. A separate C.2.1 episteme asserts the `unknown` verdict of `SafetyAcceptanceApplication-17` and cites its provenance under A.10 and, when the EvidenceGraph extension is present, G.6. Check currentness under B.3.4 and use G.11 for refresh. For a comparison alone, report what the evidence settles and what remains open. If a later chooser uses this verdict and the C.11 rule warrants selecting postponement from the available options, the disposition is `choose now` and the selected option is to postpone. Link the choice claim to the verdict episteme by the actual premise or decision-use relation. Establish any decision-making Work separately. The clause card, proof-ledger row, evidence edge, and decision record do not retroactively establish the measurement Work or the evaluation occurrence.

**Does the available evidence settle the acceptance threshold?**

For the pump-triage use in G.5 §0.5, consider a separately declared gated variant. `AC_InputConditionGate-E1` accepts a declared probability of at least 0.85 that both the measurement series is valid (event A) and its time alignment is valid (event B) for the same 24-hour input. Its scope, evaluation window, result-input declaration, and `unknown` behavior belong to this G.4 clause, not to the default composition rule. `PumpInputEvidence-E1` supplies the receiving model and provenance for those event meanings and probabilities. An applicable `TaskMapRef` binds that clause, profile, and the matching C.22 task signature.

Suppose the application inputs establish P(A)=0.9 and P(B)=0.9 and the profile's model establishes independence. The model gives P(A ∩ B)=0.81, so the clause returns `fail`. Minimum 0.9 would incorrectly pass. With only these marginals, the intersection is at most 0.9 (it lies in each event) and at least 0.8 (the union cannot exceed 1). Coincident failures give 0.9 and disjoint failures give 0.8. At the 0.85 threshold, both a pass and a fail are consistent with the marginals. The clause returns `unknown` and its declared downstream degrade/abstain behavior applies. A formal lane tag supplies no further information about the dependence. For a criterion of at least 0.8, the lower bound already suffices.

For a different receiving question that asks only for a qualified comparison on existing heterogeneous support, the profile retains the proof, empirical contributions, shared-bias limitations, and contrary evidence under B.1.3/C.2.2. It does not invent a probability or apply `AC_InputConditionGate-E1` to that different question. The ordinary G.5 shortlist remains available without an additional assurance calculation.

### G.4:6 - Bias-Annotation

CAL clauses define what counts as acceptable. The choices below can bias that judgement:

* threshold‑selection bias (arbitrary floors masquerading as natural laws),
* measurement bias amplified by illegitimate arithmetic or hidden scalarization,
* survivorship bias in Worked‑Examples and probe telemetry,
* Goodhart pressures when report‑only telemetry is accidentally treated as dominance.

The pattern mitigates these by requiring typed acceptance clauses, explicit policy pins, and an auditable ledger of proofs and justifications, while identifying cross-sense and ReferencePlane reuse. For a numerical assurance penalty, the model for the receiving use determines which results it affects.

### G.4:7 - Conformance Checklist (normative)

| ConformanceId     | Statement                                                                                                                                                                                                                                                                                                      |
| ----------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **CC‑G4‑CoreRef** | Conformance with `G.4` requires satisfying the effective `G.Core` obligations referenced by the `GCoreLinkageManifest` in **G.4:4.1** (profiles, pin sets, consumed defaults, and trigger kinds).                                                                                                              |
| **CC‑G4‑01**      | `CAL Pack@CG-Frame` is published as a notation-independent object with stable UTS ids (Name Cards under F.17/F.18) for `CAL.Charter`, `TaskMap` when applicable, all operator, acceptance-clause, flow, and evidence-profile declarations, Worked-Examples, and public-id continuity notes, including deprecations and lexical-continuity notes. Tooling/vendor details remain non-normative. |
| **CC‑G4‑02**      | Each exact `CALCharterRef = <charterId, charterEdition>` resolves one immutable charter edition naming the exact `CGFrameId`, `EntityOfConcernRef`, `ReferencePlane`, `CNSpecRef.edition`, `CGSpecRef.edition`, and assumption envelope on which the pack relies. |
| **CC‑G4‑03**      | Every `CAL.Operator` has a declared CHR‑typed signature and stated preconditions and postconditions, and a reference to its failure rule. Cite each referenced legality guard macro by id.                                                                                                                                             |
| **CC‑G4‑04** | Every reusable `CAL.Acceptance` binds the exact Characteristic and exact A.6.1 `resultInputDeclarationRef` values that declare the admissible result epistemes (C.16 for measurements, the declared scheme for assigned classes); the exact current result episteme is bound only in an actual application. A clause marked one-off may additionally cite `fixedResultEpistemeRefs[]?`. Every clause also declares its predicate or threshold, `ClaimScope`, any evaluation window required by the predicate or receiving use, any separate qualification window that limits use, unknown handling, and failure behavior. A statistically risk-controlled clause also names its loss, target, calibration population and window, sampling or exchangeability assumptions, declared treatment of shift, and the exact policy that states or defines the guarantee. For any inference relying on a correspondence between source-local meanings, cite the exact F.17 cells, the obtaining F.9 relation and grounds for its use in that direction. Cross-plane or cross-edition inputs cite their applicable crossing records. None of these declarations establishes performed evaluation or a verdict. |
| **CC‑G4‑05**      | If an acceptance clause, operator, or flow induces numeric comparison or aggregation, it cites the relevant `CG‑Spec.characteristic` ids and links to legality proof refs (CSLC) in the ProofLedger; if required legality grounds are missing, declare how downstream use degrades or abstains before the unsupported operation. |
| **CC‑G4‑06**      | Every `CAL.Flow` declares its result kind and the set of gating acceptance clauses; any thinning/selection‑aid policies (e.g., ε‑front selection) are explicitly policy‑bound and do not silently replace the underlying result kind.                                                                      |
| **CC‑G4‑07** | Every `CAL.EvidenceProfile` declares the provenance anchors, evidence lanes, and currentness or loss-policy pins its use needs. It cites `DefaultId.GammaFoldForR_eff` for B.3/C.2.2 support-model discipline and pins any numerical Γ-fold actually used. That calculation must preserve input meanings, scales, dependencies, formal/empirical distinctions, and mapping limits; absent a common model, retain separate support and a bounded synthesis. The selected receiving model determines which results a numerical loss consequence affects, including whether an R-only restriction applies. Loss assessment alone defines neither dominance nor an acceptance threshold. |
| **CC‑G4‑08** | `CAL.ProofLedger` links each operator, flow, or clause to its required proof or justification and explicit failure behavior. A numerical Γ-fold or loss includes its receiving quantity, input scales, dependency model, derivation or calibration, assumptions, and boundary behavior; monotonicity and boundedness alone are insufficient. A missing required model cannot be repaired by F-to-R conversion or an invented default score. |
| **CC‑G4‑09**      | For a new or revised acceptance rule, the author shows why its conditions support the recipient's decision over the stated scope (§4.0). CAL publication includes RSCR tests and Worked‑Examples sufficient to detect illegality (incl. incompatible units or arithmetic that assumes unsupported distances between grades), to exercise authored acceptance/flow behavior, and to validate the authored freshness envelope when it is part of admissibility; record missing tests or examples as an auditable gap. |
| **CC‑G4‑10**      | Each `TaskMapRef = <taskMapId, taskMapEdition>` resolves one immutable map edition containing the exact `CALCharterRef`, task, C.22 `TaskSignatureRef`, and edition-bearing acceptance-clause, operator, flow, and evidence-profile refs used by selection. Changing the charter, task, signature edition, or a cited component creates a new map edition. When G.4 gates are current, G.5 consumes this exact map alongside the same `TaskSignatureRef`; a mismatch or unresolved ref blocks that gated selector use. The map neither constructs the TaskSignature nor embeds thresholds or duplicates acceptance semantics. |
| **CC‑G4‑11**      | Any method/discipline specifics are placed under `G.4:4.5 Extensions` as `GPatternExtension` blocks (stable `PatternScopeId`, explicit governing definition, pins, and RSCR triggers); no extension introduces competing defaults or replaces `G.Core` invariants. |
| **CC‑G4‑12**      | `CAL Pack@CG-Frame` includes public-id continuity records for public ids: deprecations, edition bumps, and lexical-continuity notes. It exposes refresh payload pins, including editions, policies, UTS ids, and, when present, `PathId` and `PathSliceId`, sufficient for `G.11` to plan RSCR without inferring semantics from prose. |
| **CC‑G4‑13**      | When `G.4:Ext.NQD` is present, `CAL.NQD[]` is present and is wired only via the declared subject pattern (`C.18`): at minimum it pins `DescriptorMapRef.edition`, `DistanceDefRef.edition`, and `InsertionPolicyRef`, and it treats archive/illumination summaries as report‑only unless explicitly promoted by a CAL acceptance clause/policy. |
| **CC‑G4‑14** | CAL does not mint new universal types to encode “strategy/policy”. Strategy is expressed as authored flows + acceptance clauses + policy/task pins (and downstream registry/composition in `G.5`); any specialization is introduced only via `GPatternExtension` wiring blocks or cited subject patterns. |
| **CC‑G4‑15** | A runtime account distinguishes the reusable Method and MethodDescription, the A.6.1 declaration and actual bindings, dated Work under A.15.1, the local verdict and any C.2.1 episteme reporting it. For each performance attributed, establish the performer under A.13 at the scale claimed. For attribution under an assignment, establish the obtaining assignment and the F.6 relation to the contribution. When separate applications support a combined verdict, retain the input and result of each application the verdict uses. A compact account retains the grounds required for its use. |
| **CC‑G4‑16** | Each performed acceptance or decision path names its exact local result, applies the relevant result pattern, and states the exact relation for any later use claimed. Use A.10 for provenance, G.6 for shared or required paths, B.3.4 for currentness, G.11 for refresh, B.3 for assurance and C.11 for decisions; no universal evaluation-result, work-result, evidence-use, or criterion-participant relation is introduced. |

### G.4:8 - Common Anti-Patterns and How to Avoid Them

* **Hidden thresholds.**
  Avoid: embedding cutoffs in CHR prose or in operator descriptions.
  Prefer: `CAL.AcceptanceClause` with explicit ids and pins.

* **Untyped “score(x)”.**
  Avoid: operators with implicit units and untracked legality assumptions.
  Prefer: explicit CHR‑typed operator signatures + cited legality checks.

* **Silent cross-sense or cross-plane reuse.**
  Avoid: importing expressions with distinct source-local meanings, or values across ReferencePlanes or editions, without the obtaining relation and required crossing records.
  Prefer: cite the exact F.17 cells, F.9 relation and grounds for any inference across meanings, cite the applicable plane or edition crossing records, and keep each clause bounded by its stated `ClaimScope` and window.

* **Acceptance as implementation detail.**
  Avoid: acceptance embedded in tool logic.
  Prefer: publish acceptance as citable CAL artifacts; downstream consumes ids.

* **Exploratory telemetry treated as dominance.**
  Avoid: letting probe/illumination telemetry quietly become a dispatch criterion.
  Prefer: keep it report‑only unless a policy-bound acceptance clause expressly authorizes its promotion.

* **Declaration mistaken for execution.**
  Avoid: treating a CAL card, `TaskMap`, proof-ledger row, worked example, or evidence edge as proof that an operator ran or a verdict obtained.
  Prefer: recover the actual bindings and evidence of the evaluation work under A.15.1. Identify the contributing Systems under A.13 at the scale claimed. Cite F.6 where the conclusion concerns a contribution under a particular obtaining assignment. State the domain result and the evidence supporting it, including any episteme that reports the result.

### G.4:9 - Consequences

* CAL operator/acceptance semantics become stable, citable CAL Pack content rather than tacit code behavior.
* RSCR tests can expose illegal declarations. An inadmissible input can still arrive at runtime (§5).
* Downstream patterns (`G.5`, `G.8`, `G.9`, `G.10`, `G.11`) can reference stable ids/pins without redefining acceptance or operator semantics.
* Method pluralism is supported: multiple calculi can coexist as separate operator/flow/acceptance families, wired via Extensions rather than mixed into the core kit.

### G.4:10 - Rationale

CAL gives the receiving evaluator a rule for using typed results. Publishing testable declarations makes unannounced changes to those rules easier to detect.

The design separates concerns:

* CHR governs measurement typing and legality guard macros,
* CG‑Spec and CN‑Spec govern the legality gate and governance card, respectively,
* `G.Core` governs Part‑G invariants and trigger/default discipline,
* `G.4` governs the CAL kit: authoring objects, publication surface, and handoff manifest.

This yields modularity (one governing definition per invariant or default), auditability (pins/ids and proof refs), and extensibility (method families attach through explicit extension modules).

### G.4:11 - SoTA-Echoing

These sources contribute to the CAL clauses or extensions identified below under the stated conditions. Reconsider the affected use when its source assumptions or adopted contract change.

| Source and adopted contribution | Use in CAL | Applicability limit | Return when |
| --- | --- | --- | --- |
| Angelopoulos, Bates, Fisch, Lei, and Schuster, [*Conformal Risk Control*, ICLR 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html) — **adapt** bounded monotone-loss risk control only for a CAL clause whose statistical assumptions are explicit. | C3 and `CC‑G4‑04` require loss, risk/coverage target, calibration population/window, exchangeability or declared shift treatment, and failure/abstain behavior before such a clause is published. Only an actual application under §4.4a supplies the required binding and verdict. | “Conformal”, a calibration set, or a coverage target does not make a universal acceptance guarantee, authorize deployment, or establish that evaluation occurred. | If the assumptions or guarantee change, revisit C3, `CC‑G4‑04` and every clause, test and application relying on the guarantee. |
| Fontaine, Togelius, Nikolaidis, and Hoover, [*Covariance Matrix Adaptation for the Rapid Illumination of Behavior Space*, GECCO 2020](https://doi.org/10.1145/3377930.3390232) — **adapt** only the need to pin descriptor, distance, insertion, archive, and reporting policy when `G.4:Ext.NQD` is used. | C6, `G.4:Ext.NQD`, and `CC‑G4‑13` keep QD method semantics in C.18 while making the CAL wiring reproducible. | Archive occupancy, coverage, QD-score, or the presence of CMA-ME wiring is not dominance, acceptance, selection, or a runtime result. | If the adopted descriptor or archive contract changes, revisit C6, `G.4:Ext.NQD`, `CC‑G4‑13` and the affected examples, tests and uses. |
| Wang et al., [*Enhanced POET: Open-ended Reinforcement Learning through Unbounded Invention of Learning Challenges and their Solutions*, ICML/PMLR 119 (2020)](https://proceedings.mlr.press/v119/wang20l.html) — **reject as a source of G.4 core or acceptance semantics**; retain it only as an exact lineage reference for optional exploration wiring under the applicable pattern. | C6 and `CC‑G4‑11` require an exact current pattern and present-task entry and stop condition before any exploration extension is admitted; no POET-specific rule enters the CAL core. | Open-ended generation, transfer, or progress telemetry does not become a CAL acceptance rule, task authority, or selected governor by citation. | If the applicable pattern explicitly adopts a changed POET-family rule set, revisit C6, `CC‑G4‑11`, the exact C.19 or C.23 extension block and its dependent uses. |

Use A.18/A.19 for comparison, partial-order and selected-set rules. Distributionally robust and broader multi-objective methods are further candidates to investigate when the receiving question needs them. Revisit only the clauses, extensions and applications that depend on a changed source claim.

#### G.4:11.1 - CAL architecture and publication inventory

The charter fixes the pack's scope and assumptions. Typed operators and clauses define admissible applications; flows compose them; evidence profiles and the ProofLedger expose their required grounds. Where selection uses these gates, the `TaskMap` connects it to these declarations. Later applications bind actual inputs and produce results under §4.4a. Extensions add only the method-specific declarations needed by that use.

### G.4:12 - Relations

**Builds on:** `G.Core` (and the pattern template discipline in `E.8`).

**Uses:** `G.1` (CG‑Frame Card), `G.2` (SoTA Synthesis Pack), `G.3` (CHR Pack), `G.0` (CG‑Spec legality gate), `A.19` (CN‑Spec plus direct comparison and selection patterns), `A.18` (CSLC), `A.2.6` (`U.ClaimScope`), `A.6.1` (declarations and actual bindings), `A.13` (precise performer core), `A.15.1` (independent Work admission), `A.2.1` (assignment species and occurrences), and `F.6` only when the receiving claim needs to establish that the Work was performed under the same obtaining assignment, `C.2.1` (result epistemes), `C.11` (decision results), `A.10` (provenance and bounded reliance), `B.3` (assurance), `B.3.4` (currentness), `G.11` (refresh), and `E.18` (transformation-flow structure and GateCrossing), `A.21` (gate decisions from independent check results), `F.9` (actual relations between source-local meanings), `F.17` (SchemeSenseCells), and `E.17` (multi-view publication).

**Uses (via Extensions):** `G.6` (EvidenceGraph/Path citation; when `G.4:Ext.EvidenceGraphWiring` is present), `C.18` (NQD), `C.19` (E/E‑LOG), `C.23` (SoS‑LOG).

**Used by:** `G.5` (selector/dispatcher), `G.8` (SoS‑LOG bundles), `G.9` (parity), `G.10` (shipping), `G.11` (refresh orchestration).
**Publishes to:** UTS (public ids and public-id continuity records), RSCR (tests and trigger emissions), `G.5` (handoff manifest), and, as cited payload, shipped packs governed by `G.10`.

**Constrains:** any run‑time LOG implementation that executes CAL operators/flows must treat CAL artifacts as citable specifications and must not re‑invent acceptance semantics.

### G.4:End
