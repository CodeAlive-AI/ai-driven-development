## A.2.1 - U.SystemRoleAssignment - Contextual System-Role Assignment

> **Type:** Definitional (D)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### A.2.1:0 - Use This When

**Plain name.** Assignment to a system role.

Use this pattern when another claim must rely on one obtaining assignment of an admitted `U.System` under one local system-role kind.

Typical moments:

- a MethodDescription names `InspectorSystemRole`, but no current assignment occurrence has been established;
- dated Work must be attributed through `performedUnderAssignment(W, RA)` and the exact assignment `RA` is still missing;
- the same system receives the same system-role kind during two separated episodes;
- two overlapping commissions or positions distinguish two assignments with the same holder and system-role kind;
- an appointment, installation locus, or work commission may be a real additional participant of one domain assignment species;
- a roster, configuration row, observation, decision, or evidence item supports an assignment claim without becoming an assignment participant.

**Primary EntityOfConcern.** One assignment occurrence whose relation species is declared directly under `U.SystemRoleAssignment`. Every species declares a holder participant with `U.System` as its domain, an assigned-kind participant drawn from one exact local system-role-kind domain, its own predicate and applicability, any real additional participant meanings, and its occurrence-identity rule. The occurrence supplies the actual participant values, including its holder System.

**Working reader.** A practitioner who must identify an assignment and any needed Work attribution while keeping their neighboring claims separate.

**First useful move.** Start with the claimed assignment and the time it matters. Find the rule that governs selection for this contribution. Identify who or what was selected, for which role and by which act or arrangement. Check whether that selection was in force at the time in question (§4.3). Could another appointment run alongside this one, or replace it without any break in the holder’s duties? Find what distinguishes the appointments under the rule (§4.2). Use these facts to pick the declared assignment species and identify its participants. Check the rule it gives for when the assignment holds, its *predicate*, against the facts. Cite a particular occurrence when another claim needs to distinguish it.

**What goes wrong if missed.** A kind name is mistaken for an assignment, a permissive generic signature accepts arbitrary kinds, two real commissions collapse into one record, or a taxonomy and scheme become world-side participants. Work can then be attributed to the wrong occurrence while capability, authorization, and evidence hide as assignment fields.

**What this buys.** Simple assignments remain simple, stronger assignments retain their real participants, and every occurrence exposes its actual holder through the species-declared holder slot used by F.6. Repeated episodes are distinguishable without manufacturing a second generic assignment beside a stronger one.

**Not this pattern when.**

- Use `A.2` and C.3.2 for the system-role kind and one classification judgment.
- Use `A.2.2` for capability, `A.2.5` for assignment state, and `A.2.7` for relations among system-role kinds.
- Use `A.3`, `A.15`, and `A.15.1` for Method, MethodDescription, Work, and enactment.
- Use `F.6` for performed-Work attribution through an already identified assignment.
- Use the direct responsibility, commitment, permission, authority, access, decision, evidence, reliance, provenance, publication, external-rule, or currentness pattern when that relation is current.
- Use `E.10.ROLE` when the source word *role* has not yet been resolved; use `A.6.RSIR` when it means relation participation or a declaration place.

### A.2.1:1 - Problem Frame

`InspectorSystemRole` can classify Robot-7 for one maintenance slice without any assignment occurrence. Conversely, an assignment can obtain while no Work occurs, and a local `KindSignature` can use or ignore that assignment when classifying the holder.

`U.SystemRoleAssignment` is the common relation family. It has no permissive root `RelationSignature`. Concrete domain species declare the participant law that their occurrences satisfy. A simple inspection assignment may need only the holder and assigned kind. A project-review appointment may also depend on one exact commission. The stronger occurrence itself is the assignment; it does not sit beside a weaker generic assignment with the same projection.

The holder can be any independently admitted `U.System`, including a person, team, organization, deployed service system, organism, or non-human technical object. Assignment establishes neither capability, responsibility, commitment, permission, authority, access, gate passage, functioning, Method enactment, nor performed Work.

Taxonomy epistemes, reference schemes, `KindSignature`s, assertions, and interval descriptions can interpret or describe the assignment claim. They are not generic world-side assignment participants. A selected `BoundedModelUseStructure` belongs in the receiving assertion or use unless one separately admitted relation species makes that structure a required identity-bearing participant.

### A.2.1:2 - Problem

Without this pattern:

1. a system-role kind or familiar job label is used as if it identified an assignment episode;
2. one broad `U.Kind` slot admits physical, functional, assignment-occurrence, and arbitrary local kinds;
3. a root signature hides different participant laws behind optional fields;
4. a strong appointment is represented as one generic assignment plus another unrelated occurrence;
5. assignments with the same holder and kind but different commissions or separated episodes collapse;
6. taxonomy, scheme, context, interval, decision, and evidence become generic participants;
7. assignment is treated as classification, capability, authorization, responsibility, or Work;
8. a storage key replaces the predicate and uninterrupted occurrence identity.

### A.2.1:3 - Forces

| Force | Tension |
| --- | --- |
| Common attribution projection vs domain-specific assignment identity | F.6 needs the holder of every assignment, while domains can require different real participants. |
| Simple cases vs stronger appointments | A two-participant assignment should stay light; a real commission or position must not be hidden or downgraded. |
| Readable assertion vs explicit occurrence | A sentence can state an assignment; attribution or state claims may also need a stable occurrence reference. |
| Stable participants vs repeated episodes | Identical participant values can recur after an interruption; time describes and distinguishes episodes without becoming a participant. |
| Interpretation vs world-side identity | Taxonomies, schemes, signatures, and evidence matter to claims but do not automatically participate in the assignment. |
| Assignment vs neighboring facts | Classification, capability, permission, responsibility, access, Method, and Work can vary independently. |

### A.2.1:4 - Solution

Declare each assignment relation species directly under `U.SystemRoleAssignment`. Do not give the family one universal participant signature. Every admitted species declares:

- `HolderSystemSlot : U.System`;
- one declaration-local `AssignedSystemRoleKindSlot` whose `ValueKind` is the exact local system-role-kind domain used by that species;
- its direct assignment predicate and applicability;
- every additional actual participant that changes the predicate or occurrence identity; and
- its occurrence-identity rule.

The `HolderSystemSlot` and `AssignedSystemRoleKindSlot` names are declaration-local SlotKinds. Their spelling does not create global slots. Their complete A.6.5 SlotSpecs state ValueKind, refMode, participant meaning, multiplicity, and any constraints.

#### A.2.1:4.1 - Simple Direct Species

When the holder and assigned kind exhaust the participants, establish what selects this system to supply the contribution in the kind’s definition. A stable test for membership alone leaves selection open. Could two appointments still differ? If so, use §4.2 ([§5.5](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2155---two-review-commissions)).

#### A.2.1:4.2 - A Stronger Species Retains Its Real Participants

Hold the system, assigned kind and time fixed. Could two assignments coexist? What could end one while leaving the other in force? Now follow the same holder in the same role through a change of commission, position or installation. Would the previous assignment still cover the next act? Check what the appointment or installation rule keeps in force. If the assignment follows the commission, replacing the commission changes the assignment even when the duties continue without a break. If a commission, position, locus or other participant changes the predicate or occurrence identity, declare it in this species ([§5.3](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2153---motor-assigned-as-drive) and [5.5](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2155---two-review-commissions)).

The domain rule determines which values participate. A decision record, roster entry or evidence about a participant can help identify it. Find what brings the assignment into force under the appointment or installation rule. Where a record is involved, check how the entry is made. Could someone correct it without a new assignment, or could the assignment end before the entry changes? Check separately whether making that entry helps constitute the assignment.

If no current pattern admits the proposed participant kind or direct predicate, return `A.6.RCD missing-governor` for that specialized assignment. Do not hide the gap in an optional field.

#### A.2.1:4.3 - Occurrence Identity

Identify the event or circumstances that put the assignment into effect under the rule for that species. Follow the assignment until it ceases to be in force or one of the participants changes. A pause in the work can leave the assignment in force. A brief release followed by reinstatement separates two assignments even if no work fell due during the break. In the formal description one occurrence spans the maximal uninterrupted interval during which the direct assignment predicate is true for those fixed participant values. A later resumption is another occurrence.

A reference field ending in `...SystemRoleAssignmentRef` uses `U.RelationRef constrained to U.SystemRoleAssignment` and resolves to the exact occurrence while keeping its declared species recoverable.

An assignment assertion or occurrence description can state `assignmentInterval` with a temporal reference, start, end or explicit open end, and continuity claim. A later assertion may close an open interval while referring to the same world-side occurrence when obtaining was uninterrupted. Changed claim content is separately identified under C.2.1.

A gap in evidence establishes neither continuity nor a split. Retain what the remaining evidence settles. Where it leaves the predicate open, whether the assignment obtained remains `unknown`. Seek evidence of what kept the assignment in force or ended it during the gap ([§5.2](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2152---repeated-assignment-episodes)).

Keep ordinary interval content here. When a positive temporal aspect itself becomes a relied-on object—its temporal reference, validity or currentness window, duration, cadence, rhythm, or interval structure—use `C.27.TA` for that aspect and keep the assignment occurrence separate. Use `C.27` only for the different question of whether a temporal claim is adequate.

Taxonomy, scheme, `KindSignature`, assertion, interval description, and selected publication form can be cited when they matter to interpretation or evidence. Only the species' declared participants and predicate determine world-side occurrence identity.

#### A.2.1:4.4 - One Strong Occurrence, Not a Generic Duplicate

For one species, different values of a required participant distinguish assignments even under one predicate, with the same holder, kind and period. A statement about the holder and kind alone can report that at least one such assignment obtains. If several assignments could give that same pair, the pair alone cannot identify one or tell us how many obtain. Use the species rule to check whether the other participants are determined. Recover any missing distinction and check continuity under §4.3. Keep precise Work attribution to the actual assignment ([§5.5](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2155---two-review-commissions)).

Every admitted species supplies the common projection:

```text
holderSystem(RA : U.SystemRoleAssignment) = RA.HolderSystemSlot
assignedSystemRoleKind(RA) = RA.AssignedSystemRoleKindSlot
```

Reading off the holder and kind from an established assignment leaves all its participants in place and adds no occurrence. Keep the link to the assignment if the reader must recover those other participants. The two projected values alone can be identical for different commissions (§5.5).

#### A.2.1:4.5 - Assignment and Classification Are Independent

A C.3.2 judgment classifies one system under one local system-role kind for one signature edition and slice. An assignment occurrence relates participants under its species predicate. Either can be current without the other.

An assignment can be one membership feature only when the exact local `KindSignature` explicitly cites that independently obtaining predicate. A later `U.SubkindOf` result records monotonic implication among independently evaluated judgments; it creates no broader assignment. See [§5.1](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2151---robot-assigned-for-one-inspection-shift).

#### A.2.1:4.6 - Demand-Driven Materialization

For a simple claim you can stop after stating which system was assigned, in what kind and under what conditions for the period in question ([§5.1](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2151---robot-assigned-for-one-inspection-shift)).

Expose an occurrence identifier only when a receiver must distinguish episodes, cite the assignment as a participant, compare assertions, or preserve provenance. If a required participant or predicate is unresolved, state that missing basis and limit the claim. Use A.6.P to recover unclear relation meaning; return `A.6.RCD missing-governor` only when the recovered relation lacks an applicable governor. Never insert a dummy value or broaden the assigned-kind domain.

#### A.2.1:4.7 - Direct Neighboring Relations

| Current question | Direct exit | Why it stays separate |
| --- | --- | --- |
| Does the holder count under the system-role kind? | `A.2`, `C.3.2` | Classification is a four-input judgment, not assignment obtaining. |
| Can the holder do the Work? | `A.2.2` capability and fit | Assignment does not create ability. |
| Does the assignment satisfy a state predicate? | `A.2.5` | State has its own predicate, relation occurrence, and truth interval. |
| Which Method admits or organizes the Work? | `A.3`, `A.15` | Method and MethodDescription do not assign a holder. |
| Was Work performed under this assignment? | `A.13`, `A.15.1`, `F.6` | Use A.13 to identify the actual performer and A.15.1 to admit the dated Work independently. Because this question explicitly asks under which assignment the Work was performed, F.6 then checks that separate relation against the assignment already used by A.13. |
| Does a decision or installation help constitute this species? | the direct domain relation and species predicate | It matters only when the admitted species says so; an episteme is not a generic participant. |
| May I still sign off? Is the holder responsible, committed, permitted, authorized, or able to access something? | the admitted direct domain predicate, `A.2.8`, `A.2.8.PER`, or `missing-governor` | Evaluate the claim about the holder using the direct predicate and its declared participants. If the holder takes up the same role again, [does the permission name this holder, a kind or the former assignment?](17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md#a28per42---use-the-closed-beneficiary-reference-family) [Is it still in force?](17-a-2-8-per---granted-permission-exercise-and-non-prohibition.md#a28per44---declare-the-strong-granted-permission-relation) |
| What supports use of the assignment claim? | evidence, reliance, provenance, source-use, or publication pattern | Support concerns the assertion; it does not make the relation obtain. |
| Does a model-use structure change this receiving interpretation? | `A.1.1` plus the receiving assertion or use | It is not an optional participant of the assignment family. |

Assignment-establishing world-side relations and epistemic support are not interchangeable. A constituting decision or installation occurrence affects a species only when its direct predicate says so. Evidence can support relying on the assertion without constituting the assignment.

#### A.2.1:4.8 - Performed-Work Attribution

F.6 retains one direct attribution with a comparison-only projection:

```text
performedUnderAssignment(W : U.Work, RA : U.SystemRoleAssignment)
attributedPerformerSystem(W, RA) := RA.HolderSystemSlot
```

A.13 first identifies the actual performer `S`, and A.15.1 independently admits `W : U.Work` from its performance history, enacted Method, temporal extent, and containing-System relation.

F.6 is needed only for a **precise assignment-bound attribution**—when the current use must also say exactly under which assignment `W` was performed. It then establishes `performedUnderAssignment(W, RA)` against the same assignment already used by A.13 and requires `S = attributedPerformerSystem(W, RA) = RA.HolderSystemSlot`.

The projection exposes the assignment holder only for comparison with `S`; it identifies neither assignment nor performer. A missing or failed F.6 check alone leaves independently admitted Work intact; recheck an admission premise only when the same finding questions it.

`SystemRoleAssignmentSlot` in F.6 accepts any admitted assignment species because its `ValueKind` is the family `U.SystemRoleAssignment`. It is not a union of a generic relation and stronger non-assignment values.

Assignment does not prove that Work occurred. Work and assignment have separate identity rules; whether performed Work ends an assignment depends on the species predicate. For wording such as `RoleEnactment`, establish the actual performer under A.13, including the assignment in force. Use A.15.1 to admit the dated Work independently of F.6. When the question also asks whether the performer did this work under that assignment, test `performedUnderAssignment` separately (F.6). Do not create a duplicate run-time kind or occurrence.

**Which requests did the performances satisfy?** Start with the requests in force, including any for which no response arrived. For each one, establish whether it calls for a new performance, an existing result or both. Trace what actually supplied it. One performance can serve several requests when their terms allow it. If they require separate performances, can you match each request to a qualifying occurrence without using one twice? For a finite list with one performance due per request and eligibility decided per pair, try [matching requests to occurrences](../09-part-c---kernel-extension-specifications/89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md#c32mwapp471---can-we-assign-the-work-before-we-know-who-will-have-access). If sharing is restricted to certain groups, test the permitted groupings together. A successful match establishes possible coverage. Failure rules it out only if the search covers all eligible occurrences and pairings or otherwise excludes every completion. Use the performance history to establish [which request each occurrence actually served](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2155---two-review-commissions). Distinguish [performance under an assignment](../12-part-f---the-unification-suite-concept-sets-sensecells-and-system-role/11-f-6---systemroleassignment-and-performed-work-attribution-ch.md#f642---obtaining-and-occurrence-identity), [fulfilment of an order](../07-cluster-a-v---constitutional-principles-of-the-kernel/16-a-15-1---u-work-dated-performed-work-occurrence.md#a15112---existing-work-log-repair-applications) and [fulfilment of a plan item](../07-cluster-a-v---constitutional-principles-of-the-kernel/17-a-15-2---u-workplan-plan-content-for-coordinating-future-wor.md#a15245---how-workplan-meets-work).

#### A.2.1:4.9 - Source Context Shorthand

`Holder#Role:Context@Window` is source notation, not the assignment ontology. Apply E.10.ROLE to recover the system-role kind or another meaning. Recover the object denoted by `Context` and its direct relation separately. It can be an actual system or Work locus, a claim scope, or a selected `BoundedModelUseStructure`; these have different kinds and uses.

If one assignment species depends on a structure or locus, its direct pattern declares that participant and stronger identity law. Otherwise keep the recovered object in the receiving assertion or use; never invent a generic context participant. To check who set the terms used in an exchange and what the receiver took them to mean, trace each distinction across the boundary ([A.1.1 §4.6](04-a-1-1---bounded-model-use-structure-applicability-use-and-ex.md#a1146---recover-ddd-context-mapping-by-direct-object), [§5.4 below](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2154---ddd-model-use-structure-changes-a-receiving-interpretation)).

### A.2.1:5 - Archetypal Grounding

#### A.2.1:5.1 - Robot Assigned for One Inspection Shift

For this shift, selection by the duty controller assigns a robot to supply the inspection function while the selection is in force. The controller selected `Robot-7` for the whole shift and left that selection in force. With the simple species in [§4.1](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2141---simple-direct-species) the supervisor can say (§4.6)

```text
During Shift-17, Robot-7 is assigned as inspector under
MaintenanceInspectionAssignment.
```

To cite this occurrence later, give the declaration and the description separately.

```text
MaintenanceInspectionAssignment <: U.SystemRoleAssignment
  HolderSystemSlot: U.System, U.EntityRef
  AssignedSystemRoleKindSlot: MaintenanceSystemRoleKindDomain, ByValue

InspectionAssignment-17 : MaintenanceInspectionAssignment
  HolderSystemSlot: Robot-7
  AssignedSystemRoleKindSlot: InspectorSystemRole
  assignmentInterval: [2026-07-13T09:00, 2026-07-13T17:00]
```

The two fields designate the species participants. The interval is assertion content about the occurrence extent. `MaintenanceSystemRoleVocabulary-2026`, its effective scheme, and the relevant `KindSignature` can be cited to interpret the claim without becoming participants. Sensor capability, assignment state, inspection Method, and any performed inspection Work remain separate. By the same reasoning, `RoboticsAssignment-1` alone establishes neither `RoboticsEngineerSystemRole` nor `EngineerSystemRole` membership ([§4.5](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2145---assignment-and-classification-are-independent)). Check the classification rule separately.

#### A.2.1:5.2 - Repeated Assignment Episodes

Suppose the controller’s selection of Robot-7 expires at the end of the shift. Next day the controller selects the same robot for the same role under the same rule. No assignment was in force overnight, so this is a second `U.SystemRoleAssignment` occurrence. Reusing one staffing-row identifier cannot collapse the episodes. Now suppose the log is missing overnight. A binding end to the first appointment and a new appointment next day still establish two episodes. Without evidence of either interruption or continuation, the two entries alone leave their number open ([§4.3](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2143---occurrence-identity)).

#### A.2.1:5.3 - Motor Assigned as Drive

For a current equipment assignment, declare the species and identify its occurrence: `Motor-M1` is the holder and `DriveMotorSystemRole` is the assigned-kind value. `PumpAssembly-A` remains the actual assembly System and Work locus rather than a generic context participant. If installation in that exact assembly distinguishes assignment identity, the domain species must declare a real installation-locus participant and predicate, and the occurrence must supply its actual value.

The separate claim “Motor-M1 drives PumpAssembly-A during PumpRun-17” is not established by assignment. Until a domain predicate supplies its participants, applicability, and identity, return `missing-governor` for the motor-drive-functioning relation. Torque capability, installation Work, pumping Work, and the assignment remain usable independently.

#### A.2.1:5.4 - DDD Model-Use Structure Changes a Receiving Interpretation

Orders uses `ApproverSystemRole` for accepting an order. Fulfilment uses that label for releasing a shipment. Suppose `ApprovalService-2` holds `ShipmentApproval-8` under the `ShipmentReleaseAssignment` species. This can settle who is assigned to release the shipment. It leaves open who was assigned to accept the order or who did either job. If the question turns on the model and translation in use along the route from Orders to Fulfilment, cite the independently established `Orders-Fulfilment-ModelUseStructure` with the occurrence in the receiving claim ([§4.9](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2149---source-context-shorthand)).

The structure qualifies this interpretation. An assignment species that depends on it must declare that participant and state the stronger predicate and identity law.

#### A.2.1:5.5 - Two Review Commissions

**What identifies a journal appointment?** If selection of the holder for the review contribution fully determines the assignment, the two participants in §4.1 suffice.

```text
JournalReviewAssignmentRelation <: U.SystemRoleAssignment

RelationSignature:
  HolderSystemSlot: U.System, U.EntityRef
  AssignedSystemRoleKindSlot: JournalReviewSystemRoleKindDomain, ByValue

predicate:
  the admitted holder is selected to supply the contribution denoted by
  the assigned system-role kind under JournalReview assignment conditions

applicability:
  JournalReview-2026 assignment episodes
```

`JournalReviewSystemRoleKindDomain` is the local C.3 domain defined by A.2. Check the contribution too. A circulation role can have a stable membership rule and still fail the journal’s requirement for a review function.

**What if one appointment can end while another continues?** Here the domain admits `ProjectReviewCommission` and appoints reviewers by commission ([§4.2](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2142---a-stronger-species-retains-its-real-participants)).

```text
ProjectReviewAppointmentAssignment <: U.SystemRoleAssignment

RelationSignature:
  HolderSystemSlot: U.System, U.EntityRef
  AssignedSystemRoleKindSlot: ProjectReviewSystemRoleKindDomain, ByValue
  ReviewCommissionSlot: ProjectReviewCommission, U.EntityRef

predicate:
  the holder is appointed under the identified commission to supply the
  contribution denoted by the assigned system-role kind
```

Alice is independently admitted as `U.System`. `Commission-A` and `Commission-B` satisfy the admitted `ProjectReviewCommission` kind. Two overlapping `ProjectReviewAppointmentAssignment` occurrences have the same holder and `ReviewerSystemRole` but different commission participants. The same predicate holds for the two commissions. We have two assignments. The shorter statement about the reviewer adds no third occurrence (§4.4).

Suppose each commission requires a separate review. Start with both requests, even if only one reply arrived. Follow the work that answered each request (F.6 §7.2). In this example the two histories establish `ReviewWork-A` under `ReviewAssignment-A` and `ReviewWork-B` under `ReviewAssignment-B`. “Alice is the reviewer” can remain a recognition sentence. The shared name neither merges the appointments nor tells you which review fulfilled each request. If Alice instead sends the same report twice, the second delivery supplies no second review. A request for the earlier finding alone can be met by supplying it without reviewing again ([§4.8](09-a-2-1---u-systemroleassignment---contextual-system-role-assi.md#a2148---performed-work-attribution)).

#### A.2.1:5.6 - Reviewer and Review Report

In a separate example, a commission appoints `ReviewService-4` to review a submission. Suppose the service carried out the review. Establish its A.13 performer basis, including its appointment throughout the review. Use the performance history to admit `ServiceReview-4` under A.15.1. The service undertook and returned this review in fulfilment of that commission. Those facts support attribution through the same assignment under F.6. If only the delivery of an earlier report were known, the new review would still be in question.

`ServiceReport-4` is a separately identified `U.Episteme`. When the Work first constitutes that episteme and the inception claim matters, A.15.PROD recovers one local entity-inception claim from the exact Work, change, and identity bases. The report can later participate in an evidence relation.

### A.2.1:6 - Bias Annotation

| Bias risk | Failure | Repair |
| --- | --- | --- |
| Record-first bias | A roster row or identifier is treated as the assignment occurrence. | State the species predicate and uninterrupted occurrence identity; keep the row as an assertion or publication. |
| Universal-signature bias | One broad root signature hides several participant laws. | Admit direct species with exact local domains and real participants. |
| Generic-duplicate bias | A stronger appointment is accompanied by a weaker assignment occurrence. | Let the specialized occurrence itself satisfy `U.SystemRoleAssignment` and use its common holder projection. |
| Universal-context bias | Every assignment receives a context or optional model-use participant. | Keep context-denoted objects in their direct relation; declare a required participant only in a dependent species. |
| Assignment-as-classification drift | Assignment is used as proof of kind membership. | Evaluate the C.3.2 judgment; use assignment only if the signature names its independently obtaining predicate. |
| Assignment-as-Work drift | Current assignment is treated as completed Work. | Recover the performer and its assignment under A.13. Establish `W : U.Work` from the action and the other grounds required by A.15.1. For a claim that the performer did `W` under `RA`, name that occurrence and apply F.6. |
| Episteme-as-holder drift | A standard, report, model, or dataset fills `HolderSystemSlot`. | Keep the episteme in its evidence, reliance, external-rule, source-use, or publication relation. |
| Responsibility or authority drift | The kind or assignment is treated as the responsibility or authority result. | Cite and apply the rule for responsibility or authority. State whose responsibility or authority it establishes and which facts remain open. Return `missing-governor` when the required rule is absent. |

### A.2.1:7 - Working Guidance

1. State the assignment claim in ordinary language.
2. Select the direct assignment species if already admitted. To admit a new species under §4, hold the system, role kind and time fixed. Use the appointment or installation rule to find which other participants the assignment depends on. What could end one assignment while leaving another in force? What could replace an assignment without interrupting the holder’s duties (§4.2)? Do not start from a universal root signature.
3. Confirm the holder and exact local system-role-kind domain.
4. Declare every real additional participant and the species predicate; reject placeholder fields.
5. For a positive claim establish the predicate for these participants over the claimed interval. Stop at the readable assertion if the receiver needs no explicit occurrence identity.
6. Distinguish repeated episodes by uninterrupted predicate obtaining, not by storage identifiers.
7. Keep classification, capability, state, Method, Work, responsibility, commitment, permission, authority, access, evidence, reliance, and publication under their direct patterns.
8. Use reference fields ending in `...SystemRoleAssignmentRef` only with `U.RelationRef constrained to U.SystemRoleAssignment` and an exact recovered occurrence.
9. For source shorthand, recover each hidden value by kind and relation before relying on it.

### A.2.1:8 - Conformance Checklist

| ID | Check |
| --- | --- |
| `CC-A2.1-1` | `U.SystemRoleAssignment` has no permissive root `RelationSignature`; every occurrence belongs to one directly declared species. |
| `CC-A2.1-2` | Every species declares `HolderSystemSlot : U.System` and one declaration-local `AssignedSystemRoleKindSlot` with an exact local system-role-kind domain. |
| `CC-A2.1-3` | Every additional participant changes the predicate or occurrence identity and has an admitted kind and complete SlotSpec. |
| `CC-A2.1-4` | The direct predicate, applicability, and occurrence-identity rule are explicit. |
| `CC-A2.1-5` | One occurrence covers the entire period the assignment stays in force without a break or a change of participants (§4.3). Resumption after an actual break begins another occurrence. |
| `CC-A2.1-6` | `assignmentInterval` describes known extent and is not a participant or proof of obtaining. Ordinary interval content stays local; a relied-on positive temporal aspect uses `C.27.TA`, while temporal-claim adequacy uses `C.27`. |
| `CC-A2.1-7` | Taxonomy, scheme, signature, assertion, evidence, publication, and model-use structure are not generic assignment participants. |
| `CC-A2.1-8` | A specialized occurrence is itself a `U.SystemRoleAssignment`; no weaker generic duplicate is created. |
| `CC-A2.1-9` | Every species declares the common holder slot that F.6 may use to compare an assignment's holder with an already recovered performer. The comparison erases no additional participants and discovers no performer. |
| `CC-A2.1-10` | Classification and assignment remain independent; assignment is a criterion feature only when the signature explicitly says so. |
| `CC-A2.1-11` | A.13 identifies the actual performer and A.15.1 independently admits the dated Work. F.6 checks the same assignment only if the current use must also say exactly under which assignment the Work was performed; attribution failure alone leaves independently admitted Work intact. Recheck any admission premise it undermines. |
| `CC-A2.1-12` | A `...SystemRoleAssignmentRef` field is typed by `U.RelationRef constrained to U.SystemRoleAssignment`, resolves to one exact occurrence, and keeps its declared species recoverable. |
| `CC-A2.1-13` | Preserve established findings. Mark the claim `unknown` if the available evidence leaves it unresolved. The occurrence ends when the assignment ceases to be in force or a participant changes. Use evidence of what brought that about to establish the boundary. |
| `CC-A2.1-14` | Reduced use stops before explicit individuation when no receiver needs an assignment reference. |

### A.2.1:9 - Common Anti-Patterns

| Anti-pattern | Why it fails | Repair |
| --- | --- | --- |
| `Alice is reviewer`, used as assignment identity | It names neither species nor occurrence. | Recover the direct species and the obtaining occurrence needed by the receiver. |
| One universal binary assignment relation over `U.Kind` | It admits arbitrary kinds and hides stronger participant laws. | Use one exact local assigned-kind domain in every direct species. |
| Generic assignment plus appointment occurrence | One world-side episode receives two competing identities. | Make the appointment species a subtype of `U.SystemRoleAssignment`; use its holder projection. |
| One assignment row reused for every shift | Storage identity collapses repeated occurrences. | Check whether the assignment continued across shifts or ended and was renewed. |
| Assignment proves Work | Holding is confused with dated performance. | Establish the actual performer and the assignment in force under A.13, then admit the Work under A.15.1. Test precise attribution separately under F.6 when needed. Failure of attribution alone leaves independently admitted Work intact. Recheck any admission premise the finding undermines. |
| Durable `RoleEnactment` object | It duplicates Work and attribution. | Use the dated Work admitted under A.15.1. For attribution, apply F.6 to that Work and the assignment already established under A.13. This requires no duplicate occurrence. |
| Report holds a system-role assignment | An episteme is made a holder by usefulness. | Use its direct evidence, result, source-use, or publication relation. |
| Optional `ContextSlot` everywhere | Unrelated locality, scope, structure, and locus meanings collapse. | Recover the denoted object and declare it only when a direct species depends on it. |

### A.2.1:10 - Consequences

| Gain | Cost or tradeoff |
| --- | --- |
| Simple assignments keep two participants. | Each bounded vocabulary must define its exact system-role-kind domain. |
| Strong appointments preserve their real identity. | A domain must admit every additional participant and predicate it relies on. |
| All species support F.6 through one holder projection. | Receivers must preserve both the assignment occurrence and its declared species rather than replace them with a generic record. |
| Repeated episodes remain distinguishable. | Reliance-bearing use must recover uninterrupted predicate history, not just a row key. |
| Interpretation and evidence remain separate from world-side participants. | Assertions must cite their actual semantic and evidence basis when the receiver needs it. |
| Ordinary prose remains lightweight. | Authors must decide when explicit occurrence identity is required. |

### A.2.1:11 - Rationale

Classification determines whether the system qualifies. Assignment identifies a selection in force. Each species needs its own participant rule because even with the holder, kind and time fixed, some practices allow distinct assignments to coexist (§4.2).

One root signature would either reject legitimate stronger assignments or hide them behind optional slots. A generic occurrence beside a stronger one would duplicate the world-side episode and make F.6 choose between competing identities. Subtyping the direct species under `U.SystemRoleAssignment` preserves one assignment identity and one common holder projection.

Predicate obtaining, assertion, explicit individuation, identifier assignment, evidence, and publication also answer different questions. Keeping them separate lets evidence be corrected without rewriting the occurrence and lets ordinary recognition text remain shorter than a full relation declaration.

### A.2.1:12 - SoTA-Echoing

| Practice line | Source and status | FPF mutation | Practical consequence |
| --- | --- | --- | --- |
| Does the same role name imply one appointment? | Almeida et al., [gUFO](https://arxiv.org/html/2603.20948v1), §§4.2.3, 5.1, distinguish relationally dependent types and individuals that mediate relations. | **Adapt** the distinction. Keep classification, the assignment relationship and actual work separate (§§4.1–4.5). FPF uses the declared participants and uninterrupted tenure to count occurrences. | A system can hold simultaneous commissions or resume after a break. Revisit the participant rule if two appointments still collapse. The continuity rule here is FPF’s. |
| How much of the appointment must the reader recover? | [W3C ORG §2.2](https://www.w3.org/TR/vocab-org/) supports both a direct membership statement and an explicit membership with further qualifications. | **Adapt.** The projection in §4.4 is enough for an existence claim. Under A.6.0, A.6.5 and A.6.REL a species declares any participants needed for a stronger claim. | Recover them for precise attribution in F.6. This costs more than a holder lookup but preserves the choice between commissions (§5.5), without requiring an organization for a motor (§5.3). |
| Which contribution does a shared term denote? | Evans, [*Domain-Driven Design Reference*](https://www.domainlanguage.com/wp-content/uploads/2016/05/DDD_Reference_2015-03.pdf), pp. 2, 29, on the limits of a model and actual exchanges. | **Adapt.** Recover the two meanings before relying on a common title (§§4.9, 5.4). Cite the joint organization only if it changes the interpretation. | Check again when the task or the translation changes. An assignment gains a participant only through the rule of its own species. |

### A.2.1:13 - Relations

**Builds on:** `A.2` for system-role kinds and their exact local domains; `A.6.REL` for relation obtaining and occurrence identity; `A.6.5` for complete SlotSpecs; and `C.2.1` for assertions and interpretation epistemes.

**Coordinates with:** `A.2.2` for capability; `A.2.5` for assignment state; `A.2.7` for relations among system-role kinds; `A.3` and `A.15` for Method and Work; `A.15.1` and `F.6` for performed-Work attribution.

**Uses when current:**

- `A.1.1` for a selected model-use structure.
- `C.27.TA` when a positive temporal aspect is itself relied on.
- `C.27` for temporal-claim adequacy.
- `C.3.3`, `F.9`, and `A.6.9` for cross-context use.
- direct responsibility, commitment, permission, authority, access, decision, evidence, reliance, provenance, currentness, and publication patterns.

**Does not replace:** a local system-role kind, a separate System-classification judgment, assignment state, capability, Method, Work, responsibility, commitment, permission, authority, access, assignment decision, evidence, publication, or their descriptions.

### A.2.1:End
