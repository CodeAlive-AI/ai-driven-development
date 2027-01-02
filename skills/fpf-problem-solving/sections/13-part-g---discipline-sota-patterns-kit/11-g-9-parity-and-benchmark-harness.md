## G.9 — Parity and Benchmark Harness

> **Status:** Stable

### G.9:0 — Use this when

- the recipient needs a repeatable comparison of specified alternatives or of results about one subject, whether the rivals are method families, adaptation paths or other arrangements admitted by the comparison specification
- you need parity to publish one reproducible report rather than one opaque benchmark score
- downstream selection must recover comparator, normalization, bridge, and evidence pins without relying on one hidden scoring sheet

**First move.** Establish what the recipient wants to learn, explain or decide. To tell whether you are comparing alternatives or results about one subject, try completing the report in the recipient’s words (§4.1). Compare the methods if you need to know which is faster. Compare their findings about a particular pump if you need to know whether both reports indicate the same fault. Identify what each alternative includes. For a proposed arrangement, follow the work and help it would require. For an observed result, trace what went into it. Locate the differences that could affect the requested comparison (§4.2). Use an applicable comparison rule when one is given. When designing one, derive the rule and common conditions under §4.2. A.19.CPM suffices for a bounded comparison. Use G.9 when the recipient needs a report whose comparison can be reproduced.

#### G.9:0.1 — What goes wrong if missed

- benchmark reports present numbers from different windows, baselines, or comparator editions as comparable
- reuse across distinct source-local meanings, a reference-plane crossing, or a normalization mapping stays hidden until a disagreement appears downstream
- parity flattens a partial order into one scalar winner and silently changes what the comparison means

#### G.9:0.2 — What this buys

- one `ParityPlanRef` that fixes the plan edition, baseline, freshness, comparator, and bridge discipline up front
- one `ParityReport` that cites that plan edition and echoes its active baseline binding, pins, outcomes, and evidence trace by value
- one harness that downstream selection can consume without inventing a `G.9`-local CSLC gate or a shadow governance card

Illumination, coverage and regret are telemetry by default. To use them in dominance, declare the policy that authorizes the promotion and record its ID.

### G.9:1 — Intent

Provide a **notation‑independent** harness that:

* plans parity runs for one explicit subject—either one `EntityOfConcernRef` or target refs under their existing subject patterns—with a `ReferencePlane`, scope, window, applicable rules, CSLC comparability and admissibility references, comparator references (`CNSpecRef`, `CGSpecRef`, `ComparatorSpecRef`), and reproducibility pins for editions and policy ids;
* executes the comparison with a DRR and SCR evidence trace; when selection is current, **G.5** consumes its result and declares the selector outcome;
* publishes an edition-pinned **ParityReport** suitable for downstream consumption, shipping, refresh wiring, and RSCR.

### G.9:2 — Problem frame

Parity claims become non‑reproducible or non‑comparable when any of the following are implicit:

* evidence window and freshness regime,
* comparator semantics, including any normalization or comparability mapping,
* the active C.21 replay basis when DHC coordinates are compared, including the exact Characteristic, Scale, measurement definition, Method, MethodDescription or model, and time or population basis,
* reuse across distinct F.17 source-local meanings, kinds or ReferencePlanes (the relation relied on, crossing pins and any model-based loss calculation),
* dominance and `PortfolioMode` interpretation rules,
* gate outcomes (why a run abstained or degraded).

G.9 publishes the references needed to recover these inputs and outcomes when disclosing how the comparison was obtained (MOO). This disclosure cites the governing specifications without introducing a new governing specification reference.

### G.9:3 — Forces

* **Pluralism vs comparability.** Support justified comparisons across Traditions while preserving their differences in meaning and admissibility.
* **Partial orders.** Many targets are only partially ordered; parity reporting must preserve CSLC-admissible outcome shape (often declared set results rather than a single scalar; an archive may supply the compared candidates).
* **Edition sensitivity.** A reader must be able to tell which measurement and comparator definitions a parity run used, even after those definitions change. When DHC, QD, or OEE modes are used, the required definition pins are introduced only through the corresponding `Extensions` blocks; omit them when unused.
* **Telemetry versus objectives.** `IlluminationSummary`, coverage, and regret are report-only telemetry by default. A dominance change needs an explicit CAL policy id recorded in the audit pins.
* **Crossing visibility.** An actual E.18 flow crossing or A.21 gate used by parity retains its required `CrossingBundle`, pins and checks. Failure blocks the dependent publication or use.
* **Cross-sense and reference-plane reuse.** For transfer between distinct F.17 meanings, recover both cells and establish the required F.9 relation. A ReferencePlane crossing needs its own basis. Retain the grounds for each transfer. The applicable receiving model determines which results a numerical assurance penalty affects (A.6.7 §4.2, item 2).
* **Refreshability.** Parity must emit RSCR-relevant causes as canonical ids, with enough pins to identify the affected use and plan any needed rerun.

### G.9:4 — Solution
#### G.9:4.0 — G.Core linkage (normative)

This pattern binds to **G.Core** through the following manifest.

**GCoreLinkageManifest (G.9)** *(normative; expands per `G.Core:4.2`)*
Effective obligations/pins/triggers are computed as **union(expand(sets), explicit deltas)** under `Nil‑elision`.

* `CoreConformanceProfileIds` := {
  `GCoreConformanceProfileId.PartG.AuthoringBase`,
  `GCoreConformanceProfileId.PartG.TriStateGuard`,
  `GCoreConformanceProfileId.PartG.ShippingBoundary`,
  `GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted`
  }

* `RSCRTriggerSetIds` := {
  `GCoreTriggerSetId.CGSpecGate`
  }
* `RSCRTriggerKindIds` := {
  `RSCRTriggerKindId.EvidenceSurfaceEdit`,
  `RSCRTriggerKindId.PenaltyPolicyEdit`,
  `RSCRTriggerKindId.BaselineBindingEdit`,
  `RSCRTriggerKindId.TelemetryDelta`
  }
  *(Pattern-local deltas; cross-tradition or Bridge-calibration causes are wired via `G.9:Ext.CrossTraditionParity` and MUST NOT over-trigger parity runs that use one already recovered meaning and ReferencePlane.)*

* `DefaultsConsumed` := {
  `DefaultId.DominanceRegime`,
  `DefaultId.PortfolioMode`,
  `DefaultId.GammaFoldForR_eff`
  }
  *(Use each default when its operation needs it. G.Core.DefaultGoverningDefinitionIndex identifies the governing definitions CC‑G5.28, CC-G5.23 and CC‑G5.4 respectively.)*

* `CorePinSetIds` := {
  `GCorePinSetId.PartG.AuthoringMinimal`,
  `GCorePinSetId.PartG.CrossingVisibilityPins`
  }

* `CorePinsRequired` *(pattern delta; pin names only; all are id‑valued unless noted)* := {
  `ComparatorSpecRef.edition`,
  `TaskSignatureRef?`, `TaskMapRef?`, *(when a selector consumes the parity result; TaskMapRef only when its G.4 CAL gates are current)*
  `entityOfConcernRef?`, `targetRefs[]?`, *(exactly one subject branch)*
  `ClaimScope`, `EvaluationWindow`, `FreshnessWindows`,
  `BaselineSet`, `BaselineBindingRef`,
  `ParityPinSet`,
  `PlannedFillingRows[]?`,
  `EvidenceGraphId` *(report, and plan when existing graph evidence is used)*,
  `Budgeting?`,
  `EpsilonDominance?`,
  `UNM_id?`, `NormalizationMethodId[]?`, `NormalizationMethodInstanceId[]?`,
  `SCPRef.edition?`, `MinimalEvidenceRef.edition?`
  }
*(Nil‑elision applies; mode‑specific definition pins are introduced only by the corresponding `GPatternExtension` blocks.)*

* `TriggerAliasMapRef` := `∅`

#### G.9:4.1 — Objects and publication records

All objects below are **notation‑independent**; serialisations (if any) are handled in shipping and interop publication forms, not here.

**(1) `ParityPlan`** *(one `U.WorkPlan` episteme; `ParityPlan` is the local application name)*
A plan that fixes *what is being compared* and *under what pinned conditions*.

Minimal fields (conceptual; ids/pins only):

```text
ParityPlan := ⟨
  ParityPlanId(UTS),                       // continuing plan lineage
  planEdition,                            // one immutable edition
  CGFrameId?,                              // exact cited CG frame when the plan depends on one
  TaskSignatureRef?, TaskMapRef?,           // conditional G.5 input; TaskMap only for current G.4 CAL gates
  entityOfConcernRef? := EntityOfConcernRef, // one-EntityOfConcern branch only
  targetRefs[]?,                            // exact-target branch only; existing kinds and editions
  groundingHolonRef?,                       // required for the empirical grounding used by this claim
  referencePlaneRef := ReferencePlane,
  claimScopeRef := ClaimScope,
  EvaluationWindow,
  UNM_id?, NormalizationMethodId[]?, NormalizationMethodInstanceId[]?, // when “normalize, then compare” is required (ids only; semantics come from CN‑Spec / UNM)
  EpsilonDominance?,                       // optional ε-front thinning (ε≥0; id/param; pinned when used)
  PortfolioMode?, DominanceRegime?,         // cite each when the operation uses it, explicitly or through its governing default
  BaselineSet,                            // exact alternatives serving as the baseline, under their existing kinds and applicable editions
  BaselineBindingRef,                      // evidence-backed baseline-set reference that says what counts as baseline
  FreshnessWindows,
  CNSpecRef.edition, CGSpecRef.edition, ComparatorSpecRef.edition, // edition-pinned refs
  SCPRef.edition?,                         // optional (when a specific SCP profile must be pinned/cited)
  MinimalEvidenceRef.edition?,             // optional (when CG-Spec exposes minima profiles by ref)
  Budgeting?,
  ParityPinSet,
  EvidenceGraphId?, PathId[]?, PathSliceId?, // existing grounds where cited, plus the collection plan below
  EvidenceRequirements,                    // what the comparison must collect and retain
  PlannedFillingRows[]?                    // declaration-local A.15.3 content inside this WorkPlan; no independent row refs
⟩
```

`ParityPlanRef := <ParityPlanId, planEdition>` designates one immutable plan edition. Changing its subject, baseline binding, comparator edition, or another active value that can change the run or its interpretation creates a new `planEdition`.

For a new selection (G.5-3) pin `TaskSignatureRef` and the effective `PortfolioMode`. When that selector uses G.4 CAL gates, pin its `TaskMapRef` and require the map’s task-signature reference to match. For a declaration alone cite the task and inclusion basis and retain any selector inputs the parity contract requires. Omit inapplicable selector references. Pin the effective dominance rule and portfolio mode wherever used.

A later edition may retain the lineage ID only if it continues the same plan. Earlier `ParityPlanRef` values still resolve their original editions.

Exactly one subject branch is present. Use `entityOfConcernRef` when the report compares results about one EntityOfConcern. Use `targetRefs[]` when the targets themselves are compared; each ref keeps the kind and edition defined by its existing subject pattern. In particular, a G.5 method-family target is an exact `MethodFamilyRowRef`, and a generator-family target is an exact `GeneratorFamilyRowRef`.

See §8 for a comparison of two method rows and for the alternative question about their results for the same subject.

`BaselineSet` names the alternatives whose results provide the baseline. Keep their existing kinds. A reference identifies the applicable edition or condition when a change would affect the comparison. If the same exact alternatives are also the objects being compared, the same refs may occur in `targetRefs[]`. Otherwise `BaselineBindingRef` explains how the baseline bears on the named subject. Two service arrangements may use the same method with different allocations of work. For a comparison of those arrangements, an exact reference to the current arrangement can provide the baseline. A G.5 method-family baseline retains its exact family-row reference.

These values determine what is compared and when the parity claim is usable; do not add `ParityContextId`. If the plan relates expressions with distinct source-local meanings, first recover the exact F.17 cells and establish the required F.9 relation. A shared label, source note, or generic context identifier does not establish comparability.

**(2) `ParityPinSet`** *(pin set)*
A declared set of pins required for reproducibility and audit (editions + policy‑ids + UTS/Path pins).
G.9 specifies the contents of `ParityPinSet` under the common pin rules in `G.Core`.

**(3) `ParityReport`** *(UTS publication record; work-result or audit-facing publication record only when the neighboring source exists)*
A UTS-publishable parity publication record produced by a parity run under one `ParityPlanRef`. Work or audit occurrence claims use `A.15`/`A.15.1`; evidence-path claims use `A.10`/`G.6`; a separate named assurance claim uses `B.3`; and a gate decision uses `A.21` under its applicable profile. Keep each such occurrence, path, or result distinct from the report.

```text
ParityReport := ⟨
  ParityReportId(UTS),
  parityPlanRef := ParityPlanRef,
  entityOfConcernRef?, targetRefs[]?,        // exactly one subject branch is present
  TaskSignatureRef?, TaskMapRef?,           // echoed when the selector branch is used
  groundingHolonRef?, referencePlaneRef,    // echo the empirical ground when used
  claimScopeRef, EvaluationWindow,
  BaselineSet, BaselineBindingRef, FreshnessWindows,
  CNSpecRef.edition, CGSpecRef.edition, ComparatorSpecRef.edition,
  SCPRef.edition?, MinimalEvidenceRef.edition?,             // echoed iff used/pinned in the plan
  UNM_id?, NormalizationMethodId[]?, NormalizationMethodInstanceId[]?, // echoed iff used in the plan
  ParityHarnessRef, PortfolioMode?, DominanceRegime?, // actual harness and applicable choices
  OutcomeRefs,                              // parity/comparison results plus any G.5 outcome refs from a new selection or a declaration alone
  EpsilonDominance?,                        // echoed when used
  AbstainReasons[]?,                        // ids/labels (policy-bound) for abstain/degrade; refusal paths included
  TelemetrySummary? := ⟨IlluminationSummary?, coverage?, regret?⟩,  // report-only by default; promotion requires CAL policy-id pins
  GuardOutcomeTraceRef?,                    // pass/degrade/abstain trace + cited reasons (policy-bound)
  EvidenceTrace := ⟨EvidenceGraphId, PathId[], PathSliceId?⟩,
  CrossingPins?,                            // Bridge/CL/Φ/Ψ/Φ_plane pins, when crossings are invoked
  EditionPinsDelta?,                        // list changes from the plan, preserving all effective editions
  PolicyPinsDelta?,                         // likewise for effective policies including defaults
  RSCRRefs[]                                // parity RSCR test ids / trigger emissions
⟩
```

The report carries the `ParityPlanRef` and echoes the `BaselineBindingRef` used in that edition. For example, if `<PumpParityPlan, E4>` used `PumpBaselineBinding-E7` and a later `E5` changes the binding or comparator, an old report still resolves `E4` and `PumpBaselineBinding-E7`. A missing historical plan edition or binding is an unresolved required input; it is never replaced with the current value.

**Naming discipline.**

* Head names follow the existing kind definitions and LEX discipline.
* The older labels `ParityPlan@Context` and `ParityReport@Context` are retired. The suffix did not identify the object or the comparison basis. Use `ParityPlan` and `ParityReport`, with all operative conditions carried in explicit fields and exact refs.
* Tech/Plain twins follow E.10 rules (no drift‑inducing synonyms in Tech).

#### G.9:4.2 — Parity planning (one `U.WorkPlan`)

Start with the conclusion the report must support. To compare two methods on the same task, hold the task and the relevant starting conditions fixed. Each method can require different work. Comparing the arrangements for providing a service can require following the different work, assistance and outcomes each arrangement produces under the same external conditions. Decide how far to follow the parts and their interaction by asking where a difference could change the recipient’s judgement. The time spent on one operation may settle a question about that operation. It may leave waiting between operations, or the work of another participant, decisive for the service as a whole.

If you must design the comparison, take a task the recipient needs to perform. What must they be able to do or conclude with the result? Try the task with the result each alternative could supply. Identify when the recipient could act or justify the conclusion and where they would get stuck. Use those conditions to propose what to compare and by which rule (G.0 §4.5.1). Try keeping the proposed benchmark answers the same while varying an allowed method, use or dependence between parts. Could the recipient then need a different conclusion or a different explanation for it? Bring the missing distinction into the task, comparator or grounds for transfer. A known relation may already establish the answer throughout the intended range. If the task and comparator were supplied, check their applicability and use them. Record the conditions that make the resulting comparison repeatable:

1. **Fix the baseline set.** For the gain from a proposed change, trace what the recipient could do without it. If no earlier method exists, look for what someone else could supply or what would happen with the work left undone. For a request to beat the best available method, examine the rivals the claim covers (C.11 §4.2). Choose the exact alternatives whose results will serve as the baseline and justify their relevance. Keep the actual kind of each alternative. When a G.5 family supplies a baseline, identify its exact method-family or generator-family row edition. If a SoS-LOG rule or a finding about a family changes a baseline’s eligibility or interpretation, cite the applicable `SoS‑LOGBundleRef` or the finding and its conditions, directly or by `AdmissionEvidenceRef`. Retain the applicable edition. G.4 Acceptance governs any applicable acceptance thresholds.
2. **Bind subject, scope, and evaluation window.** Choose exactly one subject branch: one `entityOfConcernRef`, or exact `targetRefs[]` under their existing kinds and editions. For G.5 families, use `MethodFamilyRowRef` or `GeneratorFamilyRowRef`, not a bare lineage id. Record the `ReferencePlane`, `ClaimScope` and `EvaluationWindow`. An empirical claim identifies its `groundingHolonRef`. For a comparison of two proven operation-count bounds on a formal domain, identify the bounds, their proofs and the domain. A computer that stores a proof supplies no empirical premise merely by storing it.
3. **Define baseline-set reference.** Declare what counts as the baseline and how it applies to the selected subject in `BaselineBindingRef` (for example, through an EvidenceGraph path slice or an upstream shipped package or publication-record id). If `BaselineSet` also supplies the exact compared targets, say so and use the same refs by value; otherwise keep baseline and subject refs distinct.
4. **Set common comparison conditions.** Apply one declared `FreshnessWindows` policy to all baselines. If the commission compares alternatives under a common resource allowance, pin that allowance in `Budgeting`. Preserve any difference in staffing, expenditure or assistance that defines the alternatives being compared. For the same assigned jobs, compare what each arrangement requires and delivers on them. To compare the whole service, check whether offering it changes who would request what. Keep the starting circumstances comparable and include work the arrangement could create or avert (G.0 §4.5.1). Establish the grounds for attributing that difference to the offer (§4.3b).

    For a comparison of acquisition under equal training opportunities, hold the task family, threshold, adaptation budget, prior exposure and freshness conditions fixed as the claim requires. Identify what each candidate performed and what assistance it had. Work back from the first choice it had to make. Look for words, examples, prompts or tools that already make that choice. Equal help can leave the ability in question untested in both groups. Tie the performance to the attempt observed. A fresh attempt at a scheduled check establishes performance then. A reused result covers its original attempt. Identify any further grounds for when the ability first appeared, what produced it and whether it persisted. To see whether the task still requires unaided recognition, set that skill aside. Try choosing with the task inputs, other skills the learner can use and all the hints together, including the way material is selected. Could the learner now satisfy the test without recognising the occasion independently? To establish whether someone recognised the occasion unaided, look for evidence of their attempt before the help. If a new observation is needed, preserve that opportunity (C.2.8 §4.5). For a comparison of complete arrangements, record the training, staffing and support included in each and assess what each can deliver in the intended conditions. When transfer, retention, later efficiency, downside or corridor entry matters, keep the observations and baseline supporting that claim under C.22.1:8.

5. **Pin governance, CSLC comparability and admissibility references, and comparator references.** `CNSpecRef`, `CGSpecRef`, and `ComparatorSpecRef` are referenced with explicit edition pins.
6. **Pin measurement/comparator definitions (conditional).** Where parity depends on mode‑specific definition records (e.g., DHC/QD/OEE), pin the relevant definition ids/editions/policies. The minimum required pins are declared by the applicable `Extensions` blocks (e.g., `G.9:Ext.DHCParityPins`, `G.9:Ext.QDArchiveParity`, `G.9:Ext.OEEParity`) and the referenced records they cite.
7. **Bind comparator choice to CG-Spec.** Any numeric comparison or aggregation MUST be CSLC-admissible and cite the corresponding CG-Spec entry (`ComparatorSpecRef`). Compare corresponding coordinates on compatible scales and bases. A Pareto comparator can compare kWh with kWh and minutes with minutes in their own units. When a coordinate needs conversion or the admitted operation uses normalization, declare the applicable `UNM_id?`, `NormalizationMethodId[]?` and `NormalizationMethodInstanceId[]?` and work out what happens to the comparison. Multiplication by a common positive factor preserves order and equality. Convert thresholds and absolute tolerances in the same units. For any other tolerance, recover its rule and check that the conversion preserves the test. Check whether rounding could merge distinguishable values. Dividing by a different positive allowance for each alternative can reverse the order. Establish whether the recipient needs the shares or the original quantities. Justify the conclusion the comparator draws from the converted values across the intended range.
8. **Declare the required result.** An admitted A.19.CPM comparison returns relation or poset tokens. Preserve established incomparability. `CompareEligibility` can also withhold comparison if required evidence is missing. Pin the dominance regime when using dominance, including for a frontier. Pin the portfolio mode when the operation uses one. Each can cite its applicable default through `G.Core.DefaultGoverningDefinitionIndex`. IlluminationSummary, coverage and regret remain telemetry unless a cited CAL policy promotes them.
9. **Attach planned fillings when applicable.** If parity depends on planned slot fillings, this WorkPlan contains the relevant A.15.3 rows in `PlannedFillingRows[]`; each row points to a declaration member defined by its own pattern and has no independent reference or identity. Omit the field when no such row is needed.
10. **Publish the relation and its receiving use (when invoked).** For transfer between distinct F.17 meanings, establish the F.9 relation and the separate bounded-use claim and matching reliance. Cite any required calibration, CL and policy pins. The calibration summary does not decide parity admissibility. When relying on correspondence between kinds, establish its direction and where it is defined (C.3.3, KB-01 and KB-03). If the comparison relies on an inclusion between kinds, establish that inclusion in the source and check it separately for the corresponding kinds in the receiving scheme (KB-05). For a claim about an individual candidate, check its admissibility there and, if admitted, apply the receiving criterion, retaining `unknown` when the evidence leaves it open (KB-04). Reuse an earlier judgement when it suffices for this use. Perform any separately required new check. A plane relation keeps its own basis. Any numerical assurance penalty follows the applicable B.3 model for the named use.

#### G.9:4.3 — Execution protocol (run‑time / selector‑adjacent)

For one run under the pinned plan, follow these steps:

1. **Validate CSLC references and pins.** Validate the cited CSLC comparability and admissibility references, active pins, and witnesses. Apply the eligibility or acceptance checks required by the pinned comparison and refuse or abstain on non-admissible operations. When using G.5, record its branch trace in its own result vocabulary. For a new selection (G.5-3), use the planned `TaskSignatureRef` and add the matching `TaskMapRef` when the selector uses G.4 CAL gates. For a declaration alone (G.5-6), check the task, the current basis for inclusion and any selector inputs the parity contract requires (§4.1). If a live `A.21` gate consumes this check, cite its `GateDecisionResult` and add a `DecisionLog` only when needed for audit or reuse. The profile application and its action consequence remain governed by A.21. Do not create a `G.9`-local CSLC gate.
2. **Run the comparison and any required selection.** Apply the pinned comparator to the admissible comparison inputs and retain its lawful result shape in `ParityReport`. If a selector-facing result is required, apply **G.5** using the inputs for the applicable branch in step 1 and publish its declared outcome. An ordinary parity or benchmark report ends without G.5 when no selector result is needed.

   For uncertain profiles, [compare jointly possible values](../07-cluster-a-v---constitutional-principles-of-the-kernel/46-a-19-cpm---compare-admitted-profiles-under-a-declared-compar.md#a19cpm42---interpretation-notes--informative). Establish that at least one combination fits. A relation valid throughout follows from the evidence even when individual coordinates remain uncertain. If the relation varies, report only the alternatives or partial finding allowed by the comparator. When another candidate enters, check whether the comparison uses the whole field to set its scale or ordering. If pairwise preferences stay fixed, a new candidate can dominate an earlier survivor while each earlier strict dominance between retained candidates still holds.

   Distinguish inconsistent evidence from an established failure. Resolve conflicting bounds that must hold together before inferring a relation. If the profiles are consistent but none can meet the required limits, report that exclusion. If a required calibration is missing, follow the evidence policy. An admitted narrower comparison can return only its justified tokens. An `abstain` decision leaves the comparison slot unbound.

    For a bounded-specialization comparison, the report should include the active specialization profiles or equivalent pins so readers can recover the work-measure threshold target, prior exposure, elapsed time and resources spent reaching the threshold or the bounds known for each (C.22.1 §7), post-threshold efficiency when relevant, transfer, retention, downside field, and any corridor-entry baseline or evidence note from the report.

3. **Record the comparability mapping when used.** If `UNM_id?`, `NormalizationMethodId[]?`, or `NormalizationMethodInstanceId[]?` was declared, echo it in `ParityReport` or its explicit pins delta. Record the ids and any scoped notes required by the cited specification in the audit pins and SCR; cite the applicable `PathId` values.
4. **Publish trace.** Cite the `ParityPlanRef`, `BaselineBindingRef`, actual harness and applicable selector inputs. Link the results, refusals and restrictions to their evidence paths. Resolve all effective editions and policies from the report, including its references and changes from the plan. Record departures against the original plan. If a change can affect the run or its interpretation, use a new plan edition for the changed comparison and establish which observations still apply.

   **Can an earlier run answer the revised question?** Did the changed condition affect only how the result is judged? [Apply the new rule to what the old observations establish](../06-cluster-a-iv-a---signature-stack-boundary-discipline/13-a-6-0---u-signature---reusable-law-governed-declaration-epis.md#a604101---which-earlier-findings-still-settle-a-question-under-a-revised-rule). If the change could affect conduct from the start, find the first choice or transition it could alter. Even an unused allowance can change the strategy. To reuse a prefix, establish that the starting conditions and the behaviour up to the point needed support the same inference under the revised plan. Keep the original observations for what they still establish.

   Give the recipient the conclusion the report supports about the named methods, work or arrangements. When the work extends beyond the benchmark tasks, follow it from the inputs and help the intended performer has, including the instructions and tools available to an automated solver. Look for a step the test omits or the instructions already perform. If the test shares a possible cause of error with the method it tests, seek an independent basis for the expected answer. Explain what supports transfer to the intended work, or limit the result to the conditions compared. The distinction matters empirically: a systematic review of language-model benchmarks found widespread gaps in how their tasks and scores were related to the capabilities they claimed to measure. [Bean et al., 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/1967e0fc3aa6cbbace562f5cb8e3954e-Abstract-Datasets_and_Benchmarks_Track.html)
5. **Emit telemetry for refresh when produced.** Publish the telemetry pins or events used for refresh. Treat the values as report-only unless a CAL policy promotes them and its ID is recorded.

#### G.9:4.3a — Worked parity slice

For a comparison alone, stop with the justified relation. For a choice, apply the selection rule to the whole eligible field. [Compare the effect of adding a candidate in §8](11-g-9-parity-and-benchmark-harness.md#g98--archetypal-grounding), then follow the pump comparison from its plan to the requested shortlist.

#### G.9:4.3b — Conditional causal method rung parity

Use this extension only for comparisons of causal methods or causal-use claims. Start the screen with what each method can establish. Identify the event, the people or systems it concerns and the time covered. For observations, compare what is being predicted and under what conditions. For interventions compare the proposed actions, the alternatives and what the evidence establishes under each. Does the question also require comparing what would happen to the same case under both alternatives (C.28 §4.1)? A forecast under ordinary practice can leave the effect of changing that practice open (C.28 §4.1). If the original questions differ in a way that defeats comparison, abstain on that comparison. Within an authorized branch report any narrower comparison the evidence supports with its conditions.

```text
CausalRungParityScreen:
  comparedMethodsRef
  targetCausalityLadderRungSet
  causalSupportComponentTypeSet
  sameEstimand: yes | no | unclear
  sameOutcomeWindow: yes | no | unclear
  sameTransportEndpoints: yes | no | unclear
  cheapParityStop:
    comparableEnoughForFullRecord |
    crossRungDegrade |
    crossSupportComponentsDegrade |
    differentEstimandAbstain |
    differentOutcomeWindowAbstain |
    differentEndpointsAbstain |
    returnToC28
```

`causalSupportComponentTypeSet` records which methods rely on evidence paths/data regimes, identification, estimates, direct counterfactual sampling, simulation, or transport. Expose the difference and justify the proposed comparison under its causal-support conditions; a shared label does not make unlike components equivalent.

Open the full record only when comparison remains meaningful:

```text
CausalMethodRungParityRecord:
  comparedMethodsRef
  causalUseQuestionRef?: CausalUseQuestionRef
  targetCausalUseClaimKind: CausalUseClaimKind
  targetCausalityLadderRung: CausalityLadderRung
  causalEstimandRef: CausalEstimandRef
  declaredCausalityLadderBridgeOrLossRef?
  interventionBudgetOrActionSetRef?
  causalSupportComponentRefs: CausalSupportComponentRefs
  declaredCausalSupportLossRef?
  causalUseSupportResultRef?: CausalUseSupportResultRef
  causalFollowUpWindowRef
  outcomeMeasureRef
  sourcePopulationRef?
  targetPopulationRef?
  sourceDomainRef?
  targetDomainRef?
  sourceEnvironmentRef?
  targetEnvironmentRef?
  sourceDataGeneratingRegimeRef?
  targetDataGeneratingRegimeRef?
  transportabilityResultRef?
  estimateResultRef?
  parityVerdict: parityEstablished | degraded | abstain
  supportedParityUse
  unsupportedParityUse
```

The record names every changed transport endpoint that matters; population and semantic scheme do not substitute for domain, environment, or data-generating regime. Different rungs, estimands, windows, endpoints, or support components call for a justified correspondence with limits, a narrower supported comparison or abstention. For `degraded`, specify exactly which question survives, on what grounds and under what restrictions. G.9 makes the parity conclusion; C.28 supplies the cited causal-support result and does not authorize the benchmark conclusion.

#### G.9:4.9 — Extensions (pattern‑scoped; non‑core)

For ordinary parity finish after the applicable comparison and report in §4.3. Use §4.3b for causal comparisons. Use the extensions below for their active modes.

The extensions specify only the pins, references, policy IDs, triggers and links needed for each mode. The referenced patterns define what these mean.

**GPatternExtension block: `G.9:Ext.CrossTraditionParity`**
**GPatternExtension: CrossTraditionParity**
* **PatternScopeId:** `G.9:Ext.CrossTraditionParity`
* **GPatternExtensionId:** `CrossTraditionParity`
* **GPatternExtensionKind:** `DisciplineSpecific`
* **GoverningPatternId:** `G.7`
* **Uses:** `{G.7, F.9, E.18, A.21}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum; conditional on use):**
  * `BridgeId/BridgeCardId[]` *(for an actual F.9 sense correspondence; cite a card when used)*
  * `BridgeMatrixId?`
  * `CalibrationLedgerId?` / `BCT.id?`
  * `RegressionSetId?` / `SentinelId[]?` *(when sentinel wiring is used)*
  * `CL/CL^k/CL^plane` *(only the channel values consumed or required by the calibration, receiving rule or named assurance account)*
  * `Φ(CL) policy-id`, `Φ_plane policy-id`, `Ψ(CL^k) policy-id?` *(when required by the calibration, receiving model or rule, loss calculation or named assurance account)*
  * `CrossingBundleId?` *(required for an actual flow/gate use whose governing rule requires the bundle)*
* **RSCRTriggerSetIds:** `{GCoreTriggerSetId.BridgeCalibrationKit}` *(preferred; expands in `G.Core`)*
* **RSCRTriggerKindIds (delta, if any):** `∅`
* **Notes:** Apply the channel and receiving-use conditions of G.Core:4.2.3. A kind or plane correspondence keeps its own relation and receiving grounds; it creates no F.9 Bridge. The pins cite the calibration, loss model or crossing bundle consumed.

**GPatternExtension block: `G.9:Ext.SoSLogGuardNarration`**
**GPatternExtension: SoSLogGuardNarration**
* **PatternScopeId:** `G.9:Ext.SoSLogGuardNarration`
* **GPatternExtensionId:** `SoSLogGuardNarration`
* **GPatternExtensionKind:** `MethodSpecific`
* **GoverningPatternId:** `C.23`
* **Uses:** `{C.23, G.6, G.4}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum; conditional on use):**
  * `SoSLogRuleId[]` / `BranchId[]` *(ids as cited labels; semantics come from `C.23`)*
  * `FailureBehaviorPolicyId/SoSLogBranchId`
  * `EvidenceTrace.PathId[]` / `PathSliceId?`
  * `AcceptanceClauseId[]` *(when referenced)*
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.EvidenceSurfaceEdit, RSCRTriggerKindId.TelemetryDelta}`
* **Notes (wiring-only):** Explains **why** a parity run degraded/abstained by citing SoS‑LOG ids and evidence paths; does not redefine guard semantics.

**GPatternExtension block: `G.9:Ext.DHCParityPins`**
**GPatternExtension: DHCParityPins**
* **PatternScopeId:** `G.9:Ext.DHCParityPins`
* **GPatternExtensionId:** `DHCParityPins`
* **GPatternExtensionKind:** `MethodSpecific`
* **GoverningPatternId:** `C.21`
* **Uses:** `{C.21}`
* **⊑/⊑⁺:** `∅`
* **Required replay values and pins (minimum; conditional on DHC parity):**
  * `DisciplineRef`
  * `IntendedUse`
  * `ClaimScopeRef`
  * `ComparisonBasis`
  * `CharacteristicRef.edition`
  * `ScaleRef.edition`
  * `UnitRef.edition?`
  * `DHCMethodRef.edition`
  * `MethodRef`
  * `MethodDescriptionRef.edition?`
  * `MeasurementModelRef.edition?`
  * `CalibrationBasisRef?`
  * `TimeOrPopulationBasis`
  * `DHCDefinitionSetRef.edition?`
  * `TargetSliceRef?`
  * `DistanceDefRef.edition?`
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.EvidenceSurfaceEdit}`
* **Notes (wiring-only):** Carry exactly the active fields of the C.21 replay basis. `TargetSliceRef` appears only when the parity computation consumes that A.2.6 selection and states its relation to `ClaimScopeRef`. Compatible same-semantics readings use the admitted C.16 comparison basis directly. When a comparison relies on a relation between local senses, cite the obtaining F.9 relation, observed loss and the separate affirmative claim for the intended use, direction, rule and loss tolerance, with its current reliance basis. C.21 defines the DHC semantics.

**GPatternExtension block: `G.9:Ext.QDArchiveParity`**
**GPatternExtension: QDArchiveParity**
* **PatternScopeId:** `G.9:Ext.QDArchiveParity`
* **GPatternExtensionId:** `QDArchiveParity`
* **GPatternExtensionKind:** `MethodSpecific`
* **GoverningPatternId:** `C.18`
* **Uses:** `{C.18, C.19, G.5}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum; conditional on use):**
  * `DescriptorMapRef.edition`
  * `DistanceDefRef.edition`
  * `CharacteristicSpaceRef` with separate `characteristicSpaceDescriptionRef: U.EpistemeRef` *(when discretisation/topology is referenced; resolve the same-space pair under A.19:5.1.1.1)*
  * `EmitterPolicyRef`
  * `InsertionPolicyRef`
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta}`
* **Notes:** Pin the QD definitions used by the comparison; their semantics remain in `C.18`, `C.19` and `G.5`.

**GPatternExtension block: `G.9:Ext.OEEParity`**
**GPatternExtension: OEEParity**
* **PatternScopeId:** `G.9:Ext.OEEParity`
* **GPatternExtensionId:** `OEEParity`
* **GPatternExtensionKind:** `MethodSpecific`
* **GoverningPatternId:** `C.19`
* **Uses:** `{C.19, G.5}`
* **⊑/⊑⁺:** `∅`
* **RequiredPins/EditionPins/PolicyPins (minimum; conditional on use):**
  * `TransferRulesRef.edition`
  * `EnvironmentValidityRegionId`
  * `ExplorationBudgetPolicyId?`
  * `EvidenceTrace.PathSliceId?` *(for transfer‑keyed events)*
* **RSCRTriggerKindIds:** `{RSCRTriggerKindId.EditionPinChange, RSCRTriggerKindId.PolicyPinChange, RSCRTriggerKindId.TelemetryDelta}`
* **Notes (wiring-only):** For open-ended parity, cite the policies and editions above and connect their telemetry to refresh. If autonomy interacts with open-ended search, include the budget consumption and guard violations required by E.16-S7. The extension adds no core rule.

### G.9:5 — Interfaces (minimal I/O; conceptual)

| Interface                          | Consumes                                                                                                                                         | Produces                                                                                        |
| ---------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------- |
| **G.9‑1 `Plan_Parity`**            | exactly one subject branch—one `EntityOfConcernRef` or exact `targetRefs[]` under their existing kinds and editions—plus `GroundingHolonRef` when empirical grounding is used, `ReferencePlane`, `ClaimScope`, `EvaluationWindow`, `BaselineSet`, `BaselineBindingRef`, `FreshnessWindows`, `Budgeting?`, `EpsilonDominance?`, `CNSpecRef.edition`, `CGSpecRef.edition`, `ComparatorSpecRef.edition`, mode-specific measurement or normalization editions when used, `SCPRef.edition?`, `MinimalEvidenceRef.edition?`, `UNM_id?`, `NormalizationMethodId[]?`, `NormalizationMethodInstanceId[]?`, for G.5-3 `TaskSignatureRef` and with G.4 gates the matching `TaskMapRef`, for G.5-6 the task, current inclusion basis and any selector inputs required by the parity contract (§4.1), applicable portfolio and dominance settings, `ParityPinSet`, `EvidenceRequirements`, `EvidenceGraphId?`, `PathId[]?`, `PathSliceId?`, `PlannedFillingRows[]?` | one immutable `ParityPlan` WorkPlan edition and its `ParityPlanRef` |
| **G.9‑2 `Run_Parity`**             | `ParityPlanRef` and comparison inputs. For a selector-facing result with members already fixed, use **G.5-6 DeclareSetResult** with their current inclusion basis and the applicable inputs from §4.1. For a new selection use **G.5-3 Select** with the plan's `TaskSignatureRef` and conditional matching `TaskMapRef` | parity/comparison result refs and any resulting G.5 outcome refs. DRR and SCR pins with `PathId[]` and, when needed, `PathSliceId` |
| **G.9‑3 `Publish_ParityReport`**   | `ParityPlanRef`, parity-run trace refs, and active pins                                                                                   | `ParityReport` carrying the same plan ref and baseline binding (UTS publication record; emits canonical RSCR ids) |
| **G.9‑4 `Expose_ParityTelemetry`** | Telemetry deltas (archive changes, coverage/regret signals, etc.)                                                                                | Telemetry events carrying `PathSliceId?`, policy‑ids, and edition pins for refresh wiring       |

*Publication records are conceptual here; serialisations belong in shipping and interop publication forms (see `G.10` and interop annexes), not in `G.9`.*

### G.9:6 — Conformance Checklist (CC‑G9)

**CC‑G9‑CoreRef (normative).**
G.9 conforms only if it satisfies the **effective** set of `CC‑GCORE‑*` declared in **G.9:4.0 GCoreLinkageManifest** (including trigger typing, Default Governing Definition Index links, and P2W split).

1. **CC‑G9.1 — Exact comparison boundary, common freshness rules, applicable budget and pinned spec editions (local).**
   A `ParityPlanRef = <ParityPlanId, planEdition>` **SHALL** resolve one immutable plan edition. That ParityPlan **SHALL** choose exactly one subject branch: one `EntityOfConcernRef`, or `targetRefs[]` under their existing kinds and editions. It **SHALL** name `GroundingHolonRef` when empirical grounding is used. It **SHALL** also name `ReferencePlane`, `ClaimScope`, `EvaluationWindow`, baseline set and binding, evidence requirements and references to existing evidence used, and **SHALL** declare a single `FreshnessWindows` shared across baselines. `BaselineSet` supplies the target refs only when the plan explicitly identifies the same refs in both places; otherwise `BaselineBindingRef` relates the separate baseline to the named subject. When the commission specifies a common resource allowance, the plan **SHALL** pin it in `Budgeting` and apply it across the baselines. The plan **SHALL** preserve resources or support constitutive of each alternative when the arrangements themselves are compared. `ParityPinSet` **SHALL** include the editions required by the referenced specification, comparator, and any measurement or normalization method in use (at minimum `CNSpecRef.edition`, `CGSpecRef.edition`, `ComparatorSpecRef.edition`).

   When designing a plan, establish how the chosen tasks, baseline and comparison rule bear on the conclusion the recipient needs. Where a prescribed plan answers a narrower question, identify which conclusion can already be delivered and the grounds still needed for the intended use.
   If the parity run depends on planned slot fillings, its exact `ParityPlan` WorkPlan **SHALL** carry the relevant declaration-local A.15.3 rows in `PlannedFillingRows[]` (nil-elision when not applicable). Each row resolves only inside that WorkPlan and has no independent reference, kind, or edition.

2. **CC‑G9.2 — Mode‑specific definition pins are declared via Extensions (local; conditional).**
   When parity depends on mode‑specific definition records beyond the pinned governing spec refs (e.g., DHC/QD/OEE), the ParityPlan/Report **SHALL** include the corresponding `GPatternExtension` blocks and satisfy their `RequiredPins/EditionPins/PolicyPins` (typically carried inside `ParityPinSet`, and echoed via pins deltas in audit):
   * DHC parity → `G.9:Ext.DHCParityPins`
   * QD archive parity → `G.9:Ext.QDArchiveParity`
   * OEE parity → `G.9:Ext.OEEParity`

3. **CC‑G9.3 — CSLC-admissible orders and arithmetic (delegation point + local constraint).**
   Delegated to `CC‑GCORE‑SET‑1` (and the relevant G.5 `PortfolioMode` / selected-set semantics). Additionally: any numeric comparison or aggregation invoked by parity **SHALL** be CSLC-admissible and cite the corresponding CG‑Spec entry; non-admissible operations (e.g., ordinal means / mixed‑scale weighted sums) **SHALL** be refused or abstained with path‑cited trace (citation only; arithmetic admissibility comes from `CG‑Spec`/`MM‑CHR`).

4. **CC‑G9.4 — Normalization discipline (local citation only).**
   When the comparator or an operand requires a CSLC-admissible comparability mapping, the ParityPlan **SHALL** cite the mapping and its applicable ids (`UNM_id?`, `NormalizationMethodId[]?`, `NormalizationMethodInstanceId[]?`) and compare the mapped values. A componentwise comparison may use the native units of different characteristics when operands match within each coordinate.
   If such mapping ids are used, the ParityReport **SHALL** echo the same ids (directly or via explicit pins deltas) so the run is reproducible and auditable without unrecorded information.
   The harness **SHALL NOT** define a local mapping.

5. **CC‑G9.5 — Dominance/PortfolioMode interpretation & telemetry separation (local).**
   `ParityPlan` and `ParityReport` **SHALL** identify the dominance regime for operations using dominance and the portfolio mode for operations using a portfolio. Cite each applicable reference or its governing default in `G.Core.DefaultGoverningDefinitionIndex`. Bind and record a policy for any non-default promotion.
   `IlluminationSummary`, coverage, and regret **SHALL** be treated as telemetry (report-only by default); any promotion into dominance is an explicitly pinned CAL policy and **MUST** be recorded in the audit pins and SCR.

   5a. **CC‑G9.5a — Adaptation parity disclosure (local; conditional).**
   When the parity claim concerns bounded specialization, the ParityPlan and ParityReport **SHALL** pin the declared task family or target scope cut, the work-measure threshold target, adaptation budget, prior exposure, and the performer and assistance relevant to the claimed capability. Specify the starting point, what counts as resource use and how you recognise the first qualifying result. In the report give elapsed time and resources used to reach the threshold or the bounds the observations support for each. Say when either is unknown (C.22.1 §7). Identify any additional grounds for dating acquisition itself. Retain the basis for any transfer, retention, later exploitation efficiency, downside or corridor-entry claim that affects the comparison.

6. **CC‑G9.6 — Epsilon‑front thinning (local; conditional).**
   If ε‑front thinning is used, `EpsilonDominance (ε≥0)` **SHALL** be explicit in the plan/report and pinned (param/id) such that the same ε is reproducible.

7. **CC‑G9.7 — Crossing visibility (delegation point).**
   Delegated to `CC‑GCORE‑CROSS‑1` and `CC‑GCORE‑PEN‑1`. This item remains as a stable delegation point for visibility of the actual crossings and application of the model specified under A.6.7 §4.2, item 2.

8. **CC‑G9.8 — Report replay and evidence trace completeness (local).**
   A ParityReport **SHALL** carry the `ParityPlanRef` and `BaselineBindingRef` used for the run, echo `TaskSignatureRef` and any required `TaskMapRef` for a new selection and retain any such references required for a declaration alone (§4.1), and include an EvidenceTrace with `EvidenceGraphId` and the relevant `PathId[]` (and `PathSliceId?` when needed), covering inclusions, refusals, abstentions, and degradations. For a selection to be replayed, follow the report back to the inputs and rule of that run, including any random choices needed to reproduce the result (G.5 §4.4a and CC-G5.2). If the historical plan edition or binding cannot be resolved, identify which input is unresolved and what it prevents you from establishing. Retain the original reference.

9. **CC‑G9.9 — Telemetry hooks are emitted with pins (local).**
   When parity emits telemetry for refresh, emitted telemetry **SHALL** carry the active edition pins and policy‑ids needed to re‑run parity (including the active subset of `ParityPinSet` relevant to the emitted event).
   In particular, telemetry items SHOULD cite `PathSliceId` when available, and **SHALL** include the policy id governing the telemetry interpretation.
   Mode‑specific definition pins **SHALL** be included as declared by the active `Extensions` blocks (e.g., `G.9:Ext.QDArchiveParity`, `G.9:Ext.OEEParity`, including `EnvironmentValidityRegionId` when OEE parity is in scope).

10. **CC‑G9.10 — RSCR parity tests are published (local).**
    Parity publication **SHALL** include RSCR parity tests (via `F.15` harness refs) that cover negative/refusal paths relevant to this plan (missing pins, edition drift, missing bridge calibration refs, etc.).

11. **CC‑G9.11 — GateCrossing visibility (delegation point).**
    Delegated to `CC‑GCORE‑CROSS‑1` and the applicable GateCrossing/CrossingBundle harness checks (`E.18`, `A.21`, `F.9`, and relevant Part G bridge or crossing wiring).

12. **CC‑G9.12 — Tech‑register lexical discipline (local).**
    Tech prose and heads **SHALL** follow E.10: do not introduce drift‑prone primitives (e.g., “metric” as a Tech primitive); reference the source pattern's canonical terms and pinned refs.

13. **CC‑G9.13 — MOO disclosure for parity (local).**
    `Run_Parity` / `Publish_ParityReport` **SHALL** record the ParityHarness identity (UTS ids) and the active pins required to interpret the outcome (editions + policy‑ids), so the reader can recover the harness and pins from the parity record itself.

14. **CC-G9-CLP-1 - Causal method rung parity.** For a report comparing causal methods, the comparison SHALL begin with `CausalRungParityScreen`. When full parity remains plausible, the report SHALL declare target causality-ladder rung, causal-use claim kind, `causalEstimandRef`, interventional-action basis, causal support-component refs, exact transport endpoints and transportability result when needed, estimate result when needed, bridge and loss where rungs differ, and `causalUseSupportResultRef` when relevant C.28 support is consumed. Where parity cannot be established, the report SHALL state the narrower supported comparison with its conditions or abstain.

### G.9:7 — Anti‑patterns and remedies

* **AP‑1 Hidden edition drift.** Remedy: require edition pins in `ParityPinSet`; treat changes as RSCR‑relevant via canonical trigger kinds.
* **AP‑2 Baseline set is informal prose.** Remedy: require `BaselineBindingRef` and EvidenceTrace pins.
* **AP‑3 Comparator semantics are “whatever the code did”.** Remedy: `ComparatorSpecRef.edition` (and any normalization/comparability refs) must be cited and pinned.
* **AP‑4 Cross-sense or reference-plane reuse without its obtaining relation and visible pins.** Remedy: recover the exact F.17 cells and cite the obtaining F.9 relation when local meanings differ; cite the exact reference-plane crossing basis and visibility records when planes differ (delegated to G.Core).
* **AP‑5 Parity report becomes a hidden scoring sheet.** Remedy: preserve CSLC-admissible outcome shape and keep telemetry as telemetry unless explicitly policy‑promoted by the governing policy pattern.
* **AP‑6 “Metric” as a primitive in Tech.** Remedy: name the exact `CharacteristicRef`, `ScaleRef`, `UnitRef` when applicable, `DHCMethodRef` for DHC, `MethodRef`, and the C.16 reading content or its result episteme; add `DistanceDefRef` only when used. “Metric” may appear only in Plain with a pointer to those canonical objects.
* **AP‑7 Hidden DHC replay drift.** Remedy: carry every active field of the C.21 replay basis and verify comparability. A changed observation may be just what the comparison asks about. An unresolved or incompatible meaning prevents the comparison that requires it. Register refresh tests only for a named receiver that consumes those changes.

### G.9:8 — Archetypal grounding

**Which comparison changes when a candidate enters?** Under componentwise minimization, A=(8,3) and B=(10,2) trade cost against time. An admitted comparison can return the singleton `{A ∥ B}`. If A and B are all eligible candidates, both are nondominated. Add C=(7,2) and the frontier becomes `{C}` while the relation between A and B stays the same. Under a comparator that admits intervals, take A=(8,[3,4]) and B=(10,2). Every allowed value for A’s time still gives incomparability. With A’s time in [1,4], A may dominate B or the two may trade off.

**Compare two pump-triage method rows.** The team from the G.5 example wants a reproducible comparison of the two exact selector-row editions, not a claim that one Method is universally better. Both rows use the same scheme, units, and ReferencePlane, so no normalization or crossing branch is needed.

```text
ParityPlanRef = <PumpTriageParity, E2>
targetRefs = [<ThresholdTrendReview-local, R3>,
              <SpectralResidualReview-local, R2>]
entityOfConcernRef = absent
groundingHolonRef = PumpMaintenanceProgram-H1
referencePlaneRef = PumpVibrationTriage-RP1
claimScopeRef = PumpFleet-F7-VibrationTriageClaims-E1
EvaluationWindow = 2026-08-01T00:00Z .. 2026-08-07T23:59Z
BaselineSet = [<ThresholdTrendReview-local, R3>,
               <SpectralResidualReview-local, R2>]
BaselineBindingRef = PumpTriageBaselineBinding-E1
FreshnessWindows = { sensorSeries: at-most-24h-old-at-run,
                     evidencePath: at-most-72h-old-at-run }
CNSpecRef.edition = PumpCN-E2
CGSpecRef.edition = PumpCG-E4
ComparatorSpecRef.edition = PumpTriageComparator-E3
TaskSignatureRef = PumpVibrationTriage-T1
TaskMapRef = absent                         // this G.5 case uses no G.4 CAL gate
ParityPinSet = [PumpCN-E2, PumpCG-E4, PumpTriageComparator-E3, PumpVibrationMeasureSpec-E2]
EvidenceGraphId = PumpTriageEvidence-E5
PathId[] = [PumpReadings-P7]
PathSliceId = PumpParitySlice-S2
EvidenceRequirements = readings, comparison inputs, outcomes and paths, including stops
PortfolioMode = Archive (G.5 default for a new selection)
requested selector output = unordered Shortlist if selection is supported
```

The plan explicitly says that `BaselineSet` and `targetRefs[]` contain the same two row refs. `EvaluationWindow` bounds the observations and results included in the comparison. `FreshnessWindows` asks a different question at run or reuse time: whether each required input and evidence path is still recent enough to rely on. If the question instead concerns agreement on the fault in `Pump-P17`, compare the findings. In that plan put `Pump-P17` in `entityOfConcernRef`, leave `targetRefs[]` absent and use `BaselineBindingRef` to say how the two method rows supply results about that pump.

For the original comparison of methods the team requests an unordered shortlist. The comparison report carries `parityPlanRef=<PumpTriageParity, E2>`, `BaselineBindingRef=PumpTriageBaselineBinding-E1` and the actual harness and policies, including `Archive`, and paths for the readings and comparison (`ComparatorRun-P3`). Suppose the comparator asks only whether each method can review the specified 24-hour series within 30 minutes. If the cited results establish that both can, they tie on this test. That does not settle which runs faster. The comparison is complete. The requested shortlist still needs its inclusion basis.

**Which rows can the planner retain?** Suppose `PumpTriageEligibility-E1` in [G.5 §0.5](07-g-5---method-family-registry-dispatch-and-selected-set-resul.md#g505---minimum-ordinary-slice-and-bounded-non-use) still covers this use. Both Methods can review the specified 24-hour series within 30 minutes. The decision keeps both and gives no preference. Apply `DeclareSetResult` to return the unordered shortlist of ThresholdTrendReview-local R3 and SpectralResidualReview-local R2 with those conditions and that decision as its basis. The request in the plan alone would not justify this result.

For a new selection, use G.5 S3 with the current task and evidence. If the additional calibration rule of [G.5 §0.6](07-g-5---method-family-registry-dispatch-and-selected-set-resul.md#g506---reuse-a-local-grouping-then-register-it-publicly-when-needed) applies and calibration evidence is missing, that rule requires abstention. The plan above imposes no such rule by itself.

**Conditional specialization case.** Loop-engineering parity may add further pins after the ordinary comparison boundary above is complete. An evaluation program, benchmark script, or dashboard is part of the evaluation or comparison procedure; it is not the Characteristic being improved.

- Two agentic search setups both claim bounded specialization on the same declared task family.
- Hold the target, checking schedule, budget, available assistance, relevant exposure and entry conditions fixed. Setup A passes at the first check. B passes only at a later check. This establishes the order of observed passes. At the retention check only B passes, and only B succeeds on the specified unpractised tasks. Establish any attribution of transfer to training separately. Suppose the new task names the method to use. To credit B with applying that method, look for the steps it used. A different method might also succeed. For independent selection, look for a record of B choosing before anyone named the method or gave feedback. Check the clues in earlier tasks and in the choice of materials (C.2.8 §§4.3, 4.5). If earlier help could settle the choice, look for an occasion within scope where it leaves the choice open. Where possible, keep the earlier clues and vary a fact of the task that calls for a different method. If a new observation matters, allow for prior exposure and withhold any prompt that would supply the choice. The attempt can show what B selects then. If the assignment prescribed the only permitted method, B had no choice of method to make under that assignment. Where there is no evidence of an independent opportunity, success with the given method leaves B’s ability to choose independently open. [NIST’s January 2026 draft on benchmark evaluations](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-2.ipd.pdf#page=21) discusses how instructions can change which ability an evaluation measures.
- Their `ParityReport` names the controls, evidence and telemetry. With A and B the only eligible alternatives, a Pareto frontier on earlier observed success and better later performance retains both. The comparison still needs its subject, scope, windows, baseline binding and comparator editions.

**Show-A — Multi-tradition parity for decision systems.**
Decide whether two reported methods were compared on the same decision problem. Suppose one report measures the error in predicting tomorrow’s failure; another measures the downtime after choosing whether to intervene. A common week of observations does not turn prediction error into downtime. To compare interventions, specify the two decision rules, common outcome and exposure conditions, then establish or calculate that outcome for both. The two original reports can still answer their own questions. ParityPlan pins the evidence window and comparator references. ParityReport publishes what the comparison established and the supporting evidence. A commissioned selection adds its declared outcome. Identify each actual family from a G.2 SoTA pack or a current source. For a comparison of causal methods or a causal-use claim, apply the screen in §4.3b. With only those two reported measures, neither report gives the missing intervention comparison. If both methods also support a common prediction task, compare them on that task with its own evidence and limits.

**Show-B — QD parity (for example, CMA-MAE `arXiv:2205.10752` and DQD `arXiv:2106.03894`).**
For a quality-diversity comparison, suppose a music group keeps generated phrases in two tempo bands. Both archives use the same band boundaries, listening panel, ten-point rating and rule of keeping the highest-rated phrase in each band. Archive A has a slow phrase rated 8 and a fast phrase rated 6. Archive B has a slow phrase rated 9 and no fast phrase. Which archive supplies a choice in both bands? A does. Which supplies the higher-rated slow phrase? B does. If one archive merged the bands, use tempo tags on the retained phrases to determine which bands those phrases cover. The ParityPlan identifies the descriptors, distances and insertion rules used. The ParityReport names the archive states and reports those comparisons separately.

**Show-C — Open-ended parity (POET `arXiv:1901.01753` as an environment–method co-evolution lineage).**
In an open-ended puzzle search, distinguish finding a new puzzle from transferring a solver to it. Two solvers trained on the old maze are frozen before the new maze is generated. Both clear the old maze in the agreed move budget. On the newly generated maze, only the second solver clears it without further training under that same budget and success rule. Use the second trace to show a recorded success. For a live demonstration check that the setup can reproduce it. To assess a double-budget trace under the old limit, first establish the same starting state and show why the solver would behave and the maze respond the same way up to the earlier of termination and that limit. Check whether the prefix reaches the goal. The ParityPlan identifies the environment, transfer test and exploration policy editions. The ParityReport connects the reported result to those test traces. A changed policy reopens its dependent comparisons under G.11.

**Show-D — Causal method rung parity.**
A team compares an observational predictor, an intervention optimizer, and a counterfactual policy strategy under one "best causal method" headline. The team first applies `CausalRungParityScreen`. If differences in rungs, support components, estimands, endpoints or outcome windows make the proposed comparison untenable, it stops at the screen. Report only an independently supported narrower comparison within the permitted branch or abstain.

When full parity remains plausible, `G.9` requires `CausalMethodRungParityRecord`. For each method, the record states `targetCausalUseClaimKind`, target `CausalityLadderRung`, `causalEstimandRef`, interventional-action basis, the support components consumed, relevant C.28 support result, follow-up window, outcome measure, changed transport endpoints, and estimate-result basis.

For different rungs identify the applicable `declaredCausalityLadderBridgeOrLossRef`. Retain any transportability and estimation results required by the comparison. For degraded parity state the common claim that remains, its conditions and grounds. Without one, abstain. If a selection is also required, G.5 can report the selected members for each supported comparison.

### G.9:9 — Cited Records (what this pattern publishes)

**Exports (UTS‑publishable, edition‑pinned):**

* `ParityPlan` and its `ParityPlanRef` (one `U.WorkPlan` episteme and immutable edition reference; any planned-filling rows remain declaration-local content)
* `ParityReport` (UTS publication record carrying the plan and baseline-binding refs; work-result or audit-facing publication record only when the neighboring source relation is live)
* DRR and SCR refs by id and, when applicable, `PortfolioPackRef?` and selector-output refs by id, for downstream consumption.
* Telemetry pins and events by id, for refresh wiring (`G.11`) and RSCR harnesses (`F.15`).

### G.9:10 — Relations

**C.27 temporal-claim relation.**

- C.27 may flag: dynamic parity when a benchmark compares rate-change, rhythm change, recovery speed, intervention effect, effort budget, or dynamic outcome.
- This pattern keeps: baseline, freshness, comparator edition, effort/budget parity, bridge discipline, parity plan, parity report, and reproducible benchmark publication.
- A faster improvement can settle a comparison of observed rates while leaving the cause or the preferred method open. A `dyn2BenchmarkParityBlock?` in a source can supply inputs. Establish the comparison separately.
- For a dynamic comparison, recover the temporal claim (C.27), baseline, sampling and applicable adaptation, intervention or effort windows. Identify the measures and what must be common about effort or budget (§4.2). For a claim about the effect of an input, recover the grounds for that dependence. Resolve any local `dynOrderCompared`, `G9ParityPlanRef` and `G9ParityReportRef` against that claim, `ParityPlanRef` and the actual report, if any. Use G.5 for any requested selector result.

**C.29 mathematical-lens use relation.**

- C.29 may flag: parity or benchmark input whose comparator, distance, descriptor geometry, embedding, normalization, surrogate model, learned representation, parity measure, model-family label, or model-selection basis depends on a mathematical lens that changes the parity claim and is missing, under-specified, or overread.
- This pattern keeps: baseline set, freshness, comparator edition, normalization ids, bridge discipline, parity plan, parity report, and reproducible benchmark publication.
- The `C.29` mathematical-lens account is a cited input to parity. `G.9` governs the benchmark report and conclusion, and `G.5` governs any selector-facing output declaration. Parity-measure admissibility comes from the cited `CG‑Spec`/`MM‑CHR`.
- If the comparison lacks a suitable mathematical representation or calculation, start from the work being compared. Trace the proposed ranking or choice back to the property on which it depends. Use C.29 §4.1 to construct the correspondence and check what it permits. If someone draws a stronger conclusion than the calculation warrants, vary a feature of the work the model omits and check what follows. Cite the applicable `C.29` output for that use. It may be `NoMathLensUseNeeded`, `MathLensUse.LensCandidateNote`, `MathLensUse.OneLine`, `MathLensUse.MiniCard`, `MathLensUse.FullCard`, or `NeighborGoverningPatternNote`. Use the least costly adequate account for the requested conclusion and its required grounds. Use the full card when the comparison requires it.

**Builds on:** `G.Core`, `G.6`, `F.15`, `E.17`, `E.18`, `A.21`, `F.17`, `E.5.2`, `E.10`. Use `G.5` when the commission includes selection and `G.4` when the comparison consumes an acceptance rule.
**Publishes to:** **UTS** (plan/report ids), **G.11** (refresh wiring), **G.10** (shipping publication form; parity records are cited records).
**Uses:** **G.0**, **A.19**, `A.2.6` for exact `U.ClaimScope`, **F.9**, and `C.28` when parity compares causal methods or causal-use claims.
**Uses (optional, via Extensions):** **G.7**, **C.18 and C.19** (QD/OEE wiring), **C.23** (SoS‑LOG narration and failure‑policy pins).

### G.9:11 — Working reading checks

- Do the baselines and other inputs meet the freshness and comparison rules that apply to each? Different observed values can be the object of the comparison. Resolve any incompatible measurement or normalization meanings before relying on the result.
- Use the report and its cited sources to derive the comparison under the conditions held fixed. Could the same reported results warrant different conclusions for the intended use (§§4.2–4.3)? Give the grounds that settle the difference or limit the claim.
- If a scalar winner is being claimed where only a selected set or partial order is CSLC-admissible, parity is overclaiming and should publish the CSLC-admissible outcome shape instead.

### G.9:End
