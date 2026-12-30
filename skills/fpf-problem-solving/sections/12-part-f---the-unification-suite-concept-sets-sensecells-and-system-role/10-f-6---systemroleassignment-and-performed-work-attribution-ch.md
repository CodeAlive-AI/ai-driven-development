## F.6 - SystemRoleAssignment and Performed-Work Attribution Check

> **Type:** Boundary and use pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### F.6:0 - Use This When

**Plain name.** Check whether this already admitted Work was performed under this exact system-role assignment.

Use F.6 only after A.15.1 has independently admitted a dated `U.Work` occurrence, and when you need to decide whether it was performed under a particular assignment occurrence from the `U.SystemRoleAssignment` family. When it was, the direct world-side performed-under-assignment relation obtains. A separate assertion or record can identify the two occurrences and state that relation.

Typical moments:

- a work record says “Alice reviewed”, “Robot-7 inspected”, or “the operations team approved”, but the assignment occurrence is missing;
- a MethodDescription names a system-role kind and the project must connect actual Work to the assigned performer;
- source wording says `RoleEnactment`, “played the role”, or `Holder#Role:Context@Window`;
- a stronger appointment has a commission, position, or locus participant and must retain that occurrence identity during attribution;
- an attribution claim names a report instead of the Work's already admitted performer System;
- a corresponding kind or assignment from another context is used to stand in for the actual assignment occurrence.

**Primary EntityOfConcern.** One obtaining `performedUnderAssignment` relation occurrence between a `U.Work` occurrence and an assignment occurrence whose species is declared under `U.SystemRoleAssignment`.

**Primary working reader.** An engineer, operator, Method author, manager or FPF author can use this check to decide whether an attribution is sufficiently grounded for its next use.

**First useful move.** Confirm that A.15.1 has already admitted the exact dated Work without using an F.6 conclusion. Name that Work and the assignment occurrence under which it is said to have been performed. Recover the assignment’s declared species and participant values. Confirm that the actual performer has the A.13 core for this action and any scope, working situation and window needed by the attribution use. Check that this is the same assignment occurrence that obtains under A.13. Evidence supports those core facts; a characteristic profile enters only for a consumed Grade, autonomy or profile result, criterion-dependent characteristic, or assurance use.

Trace the assigned contribution through the actual start and conduct of the work, including where the result went if that helps identify the undertaking (§4.2). Confirm holder equality and interval coverage; those checks alone do not create the link. If the facts leave the pair undecided, leave it unresolved. If they rule this pair out, say so. Retain independently admitted Work while its admission grounds hold; apply section 4.2's premise-recheck rule when the same finding also defeats one of those grounds. When the case establishes the pair and the required grounds hold, say that the holder System performed the Work under that assignment.

**What goes wrong if missed.** Assignment is treated as proof of Work, a label replaces the assignment occurrence, a generic assignment duplicate erases a stronger appointment, or a log or report is made the performer. When several assignments overlap, interval coverage then attributes the same Work to all of them even though the exact pair was never established.

**What this buys.** Attribution is one relation between the Work and assignment occurrences. The holder System remains the actor, the assignment occurrence remains linked to its species and participant values, and Work, Method, capability, state, result, evidence, publication, and cross-context use remain separate.

**Not this pattern when.** Use `A.2` for the system-role kind and classification, `A.2.1` for assignment species and occurrence identity, `A.2.5` for assignment state, `A.2.2` for capability, and `A.15.1` for the Work occurrence. Use the direct evidence, source-reliance, publication, access, authority, permission, responsibility, status, gate, or decision pattern when that relation is current. Use `E.10.ROLE` and `A.6.RSIR` when *role* denotes another object or relation position.

### F.6:1 - Problem Frame

`U.SystemRoleAssignment` and `U.Work` classify different world-side occurrences. An assignment occurrence belongs to a declared species, relates fixed participant values, and lasts for one maximal uninterrupted interval in which its predicate remains true. A `U.Work` occurrence is dated. Their existence does not establish the additional attribution relation.

Use F.6 to state that missing relation between the Work and assignment occurrences. Every assignment species declares a holder slot, and each assignment occurrence supplies its actual holder System. F.6 exposes that holder only so the attribution can compare it with the actual performer already recovered through A.13 and used by A.15.1 to admit the Work; it does not discover a performer. This preserves a commission-sensitive or otherwise stronger assignment instead of replacing it with a generic duplicate.

A roster can assert the assignment; a log can assert the Work and attribution; evidence can support either assertion. Those epistemes help a system know or use the claim. They do not become relation participants or make world-side attribution obtain merely by being stored.

This separation matters because one finding about assignment, classification, state, ability, performance, result, evidence or acceptance can leave the others open. A system can hold an assignment and do no Work. It can perform poor Work under a valid assignment. A report can accurately describe the Work without performing it.

### F.6:2 - Problem

Without the direct attribution relation:

1. **Assignment becomes Work.** Current assignment is treated as evidence that a system performed one occurrence.
2. **Performer comes from a label.** `Reviewer` or `Operator` is used without a holder and assignment episode.
3. **A stronger assignment is flattened.** A commission-sensitive appointment is replaced by a weaker generic record.
4. **Episodes do not cover.** Work is attributed outside the interval in which the exact assignment predicate obtains.
5. **Support becomes constitution.** A log, report, standard, dashboard, or decision is treated as what makes attribution obtain.
6. **Enactment is duplicated.** `RoleEnactment` or `RoleEnactmentFact` becomes another object beside Work and attribution.
7. **Locality is hidden.** A context word replaces the exact local kind, assignment species, Work locus, scope, or selected model-use structure.

### F.6:3 - Forces

| Force | Tension |
| --- | --- |
| Readability vs exact identity | Ordinary prose should stay short, while reliance-bearing use may need exact Work and assignment occurrences. |
| Attribution-facing holder projection vs actual-performer recovery | F.6 may expose the assignment holder for an exact equality check, while A.13 and A.15.1 have already recovered the actual performer independently. The projection must preserve every additional assignment participant. |
| Assignment vs performance | An exact assignment can be a participant in Work attribution; its existence, holder, and temporal coverage neither make the Work happen nor establish the attribution relation. |
| World-side obtaining vs knowledge | A missing record can limit reliance without ruling out performance. |
| Local interpretation vs cross-context reuse | Similar names or Bridges do not retarget Work to another assignment. |
| Thin attribution vs neighboring checks | Capability, state, Method, result, acceptance, and evidence can matter without becoming attribution participants. |

### F.6:4 - Solution

Treat performed-Work attribution as one direct relation species under `U.Relation`.

#### F.6:4.1 - Direct Relation Declaration

```text
performedUnderAssignment : U.Relation
  WorkOccurrenceSlot: U.Work, U.EntityRef
  SystemRoleAssignmentSlot: U.SystemRoleAssignment, U.RelationRef

when performedUnderAssignment(W, RA) obtains:
  attributedPerformerSystem(W, RA) := RA.HolderSystemSlot
```

`WorkOccurrenceSlot` names a dated Work already admitted under A.15.1 from independently grounded performance history, A.13-qualified actual performer facts, Method, extent, and containment. The typed slot consumes that completed membership result; F.6 does not establish `W : U.Work`; a finding that also invalidates a consumed admission premise invokes section 4.2's premise recheck.

The declaration-local `SystemRoleAssignmentSlot` names one occurrence of an admitted assignment species declared under `U.SystemRoleAssignment`. Its `U.RelationRef` names that occurrence and is limited to `U.SystemRoleAssignment`.

Filling the two slots, matching the holder, or finding temporal overlap does not establish that this Work was performed under this assignment; the case must independently establish that link.

For an obtaining attribution:

```text
S = attributedPerformerSystem(W, RA) = RA.HolderSystemSlot
```

`S` is the admitted System already recovered as an actual performer through A.13 and used by A.15.1 to admit `W`; F.6 does not discover it. `RA` is the assignment under which that Work is attributed. The projection exposes the holder already carried by `RA` only to test equality with `S`; it creates neither performerhood, Work, attribution, classification, nor a generic assignment occurrence and discards none of RA's additional participants.

A legacy `performedBy` claim can simply identify a performer. Recover that System through A.13 and the dated Work through A.15.1. To attribute performance to a particular assignment, also establish the link under §4.2. Say that the holder performed this Work under this assignment (`performedUnderAssignment`).

No evidence, log, status, MethodDescription, result, publication, context record, or assignment-state assertion is a generic attribution participant.

#### F.6:4.2 - Obtaining and Occurrence Identity

The direct Work-assignment attribution is a world-side fact, separate from any assertion or evidence. A positive check requires all of the following:

1. `W` is one exact dated `U.Work` occurrence already admitted under A.15.1 from its independently grounded candidate-action history, A.13-qualified actual performer basis, Method actually followed, temporal extent, and containing-System relation; that admission neither assumes nor depends on this F.6 relation;
2. the actual performer `S` has the A.13 core for this action and any scope, working situation and window needed by the attribution use: `S` is an admitted System, satisfies and is classified under one exact local agential system-role kind, and holds the same obtaining assignment `RA`; evidence supports those core facts, while a characteristic profile is required only for a consumed Grade, autonomy or profile result, criterion-dependent characteristic, or assurance use;
3. `RA` is one named assignment occurrence of a declared `U.SystemRoleAssignment` species, with all identity-bearing participants and its rule recovered;
4. the case establishes that `W` was performed under `RA`, rather than deriving that link from a label, common holder, assignment existence, or temporal overlap;
5. `RA.HolderSystemSlot = S`, the admitted System that actually performed `W`; and
6. RA's species predicate obtains throughout the attributed temporal extent of `W`.

Conditions 1–3, 5, and 6 are five constraints on a valid attribution but do not establish it. F.6 reuses the obtaining A.13 assignment; it does not create the A.13 classification, assignment, evidence, optional profile, or Work. Where the independent A.13/A.15.1 admission grounds still hold, missing or failed attribution leaves `W : U.Work` intact and leaves only this exact assignment-bound attribution unasserted. If the same finding invalidates a premise used in that admission, recheck the premise and its dependent conclusions under A.15.1.

Preserve independently grounded history and relations; absence of attribution alone is not evidence of no performance.

Two overlapping assignments held by the same System may satisfy all five constraints while the Work was performed under only one. To recover the link, start from the contribution required by each assignment and follow the actual action's initiation and execution, including the return of a result when it matters to that contribution. A request or commission can identify which contribution was undertaken; execution facts and any result-return facts can show whether this Work carried it out. Use the identity-bearing participants and rule of the actual assignment species to distinguish competing occurrences.

These facts may be recoverable from an existing execution trace, correspondence, direct observation or another adequate source; no particular record format is required.

Reuse an already established pairing. When it is not established, inspect the point at which the histories would differ: for example, which commission's question the performer undertook and to which commission the resulting review answered. Shared task wording, holder and time alone do not decide that question. If the available facts still cannot distinguish the assignments, leave the attribution unresolved rather than asserting both.

Select the Work occurrence from the contribution the recipient wants attributed. If it is one constituent of a larger job, identify that constituent under A.15.1 and check its assignment. An adequate commission and execution record can link the whole job directly to its assignment. Where the answer depends on contributions to that job, establish which performances composed it and how they supplied its result (B.1.5.EW). A confirmed assignment for a constituent can answer a question about that constituent. Its bearing on the whole depends on that Work-part relation and the contribution the assignment covered.

When a receiver needs an explicit attribution occurrence:

```text
PerformedUnderAssignmentOccurrenceKey =
  <WorkOccurrenceSlot, SystemRoleAssignmentSlot>
```

This key identifies an already obtaining relation; it does not make one obtain. The attribution extent follows `W`. Extending an open Work interval or later recording its end does not create another attribution occurrence while both participants and the direct relation remain the same. Another Work occurrence, separately identified Work part, or assignment episode yields another possible pair whose relation must be checked independently.

An assertion can state the exact pair, and evidence can support reliance on that assertion. Neither the assertion nor its evidence constitutes the world-side relation. If a record is missing, ask whether the work under this assignment would necessarily have left an entry still visible here (A.10 §4.6b). If not, the absence alone cannot rule out this link. Where the facts leave the link open, withhold attribution and state the limit on reliance. If another performer is established, rule this one out only where their contributions are incompatible. Failure of coverage or of the direct link rules the pair out.

#### F.6:4.3 - Preserve the Exact Assignment Species

Before checking or relying on attribution, recover RA's declared species and occurrence. This distinguishes the assignment even when the final practitioner sentence omits its full declaration. Every species declares:

- a `HolderSystemSlot` whose `ValueKind` is `U.System`;
- a declaration-local `AssignedSystemRoleKindSlot` whose `ValueKind` is the exact local system-role-kind domain admitted for that species;
- every additional participant meaning and its `ValueKind`;
- the rule, applicability, and maximal uninterrupted occurrence identity.

An assignment occurrence supplies one participant value for each slot. In particular, it supplies one local system-role-kind value from the `AssignedSystemRoleKindSlot` domain; the value does not replace or narrow that declared domain.

A simple assignment may have only holder and kind. A project appointment may also have `ReviewCommissionSlot`. F.6 accepts both through the family ValueKind and holder projection while retaining the declared species and all participants that distinguish the assignment occurrence. Those participants and the assignment rule still do not establish that the Work was performed under the assignment; the case must establish that link separately. F.6 never creates a two-participant generic assignment beside the appointment.

Taxonomy, scheme, `KindSignature`, assertion, and `assignmentInterval` can interpret or describe RA without becoming participants by default. Verify temporal coverage from whether the assignment rule actually holds, not merely from a recorded interval.

Do not replace the species with one `Context` value. Recover what the source token denotes and use its direct pattern. It can denote a system or Work locus, claim scope, or selected `BoundedModelUseStructure`; those objects are neither interchangeable nor optional participants of generic assignment or attribution signatures.

#### F.6:4.4 - Attribution Check Sequence

1. Start from the exact `U.Work` occurrence already admitted by A.15.1 without an F.6 premise.
2. Recover the assignment occurrence, including its declared species, identity-bearing participants, rule, applicability, and time span.
3. Recover the link from the assigned contribution and actual initiation, execution or return of result as in section 4.2. Test every proposed pairing on its own grounds. More than one may hold.
4. Confirm the A.13 basis for this performer, contribution, exact agential kind and classification, and this very assignment, including holder equality and the applicable conditions (§4.2).
5. Confirm that the assignment predicate obtains throughout the attributed Work interval.
6. When all five checks pass, state the F.6 relation or say that the holder System performed the Work under that assignment. If the facts show that a required condition fails, rule out this pair. If the facts needed to decide the link or a condition are missing, leave the pair unresolved. Retain Work whose independent admission grounds still hold, and apply section 4.2's premise-recheck rule when the finding also affects those grounds; test any alternative separately.
7. Keep assertions and evidence separate: they can support reliance on the attribution claim but do not make the relation obtain.
8. Send classification, assignment state, capability, Method, evidence, source use, result, acceptance, publication, bridge, responsibility, and authority questions to their subject patterns.

This sequence is application guidance, not a new check record or workflow object. The first useful result is a finding that the Work was or was not performed under this assignment, an unresolved pair with the missing fact named, or a reference to the rule for the neighboring claim.

#### F.6:4.5 - Method and Work Boundary

`performedUnderAssignment` has no Method participant. A separate claim may say that the Work enacts one exact semantic Method. The holder System performs the Work; the Work, not the performer or assignment, enacts the Method.

The assignment, system-role kind, capability, Method, and MethodDescription do not act or perform Work. Citing a description can identify, constrain, or support a receiving use of the Method, but it neither enacts the description nor establishes `D : U.MethodDescription`; use A.3.2 to test that membership separately.

#### F.6:4.6 - Direct Neighboring Relations

| Current question | Direct exit | Why it stays separate |
| --- | --- | --- |
| Does the assignment obtain? | `A.2.1` | The declared species and predicate, the occurrence's participant values, and the occurrence-identity rule precede attribution but do not establish it. |
| Does the holder count under its system-role kind? | `A.2`, C.3.2 | Classification is not supplied by attribution. |
| Does the assignment satisfy a state predicate? | `A.2.5` | State has its own predicate, relation, window, assertion, and evidence. |
| Can the holder perform the Work? | `A.2.2` capability and fit | Ability is not actual performance. |
| Which Systems actually performed the Work as a whole or one of its constituent Work occurrences? | Use `A.13` for the Systems whose contributions the question asks you to identify, at the scale of the claimed Work. Use `A.15.1` for the actual occurrence and F.6 for each precise attribution to a performer's obtaining assignment. | A commission can ask about the team's Work as a whole or about each member's part. A lead's signature alone cannot establish which members supplied the findings. For each child Work recover its own A.13 performer basis including a covering assignment, its A.15.1 admission and its Work-part relation. Apply F.6 if the question also asks under which assignment that part was performed. Missing or failed attribution alone leaves independently admitted child Work intact; a finding that invalidates a consumed admission premise requires the separate recheck in section 4.2. |
| Did a passive test article participate in Work? | the domain rule that defines passive participation; if no such rule is current, `A.6.RCD` returns `missing-governor` | Holding a test-subject assignment does not make the article a performer or establish passive participation. |
| Which Method did the Work enact? | `A.15.1`, `A.3.1`, and A.3.2 only for a separate description-membership question | Method, description, and assignment do not become performers. |
| What supports the attribution assertion? | `A.10` or the direct evidence relation | Support concerns knowledge or use, not relation obtaining. |
| Which encountered material is relied upon? | `A.15.4` | Reliance on a visible item is not attribution. |
| What changed, first existed, was measured, evaluated, delivered, or accepted? | `A.6.1` only when the claim consumes one exact operation application or returned-value binding; `A.15.PROD` plus the subject's identity rule for a produced entity or its inception; `C.2.1` for a result episteme; otherwise the exact change, measurement, evaluation, delivery, or acceptance pattern | Each claim follows its own pattern, and none supplies a performer-attribution participant. An operation binding alone establishes neither production nor a result episteme. |
| Does another context have a corresponding kind or assignment? | `C.3.3`, `F.9`, `A.6.9` | A Bridge merges neither kind nor assignment and does not retarget Work. |
| Does a selected model-use structure change this attribution interpretation? | `A.1.1` plus the receiving assertion or use | Generic assignment and attribution gain no optional structure participant. |

#### F.6:4.7 - Source Shorthand and `RoleEnactment`

`Holder#Role:Context@Window` is readable source notation only. Identify the system denoted by the shorthand, the local system-role kind, the assignment species and occurrence, and the object denoted by `Context`. The source spelling is not a signature.

When a source uses `RoleEnactment` or `RoleEnactmentFact`, recover what it claims. Its meaning in that source can answer a terminology question. For a claim that dated Work was performed under an assignment, identify the Work and test `performedUnderAssignment`. This direct relation suffices without a second enactment kind.

#### F.6:4.8 - Lightweight Use

After the Work–assignment link and its necessary constraints are established, ordinary use can stop at:

```text
InspectionWork-17 was performed by Robot-7 under InspectionAssignment-17.
```

Expose declarations and occurrence keys only when a dependent use must distinguish occurrences, cite one as a participant, compare assertions, or preserve provenance. If the assignment cannot be recovered for this attribution, retain the independently grounded Work and actual performer, leave the attribution unresolved, and apply section 4.2 to any affected admission premise. State any source-reliance or evidence limit under its direct predicate.

Another pattern may require a **complete A.13/A.15.1/F.6 basis** when its receiving use needs both admitted Work and precise assignment-bound performer attribution, and may point here instead of repeating this declaration and check sequence.

For a combined claim, first establish under A.13 the actual System to which each relevant contribution is attributed at the scale claimed. Identify its agential kind and criterion, classification, obtaining assignment, applicable scope, situation, window and core evidence. A.15.1 independently admits the dated Work from its performance history, at least one obtaining `enactsMethod` relation, its extent and at least one obtaining locally declared Work-to-System containment relation. F.6 then tests each required Work–assignment pair against the obtaining assignment of the performer whose contribution is at issue. An established team performance can answer for the team while authorship of an individual finding remains open.

The combined basis is not an A.15.1 membership test. If the evidence leaves the link open, withhold attribution. If it rules out the link, reject that pairing. In either case retain independently admitted `W : U.Work` while its grounds hold (§4.2). A characteristic profile remains conditional, and another enactment or containing-system relation is named only when the receiving use relies on it.

### F.6:5 - Invariants

1. Every positive performed-Work attribution links one dated `U.Work` occurrence to one assignment occurrence of a declared `U.SystemRoleAssignment` species.
2. `SystemRoleAssignmentSlot` accepts the family and preserves the assignment's declared species, all participants, rule, applicability, and occurrence identity.
3. The actual performer is the admitted System in `RA.HolderSystemSlot`; the assignment and kind do not act.
4. RA's predicate obtains throughout the attributed Work interval; a declared window alone does not establish coverage.
5. The species declaration, occurrence participant identity, holder match, and time coverage constrain but do not establish the Work–assignment link.
6. Overlapping assignments are checked pair by pair; an unresolved basis never licenses attribution to every covering assignment.
7. Every positive precise assignment-bound performer attribution starts from an already admitted Work whose actual performer has the A.13 core for the exact action and any scope, working situation and window needed by the attribution use, then adds its own F.6 link through the same covering assignment occurrence. A characteristic profile remains conditional on its receiving use. A lead, team, member, coordination, allocation, or responsibility claim substitutes for none of these.
8. A passive assigned System is not thereby a performer. Any claimed passive participation needs a rule that defines it; otherwise A.6.RCD returns `missing-governor`.
9. Assignment does not prove performance. Use independently established A.13 classification in the attribution check. Capability, assignment state, Method validity, result quality, responsibility, authority and acceptance need their own grounds.
10. For `RoleEnactment` recover the action or Work, the performer and any precise assignment attribution actually claimed.
11. Assertions, logs, rosters, evidence, identifiers, and publications can support or designate an attribution but do not constitute it.
12. Assess reliance under A.10 for the use at issue. Withhold positive attribution while a necessary fact remains unestablished.
13. An episteme does not fill `HolderSystemSlot` because it describes or supports Work.
14. Cross-context correspondence changes neither assignment identity nor Work attribution.
15. Reduced prose may omit only an assignment identifier unused by the receiving claim, and only after the complete Work–assignment basis remains recoverable.
16. For each obtaining Work–assignment pair, the holder System is the performer identified by that attribution. Which Method the Work enacts is a separate fact.

### F.6:6 - Reasoning Rules

- Accept the attribution only when the case establishes that `W` was performed under `RA`, `W` is a dated Work occurrence, `RA` is a named assignment occurrence with its participants and rule recovered, the holder has the A.13 basis for this action through this very assignment, and the assignment rule covers the Work interval. A short account may then say that the holder System performed `W` under `RA`.
- If `W` and `RA` exist, the holder performed the Work, and the assignment covers the interval, do not infer the Work–assignment link. Check whether the facts establish the link, rule it out or leave it open.
- If the available evidence cannot support the requested attribution, state what it does support (A.10). Distinguish evidence against the link from a lack of evidence for it (§4.2).
- If a source episteme merely names a performer or *role*, do not claim attribution until the Work and assignment are identified, the case establishes their link, the holder matches the performer, and coverage is checked.

### F.6:7 - Archetypal Grounding

#### F.6:7.1 - Robot Inspection

Use the inspection to distinguish who acted from the assignment under which that particular work was performed. Matching the robot and the shift locates candidate assignments. Suppose the record establishes a particular occurrence of Work under A.15.1, `InspectionWork-17`, performed from 10:00 to 11:00 on 13 July 2026. Suppose Robot-7 qualifies under the plant’s goal-directed inspector role and holds the assignment below throughout the inspection (A.13). The dispatch for that assignment and the actual run history identify this inspection as the work Robot-7 undertook in response. In another case, the work instruction, a record of the inspection or other evidence may establish that connection.

`MaintenanceInspectionAssignment` is a declared species under `U.SystemRoleAssignment`. It declares a `HolderSystemSlot` for a `U.System` and an `AssignedSystemRoleKindSlot` for a kind from the plant’s maintenance system-role kinds. The assignment of Robot-7 below names `InspectorSystemRole`. Its rule applies within the Plant A maintenance scheme and says that the fixed holder is assigned under that kind to supply the inspection contribution; one occurrence is the maximal uninterrupted interval for which that rule stays true for the same participants.

```text
InspectionAssignment-17 : MaintenanceInspectionAssignment
  HolderSystemSlot: Robot-7
  AssignedSystemRoleKindSlot: InspectorSystemRole
  predicateTrueInterval: [2026-07-13T09:00, 2026-07-13T17:00]

InspectionWork-17 was performed under InspectionAssignment-17.
```

The case basis directly links that Work to that assignment; the matching holder and interval only confirm necessary conditions. Robot-7 is the actor.

Separately, the inspection Work enacts `TurbineInspection@Maintenance-2026` as its Method. `InspectorSystemRole`, a sensor capability, algorithm-possession wording, the Method, and `TurbineInspectionProcedure-v3` do not perform the inspection. Use A.3.2 to decide whether that last episteme is a MethodDescription. Calibration state, Method adequacy, report quality, and acceptance remain separate.

#### F.6:7.2 - Two Review Commissions

`ProjectReviewAppointmentAssignment` is a declared species. It declares three participant positions: `HolderSystemSlot`, local assigned kind and `ReviewCommissionSlot`. `ReviewAssignment-A` and `ReviewAssignment-B` have Alice and `ReviewerSystemRole` in common but different commissions, and both cover the same interval.

Commission A’s request asks Alice to compare two pump alternatives; Commission B's request asks her to review a budget. The available correspondence identifies Alice's undertaking of A's request, and the execution and return facts show her comparison of those alternatives answering that same request. Following the required contribution through those facts establishes the link from `ReviewWork-A` to assignment A. The budget review has its own history and pairing; the shared holder and interval establish neither crossed pairing.

If the available facts say only that Alice performed review Work while both appointments covered the interval, the attribution remains unresolved. This also holds when both requests ask the same question and we cannot tell which Alice undertook in this review. Both links can hold if she undertook and performed the review under both appointments. A later decision by B to reuse A’s result can satisfy B’s request without establishing the second link. The readable projection “Alice is reviewer” selects neither assignment.

#### F.6:7.3 - Reviewer and Review Report

`CommissionReviewAssignment` is a declared species. It declares three participant positions: holder, local reviewer kind, and commission. Its rule applies to admitted review commissions and says that the fixed holder is appointed under the identified commission to supply the review contribution; one occurrence is the maximal uninterrupted interval for which that rule stays true. `ReviewAssignment-82` is its occurrence for Alice and `Commission-82`, and it covers `ReviewWork-82`. The case identifies this as the assignment under which Alice performed that Work.

`ReviewReport-82` is a separate `U.Episteme`; it may state the attribution, and evidence may support reliance on that statement, but neither creates the Work–assignment fact. Use A.15.PROD only for a current report-inception claim. The report is neither the performer nor the attribution.

#### F.6:7.4 - Standard Used during Safety Work

A safety MethodDescription cites a standard, and source prose says that the standard has a “normative role”. Do not create an assignment for the standard. The standard remains an episteme in the external-rule, source-use, specification-use, or evidence relation selected by the claim.

A safety engineer or tool System can separately hold a covering safety-analysis assignment and perform dated safety Work. Attribution names the assignment occurrence and the case fact linking it to the Work; it does not use the standard as performer.

#### F.6:7.5 - Access Label and Approval Work

An access directory says Alice has `DB-Admin`. That entry describes an access or policy relation under its own scheme; the entry alone does not establish an `ApproverSystemRole` assignment.

`ApprovalCommissionAssignment` is a declared species. It declares three participant positions: holder, local approver kind, and `ApprovalScopeSlot`. Its rule applies to admitted release scopes and says that the fixed holder is commissioned to supply approval within the identified scope; one occurrence is the maximal uninterrupted interval for which that rule stays true. `ApprovalAssignment-481` is its occurrence for Alice and the current release scope. If A.15.1 admits `ApprovalWork-481`, Alice meets the A.13 conditions for this action through `ApprovalAssignment-481`, the assignment covers the Work and the case identifies it as the assignment under which Alice performed that Work, the attribution is grounded. The directory entry may support a separate authorization claim but cannot substitute for the assignment or its link to the Work.

#### F.6:7.6 - Distributed Performers and Child Work

For `JointReviewWork-9`, A.13 establishes the actual contributions of `ReviewTeam-9` and `Alice` through `TeamReviewAssignment-9` and `MemberReviewAssignment-A9` respectively. A.15.1 independently admits the joint Work. Both assignments here cover the entire joint review. The team undertook to form the joint judgement. Alice undertook to check findings in that review. The team's comparison uses her submitted check to reach its judgement. These facts link both contributions to the joint Work under their respective assignments. If her assignment covers only her check, test that child attribution separately. The team’s use of her result does not extend her appointment.

If `AliceFindingCheckWork-9` is separately admitted as child Work after its own A.13/A.15.1 basis passes, the child attribution uses its own covering assignment and F.6 link. To explain how the joint review reached its judgement, follow the finding into the team’s comparison and decision. If Alice instead sent the same finding to a different commission, the attribution to her assignment could still be sound. Evidence of what the team used distinguishes those histories. A request only for the name of the reviewer on the finding can finish with Alice.

#### F.6:7.7 - Passive Test Article

`TestArticle-7`, admitted as a `U.System`, holds `TestSubjectAssignment-7` throughout `ValidationWork-7`. `ValidationRig-2`, also admitted as a `U.System`, actually performs the Work under its own `ValidationPerformerAssignment-7`; only that Work-attribution link is established. The test article's assignment and presence during the interval do not make it a performer. If the project needs to say that the article participated passively in the validation, use the domain rule that defines that participation; while no such rule is current, return the A.6.RCD `missing-governor` result rather than treating the assignment as participation.

### F.6:8 - Bias Annotation

| Bias risk | Failure | Repair |
| --- | --- | --- |
| Record-first bias | A log or roster identifier is treated as a world-side relation. | Recover Work and assignment occurrences; keep the record as assertion or publication. |
| Generic-duplicate bias | F.6 demands a weaker assignment beside a stronger appointment. | Accept the family ValueKind and project the holder from the assignment occurrence through its declared species. |
| Universal-context bias | One context field replaces kind, species, extent, scope, locus, and model-use selection. | Recover each object and direct relation; add no optional generic participant. |
| Enactment reification | `RoleEnactmentFact` duplicates Work and attribution. | Recover the Work. Use `performedUnderAssignment` for a precise assignment claim. |
| Support-as-constitution | Evidence becomes an attribution participant. | Keep it in the relation supporting the assertion. |
| Assignment-as-performance | Staffing is treated as completed Work. | Name dated `U.Work` before attribution. |
| Bridge overreach | A corresponding kind or assignment licenses local attribution. | Recover the local assignment and preserve Work's exact attribution. |

### F.6:9 - Conformance Checklist

1. `WorkOccurrenceSlot` names one dated `U.Work` independently admitted under A.15.1. The System whose contribution is attributed has the A.13 core for that action at its stated scale, within the scope, situation and window needed for the claim. A characteristic profile is required only by its own Grade, autonomy, criterion-dependent, profile or assurance use.
2. `SystemRoleAssignmentSlot` names one assignment occurrence of a declared species under `U.SystemRoleAssignment` through `U.RelationRef`.
3. The assignment's declared species, all identity-bearing participants, rule, applicability, and uninterrupted occurrence identity remain recoverable. Each species keeps its SlotSpec `ValueKind` domains distinct from the participant values supplied by the occurrence; `AssignedSystemRoleKindSlot` takes one kind value from its declared local system-role-kind domain.
4. The case establishes that W was performed under RA; the assignment's existence, matching holder, and temporal overlap do not establish that link.
5. The assignment holder is the System that actually performed W.
6. The assignment predicate covers the selected Work interval; attribution to a Work part first identifies that part as `U.Work`.
7. Checks 2, 3, 5, and 6 constrain a valid attribution but do not by themselves establish it.
8. Overlapping assignments are distinguished by all their participants and by checking each Work–assignment link from the case; an unresolved case yields no blanket attribution.
9. Every positive precise attribution for a Work occurrence, whether considered as a whole or as part of another, has its own covering assignment and F.6 link to that already admitted Work; lead, team, member, allocation, coordination, and responsibility claims do not substitute.
10. A passive assigned System receives no performer attribution from assignment or overlap; any claimed passive participation uses the rule that defines it or returns the A.6.RCD `missing-governor` result.
11. F.6 uses `performedUnderAssignment` and introduces no `RoleEnactmentFact` or generic assignment duplicate.
12. Assertions and evidence may support reliance on the attribution claim but do not make it true.
13. Classification, assignment state, capability, Method, result, evidence, source reliance, publication, responsibility, authority, gate, and decision claims use direct patterns.
14. Any selected model-use structure is designated by the receiving assertion or use, not by an optional generic slot.
15. Where a record is missing, the grounds for any inference from its absence are explicit. State the support available for the intended use and withhold any ungrounded attribution.
16. Source shorthand is unfolded before a receiver depends on hidden values.
17. The Method enacted by W remains a separate fact, and no kind, assignment, capability, Method, or description is made the actor.
18. A short practitioner sentence may omit declaration and occurrence detail only after the Work–assignment link and its constraints are established.

### F.6:10 - Common Anti-Patterns and Repairs

| Anti-pattern | Failure | Repair |
| --- | --- | --- |
| Assignment proves Work | Holding is confused with dated performance. | Name the Work and assignment, then establish from the case that the Work was performed under that assignment. |
| Holder plus interval constructs attribution | Any covering assignment held by the performer is treated as the assignment under which W occurred. | Treat the matching holder and interval coverage as necessary checks; establish from the case which assignment the Work was performed under. |
| Overlap attributes to every commission | Attribute the Work to both assignments solely because their holder and interval coincide. | Recover all participants; test each link against the work undertaken and performed. |
| Lead or team assignment covers everyone | A single assignment is treated as evidence about every contributor. | If the commission asks who carried out the review as a whole, establish the reviewing System under A.13 at that scale and the actual review under A.15.1. To credit a member, identify that member's own contribution. For each contribution the receiving question attributes to a particular assignment, test the F.6 link from the admitted Work to that performer’s covering A.13 assignment. Missing assignment-bound attribution leaves independently admitted Work intact unless it also invalidates an admission premise under section 4.2. |
| Passive article becomes performer | A test-subject assignment and overlap are read as Work attribution or passive participation. | Attribute Work only to actual performers; use the rule that defines passive participation or return the A.6.RCD `missing-governor` result. |
| Work attributed by a system-role label | The holder and assignment occurrence are unavailable. | Recover the assignment and its participants. Test its link to the admitted Work (§4.2). |
| F.6 creates a generic assignment | A stronger appointment is flattened or duplicated. | Keep RA's declared species and let `SystemRoleAssignmentSlot` consume the family. |
| Non-covering assignment | Work lies outside RA’s predicate-true episode. | Rule out this pairing. Attribute the Work to another assignment only if the case establishes coverage, a direct link to that assignment and the other required conditions. |
| `RoleEnactmentFact` retained | A duplicate object competes with Work and attribution. | Use F.6 where exact assignment attribution is claimed. |
| Assertion or evidence creates the pair | A report or support path is treated as what makes the Work–assignment fact true. | Keep the assertion and evidence in their own relations; use them only to support reliance on the attribution claim. |
| Report as performer | A result or evidence episteme fills holder position. | Keep the report in its result, evidence, source, or publication relation. |
| Context shorthand becomes ontology | `Context` is inserted as a universal participant. | Recover the denoted object and the applicable relation. |

### F.6:11 - Consequences

**Benefits.** Assignment and Work remain independently identifiable, while attribution becomes a direct relation that can be cited, supported, corrected, or left unresolved. The rule applies to every admitted holder System because each assignment occurrence exposes that holder through its species-declared holder slot.

**Costs.** Reliance-bearing use must recover both the assignment occurrence and its declared species rather than stop at a familiar label. A compact sentence can split into assignment assertion, Work occurrence, attribution, Method enactment, change or production claim, result episteme, and evidence relation when the receiving use needs them.

**Limits.** F.6 determines neither classification, capability, readiness, Method validity, Work success, result acceptance, permission, authorization, responsibility, access, nor evidence sufficiency. It governs only attribution of one Work occurrence through one assignment occurrence.

### F.6:12 - Rationale

The direct relation is needed because assignment and Work have different occurrence identities. `performedUnderAssignment` is an additional world-side fact, not a field stored inside either participant. A separate assertion can say that the assignment obtains, the Work occurred, or their attribution relation obtains.

Using the family ValueKind in F.6 does not license a family-wide assignment signature. It lets F.6 project the actual holder from each occurrence through its species-declared holder slot while preserving any commission, position, locus, or other participant of that species. Creating a generic assignment for F.6 would duplicate the episode and weaken attribution identity.

Making a log, status, decision, or evidence item a participant would confuse attribution with knowledge of attribution. Creating `RoleEnactmentFact` would duplicate Work and the same relation. Treating a matching holder and temporal coverage as enough would instead attribute one Work to every overlapping assignment held by its performer. The two-participant relation avoids these errors: the case fact linking Work to assignment is checked separately, while assertions and evidence can change without rewriting the Work, assignment, or their link.

### F.6:13 - SoTA-Echoing and Source Use

**Internal basis.** A.2.1 and A.6.5 supply the declaration-local slot, domain, and participant-value discipline. A.2.5 keeps assignment state distinct from the assignment occurrence. A.6.REL supplies relation obtaining and occurrence identity. A.13 supplies the actual-performer basis; A.15.1 independently admits dated Work using that basis. F.6 uses these as its governing FPF neighbours; they do not replace comparison with external work.

| Source and status | Decision for F.6 | What F.6 uses and does not import | Affected loci and smallest source-driven revisit |
| --- | --- | --- | --- |
| Almeida, Guizzardi, Sales, and Fonseca, [gUFO](https://arxiv.org/abs/2603.20948), 2026 preprint — current ontology comparator for this narrow question | **Adapt.** Use its separation of classification, relational aspects, and relation occurrences to test whether F.6 keeps a system-role kind, an assignment species, an assignment occurrence, and Work–assignment attribution distinct. | Keep the distinctions. Do not import gUFO's category hierarchy, OWL commitments, reified-aspect design, or a direct identity between a gUFO category and an FPF kind. | §§4.1–4.3 and the assignment examples. Revisit them if this source materially changes the distinctions used here or a better direct Work–assignment account preserves more of FPF's identity and use requirements without greater practitioner burden. |
| W3C [PROV-O](https://www.w3.org/TR/prov-o/), 2013 Recommendation — representation lineage | **Adapt as a representation contrast.** Its qualified association keeps activity, agent, role, and plan separately addressable. | Use the separation when checking reports and provenance. Do not treat a PROV association as an FPF assignment occurrence, its role as a system-role kind, its activity as dated Work, or a provenance record as proof that attribution obtains. | §§4.2, 4.5, and §7.3. Revisit only if the qualified-association meaning used in this contrast changes materially. |
| [OCEL 2.0 Specification](https://www.ocel-standard.org/2.0/ocel20_specification.pdf), 2023 — event-log stress test | **Adapt as a logging stress test.** Trace the Work and each assignment through the export, including two commissions with the same holder and time. Check which pairings the reader can recover from the events, objects and qualified relations. Could an export with the same entries arise if a second commission only reused the result? Seek any missing distinction at the source (§7.2). | Use the separation, not the log's identities as the world-side ontology. An event is not thereby FPF Work, a qualifier is not thereby an assignment or system-role kind, and a row does not establish that attribution obtains. | §§4.2, 7.2, and 7.3. Revisit only if the event/object/qualified-relation structure used by this test changes materially. |

gUFO is the current comparator because it directly addresses the classification–relational-aspect–occurrence separation at issue; PROV-O and OCEL answer narrower representation and logging questions and therefore serve as lineage and stress tests. A new edition number, publication status, or harmless wording change does not reopen the comparison. A material change to a distinction used above, or a competitor that offers a better direct Work–assignment attribution solution with at least the same exactness, readability, and use cost, reopens only the affected row and F.6 loci.

**When to revisit the comparison.** If A.2.1 or A.6.5 changes how an assignment species declares slot domains or how an occurrence supplies participant values, revisit §§4.3, 5, 7.1, and 9. If A.6.REL changes relation obtaining or occurrence identity, revisit §§4.1–4.2, 5, 7, and 9. If A.13 changes the actual-performer or obtaining-assignment basis, or A.15.1 changes Work admission, revisit the affected attribution conditions, examples, and checks. If a better direct Work–assignment solution changes the source decision, revisit §13 and only the solution or examples that depend on it. Wording or publication changes that leave these meanings intact require no refresh.

### F.6:14 - Relations

**Builds on:** `A.6.REL` for relation obtaining and occurrence identity; `A.2` for system-role kinds; `A.2.1` for direct assignment species; `A.13` for the actual-performer basis; and `A.15.1` for dated Work.

**Uses when current:** `A.2.5` for assignment state; `A.2.2` for capability; `A.3` and `A.15` for Method and Work alignment; `A.10` for evidence; `A.15.4` for encountered-material reliance; `C.3.3`, `F.9`, and `A.6.9` for cross-context use; and `A.1.1` only when a selected model-use structure changes the receiving interpretation.

**Coordinates with:** `F.4` for system-role-kind descriptions; `F.5` and `F.18` for names; `E.17` for publication; and `E.10.ROLE` for ambiguous source wording.

### F.6:15 - Completion Conditions

F.6 use is complete when the reader has one of these results:

- a grounded finding that the direct `performedUnderAssignment` relation obtains or fails to obtain for the exact Work and assignment occurrences;
- an unresolved attribution assertion naming the missing exact-pair fact, assignment species or participant, coverage, performer, or support claim; or
- a corrected route because the current claim concerns classification, assignment, state, capability, Method, evidence, source reliance, result, publication, permission, authority, responsibility, access, gate, or decision rather than performed-Work attribution.

### F.6:End
