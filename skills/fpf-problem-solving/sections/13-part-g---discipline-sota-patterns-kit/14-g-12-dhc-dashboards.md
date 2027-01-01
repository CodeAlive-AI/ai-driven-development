## G.12 — DHC Dashboards (Discipline-Health Time Series and Views)

> **Status:** Stable


### G.12:0 — Use This When

Use G.12 to arrange recorded C.21 results across windows, present one or more of them on a dashboard or keep that view up to date.

Start with what the reader needs to establish, explain or decide. For a requested figure, use its definition to find the observations, scope and period it requires (C.21 §4.1). Choose the discipline, population, part or combination at issue and the windows that matter to that use. Look for C.21 results covering that work and period. Could different groups or interactions give the same readings but a different answer? Use §4.2 to select what the reader needs to tell them apart. Use a local view when that supplies the whole requested result.

Do not use G.12 for one ordinary field-health claim, to manufacture measurements from rows, to turn a dashboard into evidence or authority, or to require publication and telemetry for every C.21 use.

### G.12:1 — Intent

Produce a reproducible discipline-health series and view while keeping these objects separate:

1. C.16 measurement results and their C.2.1 coordinate-result epistemes;
2. one optional C.2.1 `DHCSeries` episteme that orders the coordinate-result refs by window;
3. rows and slices that represent those results or series;
4. any E.24.PUB publication occurrence, form, carrier, audience, and availability interval; and
5. any measurement, series-assembly, rendering, upload, or refresh Work.

### G.12:2 — Problem Frame

Dashboards drift or become misleading when they:

* treat `ClaimScope` and a selected `TargetSlice` as one field;
* copy a value without its C.21 replay basis;
* average nominal or ordinal values or mix Units;
* hide normalization, distance, comparison, or target-band rules;
* require a Bridge for every source difference or omit F.9 when distinct local senses are related;
* turn a row, screenshot, UTS name, form, or carrier into the measurement or series episteme;
* turn selected sets or archives into one scalar winner; or
* rebuild everything because changed definition and evidence pins cannot be localized.

### G.12:3 — Forces

| Force | Tension |
| --- | --- |
| Readable view vs replay | A useful dashboard should be easy to read, while every relied-on coordinate must return to its exact definition and result. |
| Stable history vs changed definitions | A new method or Scale edition may invalidate trend comparability without changing historical results. |
| Optional publication vs local use | A local view may be enough; audience availability adds a separate publication relation. |
| Selective refresh vs process burden | Refresh needs pins that identify the changed basis and the affected results, but a one-off view needs no telemetry framework. |
| Set-valued results vs headline pressure | A view can summarize without manufacturing a scalar winner. |

### G.12:4 — Solution

#### G.12:4.0 — G.Core linkage

This pattern consumes G.Core obligations only for the branches opened.

**GCoreLinkageManifest (G.12)**

* `CoreConformanceProfileIds` := `{GCoreConformanceProfileId.PartG.AuthoringBase, GCoreConformanceProfileId.PartG.TriStateGuard, GCoreConformanceProfileId.PartG.UTSWhenPublicIdsMinted, GCoreConformanceProfileId.PartG.ShippingBoundary}`.
* `RSCRTriggerSetIds` := `{GCoreTriggerSetId.BridgeCalibrationKit}` only when crossing or refresh wiring is used.
* `RSCRTriggerKindIds` := `{RSCRTriggerKindId.LegalitySurfaceEdit}` only when a persisted series or view depends on that surface. Optional panels add only their own declared trigger kinds.
* `DefaultsConsumed` := `∅`; portfolio defaults become current only through `G.12:Ext.PortfolioTelemetry`.
* `CorePinSetIds` := `{GCorePinSetId.PartG.AuthoringMinimal, GCorePinSetId.PartG.CrossingVisibilityPins}` with nil-elision.

The minimal durable series basis is `DHCSeriesRef.edition`, `DisciplineRef`, `IntendedUse`, `ClaimScopeRef`, `ComparisonBasis`, exact coordinate-result refs, and their windows. Each coordinate resolves the complete `DHCReplayBasis` from C.21. `PathSliceId[]`, crossing pins, public-name rows, shipping pins, publication refs, and telemetry pins are conditional.

#### G.12:4.1 — Objects

| Local name | Exact object | Boundary |
| --- | --- | --- |
| `DHCCoordinateResultRef` | Ref to one persisted C.21/C.16 coordinate-result episteme and its active C.21 replay basis. | It is not a row, series, evidence path, or acceptance decision. |
| `DHCSeries` | One C.2.1 episteme whose EntityOfConcern is the discipline and whose ClaimGraph orders coordinate-result refs by their stated windows under one intended use, ClaimScope, and comparison basis. | It is not a public U-kind, publication occurrence, dashboard, carrier, or Work. |
| `DHCRow` | One representation element showing the reference to the coordinate result and selected readable fields. | It does not compute, establish, or replace the result. |
| `DashboardSlice` | A dashboard representation or grouping over references to the rows, results or series. Use C.29 when an unresolved mathematical representation or transfer question matters to the dashboard use. | It adds no comparison, normalization, acceptance, or selection semantics. |
| `DHCTelemetryPin` | A G.11-facing refresh payload with a canonical trigger, exact affected scope, and changed definition, window, evidence, or policy pins. | It is not evidence, currentness, an edition relation, or refresh Work. |
| dashboard publication | An E.24.PUB occurrence for one exact selected episteme edition expressed by the dashboard form, with its audience, bounded use, carrier, and availability interval. The selected edition may be a series, a coordinate result, or a view independently constituted as a C.2.1 episteme. | A view element, UTS row, rendering, upload, or release label does not supply episteme identity or make publication obtain. |

Conceptual forms:

```text
DHCSeries := <
  DHCSeriesRef.edition,
  DisciplineRef,
  IntendedUse,
  ClaimScopeRef,
  ComparisonBasis,
  CoordinateResultRefs[],
  WindowOrder,
  DHCDefinitionSetRef.edition?,
  TargetSliceRef?,
  CurrentnessRuleRef?
>

DHCRow := <
  RowId,
  DHCCoordinateResultRef,
  Window,
  DisplayedValue,
  DisplayedScaleOrUnit,
  DisplayedStance?,
  DisplayAnnotations?
>

DashboardSlice := <
  DashboardSliceId,
  DHCSeriesRef.edition?,
  IncludedCoordinateResultRefs[],
  IncludedRowIds[],
  ViewSpecRef?,
  Annotations?
>
```

`TargetSliceRef` is present only when the series construction or publication consumes an A.2.6 selection. The ClaimGraph must then state how each selected slice belongs to or is covered by the authoritative `ClaimScope`. Identify changes to the time window. Do not silently substitute “latest.”

#### G.12:4.2 — Method of obtaining the result

**Stage A — Select what the view is about**

1. **Select results from the receiving question.** Establish whether the reader needs a trend in the whole discipline, a change within a particular practice, or a relation between the practices that make a joint outcome possible. A series for the whole and a breakdown for its parts can come from the same records and answer different questions. Hold the displayed values fixed and vary what could have produced them. For a total, try giving one group a larger share. Check whether it could do that much and how the other groups could account for the rest. For a trend, try replacing members between periods. To see whether the same units changed their practice, match them across periods. If identity is uncertain, try the possible matches together with all permitted entries and exits. Bound the change across the accounts that fit (C.21 §4.2). If the answer depends on how the groups work together, follow one contribution from its producer to its use. Where these possibilities give different answers, seek evidence that distinguishes them. When a result or justified bound already answers the question, use it. Select the corresponding persisted C.21 coordinate-result refs for the identified discipline.
2. **Fix use, scope, and windows.** Name IntendedUse and ClaimScope. Add a `TargetSliceRef` only when the computation or publication consumes it, and state its relation to the scope. Use the event the protocol dates to assign a result to a window. A later report can change what is known about an earlier cohort without changing what happened then (§11).
3. **Check replay identity.** For every coordinate, resolve the C.21 `DHCReplayBasis`: Characteristic, Scale, Unit when current, `DHCMethodRef.edition`, the Method used, MethodDescription edition when used, model or calibration pins when used, time or population basis, and any active distance or definition-set edition.
4. **Choose the comparison branch.** For a direct comparison establish the C.16 conditions for the intended use, even when the names and meanings agree. Check the population, observation protocol and time available for follow-up. When the comparison uses a relation between distinct local senses, cite the obtaining F.9 relation, observed loss, and a separate affirmative bounded-use claim naming direction, use rule, and loss tolerance, with the current supporting reliance required by F.9. Add reference-plane routing only when the use crosses reference planes; cite its exact basis, and assess any numerical assurance consequence under the applicable B.3 model for the named use.
5. **Choose panels for the receiving use.** Portfolio, QD, open-ended, method-family admission evidence, SoTA, shipping, and advanced-view fields appear only through their extension blocks.

**Stage B — Construct or update content**

1. When new coordinates are required, obtain their C.16 measurement results and coordinate-result epistemes with the active C.21 replay basis. Identify the Method used and the dated measurement Work, and the MethodDescription, model, and calibration basis required for that measurement use. Keep these objects separate. G.12 creates none of them from a dashboard row.
2. When the receiving use needs one series episteme, assemble or revise the `DHCSeries` ClaimGraph from exact coordinate-result refs and windows. If a series episteme is unnecessary, construct the local view over the result refs. Series assembly may be dated Work; its resulting episteme remains separate from the Work or work record.
3. Apply A.18 and the A.19/G.0 rules used for comparison, normalization, distance or aggregation. You can count cases in each category. For two nonempty groups graded by the same rule on a finite, totally ordered scale, take each grade in turn and compare the shares reaching at least that grade (G.3 §4.3 S5). Arithmetic on nominal or ordinal codes, such as averaging them as measurements, requires a separately justified scale that supports the operation.
4. Construct the `DHCRow` and `DashboardSlice` representations. Link each displayed claim to its result and replay basis. Label a reported rate with the population it describes. A filter can change the question the panel answers (§11).

   **Can the view settle a question about a wider population?** Use the basis for extending the result in C.21:4.2. Give the range, estimate or supported bound needed for the question. State which conclusions it settles and what else the reader would need. Retain the assumptions and uncertainty of an estimate. For a definite verdict from incomplete counts, establish that at least one account of the population fits the records. For a rate, could those records fit an empty eligible population? The rate would then be undefined. Establish a positive denominator or state the condition on the conclusion. Keep the displayed facts fixed and seek an admissible account that gives a different answer under the rule (C.29.1:4.4). Vary eligibility and outcomes together where the same fact affects both. Two such accounts establish that the view leaves the decision open. To settle it, rule out every other possible outcome under the rule, including an unresolved result where the rule allows one. A bound wholly on one side of the threshold can do that. A bound spanning both sides may be too loose. If no account fits, report the conflict. If consistency is still in doubt, say which facts a reader can use independently.

**Stage C — Publish or refresh only when required**

1. If public designators are needed, use F.18 for names of already constituted series or views. A name row is not publication.
2. If an audience must be able to obtain a selected episteme edition, establish E.24.PUB with that exact edition, audience, bounded use, dashboard form, carrier, and interval. If the view itself is the selected episteme, recover its independent C.2.1 identity. Otherwise, if the view presents several source epistemes, identify each selected edition and its publication occurrence. Construct a series episteme only when the receiving use needs that additional ordered account.
3. If changed definitions, windows, evidence paths, crossing bases, or policies must trigger selective maintenance, emit G.11 telemetry pins naming the affected result or series slice. Otherwise stop without refresh wiring.

#### G.12:4.9 — Optional Extensions

> An extension adds only the panel-specific fields, pins, and triggers consumed by that view. It does not redefine C.21, C.16, comparison, evidence, publication, selection, or refresh semantics.



##### G.12:4.9.1 - `G.12:Ext.SoTAPalette` — SoTA palette alignment


* `PatternScopeId`: `G.12:Ext.SoTAPalette`
* `GPatternExtensionKind`: `InteropSpecific`
* `GoverningPatternId`: `G.2`
* Optional pins: `SoTA_PackRef.edition?`, exact F.17 cell refs, and obtaining F.9 relation refs when alignment is displayed.
* No additional trigger kind by default.



##### G.12:4.9.2 - `G.12:Ext.PortfolioTelemetry` — selector result panel


* `PatternScopeId`: `G.12:Ext.PortfolioTelemetry`
* `GPatternExtensionKind`: `MethodSpecific`
* `GoverningPatternId`: `G.5`
* Conditional values: `TaskSignatureRef?`, exact selector result and basis refs, and the resolved `DominanceRegime` and `PortfolioMode` where used.
* Show which members were retained and on what terms, or the actual handoff, abstention or escalation. A scalar headline is only a view annotation unless a separate policy lawfully constructs it.



##### G.12:4.9.3 - `G.12:Ext.QDTelemetry` — illumination or archive panel


* `PatternScopeId`: `G.12:Ext.QDTelemetry`
* `GPatternExtensionKind`: `MethodSpecific`
* `GoverningPatternId`: `C.18`
* Conditional pins: `DescriptorMapRef.edition`, `DistanceDefRef.edition`, `CharacteristicSpaceRef` for the selected space and separate `characteristicSpaceDescriptionRef: U.EpistemeRef` when an exact description is consumed (resolve the pair under A.19:5.1.1.1), `InsertionPolicyRef`, `EmitterPolicyRef?`, `ArchiveSnapshotRef?`, and `PathSliceId[]` when refresh uses them.
* Illumination and coverage stay telemetry unless a separate accepted policy promotes them into the comparator, dominance set, or selected-set criteria under C.18's trade-off and authority conditions.



##### G.12:4.9.4 - `G.12:Ext.OpenEndedTelemetry` — open-ended or transfer panel


* `PatternScopeId`: `G.12:Ext.OpenEndedTelemetry`
* `GPatternExtensionKind`: `GeneratorSpecific`
* `GoverningPatternId`: `C.19`
* Conditional pins: `TransferRulesRef.edition`, `EnvironmentValidityRegionId?`, `ProbeBudgetPolicyId?`, and `PathSliceId[]`.
* Open-ended signals do not become dominance objectives by display.




##### G.12:4.9.5 - `G.12:Ext.AdmissionEvidencePanel` — evidence for a method-family decision


* `PatternScopeId`: `G.12:Ext.AdmissionEvidencePanel`
* `GPatternExtensionKind`: `DisciplineSpecific`
* `GoverningPatternId`: `G.8`
* Conditional values: the finding, its scope, the decision that uses it, and its source or evidence path. Cite `AdmissionEvidenceRef[]?` when the findings have been published as separate descriptions.
* A refresh-wired view uses `RSCRTriggerKindId.EvidenceSurfaceEdit` when a changed finding can affect the decision or its grounds. A display edit alone supplies no new decision. Follow the revised view to the cited input with the access the reader has. Use the scope and dates there to establish which work and period the finding covers. Apply the admission rule to see what follows and what remains open. If a decision used it, trace how.



##### G.12:4.9.6 - `G.12:Ext.PackInclusion` — shipping stub


* `PatternScopeId`: `G.12:Ext.PackInclusion`
* `GPatternExtensionKind`: `InteropSpecific`
* `GoverningPatternId`: `G.10`
* Conditional values: exact pack ref, selected `DHCSeriesRef.edition` or `DashboardSliceRef`, and the replay or shipping pins required by the included claims.
* G.10 governs shipping; this extension only identifies what is included.



##### G.12:4.9.7 - `G.12:Ext.ViewFamilySeed` — specialized views


An embedding, prediction, change-point, or drift panel needs its selected method, inputs, limitations, and policy before it can affect a claim or decision.

### G.12:5 — Interfaces

| Interface | Consumes | Produces |
| --- | --- | --- |
| `Create_DHCSeries` | exact coordinate-result refs, discipline, intended use, ClaimScope, windows, comparison basis, optional definition-set and target-slice refs | one C.2.1 `DHCSeries` episteme edition |
| `Update_DHCSeries` | prior series edition, added or replaced exact result refs, affected windows, edition rule | successor series episteme edition only when C.2.1's historical-continuation predicate holds, plus exact edition relation when asserted |
| `Render_DHCView` | exact result or series refs, view specification, annotations | `DHCRow[]` and/or `DashboardSlice` representations |
| `Publish_DHCView` | exact selected episteme edition (series, coordinate result, or independently constituted view episteme), dashboard form, and E.24.PUB audience, bounded use, carrier, and interval | obtaining publication relation for that edition when its predicate holds |
| `Emit_DHCTelemetry` | exact changed definition, window, evidence, crossing, or policy pin and affected slice | G.11-facing telemetry payload |
| optional panel interfaces | the values specified by the corresponding extension | only that panel's representation and conditional refresh pins |

### G.12:6 — Conformance Checklist

| Check | Passing condition |
| --- | --- |
| `CC-G12-1` | Every displayed coordinate resolves one exact C.21/C.16 result episteme and the active C.21 replay basis. A reader can establish which claim about the specified discipline, its parts or their interaction the view supports, and which decision the reported values leave open. |
| `CC-G12-2` | ClaimScope is authoritative; TargetSlice is optional, consumed explicitly, and related to that scope. |
| `CC-G12-3` | Direct same-semantics comparison uses C.16 conditions without a Bridge; a comparison using a relation between distinct local senses cites the obtaining F.9 relation, observed loss, and a separate affirmative bounded-use claim with its direction, use rule, loss tolerance, and the current supporting reliance required by F.9. |
| `CC-G12-4` | Characteristic, Scale, Unit, Method, MethodDescription, model, calibration, Work, result, result episteme, series episteme, row, slice, publication, form, and carrier are not collapsed. |
| `CC-G12-5` | Numeric, ordinal, target-band, normalization, distance, comparison, and aggregation operations cite their exact lawful definitions. |
| `CC-G12-6` | A series ClaimGraph identifies exact result refs, windows, intended use, ClaimScope, and comparison basis; content change uses the applicable edition rule. |
| `CC-G12-7` | Rows and slices are view-only representations. They introduce no new objective, scalar winner, evidence, acceptance, or authority. |
| `CC-G12-8` | Public names and E.24.PUB publication are conditional and separate; local dashboards need neither. |
| `CC-G12-9` | Refresh telemetry appears only for a named maintenance receiver and identifies the exact affected slice and changed pins. |
| `CC-G12-10` | Optional panel fields appear only with their extension and preserve the source pattern's set, archive, admission evidence, transfer, shipping, or palette semantics. |
| `CC-G12-11` | The effective G.Core obligations are expanded by value; nil-elided or unused branches are not made mandatory. |

### G.12:7 — Bias-Annotation

G.12 counters screen-first, “latest”-by-default, scalar-winner, and publication-as-truth bias. An uncluttered view can hide incompatible definitions, while a dense technical record can make a simple trend unreadable. Try removing a result or qualification. With the reader’s access and preparation, derive the intended judgement from what remains (§4.2). Trace each input needed for replay and refresh. Keep the omission only if both still work. Repeat from the reduced view. The result can be sufficient even if a different arrangement would take less space.

### G.12:8 — Consequences

**Benefits.** A view can put the requested result within direct reach and link it to the exact results and definitions needed for replay. To judge reading speed, use evidence of readers doing that work. Historical results remain distinct from changed definitions, and refresh can be local when needed.

**Costs.** A relied-on trend needs exact result, scope, window, and replay identities. Publication and refresh add their own conditional work.



### G.12:9 — Relations

**Builds on:** C.21, C.16, C.2.1, A.2.6, C.29, E.24.PUB, and G.Core only for the active Part-G branches.

**Coordinates with:** G.6 and G.11 for relied-on evidence and refresh; A.19 and G.0 for comparison or aggregation; F.9 when a comparison uses a relation between distinct local senses; F.18 for optional public names; G.5, C.18, C.19, G.8, G.10, and G.2 through the declared extensions.

### G.12:10 — Author's Quick Checklist

1. Recover the judgement the reader needs to make. Choose the discipline, parts or interaction, ClaimScope, windows and exact coordinate results in relation to it.
2. Resolve the C.21 replay basis for every coordinate.
3. Add TargetSlice only when consumed and state its relation to ClaimScope.
4. Establish C.16 comparability for a direct comparison. If a relation between distinct local senses is needed, establish the F.9 grounds in §4 as well.
5. Keep series episteme, measurement Work/result, row, slice, publication occurrence, form, and carrier separate.
6. Add public naming, publication, evidence paths, assurance, optional panels, and refresh only for named receivers.

### G.12:11 — Worked Micro-examples

**Decision-making dashboard.** Can a dashboard showing 60% adoption among respondents settle whether at least half of all eligible units adopted the practice? The portfolio owner needs a conclusion about the eligible population. Recover how many units replied, how many were eligible and which period the row covers. Use a sufficient C.21 result for the whole population if available. Otherwise check what follows from the respondents’ result (§4.2, Stage B). Suppose ten of twenty eligible units reply, six reporting adoption and four reporting non-adoption. If the reports are accurate and there are no other constraints, any total from six to sixteen adopters fits them. Consider two possible findings about the ten nonrespondents. In one case, seven are confirmed non-adopters. At most three more can qualify, leaving at most nine adopters overall. In the other case, look for records of adoption. If separate records confirm adoption by four distinct nonrespondents in the same period, the half-population threshold is met even though the exact total remains open.

**Which event places a confirmation in a quarter?** Did a greater share of tested claims replicate this quarter? C.21 counts distinct claims under its stated protocol. Two teams testing one claim can add two attempts but only one claim to the denominator. Six of last quarter’s ten claims were confirmed. Confirmations arrive for two distinct claims among the remaining four. Which date does the protocol use, the replication or receipt of its report? Count each newly qualifying claim once in the appropriate window. If both qualify within the original window, update that cohort’s result to 8/10. If both first qualify later, retain 6/10 for the original window. If the protocol also tracks cumulative confirmations for those same ten claims, report 8/10 for that cohort at the later cutoff, assuming the other results stand. To compare quarters, identify this quarter’s claims and give both cohorts comparable time for confirmation under the same rules. For a question about success per attempt, count attempts under a separate measure. The series orders results by their declared windows. E.24.PUB governs making it available.

### G.12:End
