## A.19.CN - CN-frame: Specify and Maintain Comparability and Normalization

> **Status:** Stable

> **Scope.** Use a CN-frame to state which values may be compared for the intended use. The specification can apply to one bearer or to members of a named bearer kind; each reading retains the subject or participants it concerns. Declare the characteristic space, chart and comparison basis in CN-Spec, adding normalization when needed. Maintain editions retained for later reuse or shared use, and apply the conditions for each proposed reuse.
>
> **Use this when** readings need a recoverable comparison basis or a changed basis may affect their reuse. Keep the bearer, Characteristic and Scale meanings, observation or evaluation basis and intended comparison together. An already sufficient account can serve as CN-Spec; its notation is unrestricted. Apply the corresponding `A.19` mechanism pattern when normalization, indicatorization, scoring, aggregation, comparison or selection is needed. C.16 governs measurement backing and G.0 governs the applicable admission conditions.
>
> **Reader guide.**
> - “What does `NormalizationMethodId/…InstanceId/≡_UNM/NormalizationFix` mean?” → **A.19.UNM**.
> - “What is an Indicator / `IndicatorChoicePolicy` and why NCV ≠ Indicator?” → **A.19.UINDM**.
> - “Will this normalization preserve the distinctions I need?” → **A.19.UNM §4.4**. For calibration use **C.16**. For the evidence needed to reuse the result see **CC‑A19.D1‑11**.
> - “What is admissible to compare or aggregate, and what is `MinimalEvidence`?” -> **G.0 (CG-Spec)**.

### A.19.CN:1 - Context

A.19 established a substrate‑neutral picture:

* a **CN‑frame** = a selected **CharacteristicSpace (CS)** + **chart** (coordinate patch and value basis, with Units where applicable) + a referenced **Normalization mechanism (UNM)** when the use needs normalization, for a declared bearer or bearer kind, comparison basis, intended use, and any scope/window that qualifies it. A.19.UNM defines directed normalization, its preservation/loss basis and any separately justified `≡_UNM` class use;
* **operators** (subspace, product, pullback/pushforward) and **comparability** (coordinatewise vs **normalization‑based (normalize‑then‑compare)**);
* **RSG touch-points**: state predicates use observable characteristics; an evaluation establishes whether their conditions hold for the named bearer and window;
* **entity/relational mixtures** across CN‑frames, represented by the schemas in §8.4, with each required correspondence grounded under its own rule.

**Frame, specification and explanation.** A *CN‑frame* is the selected basis for interpreting and comparing the readings. Its *CN‑Spec* fixes the bearer or bearer kind, characteristic and scale editions, chart, comparison basis, comparability rule, intended use and qualifying scope/window, with normalization and aggregation choices when used. A *CN‑Description* explains the declared comparison basis and the grounds and limits of its use. Worked examples and anti-patterns can illustrate that account. Mechanism-level terms such as `NormalizationMethod`, `NormalizationMethodInstance`, `NCV`, `≡_UNM`, and `IndicatorChoicePolicy` retain the definitions supplied by the corresponding `A.19.<MechId>` patterns.

**Normalization names.** Use A.19.UNM’s method and instance identifiers to identify the selected normalization. Ordinary mathematical “mapping” describes its function; it does not assert a specialized FPF `Map` kind or an F.9 Bridge. Resolve a legacy identifier through F.18 alias docking when needed.

The practitioner can compare values within this declared basis and identify which conclusions need reconsideration when it changes.

### A.19.CN:2 - Problem

When the comparison basis is missing or changes silently, these failures can occur:

1. **Chartless numbers.** Measures move between teams without units, reference states, or declared normalization → **illusory comparability**.
2. **Hidden normalization changes.** Re-parameterisation, such as normalising by batch size, can change the quantity being compared while a trend line still appears continuous.
3. **CN-frame sprawl.** Unrelated dashboard definitions can leave receivers unable to establish a shared comparison basis.
4. **Incompatible roll-ups.** Cross-team roll-ups average **incongruent** CN-frames without a justified common comparison or aggregation model. Use B.3 when the result serves a named assurance claim.

### A.19.CN:3 - Forces

| Force                         | Tension we must balance                                                              |
| ----------------------------- | ------------------------------------------------------------------------------------ |
| **Universality vs nuance**    | One Standard for robotics, safety, and finance, while each named source scheme retains its own meanings. |
| **Speed vs audit**            | A short sufficient comparison basis; further evidence when assurance or independent certification is required.                   |
| **Local truth vs federation** | Keep meanings tied to their schemes and claims; still allow explicit relations and bounded receiving uses. |
| **Minimalism vs safety**      | Few mandatory slots; enough structure to forbid silent normalization drift.                  |

### A.19.CN:4 - Solution — Specify the comparison basis and maintain it when reused

#### A.19.CN:4.1 - The **CN‑Spec** (comparability and normalization specification)

Start with the two results to compare or the comparison you want to make. Work back to the objects, events and conditions each value must describe. Trace how each value was obtained or would be assigned. For summaries, check which observations enter each one and how missing observations are treated. Where the bases differ, establish a common basis that preserves the distinction you need or keep the results separate. For latency, place both pairs of start and finish events on a request’s path (§8.2). If only one of the two intervals includes the return trip, obtain comparable endpoints or keep the durations separate. Include requests without a reply in this check. For an evaluation use the corresponding assessment rules. A **CN‑frame** is described by a notation-free specification. The specification names the bearer and the boundary within which its readings may be compared:

```
CN‑Spec {
  name              : CN‑frameName
  edition           : <edition>
  bearer_ref        : <evaluated bearer or bearer kind>
  characteristic_space_ref : <CharacteristicSpaceRef>
  characteristicSpaceDescriptionRef? : <U.EpistemeRef to the exact defining/description episteme>  // required for UNM and UINDM
  scope_ref?        : <ClaimScopeRef>
  window?           : <qualification interval>
  reference_or_comparison_basis : <corpus, baseline, reference state, or declared comparison set>
  cs_basis          : [{
    slot_id         : <tech-token>,
    characteristic  : <Characteristic defined under A.17>,
    scale           : { type: nominal|ordinal|interval|ratio, unit?: <measurement unit under A.18/C.16>, bounds?: <…> },
    polarity?       : <preference rule when ranking desirability; e.g. up, down or target-range>,
    // if needed: missingness?, admissible_domain? (MM‑CHR-consistent metadata)
  }]
  chart             : { reference_state, coordinate_patch, measurement_protocol_ref?, value_ascription_basis? }
  normalization?    : {
    UNM_id?,
    methods: [NormalizationMethodId],
    instances?: [NormalizationMethodInstanceId],  // identify each instance used
    method_descriptions: [NormalizationMethodDescriptionRef],
    admissible_reparameterizations,
    invariants,  // state what is preserved and what is lost
    fix?: <NormalizationFixSpec>  // when a class representative is needed
  }
  comparability     : { mode ∈ {coordinatewise, normalization-based}, minimal_evidence }
  intended_use      : <claim, comparison, admission, or aggregation use>
  indicator_policy? : { IndicatorChoicePolicyRef, scope, edition }
  acceptance        : { checklist_for_admission, window?, evidence_anchors }
  aggregation?      : { Γ_fold, selected WLNK/COMM/LOC/MONO claims, time_policy }
  alignment?        : { semantic_uses?: <Bridges and separate bounded-use claims under §4.3>, plane_relation_refs?: <applicable plane relations> }
  maintenance?      : { responsibility, DRR_links?, applicable_deprecation_arrangement }
}
```

**Reading:** the CN-frame is the selected characteristic space and chart for the declared bearer or bearer kind and intended use. When `bearer_ref` identifies a kind to delimit the candidate bearers, the specification applies to readings about members of that kind. Each reading retains the individual subject or participant tuple required by its Characteristic under A.19. Apply the admission and comparison conditions to the actual operand pair.

The normalization block is needed for normalization-based comparison; coordinatewise comparison can omit it. Add maintenance arrangements when the specification is retained for later reuse or maintained as a shared edition. `CN‑Spec` fixes the editions, comparison basis, qualifying scope/window and admission evidence needed by that use, with normalization references and aggregation choices when used. A.19.UNM defines normalization semantics, A.19.UINDM defines indicatorization, C.16 supplies measurement grounds, and G.0 supplies the applicable admission conditions. A `Γ_fold` cites its law and applicability basis. Its property codes express only the claims needed by this use; A.9 supplies an unresolved law choice or property check, while ULSAM retains the CHR fold and admissibility rules.

The space reference selects the space itself. Add `characteristicSpaceDescriptionRef` when the selected use needs one definition or description edition; UNM and UINDM require this pin for their applications. Resolve the pair under A.19:5.1.1.1 and check that the description supplies the basis of that same space. An unchanged space may have a different description episteme, and a changed basis may require a different space even when the description retains its familiar title.

**How far back must I go to compare again?** Recover the comparison now wanted. What has changed in the measured property, the observation, the conversion or the preference? Could two sets of original observations agree on the retained values yet give different answers to the new comparison? If so, trace both sets forward to the first operation that erased the distinction. Recover enough of its inputs or use other evidence for those observations. A fresh measurement can answer a new comparison. To establish a past value from it you also need grounds linking the two occasions. If at least one set fits and all give the same comparison, carry that conclusion forward on those grounds. The original values can still be unknown. If preferences do not settle the exchange between properties, keep their separate readings available.

**Did the change occur before or after the calculation?** To reuse a difference, substitute the new readings at its two ends. The same [positive affine conversion](34-a-18---cslc-in-kernel.md#a1842---scale-order-preference-and-calculation) at both ends of every pair multiplies all differences by the same positive factor. Their order survives. A strictly increasing conversion by itself preserves the order of the endpoints. It can stretch one part of the Scale more than another. If the same old difference can then have different values, recover the endpoints or establish bounds sufficient for the comparison. For a revised calibration, include the uncertainty shared by the readings ([C.16.IR §4.3](../09-part-c---kernel-extension-specifications/29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir43---obtain-values-or-bounds-without-losing-alternatives)).

**Mechanism references.** `UNM_id` identifies the admitted normalization mechanism. `NormalizationMethodId` and `NormalizationMethodInstanceId` retain the meanings declared by A.19.UNM. Check the grounds for using that instance under CC‑A19.D1‑11. CN‑Spec neither redefines those terms nor implies transport or a cross-local relation.

**L‑CN‑Spec‑NORM‑IDs (by reference).** Cite the normalization identifiers defined by A.19.UNM.

#### A.19.CN:4.2 - CN-frame registry and conditional independent certification

First identify whether the receiving claim or applicable control requires independent certification of this CN-Spec edition or admission basis. When it does, the holder certifying it must not have authored or materially selected that basis. Include relevant earlier authoring whose content the certified basis retains. Renaming an assignment or waiting until an authoring assignment ends does not satisfy this condition.

Recover the relevant holders, Work, edition, grounds and history under A.2.1 and A.2.7. An overlapping appointment can satisfy a non-self-certification rule when different eligible holders did the work. Apply any additional independence rule to the judgement it requires. Who reached it, and could a supplied answer or prior selection have determined it? Grounds and routine calculations may be shared to the extent the rule allows. Separately establish who may issue the disposition and what was actually issued for this edition and scope. An applicable certificate can settle a question about the disposition already issued. A required fact about a participant’s work remains open when the evidence does not establish it.

When no independent-certification claim or control applies, an adequately grounded comparison made by a single assessor can remain explicitly uncertified. Its measurement, comparison and reliance requirements still apply.

One named registry edition may publish the CN-frame's names, editions, characteristic-space and bearer references, the maintenance assignment, and the deprecation relation. When certification affects the receiving use, it also makes the applicable control, relied-on edition, certification result and supporting references recoverable. Distinguish:

* an adequate comparison for the named use with independent certification not required and no such claim made;
* a certification with an established disposition for the edition and scope, supported by the participation, independence, authority and examination conditions that the control requires;
* a required condition that is unmet or unresolved, with its consequence for the dependent use under the applicable control.

These are different conclusions, not interchangeable registry labels. The registry helps discovery and currentness; it supplies no missing comparison, independence or certification evidence. A changed comparison basis reopens only the certification and receiving conclusions that rely on that change. A display-only registry change does not reopen them.

#### A.19.CN:4.3 - **Bridges between local meanings**

When a comparison or reuse needs a semantic correspondence or difference between two F.17 local senses, test the F.9 predicate. Cite a Bridge only when it obtains; otherwise retain the F.9 exit and its reason. A use that needs an absent or unresolved correspondence remains unsupported. A coordinate mapping or plane relation keeps its own grounds. A compact account may show an obtaining Bridge and its separate bounded-use claim together:

```
Bridge: <obtaining occurrence between exact source and receiving F.17 cells>
  predicate_profile: <relation kind, endpoint readings and obtaining condition>
BoundedUseClaim:
  applicable_use: <the receiving comparison, admission or aggregation>
  direction: <source-to-receiving use>
  correspondence_rule: <how the local claims are used together>
  tolerated_loss: <declared limit for this use>
  polarity: affirmative | negative
  grounds: <kept/lost distinctions and other support or counterevidence>
  coordinate_transform?: <separately justified pullback, pushforward, re-scaling, re-binning, etc.>
  plane_relation_ref?: <only when a separately defined plane relation obtains>
  reliance_ref?: <required reliance judgement for this use>
  assurance_ref?: <result for a current named assurance claim>
  extra_guards?: {additional evidence, required review, or an authorized exception within its applicable scope}
```

The Bridge is only the sense relation. The separate C.2.1 claim states whether it suits the named use, direction, rule and tolerated loss. For reliance on an affirmative claim, obtain or reuse the A.10 disposition required by F.9:4.2; a negative or unresolved claim supplies no positive use basis. Add a B.3 result only for a current named assurance claim. Matching names establish no Bridge, and a reverse use needs its own justified direction. B.3 determines any assurance consequence under the selected argument or model; CN-Spec may state additional receiving-use conditions. To exhibit one case admitted under both schemes, find a corresponding pair that passes both tests. To carry admission across for every case, establish coverage of the admitted sources in scope and show that the correspondence used cannot take one to a failing target. A missing match leaves that transfer unsupported (§8.4.3).

### A.19.CN:5 - Conformance Checklist (normative)

> These checks establish the declared comparison basis. Assurance and cross-team reuse still require the evidence and relation conditions of their receiving claims.

**CC‑A19.D1‑1 (Local identity and scope).** Every CN-frame **MUST** identify its name and edition, bearer or bearer kind, characteristic space, reference or comparison basis, intended use, and any scope/window that qualifies the readings. The same label under another scheme or edition is not evidence of the same frame.

**CC‑A19.D1‑2 (Scales, units and preference).** Each characteristic slot in `cs_basis` **MUST** declare its Scale and value meanings, and its Unit when that Scale has one. A comparison that ranks values by desirability **MUST** state its preference rule. Descriptive comparisons need no preference rule.

**CC‑A19.D1‑3 (Chart).** `chart` **MUST** name its reference state and coordinate patch. For measured values, cite the applicable measurement method and protocol under C.16; for evaluated or otherwise ascribed values, cite the rule and basis that establish those values.

**CC‑A19.D1‑4 (Normalization references, not redefinition).** When normalization is used, `normalization` **MUST** identify the admitted mechanism and provide the normalization references required by A.19.UNM (methods / invariants / fix, and instances when used) so that any normalization‑based comparison is auditable. This pattern does not define what a “NormalizationMethod” is — it requires that CN‑Spec can point to the governing pattern that does.

**CC‑A19.D1‑5 (Comparability mode).** `comparability.mode` **MUST** be either **coordinatewise** (same chart, Scales and applicable Units) or **normalization‑based** (“normalize‑then‑compare” via the declared **UNM**). Mixed/implicit modes are prohibited. A.19.UNM governs the directed result and any optional classes. The receiving comparison must retain its required distinctions; equality of normalized outputs alone establishes no operational congruence. CN-Spec pins the chosen result branch and its basis.

**CC‑A19.D1‑6 (Admission checklist).** `acceptance.checklist_for_admission` **MUST** state testable conditions and any interval needed for the intended use. Each admitted datum **SHALL** have the measurement, evaluation or other value-ascription basis required by that use. Cite a StateAssertion when a state claim is being made; a datum is not automatically such a claim.

**CC‑A19.D1‑7 (Aggregation discipline).** When aggregation is used, `aggregation.Γ_fold` **MUST** identify the declared scale-lawful fold, its applicable algebraic properties and any required time policy. G.0 and A.19.ULSAM govern admissibility and the fold; B.3 applies when the fold serves an assurance claim. Keep the values separate when no fold is needed.

**CC‑A19.D1‑8 (Relation and use discipline).** When reuse depends on a semantic correspondence or difference between two F.17 local senses, test the F.9 predicate and cite a Bridge only when it obtains. To use an obtaining Bridge, the receiving C.2.1 claim **MUST** separately state the use, direction, correspondence rule, tolerated loss and polarity. Reliance on an affirmative claim requires the A.10 disposition under F.9:4.2; a named assurance use also requires its B.3 result. Missing or unresolved required correspondence blocks the dependent use. A coordinate mapping and any applicable plane relation retain their separate grounds.

**CC‑A19.D1‑9 (Conditional non-self-certification).** When the receiving claim or control requires independent certification, the certifying holder **MUST NOT** have authored or materially selected the CN-Spec edition or admission basis being certified, including relevant retained earlier content. Apply §4.2 to the required independent judgement, relevant participation and history, authority to issue and the disposition actually issued for the edition and scope. Unknown history is unresolved. An adequate use with no such requirement may remain explicitly uncertified.

**CC‑A19.D1‑10 (Maintenance, deprecation, and DRR).** A CN-Spec maintained for later reuse or as a shared edition **MUST** make its maintenance responsibility, applicable deprecation arrangement and consequential decisions recoverable. Use E.9 for decisions that need a DRR. A one-use comparison need not invent a maintenance assignment or retirement plan.

**CC‑A19.D1‑11 (Evidence for the receiving use).** An admission later used for comparison or aggregation **SHALL** retain the independently established measurement, evaluation or other value-ascription results and support relations that the receiving use needs, including applicable currentness and validity windows. Use A.10 when their provenance or bounded reliance must remain replayable. Add B.3 assurance lanes and an assurance result only when the receiving use makes that assurance claim. Missing required inputs have the disposition declared by the comparison or aggregation rule.

**CC‑A19.D1‑12 (Notation independence).** CN‑Spec content **MUST NOT** depend on a tool or file format; semantics precede notation (E.5.2 Notational Independence).

**CC‑A19.D1‑13 (Recoverable names).** Characteristic names and role labels **MUST** preserve the distinctions required by the comparison. Apply Part E lexical guidance and F.18 where a durable name or alias is needed.

### A.19.CN:6 - Consequences (informative)

| Benefit                           | Why it matters                                                                                                        |
| --------------------------------- | --------------------------------------------------------------------------------------------------------------------- |
| **Auditable comparability**       | Chart and any required normalization expose the basis on which equal numbers may be compared; changes to that basis remain visible.                   |
| **Safe roll‑ups**                 | Γ-folds preserve only the properties justified by the named quantity, operation and dependency model.                                    |
| **Pluralism without incoherence** | Obtaining Bridges and separately grounded use claims support the stated cross-local reuse. Retain the observed losses and required reliance; use CL only as optional evidence shorthand. |
| **RSG‑ready**                     | Check that the readings meet the CN‑frame’s admission conditions. Use the **RSG** rule to decide which readings support a state claim for this assignment and time (§8.4.1). |

### A.19.CN:7 - Rationale (informative)

A comparison depends on the meaning and basis of its values. Keeping that basis with the CN-Spec makes a changed chart, normalization or intended use visible to the receiver. A claimed aggregation also needs its justified model; a required assurance claim retains its applicable loss policy under B.3.

### A.19.CN:8 - Archetypal Grounding

On the welding line, we need to distinguish a difference in physical porosity from a difference in grey-level calibration. Which measurements go into a porosity estimate comparable across welds?

> For coordinate normalization identify the A.19.UNM method and instance and the backing required by C.16. Distinguish the work that produces the estimate to be compared.

#### A.19.CN:8.1 - **Industrial line** — *Weld‑quality CN‑frame* (`AssemblyLine_2026`)

* `cs_basis`: *BeadWidth\[mm] (target 6.0±0.2)*, *Porosity\[ppm] (↓)*, *SeamRate\[1/min] (↑ until limit)*
* `chart`: reference jig, fixture ID, torch type; `MethodDescription#Weld_MIG_v3`
* `measurement`: apply the affine gray-level calibration within its validated range. Recompute porosity using the correspondingly calibrated pore criterion. For each weld keep the inspected region and denominator fixed when recalculating. Across welds apply the same rules for selecting the region and forming the denominator. Carry the allowed calibration errors through the pore test, applying a shared correction together wherever the model requires it. For the 500 ppm limit below, an upper bound of 500 suffices for the porosity condition. To disprove a guarantee, exhibit an admissible result above 500. A loose upper bound above 500 leaves the question open.
* `comparability`: compare the recomputed values coordinatewise on the common chart.
* `aggregation`: a minimum bound only for a declared bottleneck quality model; commutative count addition only for disjoint contributions; time = per-shift histograms
* **RSG hook.** This frame lets the evaluator compare bead width with its width tolerance and calibrated porosity with its porosity limit for the same seam. To evaluate `WelderRole.Ready`, recover the actual holder, the assigned role, its readiness rule and which welds that rule admits as evidence for this decision. If an identified operator made this seam under the required conditions and the rule accepts that single demonstration at 6.0 ± 0.2 mm and at most 500 ppm, its compliant readings satisfy that condition. If the order concerns several operating conditions, establish the coverage the rule requires.

#### A.19.CN:8.2 - **Software/SRE line** — *Latency CN‑frame* (`SRE_Prod_Cluster_EU_2026`)

* `cs_basis`: *P50Latency\[ms] (↓)*, *P99Latency\[ms] (↓)*, *Load\[req/s]*
* `chart`: client vantage, trace sampler v4; `MethodDescription#HTTP_probe_v4`
* Before comparing a client end-to-end reading with a server processing reading, resolve their Characteristic and observation basis. Both may use ms yet answer different questions. Keep separate coordinates or obtain readings for the same declared characteristic and basis; a unit conversion alone cannot supply that match.
* `measurement`: convert the start and finish of each request to the calibrated time scale, then subtract to obtain client latency in milliseconds. A common correction of the form `t_corrected = a × t + b` with `a > 0` multiplies each duration by the same factor and preserves their order. For a varying clock rate, recompute the latencies before finding P50 and P99. For example, if recorded times 0, 2 and 3 map to 0, 1 and 3 ms, consecutive durations of 2 and 1 become 1 and 2 ms.
* `comparability`: compare the percentiles coordinatewise on the common chart. For the same percentile reported in seconds, use the declared UNM instance to convert seconds to milliseconds.
* `aggregation`: use a max-of-mins latency fold only when the declared service model justifies it; a WLNK bound needs its own bottleneck model. Neither follows from latency percentiles alone.
* **RSG hook.** The client-side P99 reading can settle the named service-level condition over its admission window. Apply it to `DeployerRole.Active` only through the applicable role-state rule, for the holder and the service it covers. Establish that the particular assignment is in force at the relevant time and that its state predicate holds. The rule determines any further conditions for the transition.

#### A.19.CN:8.3 - **Clinical/episteme line** — *Trial‑outcome CN‑frame* (`Cardio_2026`)

* cs_basis:
  - slot_id: ΔBP
    characteristic: BloodPressureChange
    scale: { type: ratio, unit: mmHg }
    polarity: down
  - slot_id: AdverseRate
    characteristic: AdverseEventRate
    scale: { type: ratio, unit: "%" }
    polarity: down
  - slot_id: Age
    characteristic: Age
    scale: { type: ratio, unit: years }
    polarity: none
* `chart`: cohort definition; `MethodDescription#TrialProtocol_v5`
* `chart` for comparison — estimate the same ΔBP contrast for the same target population under the declared covariates and propensity-score adjustment assumptions. Keep the residual limits visible. Case-mix adjustment needs the observations from which the contrast is estimated.
* `comparability`: compare supported estimates **coordinatewise** on the common chart. Use UNM only for a declared conversion of individual Coordinates.
* `aggregation`: recombine subcohorts only under the declared population and weighting model; select the law or supported bound for each named safety outcome under its own justified dependency model.
* **RSG hook**: evidence-use validation of an admission requires CN-frame acceptance. A named assurance claim uses B.3 and the relation or bounded-use evidence its argument needs; CL may summarize that evidence but supplies no automatic assurance result.

#### A.19.CN:8.4 - Worked mini-schemas (entity and relation mixtures across CN-frames, informative)

The three small schemas below show an operations use, an assurance use, and an alignment use. They are explanatory representations, not storage requirements. Each keeps the bearer, system-role kind and assignment, measurement or evaluation result, source-local relation, and evidence use distinct.

##### A.19.CN:8.4.1 - Operations CN‑frame — runtime gating and enactment

May this holder start the work now? The entry rule tells you which assignment and state matter and when they must obtain. Look for the actual assignment under its declaring species and a state assessment that covers the required time. To report work already performed, identify its performer and enactment from that occurrence.

_Entity graph view:_

```
System ── classifiedAs ──> SystemRoleKind
System + SystemRoleKind ── obtaining assignment predicate of its declared species ──> SystemRoleAssignment
Entry check ── tests assignment coverage ──> required scope and window
Role-state graph ── lists ──> State
Checklist ── tested by evaluation Work ──> StateAssertion
Work ── performed by ──> performer System
Work ── enacts ──> Method
```

The System is classified under the local system-role kind and participates in the obtaining assignment used by this RSG account.

An asserted evaluation or operational Work additionally needs the complete A.13 core: the performing System, local agential-role kind and its membership criterion, and an obtaining assignment of its declared direct species for the relevant scope and time. A.15.1 independently admits the Work; F.6 applies afterward only when precise assignment-bound attribution is needed. The schema abbreviates these grounds; its arrows do not establish them.

A role-state graph lists states such as Ready, Waiting, or Degraded. Evaluation applies the state checklist and supports a StateAssertion. In this gating use, operational enactment requires an admissible assertion that an enactable state obtains; the Work, Method, assignment, and result remain different objects.

_Relational stub:_

| Table | Key columns (essential) |
|---|---|
| **ROLE_ASSIGNMENT** | `RA_ID`; `HOLDER_SYSTEM_ID`; `SYSTEM_ROLE_KIND_ID`; `REFERENCE_SCHEME_ID`; `SCOPE_REF?`; `WINDOW_FROM`; `WINDOW_TO` |
| **RCS_SNAPSHOT** | `SNAP_ID`; `RA_ID`; `WINDOW_FROM`; `WINDOW_TO`; `CHAR_ID`; `VALUE`; `UNIT?`; `SCALE_TYPE`; `RESULT_REF` |
| **RSG_STATE** | `STATE_ID`; `SYSTEM_ROLE_KIND_ID`; `NAME`; `ENACTABLE` |
| **CHECKLIST** | `CHK_ID`; `STATE_ID`; `PREDICATE_TYPE`; `PREDICATE_SPEC` |
| **STATE_ASSERTION** | `SA_ID`; `RA_ID`; `STATE_ID`; `CHK_ID`; `WINDOW_FROM`; `WINDOW_TO`; `VERDICT`; `NORMALIZATION_INSTANCE_ID?`; `BRIDGE_USE_CLAIM_REF?` |
| **WORK** | `WORK_ID`; `PERFORMER_SYSTEM_ID`; `METHOD_ID`; `WINDOW_FROM`; `WINDOW_TO`; result and evidence refs as needed |

The RCS snapshot keeps the characteristic, value, any applicable unit, scale, window, and result identity visible. A StateAssertion separately identifies any normalization instance and any claim that uses a Bridge. For entry, find the assertions the rule requires for this assignment and window. Resolve conflicting reports by that rule. A later report may concern another state. Check the required state, verdict and other entry conditions (A.15.5). To claim performance, establish the acting System and Work (A.13, A.15.1).

##### A.19.CN:8.4.2 - Assurance CN‑frame — evidence freshness and related local meanings

_Entity graph view:_

```
NormalizationMethodInstance ── used for ──> characteristic re-expression
F.9 Bridge ── relates ──> exact source and target F.17 cells
ComparisonClaim ── cites ──> normalization instance and/or Bridge-use claim
RelianceClaim ── cites ──> evidence status and assurance limits
```

The normalization instance identifies the declared re-expression and its validity window. The Bridge identifies only an obtaining relation between two local senses. A comparison that relies on either one says so in its own use claim; its evidence and assurance limits remain explicit.

_Relational stub:_

| Table | Key columns (essential) |
|---|---|
| **NORMALIZATION_METHOD** | `NORMALIZATION_METHOD_ID`; `KIND`; `DESCRIPTION_REF` |
| **NORMALIZATION_INSTANCE** | `NORMALIZATION_INSTANCE_ID`; `NORMALIZATION_METHOD_ID`; `SRC_CHAR_ID`; `TGT_CHAR_ID`; `FORMULA_SPEC_OR_LUT_REF`; `VALIDITY_WINDOW`; `EVIDENCE_REF` |
| **BRIDGE** | `BRIDGE_ID`; `SOURCE_CELL_REF`; `TARGET_CELL_REF`; `PREDICATE_PROFILE` |
| **BRIDGE_USE_CLAIM** | `BOUNDED_USE_CLAIM_ID`; `BRIDGE_ID`; `DIRECTION`; `CORRESPONDENCE_RULE`; `APPLICABLE_USE`; `TOLERATED_LOSS`; `POLARITY` |
| **COMPARISON_USE** | `USE_CLAIM_ID`; `RESULT_REF`; `NORMALIZATION_INSTANCE_ID?`; `BRIDGE_USE_CLAIM_REF?`; `EVIDENCE_USE_REF`; `ASSURANCE_REF?` |
| **ASSURANCE_EVENT** | `AE_ID`; `USE_CLAIM_ID`; `EFFECT`; `DETAILS`; `WINDOW` |

The table can express the relevant claims and their audit path; its presence supplies no missing evidence. A changed assurance result, stale normalization instance, or revised evidence can reopen only the comparisons whose grounds it changes.

##### A.19.CN:8.4.3 - Alignment CN‑frame — design-time reuse across local schemes

_Entity graph view:_

```
Checklist for target state ← re-expression (N when normalization is used) ─ Checklist for source state
source F.17 cell ── obtaining Bridge under its predicate profile ──> receiving F.17 cell
SystemRoleKind' ── stated refinement relation ──> SystemRoleKind
```

A checklist re-expression cites the normalization instance when it uses normalization. When it also needs a semantic correspondence or difference between local senses, apply §4.3: test the F.9 predicate, retain any missing or unresolved required correspondence, and separately ground the use of an obtaining Bridge. A stated refinement between system-role kinds records how their state distinctions correspond; it must preserve the entailment needed for enactability rather than relying on similar role names.

_Relational stub:_

| Table | Key columns (essential) |
|---|---|
| **RSG_REFINEMENT** | `REFINEMENT_ID`; `SOURCE_SYSTEM_ROLE_KIND_ID`; `TARGET_SYSTEM_ROLE_KIND_ID`; `SOURCE_STATE_ID`; `TARGET_STATE_ID`; `ENTAILMENT_RULE`; `EVIDENCE_REF` |
| **CHECKLIST_REEXPRESSION** | `REEXPRESSION_ID`; `SRC_STATE_ID`; `TGT_STATE_ID`; `NORMALIZATION_INSTANCE_ID?`; `BRIDGE_USE_CLAIM_REF?`; `SOURCE_EDITION`; `TARGET_EDITION`; `VALIDITY_WINDOW?` |

For a request to exhibit one case admitted under both schemes, a single grounded correspondence can suffice. To reuse admission under the source scheme for every case in scope, show that each enactable source case in that scope meets the receiving condition under the correspondence. A source case that can pass while its target fails defeats that general reuse claim. The re-expression record fixes the two editions and any validity window required by the re-expression or receiving use, so later changes can reopen the affected alignment rather than silently changing an old checklist. A referenced UNM instance retains its required validity window.

#### A.19.CN:8.5 - Same basis, different holder and timing cases

For this worked case, the receiving comparison cites `CN-Spec E7`, and its commissioning control requires independent certification of E7's comparison basis. Alice authored that basis. After her stewardship assignment ends, she receives a certifier assignment and examines E7. The holder condition fails: the later assignment still certifies her own basis.

Bob's certifier assignment instead overlaps Alice's stewardship assignment. When Bob neither authored nor materially selected E7's basis, this local holder condition is satisfied despite the overlap. The receiver must still establish Bob's authority for E7, the required examination and any stronger organizational-independence condition from the commissioning control. Bob could examine E7 and decline to certify it, or certify it only for a limited scope. To report certification, use the disposition actually issued. To credit Bob with an independent judgement, establish his work when that is required. Forwarding Alice’s verdict alone leaves his own judgement open.

In an ordinary comparison with no independent-certification requirement or claim, Alice may use a sufficiently supported E7 basis and publish the comparison as uncertified. If E8 later changes the compared population or normalization basis, reopen only uses and certification claims depending on that changed basis. Correcting E7's registry display while its content and evidence stay fixed does not have that effect.

### A.19.CN:9 - Anti‑patterns (and the fix)

| Anti‑pattern            | Symptom                                   | Why it hurts                 | Fix (CN‑Spec slot)                           |
| ----------------------- | ----------------------------------------- | ---------------------------- | --------------------------------------- |
| **Chartless number**    | “Latency = 120”                           | No unit/vantage → untestable | Recover the subject and the procedure or assessment rule that produced the value (§4.1). For latency, trace the events timed, clock, unit and, for a percentile, the requests and calculation (§8.2). Fill `cs_basis` and `chart` from that evidence or leave the comparison open.                          |
| **Normalization smuggling**     | Quiet “per‑unit” normalisation mid‑stream | An apparent trend can reflect a change of basis | Identify the normalization (`NormalizationMethodId` / `NormalizationMethodInstanceId`) and what it preserves (A.19.UNM). Check whether the earlier readings still establish the trend (§4.1).        |
| **Bridge-by-name** | Reusing equal labels under different schemes | False comparability | Test the needed F.9 predicate; cite a Bridge only when it obtains, then ground the separate receiving-use claim and reliance. An unsupported required correspondence blocks that use. |
| **Free-hand averaging** | An arithmetic mean is used without a model for the intended risk result | The number can answer the wrong question | Use A.9 to select a justified law, bound or separate-input result; declare a `Γ_fold` only for the selected fold |
| **CN‑frame sprawl** | Overlapping definitions obscure which comparison basis to use | Avoidable reconstruction and maintenance | Reuse a sufficient basis and retain differences that change the use. A registry supports maintained editions; use E.9 when a consequential decision needs a DRR. |
| **Self-certification hidden by assignments** | A holder authors the basis and later certifies it under a new role | A required independent check still examines that holder's own basis | Apply §4.2 to participation in the edition; separate authority and examination, and keep uncertified use explicit when certification is not required |

### A.19.CN:10 - Didactic quick cards (one‑liners teams reuse)

1. **Numbers travel with their basis.** Cite the characteristic and scale editions, bearer, reference or comparison basis, any qualifying scope/window, and result.
2. **Expose a normalization used by the trend.** An undisclosed change leaves the comparison basis unresolved.
3. **The intended result selects the law.** Use a weakest-part bound only when its declared dependency model justifies it; a safety label alone selects no fold.
4. **Which state matters for entry?** Apply the assertion and conflict rules for that assignment and window (§8.4.1, A.15.5). Establish actual Work separately under A.15.1.
5. **Ground the semantic correspondence needed by reuse.** Test the F.9 predicate between local senses; use an obtaining Bridge only through the separate bounded-use claim and required reliance. Retain a false or unresolved result when no positive relation is established.
6. **When independent certification is required, check who wrote or materially selected the basis, including retained earlier work.** A later appointment cannot let them certify their own basis. Check the certifier’s authority, examination and actual disposition (§4.2). A supported comparison can remain uncertified when no such control or claim applies.
7. **Ground each chart value.** Name the reference state and coordinate patch. For measured values, cite the applicable measurement method and protocol; for evaluated or otherwise ascribed values, cite their rule and basis.
8. **Make deprecation recoverable.** A maintained edition identifies its retirement conditions and any supported successor relation.
9. **Keep the characteristics needed by the use.** Start from the inputs the comparison rule uses. Could two admissible profiles agree on the coordinates you would keep yet yield different results or require different grounds? Omit irrelevant coordinates. Keep the distinctions the comparison needs or a way to recover them in time (§§4.1, 13).
10. **Identify the normalization used.** Cite its method and instance under A.19.UNM; ordinary mathematical mapping language alone identifies neither.

### A.19.CN:11 - SCR / RSCR Harness (acceptance & regression)

> **These are concept‑level checks; notation‑agnostic.**

#### A.19.CN:11.1 - **SCR — Acceptance (first introduction)**

* **SCR‑A19.4‑S01 (Completeness).** CN-Spec has every applicable mandatory value. Each cs_basis position declares its Scale and value meanings, Unit when that Scale has one, and any preference rule used for desirability ranking. Descriptive comparisons need no preference rule. The chart names its reference state and coordinate patch; measured values cite their C.16 measurement method/protocol, while evaluated or otherwise ascribed values cite the rule and basis that establish them, as required by CC-A19.D1-2 and CC-A19.D1-3.
* **SCR‑A19.4‑S02 (Normalization clarity).** Check CC‑A19.D1‑4. Resolve the configured instance and the description of its space for each application. For an instance cited in an assurance log, check its validity and evidence under A.19.UNM §4.1 and CC‑A19.D1‑11. Use C.16 for its measurement grounds.
* **SCR‑A19.4‑S03 (Comparability test).** Establish that the basis supports the intended comparisons. Show one coordinatewise or normalization-based comparison with the grounds for its result. Use an Evidence Graph reference when that is how the required basis is represented.
* **SCR‑A19.4‑S04 (Γ‑fold audit).** When aggregation is used, establish that the declared law and model support the intended result throughout the required domain. Reconstruct the calculation on its inputs. A replay checks the calculation on those inputs.
* **SCR‑A19.4‑S05 (Required certification).** Identify the receiving claim/control and relied-on CN-Spec edition or admission basis. If independent certification is required, apply the control to the actual participants, their work, the authority to issue and the disposition for this edition. When testing the separation rule itself, try successive same-holder assignments and overlapping different-holder assignments. When neither an independent-certification claim nor a control applies, keep the sufficiently grounded comparison; add a certification status only when it matters to the receiving use.
* **SCR‑A19.4‑S06 (Bearer and basis recoverable).** For each CN-Spec characteristic the intended comparison uses, including those in the worked comparison under SCR‑A19.4‑S03, retain its bearer, Characteristic and Scale editions, reference/comparison basis, any qualifying scope/window, and the measurement, evaluation or other value-ascription grounds required for the reading. Shared frame-level values need not be repeated for every characteristic. Use A.10 when provenance or bounded reliance must remain replayable.

#### A.19.CN:11.2 - **RSCR — Regression (on change)**

* **RSCR‑A19.4‑R01 (UNM edit).** When `normalization` changes, follow the changed relation to the comparisons and Bridge uses that depend on it, directly or indirectly. Reassess the affected claims and rerun the affected comparisons.
* **RSCR‑A19.4‑R02 (Slot or basis change).** A changed definition receives a new edition. Preserve old results with their original basis; their present admissibility still depends on their evidence and intended use. A display-only correction that preserves the definition is handled as such.
* **RSCR‑A19.4‑R03 (Chart drift).** Updating measurement protocol bumps edition; **historic Work** keeps old edition link.
* **RSCR‑A19.4‑R04 (Fold change).** A changed fold requires reassessment of roll-ups that rely on the changed rule. Recompute dependent results; reuse unaffected results and retain historical outputs with their original rule.
* **RSCR‑A19.4‑R05 (Changed relation or use basis).** After either endpoint or its relation-semantic basis changes, test the applicable F.9 predicate for the new candidate. Reassess the separate use direction, correspondence rule, loss tolerance and reliance when their grounds change; reopen only dependent claims.
* **RSCR‑A19.4‑R06 (Deprecation rule).** On deprecating a CN-frame, the registry gives any supported successor relation, or states that no successor is established when that matters to reuse. Reconsider affected Bridges and uses; preserve historical relations instead of silently changing their endpoints.
* **RSCR‑A19.4‑R07 (Certification basis).** A change to the relied-on basis, relevant participation history or applicable control reopens only the certification and receiving conclusions it can change. A registry display change alone does not.

### A.19.CN:12 - Interaction summary

* **A.2 / A.2.5 (Roles / RSG).** RSG checklists cite `CN‑Spec.acceptance` where required. Check state evidence against that basis and apply A.15.5 for work-entry readiness.
* **B.1 and A.9.** B.1 supplies any claimed whole/part construction; A.9 supplies an unresolved aggregation-law choice or property check. CN-Spec records the justified `Γ_fold`, including its model and time policy.
* **B.3 (Assurance).** For a named assurance claim, retain the relation and use evidence consumed by its argument. CL may serve as evidence shorthand; any quantitative effect needs a declared Scale and model. A safety roll-up requires the law or bound justified for its named outcome and dependency model.
* **Proof/inference support and the C.16/A.19 characterization stack.** Scales, applicable Units and measurement guidance come from C.16, A.17, A.18 and A.19. Claims about folds use C.2.1 when claim/episteme identity matters, A.10 when evidence or provenance must remain replayable, B.3 for a named assurance claim, and C.23 when evidence is being used to admit a method family for a task.

### A.19.CN:13 - Minimal CN‑Spec template (copy/paste, informational)

Copy the CN‑Spec block in §4.1. Start with the comparison you need and trace its inputs to their subjects, scales and grounds. Identify the space. Add its defining description when the use requires it, including for normalization or indicator choice (§4.1). For each normalization, recover the configured instance and its validity window. When choosing indicators, keep the policy in the specification and the positions actually selected with the result of applying it (A.19.UINDM). A.19.CHR:4.8.1 shows how both choices enter a comparison of two offers.

To check a shorter account, hold what survives fixed. Vary the omitted facts together over combinations the work permits. Could another calibration reverse the latency ordering (§8.2)? Could another comparison you must still support require a distinction the chart has lost? If so, trace back to what would distinguish those cases and keep enough to recover that difference in time (§4.1).

When producing a `StateAssertion`, an implementation should be able to cite the CN-Spec edition and evidence anchors used, along with any normalization instance and Bridge on which the assertion depends.

### A.19.CN:14 - SoTA-Echoing — enough basis to compare coordinate values

**Practice question.** What must accompany two chart values before a practitioner treats them as comparable? The selected comparison basis identifies the bearer/property, value-producing procedure or evaluation rule, relevant time and result basis alongside Scale/Unit meanings. A serious smaller alternative is to carry only the quantity kind, value and unit, converting units before comparison.

The [QUDT quantity model](https://www.qudt.org/pages/QUDToverviewPage.html) is the useful comparator: it separates Quantity, QuantityKind, QuantityValue and Unit and supports precise quantity descriptions. **Adopt** that discipline where a Unit applies. Using only that portion is cheaper and sufficient when the same property, procedure and observation basis are already fixed outside the record. **Reject** treating it alone as evidence that two independently obtained readings answer the same question; this is a limit of that reduced use, not a claim that QUDT forbids richer descriptions.

The [SOSA/SSN 2023-edition working draft of 24 September 2026](https://www.w3.org/TR/2026/WD-vocab-ssn-2023-20260924/) supplies the compared observation/procedure line: it distinguishes the feature, observed property, procedure, result and temporal qualifications. **Adapt** that separation in CN-Spec's bearer, cs_basis and chart, CC-A19.D1-1/-3/-11, and SCR-S01. The source is work in progress and does not establish FPF admission, Scale lawfulness, certification independence or a Bridge; those retain their rules. An evaluated coordinate keeps its rule and basis rather than acquiring a fictive measurement or Unit.

At comparable effort, both alternatives start from the same pair of readings and existing method records. The selected line adds the references that can change this comparison, reusing common frame-level values rather than repeating a full observation history for every cell. The SRE case in §8.2 shows the gain: equal millisecond units cannot make client end-to-end latency and server processing latency the same Characteristic. Keep them separate or obtain values for the same declared characteristic and observation basis. The added references cost more than a bare numeric pair; that cost is accepted when the basis is not already common and recoverable.

Reopen when a proposed comparison changes the property, value-producing rule, reference state or relevant window, or when a smaller representation demonstrably retains all the distinctions needed by that use. These sources support the compared representational choices; they do not validate every CN-frame or make its registry self-certifying.



### A.19.CN:Close - Closing perspective


A CN-Spec keeps the comparison basis with the readings. Reuse it while that basis remains sufficient; revise it and the dependent conclusions when the Characteristic, chart, normalization or intended use changes. A registry supports maintained editions. Cross-local reuse retains the coordinate mapping, semantic relation or plane relation it needs, with any separate bounded-use claim and required reliance.

### A.19.CN:End
