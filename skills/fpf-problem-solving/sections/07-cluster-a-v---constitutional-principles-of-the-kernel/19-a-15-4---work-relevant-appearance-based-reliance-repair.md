## A.15.4 - Work-Relevant Appearance-Based Reliance Repair

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**At a glance.** Use `A.15.4` when a display, copied approval or generated explanation is about to justify work or reliance, but the prerequisite for that use is unclear. Name the action or conclusion you want the display or text to support. For an action, look in the procedure or agreement for what entitles you to act. For a conclusion, identify what must have happened or be true for it to hold. Check what evidence each claim needs. Use §3.5 to locate the check. Trace the display to its source and compare what the source establishes with what you need for this case and time. Keep the appearance at the lightest safe use until that prerequisite can be checked.

**Use this when.** Use this pattern only while appearance hides the direct object and test needed for one attempted use. If the direct question and the pattern that defines or tests it are already known, apply that pattern directly.

**First output.** Start with one ordinary sentence:

> This green tile points to `GateDecision-42`, but its link is stale. Use the tile only to find the current decision; do not deploy `Release-42` until that decision says `pass` for this release, target, scope, and window.

That sentence is a complete first result for this one-prerequisite use: it identifies the attempted use, appearance, missing prerequisite, allowed use now and return condition. If the prerequisite is recovered immediately, omit the note and apply its direct rule.

When a short worksheet is useful, unpack the same result without adding ontology:

```text
Attempted use:
Appearance:
Missing prerequisite:
Safe use now:
Blocked overread:
Return when:
```

Keep each independently required object, its subject pattern and test, required posture or currentness, and dependency on the attempted use separately recoverable. Keep a native reference when its governing rule or the receiving use requires one; an ordinary statement may identify its participants directly. Retain a sufficient existing note or accessible source account. Use `RequiredPositionEntries` when rows help compare or inspect the prerequisites; in that layout, use one row per direct object:

```text
RequiredPositionEntries:
  - SubjectPatternLocator:
    DirectObjectKind:
    ProjectSideObjectRef:
    RequiredPostureOrCurrentness:
    DependencyOnAttemptedUse:
```

These rows represent prerequisites defined by their subject patterns. When the analysis needs a separately referable claim, identify the C.2.1 episteme whose EntityOfConcern and ClaimGraph carry it; use an existing sufficient account when available. Split claims with different entities of concern. For a separated handoff, include the interpretation and source return the recipient would otherwise lose; a link is sufficient when that recipient can access and use it.

**First repair use in practice.** Choose the sufficient supported continuation: orientation or source finding, preservation of an early cue under A.16.1, ordinary planning, a bounded reversible probe, narrowed reliance, or a stop on the unsupported use. Admit WorkPlan content under A.15.2 only when that coordination claim is made.

**What goes wrong if missed.** The appearance is treated as proof of approval, gate passage, evidence, assurance, performed Work, currentness, or release authorization. Work then proceeds or stops while the relation or result that must support the claim is missing, stale, revoked, or contradicted.

**Subject of the repair in plain terms.** The pattern handles one attempted-use question. The appearance, attempted use, direct prerequisites, safe current use, and blocked overread retain the kinds and relations supplied by their own patterns.

**First repair checks.**
1. Name the appearance by its kind without treating it as the required relation or result.
2. Name the attempted use and the subject that use concerns.
3. What would suffice under the governing rule? Name a missing prerequisite and its test. It can stop a proposed route. If the rule offers alternatives, check them before concluding that none permits the use.
4. Keep each independently required claim, instituted effect, relation occurrence, result, decision, assignment, evidence relation, currentness relation, or plan separately recoverable. Choose typed rows when their arrangement helps comparison or inspection.
5. Establish one sufficient combination for the same action, participants, scope and time. Test its prerequisites together, each with its own reliance basis. Reuse applicable results and recheck changed, missing or expired premises.
6. A relevant permission or norm conflict, gate decision, or work-entry-readiness result remains a separate prerequisite. An unresolved conflict blocks only the affected use and does not make an independently obtaining grant cease.

**Not this pattern when.** Stay in A.15 when the question is only separation among the acting System, local system-role kind, classification judgment, direct `U.SystemRoleAssignment` species, `U.Method`, `U.MethodDescription`, `U.WorkPlan`, and `U.Work`. Stay in `A.15.2` for WorkPlan construction, `A.15.3` for declaration-local planned-filling content, and `A.15.5` for full-kit condition or work-entry readiness. Stay in `A.16.1` and `C.2.4` for pre-articulation cue preservation, `C.16.Q` for ambiguity about what ‘dynamic quality’ means, `A.6.A` for an action invitation, and E.17 for publication-face exposure. When the direct evidence, gate, constraint, boundary, permission, authority, Work, or other claim is already known, use the pattern and test selected by the §3 lookup instead of A.15.4.

**What this buys.** The practitioner can keep a useful source-finding or limited-use continuation while withholding an unsupported stronger conclusion. Repeated ambiguity can then be repaired in the source or presentation that causes it.

### A.15.4:1 - Problem Frame

A display or copied claim can look sufficient for a decision while the required fact, relation or result remains hidden. The practitioner must recover the prerequisite for that particular use and decide which continuation its grounds support.

**Plain recognition line.** Follow the displayed claim or pointer to the required relation or result and its test. A recoverable native reference can serve that purpose; appearance alone establishes no authorization or other relied-on fact.

**Reliance-appearance and claim/effect-position discipline.** Recover the value required for the attempted use: an actual relation occurrence, decision/finding/status result, plan, Work occurrence, or claim about that object. Apply the criterion defined for that value. A project record may be a `U.Episteme` that names it, and a publication relation may expose that record; inspect its content under the governing predicate. Use a typed reference when the governing rule or receiving use needs that identity. If the prerequisite or its applicable test cannot be recovered, keep the appearance at orientation, source-finding, cue-pack preservation, repair request, or bounded-probe use.

**How to read the optional note and rows.** The labels below are worksheet prompts for objects and relations defined by their own patterns:
- `RelianceAppearanceRef` names the dashboard tile, credential view, copied wording, generated explanation, publication face, carrier, display, API wording, source-finding pointer, or low-articulation indication whose appearance is tempting the work or reliance use. `RelianceAppearanceKind` states its kind rather than making these items one kind. If the live value is a preserve-worthy early cue, use `PreArticulationCuePack` under `A.16.1`.
- `WorkOrRelianceUseKind` and `WorkOrRelianceUseRef` name the use being justified: intended work, reliance on a claim, reliance on performed work, a work-relevant P2W claim, or a P2W chain position. These fields select the current branch; they do not create a durable kind.
- When the worksheet is selected, `RequiredPositionEntries` carries the prerequisite set for the attempted use, with one row per independently required direct object. Every row states `SubjectPatternLocator`, `DirectObjectKind`, the native `ProjectSideObjectRef` required for that object, `RequiredPostureOrCurrentness`, and `DependencyOnAttemptedUse`. The locator points to the pattern whose content defines, constrains, or tests the direct object; a proxy or navigation pattern is insufficient. One row may point to a required claim, another to an instituting speech act, grant, conflict finding, gate decision, assignment, evidence/currentness relation, plan, or other direct object; the row set creates none of them and never turns a claim into an instituted effect.
- `AllowedUseNow` states what use remains admissible after repair, such as orientation, source-finding, bounded reversible probe, narrowed reliance, or proceed-inside-recovered-relation.
- `AppearanceOverreadBlocked` names the false use that the reliance appearance would create by appearance, for example treating a dashboard color as gate passage or a copied approval as a current speech act.
- `RecoveryOrStopCondition` names the failed prerequisite and what must change. On return, recheck that premise and affected dependents; every prerequisite still needs an applicable result under its own criterion, currentness and reliance conditions. Reuse unchanged applicable results. A relevant `PermissionNormConflictFinding@Context` retains its separately recoverable A.2.8.PER disposition; an unresolved or norm-selecting result blocks the affected use without changing grant currentness.

Here evidence, attestation, provenance, and currentness relations retain their direct predicates and identity rules. A.10 makes the independently established relations, their sources, and the bounded reliance on them recoverable in a descriptive account; it defines no universal evidence-provenance relation. That account supplies no authorization by itself.

### A.15.4:2 - Problem - Cluster Boundary

A.15 remains the kernel for separating an acting System, local system-role kind, classification judgment, direct `U.SystemRoleAssignment` species, `U.Method`, `U.MethodDescription`, `U.WorkPlan`, and dated `U.Work`. A.15.4 starts only when a reliance appearance begins to justify a work or reliance claim and the team still needs to recover the required relation or result and the rule or test that applies. Recover a project-side reference when that rule or use needs one. If the question and its rule are already known, use them directly.

### A.15.4:2.1 - Forces

| Force | Tension |
| --- | --- |
| Work momentum vs. prerequisite recoverability | Teams need to keep work moving, but a reliance appearance can make the wrong claim look like work authorization while a required relation or result is still unnamed. |
| Cheap first note vs. high-impact reliance | Routine source-finding should stay light, while release, safety, compliance, system-role-assignment, credential-status, assignment-state, and gate cases need the distinctions and evidence required by their direct rules. |
| Publication face vs. required value | The visible carrier may be useful for orientation, but the work or reliance claim belongs to the project-side FPF kind, relation or result, and reference named by value. |
| Neighboring claims vs. local repair | A.15.4 can recover a missing prerequisite for the attempted work or reliance use, but evidence, gate, assurance, boundary, work-occurrence, and the permission/authority object selected by the §3 branch use the patterns and tests that define them. |
| Repeated ambiguity vs. individual burden | Repeated ambiguity about a required claim, instituted effect, relation, result, or reference should become prerequisite-lookup or source-relation repair work, not repeated manual reconstruction by every acting practitioner. |

### A.15.4:3 - Solution - Work-Relevant Appearance-Based Reliance Repair



#### A.15.4:3.3 - Core stress-case rule


**Ordinary local note.** The opening sentence or six-line note can stop at the first missing prerequisite for source finding or to withhold reliance on that route. Another sufficient basis can still warrant the action.

Treat an irreversible use or one with external impact as high-impact. For several prerequisites, a high-impact use, audit, handoff, or later reliance, keep each prerequisite separately recoverable together with the allowed use, blocked overread, and recovery or stop condition. Use a sufficient note, accessible source account, or worksheet selected for comparison or inspection.

The reliance appearance may be a tile, credential view, approval-looking memo, generated explanation, copied review, provenance mark, API wording, functional-description publication, or composed source-relation chain. The A.15.4 check asks whether every direct object required by the attempted use resolves and meets the posture and currentness predicates defined for that object, not merely whether a project-side reference is named or the reliance appearance is impressive, fluent, easy to inspect, or visually salient.

**Choose the worksheet detail by use.** The questions below help recover the distinctions required by the attempted use and each prerequisite's own rule. Such a rule may require assignment identity, assignment state, credential status, assurance, currentness, revocation, or cross-context detail. Keep that detail available in whichever expression serves the use. Read the rows you need from both ends. For a status dispute, find which entry the display actually reads. Use the rule for the proposed action to locate the entry that governs it. A check for revocation can leave suspension open (§3.1). The fields can help an ordinary note or a separately identified C.2.1 account.

| Field | Working question |
| --- | --- |
| acting or affected system | Who would act, rely on the appearance or be affected? Use ordinary practitioner wording unless a precise System, Agent or dated Work claim is needed; then recover the applicable A.1, A.13 and A.15.1 basis. |
| system-role-assignment claim | Which assignment occurrence is being claimed, and which `U.SystemRoleAssignment` species declares it? A context field ending in `...SystemRoleAssignmentRef` is typed by `U.RelationRef constrained to U.SystemRoleAssignment` and resolves the occurrence. Keep capability, authority, responsibility, and Work attribution separately recoverable. |
| intended work or work target | Is the user planning intended work, relying on a dated `U.Work` occurrence or result, or making another reliance claim? Name that branch and its required relation or result before the reliance appearance guides it. |
| affected resource or claim | Which resource, claim, gate, credential, credential-status, system-role-assignment-state relation or assertion, evidence, approval, or source-finding pointer with an authority relation is supposedly affected? |
| context | Which bounded context, environment, project slice, API setting, connector setting, protocol setting, or relying situation makes the claim applicable? |
| policy or gate version | Which policy, gate profile, constraint version, method version, or register edition applies to the claim? |
| time window | During which window is the claim, effect, source relation, or recovered-use boundary claimed to hold? |
| currentness or revocation field | Is the source relation current, stale, revoked, superseded, expired, contradicted, or unknown? |
| issuer or required reference | Which issuer, project reference, register entry, source-currentness or credential-status record, speech act, gate decision, evidence relation, or work-occurrence record is required for the current use, and where is its criterion defined? |
| verifier or relying context | Who is checking or relying on the claim, and in which context? |
| evidence or attestation relation | Which independently established evidence, provenance, or attestation relation does the A.10 account cite for this claim and bounded use? |
| sourceRelationClass | Which `E.17:5.1b` source-relation class or claim-use class applies to the reliance appearance and required claim or use? |
| unsupported effect | Which requested work claim, reliance claim, required value, or downstream effect remains unsupported and needs narrowing, repair, reopening, probing, or blocking? |

Start with the A.15.4 first repair checks above when the reliance appearance is being used as a reason for intended work, reliance, or a work-relevant claim. If the direct question is already known, use the §3 lookup and apply its predicate; permission or authority uses the single branch there. Use A.15.4 while the required object, applicable test or basis for the attempted use still needs recovery.

**When a reliance appearance seems to authorize work or reliance.** Use A.15.4 when a publication, display, credential view, wording, or explanation looks like permission, prohibition, readiness, or evidence for intended work or reliance. Ask what the user intends to do next, what relation or result would make that use admissible, and which test and supporting facts that claim requires.

Name the record or relation that authorizes, forbids, records, or supports the required claim under its subject pattern. Use `E.17:5.1c` for the shared meanings of `orientation use`, `reliance use`, operative claim, unsupported downstream use, and `reopen trigger`; use `E.17:5.1d` when the primary question under repair belongs to another FPF rule or result.

Name the attempted use, recover each required object and apply its governing predicate. Keep episteme, publication and display distinct when those differences affect access or reliance. Follow a record's reference and inspect the content needed for obtaining, applicability, currentness and evidence. Cite the defining ClaimGraph when its identity changes the use; an ordinary pattern citation is otherwise sufficient.

**Positive repaired disposition.** Recover one complete basis the rule allows for this use. Confirm that its prerequisites hold together and each satisfies its own criterion, applicability, currentness and required evidence or source relation. Reuse unchanged applicable results. A permission/norm conflict retains its separate A.2.8.PER disposition: an unresolved or norm-selecting result blocks the affected use without cancelling an independently obtaining grant. State the next supported action; a failed prerequisite blocks only the use depending on it.

Reliance dispositions after prerequisite recovery:

| Work or reliance disposition | Use when | Minimum useful result |
| --- | --- | --- |
| Orientation or source-finding note | The reliance appearance is only a publication face, publication carrier, rendering, cue, retrieval cue, learning aid, or reversible local probe trigger. | Use a sufficient ordinary sentence or note. Name the first missing direct object in plain language; choose `RequiredPositionEntries` only when rows help the current comparison or inspection. |
| Supported bounded reliance | Each prerequisite for the attempted use meets its own criterion, case facts and applicable conditions. | Keep each independently required object recoverable in a sufficient note, accessible source account or selected rows. Include participants, scope, window, assignment, capability, authority and responsibility only when the use consumes them. Retain any additional conditions required for high-impact use under its applicable rule. For each required permission or authority claim, apply the matching row in the branch below or its direct governing rule. |

If the worksheet helps, use only the rows and fields that the attempted use needs:

| Field | Value |
| --- | --- |
| `RelianceAppearanceRef` | Name the appearance being relied on by value, such as the dashboard tile, credential view, copied text, generated explanation, publication face, publication carrier, rendering, or source-finding cue. |
| `RelianceAppearanceKind` | Name the encountered object or relation kind without granting authority by appearance: selected `U.Episteme`, `EpistemePublicationRelation` occurrence or reference, publication form, MVPK face, publication carrier, rendering, `PublicationUnit`, dashboard tile, credential view, generated wording, copied wording, or source-finding cue. |
| `WorkOrRelianceUseKind` and `WorkOrRelianceUseRef` | Name the use being justified by value: intended work, reliance on a claim, reliance on a dated `U.Work` occurrence, method-family selection, selected method, method of work, work plan, planned work, work result, result measurement, release reliance decision, non-work reliance claim, work-relevant P2W claim, or P2W chain position. A planned baseline remains claim content in one `U.WorkPlan`; performed work becomes `U.Work` only after its actual performer is identified and that performer's A.13 core basis is independently recovered and the dated occurrence is independently admitted through `A.15.1`; for a work-result measurement, use C.16 to distinguish the measurement, its result and the episteme stating that result; use A.10 when a separate reliance account is needed. |
| `RequiredPositionEntries` | In this worksheet, use one row per independent direct object, whether it is a claim, instituted effect, relation occurrence, result with a pattern-defined criterion, gate decision, assignment, evidence/currentness relation, plan, or other prerequisite. Each row names its `SubjectPatternLocator`, exact `DirectObjectKind`, native typed `ProjectSideObjectRef`, `RequiredPostureOrCurrentness`, and `DependencyOnAttemptedUse`. The locator must identify the pattern whose content defines, constrains, or tests that direct object. Do not pack several independent prerequisites into one row or coerce their native refs into one generic `U.EntityRef` list. |
| `AllowedUseNow` | State the safe current use. `proceed-inside-recovered-relation` is allowed only after every required entry passes its `RequiredPostureOrCurrentness` and exact-use match; otherwise retain orientation, source-finding, bounded probe, repair request, narrowed reliance, or blocked unsupported use. |
| `AppearanceOverreadBlocked` | State the overread being blocked, such as treating display color as gate passage, copied approval as a current speech act, a credential screenshot as permission, or a generated explanation as evidence. |
| `RecoveryOrStopCondition` | Name the failed prerequisite and what would restore the required basis. Before proceeding, revisit that result and any dependencies affected by the change; reuse unchanged applicable grounds. Apply each direct object's criterion and keep separately required conflict, gate and readiness results recoverable. |

**Borrowed episteme and publication discipline.** A.15.4 borrows the `C.2.1`, `E.17`, and `E.24.PUB` distinctions. The claim-bearing FPF kind here is `U.Episteme`. When availability of its selected edition matters, name the `EpistemePublicationRelation` occurrence or reference. Publication forms, MVPK faces, publication carriers, renderings, `PublicationUnit` instances, and source-finding cues are separate kinds or relation positions in the case; no publication-kind shortcut replaces them. A planned baseline remains one `U.WorkPlan` episteme; any A.15.3 planned-filling rows remain declaration-local ClaimGraph content inside it. Keep launch and finalization values distinct from the project records stating them; decision logs remain gate or decision records, performed-work evidence remains evidence, and dated Work occurrences remain `A.15.1` matters.

When a prerequisite or its applicable test is incomplete, name the attempted work or reliance use and choose the lightest sufficient continuation. Combine the actions below as needed, adding project-side reference detail when the governing rule or receiving use requires it:

1. Use the reliance appearance only for orientation or source-finding.
2. Reopen the selected source `U.Episteme` for the current claim, the `EpistemePublicationRelation` occurrence when availability is the issue, the source-bearing relation, register entry, direct record, or direct relation; or refresh source-currentness, credential-status, system-role-assignment-state, context-state, or another currentness relation.
3. Narrow the proposed use to the participants, action, target, context and window covered by the recovered rule or result. Recover capability through A.2.2, precise assignment-bound Work attribution through F.6, and authority or responsibility through its direct predicate only when the use requires that claim; keep a missing governing rule explicit.
4. Use a bounded reversible probe when its own conditions permit it. Add a WorkPlan only when coordination of that probe needs one; reversibility supplies no missing permission or safety condition.
5. Separate finding or exposing the missing source from assigning its repair. For source finding, ask an identified issuer, maintainer, verifier, holder, publisher, source contact, or acting user to expose the source or record using the direct source, publication, register, communication, access, or contact fact already available. For an allocation or duty to repair, apply §3.4 to that distinct claim. Keep the supported information request available and every additional missing gate, evidence, assignment, state, currentness, or boundary object separately recoverable.
6. Repair the `U.WorkPlan`, `U.MethodDescription`, dashboard label, source-relation link, or boundary wording that made the overread plausible.
7. Proceed only inside the recovered scope and window.
8. Block only the work claim or reliance claim that lacks the required relation.



#### A.15.4:3.4 - Repair assignment rule


**Missing source exposure versus repair assignment.** If a required source or record is unavailable, ask an identified issuer, maintainer, verifier, holder, publisher, source contact, or acting user to expose or locate it using the available direct source, publication, register, communication, access, or contact fact. Assign repair work through the applicable allocation rule and its case facts. A claim of responsibility, commitment or duty, permission, or authority needs its own predicate, participants and grounds: permission to repair does not by itself allocate the work, and allocation does not by itself institute a duty. Use A.2.8 for an asserted commitment or duty and the §3.5 permission branch when that claim is current. A system-role kind or assignment contributes only the applicability ground consumed by the particular rule.

Keep the reason for an unresolved repair claim precise under A.6.RCD: use `missing-governor` when the needed predicate or governing condition is absent, `missing-information` when a deciding fact is unavailable, and `factually unsupported` when sufficient facts fail the positive test. A failed positive test alone does not establish a negative claim. These limits apply to the affected allocation, duty or other stronger claim; retain a source-finding request or narrowed use whose own conditions are satisfied.

**Where can we prevent the same loss next time?** Follow the decision and its grounds through each selection, copy and presentation to the agent that must act. Try two source states calling for different actions, explanations or remedies. With everything else the recipient can learn in time, where can they first lose the distinction? Restore access there or arrange a timely answer from someone who can still tell. Would a repeat query reach the changed source? Establish separately who may disclose the grounds, correct the source and change the decision.

**Can the affected party obtain a correction in time?** When apparent authority could affect an assignment, status, access, responsibility, release, compliance claim or safety, establish the route for challenging the claim before relying on it. Follow the disputed claim to the action that could cause harm. Use the review procedure to identify who can challenge it and where. Check which reasons for the decision are available. If necessary, ask which facts, interpretation or authority it rested on. Compare the answers you have with the grounds on which the reviewer can change or reopen it. Check whether a challenge can proceed without the missing reasons. Use those grounds to select evidence or an argument the reviewer can consider.

For each consequence still preventable, work back from the last opportunity to prevent it. Allow time for the remedy, notification, reconsideration and submission of evidence. Under the access conditions of each source, who can keep the grounds available until they can be considered? If access ends earlier, arrange an earlier review or secure a permitted account that the reviewer can use. If neither works, identify what will be lost. If timely review is in doubt, who can suspend the disputed step or provide interim relief? Check how the answer will reach the affected party and anyone still relying on the earlier decision [even after access changes](19-a-15-4---work-relevant-appearance-based-reliance-repair.md#a15431---archetypal-grounding---worked-dashboard-and-approval-examples).

To claim a duty of later review or repair, establish its bearer, the predicate and the basis that institutes the duty. Check allocation and permission separately. An unresolved duty limits that assertion, while a challenge can continue under its own established conditions.

**Reliance-appearance kind check.** First name the kind of the reliance appearance: episteme, publication occurrence, publication form, carrier, rendering, dashboard tile, credential view, generated/copied wording, or source-finding cue. If it exposes a typed ref, follow that ref to the required relation or result and apply the criterion defined in its `SubjectPatternLocator`. Resolve a defining or constraining `ClaimGraph` only when the rule identity or edition changes this use. If the required object and its grounds remain unrecoverable, retain only the supported orientation or source-finding use. A record's content may supply those grounds even though its form alone does not.

**Source-relation guard.** A dashboard tile may guide release when its content exposes the applicable `GateDecisionResult`, scope and window, with the evidence and currentness grounds required for this reliance. Release urgency, display color, copied wording or fluency cannot supply a missing prerequisite.



#### A.15.4:3.5 - Prerequisite lookup table


Patterns and checks by required direct-object kind:

- cue-only orientation: use only for attention, learning, source-finding, or a reversible local probe trigger; stay with `A.16`, `A.16.1`, or `A.6.A` when those claims are being made.

**Permission and authority branch — for a live permission or authority claim.** Start with what the reliance decision requires. An affirmative standing rule can directly permit an action. Establish its applicability to the beneficiary and circumstances. For exercise under such a rule, establish the actual eligible action. For incompatible norms, establish which one governs under the applicable priority or resolution rule. Where an instituted grant or decision is claimed, the rows below identify its grounds.

| Plain question | Pattern and required object | What closes or blocks this branch |
| --- | --- | --- |
| Who performed an approval, authorization, delegation, grant or revocation communication? | `A.2.9` for each claimed `U.SpeechAct` occurrence. | Recover the actual communicative Work under A.13 and A.15.1. One representative may act for several parties, several performers may issue a joint declaration, or a rule may require separate approvals. Establish each contribution that the rule uses, its authority and any F.6 assignment attribution on which the claim relies. Keep the act’s scope, time and evidence with the act. Establish its institutional effect under the applicable rule. |
| Does a policy-valid strong grant currently obtain for this beneficiary and action? | `A.2.8.PER`; one `GrantedPermissionRelation@Context` occurrence. | Match beneficiary, action specification, policy/context, scope/window, and the act or combination that instituted the grant under the rule. A joint act has one `SpeechActRef`. Separate required approvals have distinct act references. A valid revocation, supersession, or policy failure may prevent or end the grant. An unresolved same-case conflict can block this attempted use without making the grant cease to obtain; keep those results separate. This is the permission-side instituted effect. |
| Before action, did a current frame complete enough for this use contain no applicable prohibition? | `A.2.8.PER`; one `NonProhibitionFinding@Context`. | Name the frame, use, beneficiary/action, scope/window, and evaluation. A stale or incomplete frame returns `unresolved`, not permission. |
| Did dated Work actually exercise one obtaining grant? | `A.2.8.PER`; one `PermissionExerciseRelation@Context` occurrence. | Identify the performers of the claimed exercise under A.13 and admit the dated Work under A.15.1. Where joint action is required, establish the eligible contributions together. Providing technical support can fall outside the action covered by the grant. Match its action and scope to the grant, which must obtain throughout the exercise interval. An assignment beneficiary requires the named covering assignment with that performer as holder. A kind beneficiary requires a covering assignment with that holder, the named kind in its declared kind slot, and satisfaction of the policy's eligibility rule. For a party beneficiary, the performer must be that party or act under the obtaining on-behalf-of relation licensed by policy. Use F.6 when the receiving claim additionally needs precise assignment-bound attribution. No dated Work means no exercise; non-exercise is not violation. |
| After Work, did a current sufficiently complete frame find no applicable violation? | `A.2.8.PER`; one `NonViolationFinding@Context`. | Independently admit the acted-on Work under A.13/A.15.1. Recover the checked frame, its sufficient completeness and currentness, applicable prohibitions, evaluation and finding. Identify a separate dated evaluation Work only if that occurrence is asserted; then it needs its own admission basis. If the prohibition concerns representation, establish the mandate covering each relevant performer and contribution. Use F.6 for a claimed assignment-bound attribution. Exercise or non-exercise alone settles no violation result; a stale or incomplete frame returns `unresolved`. |
| Do an obtaining grant and a current norm reach incompatible conclusions for the same beneficiary/action and overlapping scope/window? | `A.2.8.PER`; one `PermissionNormConflictFinding@Context`. | For `settledByApplicableRule`, cite the policy rule whose conditions match and which selects the governing claim. For `settledByDecisionResult`, recover the current `PermissionConflictResolutionResult@Context` and its decision basis under A.2.8.PER:4.6. Identify the deciding Work and required authority, including any combination of decisions. Check the direct result, selected grant or norm, effective scope and window and reopening condition. Use F.6 for each required assignment-bound attribution. If neither branch resolves the conflict, keep it `unresolved` and block the affected use. |
| Is an actual system or separately governed party obliged, prohibited, or given a recommendation-as-duty? | `A.2.8`; one `U.Commitment`. | Name the actual duty bearer, direct predicate, modality, exact referents, scope and window, applicable constitutive policy and rule, and actual instituting basis. A system-role kind or assignment may satisfy a rule antecedent but is not the duty bearer or commitment. The utterance, record, and carrier are not the commitment. |

Keep any required gate decision (A.21) or readiness result (A.15.5) separate. Test each permission or authority claim by the applicable row above or its direct rule. Keep its own result. When only a permit, badge, message, record or tile is visible, use it to orient yourself or find the source. Before relying on it, establish each prerequisite for that use.

| What do you need to establish? | What to recover |
| --- | --- |
| A boundary, policy, API, schema or wording such as “allowed”, “authorized”, “approved”, “recommended” or “guaranteed” | Split the statement under A.6 or A.6.B. Identify the claim, quadrant and governing pattern. For permission wording use A.6.B's permission branch. For actual permission apply the rule or row above. A.6.B recommends stable `L-*`, `A-*`, `D-*` and `E-*` IDs. A material dependency needs an ID or canonical location. A one-off sentence needs no separate Claim Register. |
| Assignment or status | Recover the A.2.1 assignment and declared species. For its state use A.2.5. For a credential, who issued it, whose status is asserted and who presents it? Establish the links the use requires to the holder of the assignment or beneficiary of a permission. Check each relevant status and interval under the applicable rule. For a context state recover the direct state pattern and record. Retain any A.21 decision that established the state. |
| Gate decision or passage | Recover the A.21:4.1 `GateDecisionResult` referenced by the local `GateDecisionRef`, including `gateRef`, `profileApplicationRef`, profile and version, complete effective check set, check-application results and mappings, `rationale`, decision and action consequence, scope, window and recheck condition. Use `DecisionLogRef` for access, audit or replay through a log or when policy requires it. Retain required replay or freshness pins. |
| Flow constraint validity | For the A.20 `ConstraintValidityResult` retain evaluation state, outcome if present and `witnessOrReason`, plus `PathId` or `PathSliceId`, window, sentinel and pins as applicable. For gate use recover the `GateCheckRef` to the `GateCheckApplicationResult` citing that result by `sourceResultRef`. |
| Performed Work, such as release, deployment, repair, inspection or rollback | Establish each actual performer and its A.13 basis from performance facts. Admit dated `U.Work` independently under A.15.1. Use F.6 separately if the claim identifies the assignment under which the Work took place. For reliance use A.10 to recover the direct evidence or provenance relation. |
| Evidence, provenance, authenticity or currentness, including credentials, copies and generated material | Establish each direct relation under its own rule. The A.10 account describes those relations and cites their grounds and currentness facts. Keep the `RelianceDisposition` for this claim and use. |
| Assurance | First apply the direct test for safety, compliance, trust, release or the characteristic at issue. If assurance is required, recover the B.3 typed claim, limits and reopening condition or the decision to reject, downgrade or forgo assurance use. |
| A generated explanation | Recover the operative claim and its grounds. Use A.10 for replay of the evidence and provenance account. If the kind of explanation affects review or use, recover the E.17.EFP classification for the source or target episteme, the required relation between them and any publication occurrence affecting availability. |

For consequential reliance keep the participants, conditions and evidence for each required claim recoverable. A supported narrower use can end with orientation, source finding or a permitted reversible probe.

**What will settle the outstanding question?** For a claim passed along a chain, test the authority for each handover and the effect of the whole chain at the time of use. For a register, identify the entry, publication and rule that gives it authority for the claim. Establish the priority of conflicting sources and whether an earlier answer has been superseded. Where the conflict remains, withhold the affected conclusion. A recurring gap is a reason to [repair the connection at its source](19-a-15-4---work-relevant-appearance-based-reliance-repair.md#a15434---repair-assignment-rule). [Try the dispositions in §3.1](19-a-15-4---work-relevant-appearance-based-reliance-repair.md#a15431---archetypal-grounding---worked-dashboard-and-approval-examples).

### A.15.4:3.1 - Archetypal Grounding - Worked Dashboard And Approval Examples

**Where would you look first (§3.5)?**

| Encountered case | First `A.15.4` disposition |
| --- | --- |
| Release dashboard tile | Rely on the tile for gate passage only if it exposes the current A.21 result with `decisionValue=pass`, directly or through the log, for this release or work target, environment, scope, window, profile and version, with current A.10 support. Otherwise use the tile for display or source finding. Open B.3 for a separate assurance claim. |
| Copied review summary or approval | Follow the copy to the current source. Apply the rows above for each claim you need, including any permission, gate decision, performed Work, attribution and evidence. |
| A predecessor marked a trial “checked” | Which version ran, [which inputs did it use](18-a-15-3---slotfillingsplanitem-plan-a-value-for-an-existing-d.md#a15345---compare-later-use-without-changing-the-plan) and under what conditions? Which response did the trial call for then, what did it return and what does this order require now? Does this order accept the earlier result or require a separate performance (A.15.1:12)? A recorded response may still answer a revised question even when the new assignment calls for a fresh run. For a new run check the applicable entry conditions, including any required readiness verdict (A.15.5) and permission for the proposed performer. |
| Delegation chain with forwarded approval | Each link names delegator, delegatee, delegated operation or work class, affected work target, affected resource, affected claim, scope, window, the delegation record or relation permitting delegation, subdelegation allowance if any, revocation relation, currentness relation, and evidence relation. Test authority to delegate at each handover and the chain’s effect now. A forwarded copy alone cannot settle either. |
| System-role-assignment, revocation, assignment-state, or credential-status display | Resolve an assignment claim to both its occurrence and declared `U.SystemRoleAssignment` species. Resolve the other claims to the assignment-state relation, state-changing speech act, context-state record, credential proof or credential-status result, or gate decision with freshness field, revocation relation, or revocation record; visual display cannot defeat a higher-priority revocation or supersession relation. |
| Conflicting source relations | Do not resolve by color, visual salience, copied wording, or apparent recency. Name source-relation order, the decision or rule establishing that order, freshness policy, and supersession rule; keep the affected claim or effect contested until resolved. Source finding or a bounded reversible probe needs its own grounds (§3.3). |
| Register-backed credential status | Identify the entry episteme, publication and rule giving the register authority for this claim. Test the needed status, assignment, grant, exercise or finding with its evidence, currentness and revocation conditions. Apply the performed Work row to any claimed checking or other Work. The entry alone establishes neither exercise nor non-violation. |
| Rollback command-like cue | Treat the display as a cue; use A.6.A when action-invitation wording leaves its intended claim unclear. Recover any command, authorization, performed-work or result claim independently under the pattern that defines or tests it. |
| Generated explanation says "authorized" | Use the explanation only to find source publications, claim-bound source relations, or required relations and results. If permission or authority is the live claim, route through the single branch above. The explanation itself supplies none of that branch's objects and proves neither gate passage nor performed work. |
| Extracted source publication, rewrite, representation shift, explanation, then gate or release claim | Identify the operative claim and the basis required for the gate or release use. Return to the source-bearing side or repair a transformation when that use depends on a distinction, source relation or result no longer recoverable after the transformation. Retain independently established support and unaffected uses. Establish each required transformation, evidence, explanation, gate or assurance claim under its own rule before allowing the dependent use. |
| Repeated green-tile failures without recoverable source relation | Treat recurrence as upstream source-relation repair work: expose decision refs, fix dashboard semantics, add claim-bound source relations and currentness, revise boundary wording, or add review cues so the acting user is not repeatedly forced to reconstruct missing source relation. |

**Constructed example of a release decision.**

At 09:20 UTC on 2026-05-08, a green tile for `Release-2026.05.08-prod` points to an unavailable gate decision. The immediate question is whether the release gate passed; the engineer uses the tile for source finding and withholds that claim. The source now yields `GateDecision-May08-prod`: `pass` for that release in production during 09:00–10:00 UTC, under the applicable GateProfile, with its required evidence and currentness basis. Matching the release, environment and window supports gate-passage reliance. It establishes neither deployment nor any separate permission or readiness prerequisite. A later superseding `block` decision reopens this reliance and the decisions depending on it. The repair exposes the decision reference, scope and window on the tile, so the next receiver can follow that decision directly.

Use the §3.5 rows to check the recovered decision for this release. Resolve the current A.21 result directly or via `DecisionLogRef`. Match the profile version and check the required replay or freshness pins. If relying on the tile, also use A.10 to check the dashboard query, publication-carrier integrity, evidence references, time, window, freshness field and revocation relation or record in the verifier's and user's contexts. Could a stale display or copied status explain the tile?

What else must the engineer answer? For flow constraint validity recover the A.20 result and its `witnessOrReason`. For a separate assurance claim use B.3 with the target, evidence, limits and reopening condition. For readiness use A.15.5. For deployment use the performed Work row and, if the assignment matters, F.6. The tile's color alone establishes none of these claims. Approval, permission, compliance and rollback success each need their own grounds.

Approval memo green-tile case:

An authenticated approval memo can establish the status of an approval within its scope and window when the decision rule and the content warrant that use. To attribute the approval to particular participants, establish the act or combination of acts, who performed them and any required mandates under A.2.9 and the governing rule. For exact assignment-bound attribution, use F.6 for that performer and act. The publication or copy, evidence for the decision and the decision’s effect remain separately identifiable. A claim of subsequent release, deployment or rollback needs evidence about that work.

Credential-status and system-role-assignment-state green-tile case:

A contractor presents a credential about an inspector. The entry in the register reports no revocation. The rule for this shift also excludes suspended credentials. Check the suspension entry for the same credential and period. Even two favourable answers leave two questions. Was this inspector assigned to this job? Was the proposed action permitted? The contractor’s presentation settles neither. Apply the register rule to the claim it covers, with the required evidence and freshness. Recover authorised entry-producing Work only if the rule or the claim calls for it (§3.5).

**Who can settle the question?** The acting practitioner and the reviewer can go straight to the [prerequisite they need](19-a-15-4---work-relevant-appearance-based-reliance-repair.md#a15435---prerequisite-lookup-table). A release engineer might need both the gate decision and proof of deployment. The contact who can expose a decision, register entry, revocation, assignment state or evidence need not have any duty to repair it (§3.4). If several users have to reconstruct the same connection, a manager can have it exposed at the source (§3.5).

For a state label intended to guide action, expose the source reference and the scope, time and currentness needed by that action. For example: `Gate decision: pass; GateDecisionRef; release; environment; window`. Add a denied overread only when it is locally plausible and changes the use; F.19 governs that wording decision.

For incident learning, retain only the content needed to explain or repair the overread:

- encountered selected episteme, publication occurrence, form, or carrier
- work or reliance claim under repair
- required relation or result, its `SubjectPatternLocator`, and project-side reference
- acting or affected System
- a context field ending in `...SystemRoleAssignmentRef` only when assignment identity matters to F.6 attribution or another direct relation that independently obtains
- separately recoverable capability, authority, and responsibility claims when current
- affected target, context, and window
- missing or stale source, publication occurrence, source-bearing relation, register entry, or project-side reference
- the direct source, publication, register, communication, access, or contact fact supporting a cheap exposure request
- only for an allocation or duty to repair, its distinct rule, case facts and any unresolved ground under §3.4
- plausible overread
- safe disposition
- smallest upstream repair.

**What if the display now says “suspended”?** The inspector disputes the entry. Before anyone relies on it to cancel the shift, [find the route for challenge](19-a-15-4---work-relevant-appearance-based-reliance-repair.md#a15434---repair-assignment-rule). The register will replace the entry at noon. The reviewer meets at 13:00 and can still restore the shift before allocation closes at 14:00. The inspector’s earlier receipt shows only “no revocation”. It will not settle which credential the suspension covered.

The register custodian may retain a signed account for the reviewer showing the credential, reason, period and entry history. Arrange this before noon. If the rules prohibit retention, try to bring the review forward. If that fails, find out who may hold the place open and what other evidence the reviewer can consider. Arrange notice through a channel the inspector can still use if access to the shift system ends. The custodian’s power to supply evidence by itself assigns no duty to reverse the suspension (§3.4).

**Which words or displays invite a wrong inference?** Read the full claim first (F.19). A search can locate these cues. Use §3.5 to test the claim the decision actually needs.

| Cue | What could still change the decision? |
| --- | --- |
| “Guaranteed”, “approved”, “allowed”, “recommended” or “authorised by policy”, even in a generated explanation | Resolve any remaining ambiguity under A.6 or A.6.B. Use A.6.C for an agreement or promise. Check any permission or authority separately. If the kind of explanation matters use E.17.EFP. |
| The tile is green but the decision log says `block` | Establish which source governs, its freshness and the supersession rule. Without the A.21 result and its A.10 support, withhold the gate-passage claim. |
| Last month’s approval, an old badge or a register screenshot | A valid revocation may have taken effect while the old entry remains visible. Check the approval’s current effect and scope at its source (§3.5). For a badge or register entry apply the status and revocation rules. |
| “Grant exercised, no violation” with no recoverable performance | Keep both claims open. The exercise test and the check against a sufficiently complete, current frame need the actual Work. An evaluation occurrence needs its own grounds when claimed. Use F.6 for attribution under an assignment. |
| Provenance or attestation label, model card, datasheet or readiness display | Match intended use, version, evaluation conditions, window, limits and evidence. A.10 can establish the provenance account. Test the claim about truth, readiness (A.15.5), safety, compliance, release or permission separately. For assurance use B.3. See §3.2 for several simultaneous prerequisites. |

### A.15.4:3.2 - Archetypal Grounding - High-Impact Reliance-Repair Slice

In this constructed case, a lab manager sees `CRISPR-guide-G42 ready` and a copied approval. The intended use is to determine the next permitted preparation or intervention step. The local policy separately requires the following prerequisites; this is not a universal kit for all appearance-repair cases.

```text
A.15.4 structured local note:
  RelianceAppearanceRef: B17-G42-GreenTile plus B17-CopiedApprovalMessage
  RelianceAppearanceKind: dashboard display plus copied wording
  WorkOrRelianceUseKind: intended work
  WorkOrRelianceUseRef: B17-GeneEditIntervention
  RequiredPositionEntries:
    - EntryId: B17-PROTOCOL
      SubjectPatternLocator: E.24.PUB
      DirectObjectKind: EpistemePublicationRelation
      ProjectSideObjectRef: B17-ProtocolPublication-e5
      RequiredPostureOrCurrentness: obtains; protocol edition e5 is currently available to the B-17 lab audience for this intervention use
      DependencyOnAttemptedUse: supplies availability of edition e5; selecting that edition for the intended Work also requires the intervention's protocol-applicability rule and case facts
    - EntryId: B17-GRANT-ACT
      SubjectPatternLocator: A.2.9
      DirectObjectKind: U.SpeechAct occurrence
      ProjectSideObjectRef: B17-GrantSpeechAct
      RequiredPostureOrCurrentness: actual performer identified; performer's A.13 core basis independently recovered; speech-act Work independently admitted through A.15.1; the grantor assignment required by A.2.8.PER:4.7 is recoverable and F.6 establishes that the act was performed under it, with its holder matching the performer; recognized by the current grant policy
      DependencyOnAttemptedUse: grounds B17-InterventionGrant; the act itself is not permission
    - EntryId: B17-GRANT
      SubjectPatternLocator: A.2.8.PER
      DirectObjectKind: GrantedPermissionRelation@Context occurrence
      ProjectSideObjectRef: B17-InterventionGrant
      RequiredPostureOrCurrentness: obtains and is current for the exact beneficiary, intervention action, sample batch, scope, and window, with no valid revocation or supersession ending the grant
      DependencyOnAttemptedUse: the intervention requires this strong grant
    - EntryId: B17-CONFLICT
      SubjectPatternLocator: A.2.8.PER
      DirectObjectKind: PermissionNormConflictFinding@Context
      ProjectSideObjectRef: B17-InterventionPermissionNormConflictFinding
      RequiredPostureOrCurrentness: current disposition=settledByApplicableRule; B17-ConflictPrecedenceRule-e2 matches this beneficiary, intervention action, sample batch, scope, and window and selects the grant for this attempted intervention
      DependencyOnAttemptedUse: an unresolved or norm-selecting disposition blocks AllowedUseNow for this intervention; the finding neither revokes nor ends B17-InterventionGrant
    - EntryId: B17-CONFLICT-EVIDENCE
      SubjectPatternLocator: A.10
      DirectObjectKind: C.2.1 episteme carrying an A.10 evidence-provenance account
      ProjectSideObjectRef: B17-ConflictFindingEvidence
      RequiredPostureOrCurrentness: supports only the current B17-InterventionPermissionNormConflictFinding disposition and the applicability of B17-ConflictPrecedenceRule-e2 to this exact attempted use
      DependencyOnAttemptedUse: supplies the evidence/currentness path for B17-CONFLICT without becoming the finding, rule, or grant
    - EntryId: B17-GATE
      SubjectPatternLocator: A.21
      DirectObjectKind: GateDecisionResult
      ProjectSideObjectRef: B17-InterventionGateDecision-e2
      RequiredPostureOrCurrentness: current GateDecisionResult with decisionValue=pass under the applicable GateProfile application, with its DecisionLog recoverable
      DependencyOnAttemptedUse: the current lab policy separately requires gate passage; this decision does not create the grant
    - EntryId: B17-WORK-ENTRY
      SubjectPatternLocator: A.15.5
      DirectObjectKind: C.2.1 result episteme carrying an A.15.5 readiness claim
      ProjectSideObjectRef: B17-WorkEntryReadiness-e3
      RequiredPostureOrCurrentness: current A.15.5 readiness claim for the exact plan item and intended B17-GeneEditIntervention in B17-GeneEditWorkPlan-e4, performer, kit, context, and entry window; ReadinessResultValue=ready, seeking a separately governed commitment is its stated next move, and no StopCondition is triggered
      DependencyOnAttemptedUse: the current lab policy separately requires work-entry readiness; readiness does not create the grant or gate decision
    - EntryId: B17-ASSIGNMENT
      SubjectPatternLocator: A.2.1
      DirectObjectKind: B17EditorSystemRoleAssignment, a direct species of U.SystemRoleAssignment
      ProjectSideObjectRef: B17-EditorAssignment
      RequiredPostureOrCurrentness: obtains, names the intended performer as holder, and covers the proposed Work window
      DependencyOnAttemptedUse: supplies the holder-and-kind condition consumed by the grant beneficiary branch; any later precise Work attribution requires its own F.6 check after Work admission
    - EntryId: B17-PROTOCOL-EVIDENCE
      SubjectPatternLocator: A.10
      DirectObjectKind: C.2.1 episteme carrying an A.10 evidence-provenance account
      ProjectSideObjectRef: B17-ProtocolPublicationEvidence
      RequiredPostureOrCurrentness: supports only the claim that B17-ProtocolPublication-e5 obtains and exposes protocol edition e5 for this lab audience and intervention use throughout the decision window
      DependencyOnAttemptedUse: supplies the publication/currentness evidence required for B17-PROTOCOL without standing in for that publication relation
    - EntryId: B17-GRANT-EVIDENCE
      SubjectPatternLocator: A.10
      DirectObjectKind: C.2.1 episteme carrying an A.10 evidence-provenance account
      ProjectSideObjectRef: B17-InterventionGrantEvidence
      RequiredPostureOrCurrentness: supports only the claim that B17-InterventionGrant obtains and is current for this beneficiary, action, batch, scope, and window, including the instituting act, policy, revocation, and supersession sources used by that claim
      DependencyOnAttemptedUse: supplies the evidence/currentness path required for B17-GRANT without creating or replacing the grant
    - EntryId: B17-GATE-EVIDENCE
      SubjectPatternLocator: A.10
      DirectObjectKind: C.2.1 episteme carrying an A.10 evidence-provenance account
      ProjectSideObjectRef: B17-InterventionGateEvidence
      RequiredPostureOrCurrentness: supports only the claim that B17-InterventionGateDecision-e2 is the current GateDecisionResult with decisionValue=pass for this attempted use under its GateProfile application, with its DecisionLog recoverable
      DependencyOnAttemptedUse: supplies the evidence/currentness path required for B17-GATE without becoming gate passage
    - EntryId: B17-ASSIGNMENT-EVIDENCE
      SubjectPatternLocator: A.10
      DirectObjectKind: C.2.1 episteme carrying an A.10 evidence-provenance account
      ProjectSideObjectRef: B17-EditorAssignmentEvidence
      RequiredPostureOrCurrentness: supports only the claim that B17-EditorAssignment obtains, has the intended performer as holder, and covers the proposed Work window
      DependencyOnAttemptedUse: supplies the evidence/currentness path required for B17-ASSIGNMENT without creating or extending the assignment
    - EntryId: B17-PLAN
      SubjectPatternLocator: A.15.2
      DirectObjectKind: U.WorkPlan
      ProjectSideObjectRef: B17-GeneEditWorkPlan-e4
      RequiredPostureOrCurrentness: current plan for the intended performer, intervention, sample batch, method, resources, and window; not actual Work or permission
      DependencyOnAttemptedUse: coordinates intended Work; after the other entry prerequisites pass, seek the separately governed commitment required by this case before starting
  AllowedUseNow: source-finding and prerequisite refresh only; do not intervene while any entry is absent or fails its required posture or currentness
  AppearanceOverreadBlocked: tile color and copied message do not authorize biological work or prove safety
  RecoveryOrStopCondition: revisit each missing or failed prerequisite and its affected dependencies; retain unchanged applicable results. The conflict must have a current grant-selecting disposition, the gate must pass, and readiness must be ready for this use. Before the stated commitment-seeking next move, the selected protocol must also be applicable under the rule for this intervention. Intervention remains blocked until the separately required commitment and all other entry conditions obtain.
```

The note identifies the publication prerequisite; the protocol-selection rule and its case facts remain to be recovered. Keep that applicability question separate and add its prerequisite to the account when recovered. The present result remains source finding. Once all prerequisites for the next move are satisfied, follow the readiness result's stated commitment-seeking action; the commitment has its own rule and instituting basis.

**Named-but-revoked grant near-miss.** Suppose `B17-InterventionGrant` and its complete-looking record are present, but policy-valid `B17-GrantRevocation` took effect before the intervention window. The `B17-GRANT` entry then fails `RequiredPostureOrCurrentness` because the grant no longer obtains. A current protocol, plan, `GateDecisionResult` with `decisionValue=pass`, readiness result, and green tile do not repair that failure: `AllowedUseNow` remains source-finding and prerequisite repair, and the intervention stays blocked.

### A.15.4:4.1 - Bias-Annotation

A.15.4 corrects appearance-based reliance. A publication face, dashboard tile, credential view, generated explanation, copied approval, provenance mark, schema wording, or API response can look ready for work before the required relation or result is established for that use. The repair keeps the reliance appearance separate from the source relation or other relation that supports the claim.

It also corrects over-repair bias. Retain a sufficient ordinary result, choose rows when they help comparison or inspection, and persist the analysis as a reusable claim only when a later use needs it.

### A.15.4:4 - Conformance Checklist

| ID | Requirement (Normative Predicate) | Purpose and Rationale |
| :--- | :--- | :--- |
| **CC-A15.4-1 (One attempted use; proportionate prerequisite account)** | Name the attempted use. A sufficient stop or source-finding result may identify only the first missing prerequisite; for a positive answer, establish all prerequisites of one sufficient basis together. A sufficient ordinary note or accessible source account may carry these prerequisites. Keep their subject predicate and test, participants, required posture/currentness and dependency on the attempted use recoverable, with the kind and native project-side reference detail required by the governing rule or receiving use. If `RequiredPositionEntries` is selected, keep its five named fields matched to each direct object; use one row per object and retain native reference types rather than coercing them into a generic `U.EntityRef` list. If no complete basis holds, narrow `AllowedUseNow` to the supported use or stop. | Keeps the ordinary path light and every prerequisite under the rule or test that defines it. |
| **CC-A15.4-2 (P2W publication use boundary)** | A principle scheme, functional diagram, scenario, screen, or explanation that exposes a P2W chain guides only the project use selected for it: method-family selection, selection of a particular Method, work planning, reliance on dated Work, or use of a work-result record or measurement. Each claim retains its own governing pattern. Claims outside that selected use require their own relation or result and source relation named by value. | Keeps P2W publication use tied to the work use under repair instead of turning publication form into project authority. |
| **CC-A15.4-3 (Lowering and refresh)** | When no permitted route has all its grounds, state a supported narrower use or stop. Name the first failed prerequisite and its return or refresh condition. Before proceeding, keep every prerequisite consumed by that use separately recoverable, with the native reference detail required by its governing rule or receiving use. | Preserves a supported narrower use while the required prerequisite is recovered. |
| **CC-A15.4-4 (Reopening judgment)** | Before allowing the attempted use, establish one sufficient combination, testing each prerequisite under its own criterion and applicability, currentness and evidence rules. Recheck changed or failed premises and their dependents; retain unchanged applicable results. Keep permission/norm conflict separate from grant currentness: an unresolved or norm-selecting result blocks the affected use. A separately required gate and readiness result must satisfy their direct rules; neither substitutes for permission or a required commitment. | Prevents named records and green displays from replacing the current basis of the attempted use. |
| **CC-A15.4-5 (Register source and effect)** | For register-backed reliance, distinguish the entry episteme, publication, authoritative-source rule and the direct relation or finding. Recover entry-producing, exercised or evaluation Work only when the rule or occurrence claim consumes it; each asserted Work needs A.13 and independent A.15.1 admission. Add F.6 only for assignment-bound attribution. A failed F.6 test alone leaves independent Work admission intact; recheck any admission premise also affected by that finding. Use the entry only for claims supported under its rule and evidence/currentness basis. | Preserves rule-governed register authority while rejecting inference from entry presence alone. |

### A.15.4:5 - Common Anti-Patterns and How to Avoid Them

- **Appearance as source relation.** A dashboard tile, credential display, copied approval, generated explanation, provenance label, command-like cue, or composed source-relation chain is used as if presentation itself carried the work-relevant source relation. Name the attempted use, recover the required prerequisite and its test, and add a project-side reference when that rule or use requires it. If the basis is missing, lower only the unsupported reliance.

### A.15.4:6 - Consequences

| Consequence | Trade-off and cost | Mitigation |
| --- | --- | --- |
| Work can continue at the lightest use supported by a recovered relation instead of stopping on every suspicious display. | The practitioner names the claim being made and the required relation or project reference before relying on the appearance. | Retain a sufficient ordinary result; use rows when they help comparison or inspection. |
| Appearance-based approval, evidence, assurance, gate, and work-occurrence overreads are blocked. | Some convenient dashboard or copied-text shortcuts become unusable until source-currentness relation is recovered. | Keep orientation, source-finding, and bounded reversible probes available when their own conditions, including safety and permission for a probe, hold. |
| Repeated ambiguity becomes prerequisite-rule or source-relation repair work rather than repeated manual reconstruction. | The repair may reveal missing register entries, stale selected source epistemes, non-current or unresolved `EpistemePublicationRelation` occurrence refs, or underspecified gate and evidence relations. | Assign only prospective repair work or source-relation gap work; do not backdate evidence, gate passage, work occurrence, or assurance. |

### A.15.4:7 - Rationale

Practitioners often encounter a claim through a display, generated explanation, copy or credential view before its basis is recoverable. A.15.4 connects that encountered expression to the predicate and evidence required for the attempted use. The practitioner can retain a useful source-finding continuation while withholding an unsupported stronger claim.

Once the required §3 relation or result is recovered, apply its own predicate and test. Resolve a defining or constraining `ClaimGraph` only when rule identity or edition changes this use; an ordinary PatternID is otherwise enough.

### A.15.4:8 - SoTA-Echoing



| Claim need | Source contribution | Named source | FPF application | Shortcut rejected |
| --- | --- | --- | --- | --- |
| What has a policy answer settled? | Cedar can deny because a prohibition applied or because no permission matched. Its diagnostics can distinguish the two. With caching enabled, a repeated OpenFGA check can still use earlier data. | [Cedar, authorization algorithm](https://docs.cedarpolicy.com/auth/authorization.html) and [OpenFGA, consistency modes and caching](https://openfga.dev/docs/interacting/consistency). | Adopt the distinction between a decision and its grounds. Adapt it in §3.4 to recover what could change the decision and which check can reach the changed source. | The same immediate action can call for different remedies. Recheck freshness after a change in the source or the way it is queried. |
| Whose status was checked? | A credential holder can present claims about someone else. Status entries can address different purposes, and the verifier must resolve conflicts under the applicable rule. | [W3C Verifiable Credentials Data Model 2.0 §§1.2, 4.10](https://www.w3.org/TR/vc-data-model-2.0/#status) and [Bitstring Status List 1.0](https://www.w3.org/TR/vc-bitstring-status-list/) for one way of checking entries. | Adopt the role and status distinctions. In §§3.5 and 3.1 trace the claim to the assignment or proposed action. The review deadline and access rules belong to the case. | A revocation check alone cannot exclude suspension. Reopen when the status purpose, required link or rule changes. |
| Provenance and attestation marks need a checked link to the underlying assertions and a defined scope for using those assertions as evidence. | C2PA 2.4 binds provenance assertions to assets through signed claims and defines validation of their bindings and signatures. SLSA v1.2 build provenance describes a build's inputs, builder and execution; verification checks the artifact and provenance against trusted identities and expected values. in-toto Statement v1 binds a typed predicate to artifact subjects identified by digest. | [C2PA Specifications 2.4](https://spec.c2pa.org/specifications/specifications/2.4/specs/C2PA_Specification.html); [SLSA v1.2 build provenance](https://slsa.dev/spec/v1.2/build-provenance) and [artifact verification](https://slsa.dev/spec/v1.2/verifying-artifacts); [in-toto Statement v1](https://github.com/in-toto/attestation/blob/main/spec/v1/statement.md). | Follow the mark to the independently established provenance or process-trace relation. Use A.10 for bounded reliance on it and the direct subject pattern for any further truth, release, permission, gate or Work claim. | Use validated provenance as evidence within its supported scope; reject inferring truth, release authorization, deontic permission, gate passage, assurance or work occurrence from a mark alone. |
| Did the deployment take place? | In GitHub Actions, approval can leave other protection rules to satisfy before a job can proceed. Some configurations also allow a bypass while jobs are pending. | [GitHub Actions, Reviewing deployments](https://docs.github.com/en/actions/how-tos/deploy/configure-and-manage-deployments/review-deployments). | Adapt the distinction in §§3.5 and 3.1. Recover the applicable conditions, decision and actual performance separately. Check the configured exceptions before inferring which route was taken. | Approval alone leaves execution open. A completed run can leave the approval route open. Recheck after a change in protection rules. |

**Source scope and FPF application.** The FPF applications and rejected shortcuts above are this pattern's adaptation of the cited contributions. Use §3 to identify the relation or result required for the intended reliance, then inspect the relevant content and case facts under its authority, evidence and currentness conditions. Verified provenance may support a Work claim within its recorded scope; a visible mark alone is insufficient.



### A.15.4:9 - Relations

* **Cluster relation:** `A.15.4` is a cluster member under `A.15` for work-relevant appearance-based reliance repair; it does not replace the A.15 system-role-kind, assignment, Method, plan, and Work kernel.
* **Uses:** `E.17`, `E.17:5.1b`, `E.17:5.1c`, and `E.17:5.1d` for source-relation and use-boundary vocabulary; `E.17.EFP` for explanation faithfulness and source-finding; `A.16.0` when source lineage, branches, retirement, loss or a responsibility handoff needs reviewable history; `A.6`, `A.6.B`, and `A.6.C` for boundary wording; `A.10` for evidence and currentness; `B.3` for assurance; `A.15.5` for work-entry readiness; `A.20` for constraint validity; `A.21` for gate decisions; `A.2.1` for system-role assignments; `A.2.5` for assignment-state relations; A.13 for actual performers' core agency bases; A.15.1 for independently admitted dated Work; F.6 only when the receiving result must also identify the assignment under which that Work was performed; and `A.2.8`, `A.2.8.PER`, and `A.2.9` only through the single permission and authority branch in §3.
* **E.10 and E.10.MOVE relation-selection rule:** When the direct question is already known, apply its subject pattern directly or use the §3 lookup. Use `E.10.MOVE` when work-entry or readiness wording still hides the governed claim. Use `E.10.ARCH` when the distinction among a world-side fact, reusable declaration, claim or report, and representation remains unresolved. Permission or authority uses the single §3 branch. `A.15.4` starts only while a required relation or result is still hidden by the reliance appearance.
* **A.15 boundary relation:** use `A.15` directly when the remaining question under repair is system-role-kind, assignment, Method, plan, and Work alignment rather than a reliance appearance being used as a reason for Work or reliance.

#### A.15.4:9.1 - C.29 mathematical-lens use relation

> Use C.29 when choosing or transferring a mathematical representation could answer the reliance question or expose a limit on the proposed inference. Start with the condition the decision requires. If two approvals must hold together, take the times when each is in force. Keep only the times common to both and check that they include every instant when both are required. For two intervals, start with the later start and the earlier end. If the start is later than the end there is no overlap. Count a boundary instant only if both intervals include it. Check how the displayed dates relate to those intervals. Issue dates alone can leave overlap unknown. For another condition, choose a representation that lets you test it, explain what each quantity or relation stands for and check the assumptions and omissions against the proposed inference. State what would defeat that use. An adequate local calculation needs no additional lens account. For a Method, MethodDescription, plan or performed Work claim, use A.3.1, A.3.2, A.15.2 or A.15.1 respectively; A.15 explains their alignment.

#### A.15.4:9.2 - P2W Result-Related Source Boundary

When a P2W use under `E.18.1` produces result wording, use this pattern only when a reliance appearance such as publication, dashboard, generated explanation, copied statement, provenance mark, schema wording, API wording, or composed source-relation chain is about to justify result-related work or reliance by appearance.

For the result-related claim, recover the prerequisite and test its basis under its direct rule; retain a project-side reference when that rule or intended use requires it. If the applicable basis is missing, keep the appearance at orientation or source-finding and block only the unsupported result-related work or reliance.

#### A.15.4:9.3 - Lowering, Repair, and Refresh Conditions

Lower only the attempted use that depends on an unrecovered prerequisite or applicability condition; retain independently supported uses, including orientation, source-finding or a probe permitted under its own conditions.

When a change affects the appearance-to-use account, repair the local note or persisted claim. Apply the pattern governing each affected prerequisite to repair that value.

Before a consequential reliance use, confirm that the needed grounds remain applicable and sufficiently current. Reopen a changed, missing or expired prerequisite and every dependent use affected by it; retain unchanged applicable results. Apply the direct pattern to repair the failed premise, then reconsider the narrow disposition under A.15.4.


### A.15.4:End
