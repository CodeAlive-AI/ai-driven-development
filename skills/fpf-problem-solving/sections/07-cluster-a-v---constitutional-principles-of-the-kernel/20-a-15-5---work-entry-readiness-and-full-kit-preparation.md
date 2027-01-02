## A.15.5 - Work-Entry Readiness and Full-Kit Preparation

> **Type:** Architectural (A)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**At a glance.** Work back from the intended result and any commitments to what must be secured before work begins. This gives whoever admits jobs a criterion for the intended range. To judge one proposed start, apply the criterion to that WorkPlan and PlanItem at the relevant time. Keep the grounds for the verdict available to the recipient. Identify a separate checking Work when its occurrence is claimed.

**Use this when.** Can I start? If I can, what could still interrupt the work before I obtain the result? Use [§4.2](20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15542---readiness-criterion-and-full-kit-inputs) to design an entry rule, even before individual jobs have been planned. For a verdict on a particular proposed start under a given rule, use [§4.1](20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15541---one-work-entry-readiness-claim).

**Primary EntityOfConcern.** The C.2.1 readiness-result episteme has the `U.WorkPlan` being judged as its exact EntityOfConcern. Its ClaimGraph designates the relevant `PlanItem`, intended performance, criterion, evaluated facts, verdict, and applicability window. Preserve the plan's exact intended-work kind or work-family classification when that distinction is current; it remains ClaimGraph content and does not instantiate a dated `U.Work`. The plan may specify a Method family. Identify the exact `U.Method` if the criterion needs it. Cite a separately constituted `U.MethodDescription` episteme only when the readiness criterion or planned use relies on that exact description. The intended-performance designator, intended-work kind, plan item, method, and description are not a dated target `U.Work` occurrence.

**What to return.** For a criterion, give the conditions on which entry depends and why they cover the intended work and any commitments across the intended range (§4.2). For a readiness verdict, identify the WorkPlan, PlanItem, intended performance, criterion, evaluation time, readiness value, inputs and their validity intervals, reliance window and stop or recheck condition. Identify a checking Work when that occurrence matters.

**Ordinary route.** Work back from what the recipient needs to obtain, when and for what use. Include what has already been promised, even where the recipient could proceed without it. If you are designing the entry rule, establish which combinations of demand it must cover, what must be secured at entry and what may be obtained later in time. The resulting rule can answer this commission. When judging a particular start, apply the criterion in force to that plan item and its current inputs. Return `ready`, `readyWithKnownGaps`, `notReady` or `unknown` with its reliance window. Add a separate checking Work, gate, permission or assurance claim when the receiving use needs it.

When support loss, handoff or recovery can affect entry, use `A.15.8` to find what the recipient would need through the interruption and what could be restored in time. In designing the admission rule, identify the support to secure before starting. For a verdict on a proposed start, use the present-WorkPlan branch to assess the intended configuration.

**What this buys.** A team can decide what to secure before admitting jobs, or judge how far a proposed start is supported under the rule in force. The next move may be to prepare, recheck, submit the result to a gate or start once the separate entry conditions hold.

**Not this pattern when.** Use `A.15.2` for the work plan itself, `A.15.3` for planned slot fillers, `A.15.1` for dated performed work, `A.21` for gate decisions, `A.15.4` only when a reliance appearance is already being used as a reason for work or reliance before the subject pattern slot, relation, or project-side reference is named, `B.1.6` for resource aggregation after work, `E.18` for transformation-flow structure, and `E.18.1` for P2W carry-through from accepted problem-side material.

### A.15.5:1 - Problem Frame

Teams often say that work is "ready", "full-kitted", "committed", "green", "released", or "good to start." Those words can point to different FPF values: an intended WorkPlan, a PlanItem baseline, a performed preparation activity, a gate decision, a source-currentness relation, resource availability, or resulting performed work.

`A.15.5` gives the work-entry readiness question a local criterion and result semantics. A readiness judgement is pre-entry unless a recheck after launch or post-launch variance claim is explicitly current. It may use established preparation or checking Work as an input.

### A.15.5:2 - Problem

Without one local work-entry readiness claim and result semantics:

1. Full-kit preparation becomes an umbrella for planning, source relations, gate passage, and performed work.
2. A green tile or ready label is treated as a `GateDecisionResult`.
3. Declaration-local planned-filling content inside the WorkPlan is overread as evidence that the planned values were prepared or used.
4. Resource readiness is confused with resource consumption.
5. A committed item becomes "done" by position in a board, not by a separately established completion claim about dated `U.Work`.

### A.15.5:3 - Forces

| Force | Pressure |
| --- | --- |
| Work-entry speed | Teams need a short readiness result before work entry. |
| Open-world discipline | An input omitted from one criterion is not thereby absent; an unavailable required fact returns `unknown` unless an applicable explicit failure condition is established. |
| Plan and work split | A readiness claim can cite intended work and performed preparation or checking Work without becoming performed target Work. |
| Gate separation | An A.21 gate may consume a readiness result as a declared check input, but its decision cannot ground that same input. |
| Full-kit usefulness | Full-kit thinking is valuable when it states what must be known, prepared, reserved, or checked before work starts. |

### A.15.5:4 - Solution

State readiness as a domain-local result about the identified plan content. When the result needs its own reference, identify its C.2.1 episteme; retain a durable representation when later access requires it.

**Full-kitting.** Decide how far the preparation must carry you. To protect a piece of work through delivery, find what could bring it to a halt for lack of an input. Secure those inputs or a dependable way to obtain each by the time it matters. Readiness for the next step alone leaves the rest open. If only an inquiry is ready, decide separately whether to undertake it (§§4.2–4.3).

#### A.15.5:4.1 - One work-entry readiness claim

For a verdict on a particular plan item, start with this sentence:

> At evaluation time T, criterion C applied to intended performance I in PlanItem J of WorkPlan P yields readiness value R for use through window V; stop or recheck when Q occurs.

`P` is a WorkPlan episteme; `J` and `I` are its plan-local ClaimGraph content. A.15.3 applies when that content selects a member of an admitted declaration. `C` is the criterion episteme applicable to that item and evaluation time. `R` is one local `ReadinessResultValue`. If the account also identifies a dated checking occurrence W, admit it independently under §4.2's A.13/A.15.1 rule and add F.6 only for a consumed assignment-bound claim. The readiness verdict remains separate from that Work, a gate decision, permission or commitment.

Require C to give one verdict on the stated facts. If its rules conflict, recover their precedence or repair C before relying on a result. Apply failure and closure rules with any exceptions C allows.

- `ready` — all required inputs are determined and satisfy C together for V without a gap allowance.
- `readyWithKnownGaps` — at least one gap is established. C admits the actual combination of gaps for this use, every remaining requirement is established, and V and the stop condition expose the remaining risk.
- `notReady` — the facts establish an applicable failure or closure condition in C.
- `unknown` — a required fact, currentness result, predicate, or applicability basis cannot be determined, and no already determined applicable failure or closure condition settles the result as `notReady`. Absence of an assertion or persisted episteme is not by itself `notReady`.

When the result needs a separate identity, its C.2.1 episteme has P as EntityOfConcern and a ClaimGraph stating J, I, C, R, the evaluated facts, evaluation time, reliance window and recheck condition under the effective reference scheme. Include W only when its occurrence is a claimed input. C.2.1 supplies identity. For reusable predicate semantics use A.6.RCD's corresponding branch; open relation-kind admission only when a receiving use needs distinct readiness occurrences.

When reporting what a particular evaluation returned, identify its actual application and result binding or a direct evaluation-result predicate with its obtaining facts (A.15.1:4.6). Retain the ordinary result format when the receiving use asks for readiness itself.

The result episteme states the readiness judgement. If a current claim says that exact checking or preparation Work first constituted that episteme, recover that local entity-identity inception claim under A.15.PROD.

#### A.15.5:4.2 - Readiness criterion and full-kit inputs

**What must we be able to finish?** Apply a prescribed entry criterion as given and say how far its verdict reaches. To design one, begin with the result you need, when you need it and how you will know you have it. For a promise to others, include what each must receive, in what condition and by when. Work back from each use through the checks and handovers it depends on. Where could the work stop for lack of something you could arrange now?

**How much should we commit to now?** Where the scope is open, identify what the recipient could use on its own. For an inquiry, what could they learn in time to change a decision? Try leaving out work while keeping all the agreed terms. Follow what remains through delivery and use. Include any new burden that would fall on the recipient. If the result would no longer serve, try another way to supply the missing contribution. Check combinations as well as individual omissions. To claim least effort, compare the feasible alternatives on the same basis or show why none can use less. A smaller commitment that serves a different purpose needs its own agreement.

**What do we still need?** Is a fresh observation, a particular method or someone’s own contribution required? Keep every such condition. What already meets the terms, and what requires new work? Where the means are open, consider other ways of satisfying the need, including reuse. Establish that it serves the same use under the actual conditions. Keep each sufficient combination intact. For each combination, what is already secured, what can you dependably obtain in time and what remains to arrange before starting? To postpone an arrangement, establish who can make it and how late they can still do so. Include any preparation the performer will need.

**What must be ready together?** For each condition find the starts that let you meet it when required. For one continuous period of availability and fixed offsets from the start, subtract the delay to first use from the opening time and the delay to last use from the closing time. Keep starts between those two limits, respecting the endpoint rules. If the lower limit exceeds the upper, the work cannot fit. For separate periods of availability, test each required stretch of use and keep the starts that fit them all. If the timing can vary, check the combinations you have to cover (§4.2 below). If the rig must be available from ten to thirty minutes after starting and is free from 09:00 to 10:00, start no earlier than 08:50 and no later than 09:30, assuming handovers at the endpoints are allowed. A condition may have to hold at entry, throughout an operation or again at a later use. Intersect the sets of starts within one feasible arrangement. For each combination of demands you must serve, count an exclusive resource only once at a time. For stock, fix the opening time and [follow the balance](../09-part-c---kernel-extension-specifications/64-c-29-bb---construct-a-balance-across-a-boundary.md#c29bb43---combine-the-local-balances) from the usable quantity then. Count each later supply once, when we can rely on using it. At each withdrawal time check whether the remainder covers the quantities due together, then deduct them. Two jobs can each have a suitable start and still compete for the same resource. Where each job needs one of its eligible slots and distinct slots are compatible, [find a joint assignment](../09-part-c---kernel-extension-specifications/89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md#c32mwapp471---can-we-assign-the-work-before-we-know-who-will-have-access) under its stated conditions ([§5.4](20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15554---can-we-use-the-same-capacity-twice)).

**What can only be learned by doing?** First derive what the rules and available evidence already settle. For an outstanding question that matters, secure a way to get the missing evidence or judgement. Work out what each finding would let you do. Where others must act on it, trace the message and the rule they can use to interpret it through to their joint response. For a claim about their actual performance, start with existing work. For each preparation ask [what you can still learn in time](../09-part-c---kernel-extension-specifications/89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md#c32mwapp472---what-must-we-prepare-before-we-know-which-work-will-be-needed), including late or missing answers. Allow for the cost and delay of finding out. Which choices can you settle now? Which must you leave open, until when and for whom? For a guarantee, find a preparation that allows you to honour every choice still owed. At each decision choose one action that works across the possibilities the chooser still cannot distinguish, with the authority and resources then available. Apply [C.43 §4.3](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions) to later decisions. If only the inquiry can be assured, define what would complete it and when to stop and reconsider the larger undertaking ([§5.2](20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15552---documentation-repair-probe)).

**Which demands conflict?** First establish that some preparation is possible under the fixed conditions alone. If a finite set of demands defeats every preparation and dropping a demand only relaxes the test, try dropping each in turn. Leave it out if the remainder is still infeasible. To establish minimality, show that removing each retained demand permits a preparation. If a test is inconclusive, keep that demand and leave minimality open. With all these tests settled, each demand left at the end is essential to this conflict. When you tried removing it, some preparation met all the other demands then present. That preparation still covers the remaining ones. This identifies one conflict minimal by inclusion. Could earlier information or a later commitment resolve it? To change an obligation, return to those entitled to change it.

For a reusable criterion, specify the work it covers, the conditions that would permit or prevent entry and the time at which each condition must be met. Give the rule for resolving any overlap between verdicts. Show how the rule treats the combinations of demands and later choices within the agreement. When applying it to a proposed start, state:

- the exact WorkPlan and its present EntityOfConcern, PlanItem, intended-performance designator, any exact intended-work target and intended outcome or value claim current in the plan, any current intended-work kind or work-family classification, target Method or family as required, evaluation time, and applicability window it judges;
- each required positive or negative predicate, the allowed named gaps if any, and the rule for `ready`, `readyWithKnownGaps`, `notReady`, and `unknown`;
- which changed fact, expired interval, new conflict, source revision, or resource or assignment change ends reliance; and
- the stop, degraded-use, preparation, or recheck action for each non-ready result.

Full-kit thinking helps recognize possible inputs. Check only the input claims that C consumes:

1. exact A.15.2 plan content and any A.15.3 planned fillings, with the declaration member and conditions that give each filling meaning;
2. current information, source-currentness, publication, measurement, evidence, or assurance claims under their subject patterns;
3. resource-availability or reservation claims, intended performer Systems and local system-role-kind conditions, any already obtaining occurrence of an exact directly declared `U.SystemRoleAssignment` species when C requires an assignment, [any condition it must satisfy at the required time](../05-part-a---kernel-architecture-cluster/13-a-2-5---systemroleassignmentstaterelation---assignment-state.md#a2545---work-admission-use), capability threshold or fit result, and commitment claims when C uses them; plus any current work-in-progress or load and flow-policy claims under the pattern that defines their counted work, boundary, threshold, and qualification window;
4. preparation or checking results required by C, and separately admitted preparation/checking Work only when its occurrence is consumed by the criterion;
5. the applicable prospective permission basis, including a standing rule and the facts satisfying it, or the particular A.2.8.PER grant or finding the criterion uses, within its effective scope and time; and
6. an exact A.21 `GateDecisionResult` only when a current A.21 profile application governs the declared check applications and their mappings to that decision. A gate used as a premise needs an independent basis. Exclude the decision that depends on this readiness verdict.

A post-launch variance or recheck result may enter only after the target Work is actual and only through the measurement, comparison, evaluation, resource, temporal, acceptance, or other pattern that defines that result. Name the target Work, comparison or evaluation rule, local result, qualification window, and subject pattern. It may trigger or inform an explicitly marked recheck; it neither proves that readiness held before entry nor rewrites the earlier readiness result.
For each input, name the subject pattern, exact proposition or relation occurrence, and the interval or currentness result on which this readiness check relies. A generic input, evidence, context, resource, assignment, or policy reference supplies none of those facts. Omission says only that the current criterion did not consume that input; it does not prove absence.

Full-kit preparation can include gathering information, coordinating intended performer Systems and local system-role-kind conditions, producing a missing source `U.Episteme` or source publication, reserving a resource, pinning a planned filling, or creating shared understanding. When a dated occurrence is claimed as `U.Work`, actual performance and the admission basis below must be established. Plan the preparation beforehand; cite its actual result or admitted Work only after the corresponding facts are established.

For every cited preparation or readiness-checking Work occurrence, apply the complete A.15.1:4.0–4.1 admission test. Establish the common A.1:4.2 construction of that same candidate, each actual performer's A.13 core, grounded performance history following at least one identified Method, temporal extent, and the factual conditions of a locally declared relation containing the complete occurrence within a System boundary. Admit the candidate, then state its typed Method-enactment and containing-System relations. Only when the readiness claim needs precise assignment-bound attribution, establish F.6 afterward through the same obtaining A.13 assignment and keep its declared species, participants, holder, coverage, and exact Work-assignment link recoverable. Name another enacted Method, boundary, direct participant relation, or A.6.1 binding when the readiness claim uses it. A planned preparation task remains A.15.2 content until the occurrence facts obtain.

**Boundary with planned fillers and appearance-based reliance.** An ordinary missing plan choice stays with A.15.2. Use A.15.3 when the proposed choice is declaration-local planned-filling content: recover the actual declaration member and its meaning and use conditions. A known evidence, currentness, publication, gate, permission or assurance claim goes directly to its subject pattern. Use A.15.4 while an appearance is being relied on before the required predicate and its basis have been recovered.

#### A.15.5:4.3 - Commitment and Launch Boundary

Keep commitment facts separate from the readiness value. The criterion may consume current commitment claims and their qualification intervals, but `ready`, `readyWithKnownGaps`, `notReady`, or `unknown` does not mean `committed`, institute a commitment, discharge one, or authorize entry. State the practical next move—stop, prepare, probe, seek a separately governed commitment, submit to a gate, launch only under its separately satisfied entry conditions, or recheck—as the result's bounded use and return condition, not as another ontic status family.

The older labels `readyForProbe`, `readyForCommitment`, `committed`, `blocked`, and `requiresGateDecision` therefore resolve to a local readiness value plus an explicit next move, commitment claim, stop, or gate question; they are not additional `ReadinessResultValue` members.

When the readiness criterion depends on permission, establish how it arises under `A.2.8.PER`. A standing rule and the qualifying facts can directly permit entry. For a criterion that calls for one or more of the following values, identify each required value within its qualification: a current `GrantedPermissionRelation@Context` occurrence with its beneficiary, permitted-action specification, `U.ClaimScope`, and `validityWindow`; a distinct `NonProhibitionFinding@Context` with its frame and `evaluationWindow`; and any `PermissionNormConflictFinding@Context` with its `overlapWindow` and disposition. For a settled conflict, retain the applicable precedence rule and its qualification, or the current resolution result and `effectiveWindow`, according to A.2.8.PER:4.6. Non-prohibition is not a grant, and a grant does not itself settle a conflict. An unresolved conflict limits the readiness use under C; the affected action remains blocked under the permission rule. Cite `PermissionExerciseRelation@Context` or `NonViolationFinding@Context` only for already dated Work: either as evidence about a different Work occurrence or in an explicitly marked post-launch recheck after the target Work is actual, retaining its own `exerciseInterval` or `evaluationWindow`. Those retrospective findings support their named past claims; prospective grant, capability, readiness and entry claims need their own current grounds.

Use A.21 when a current profile application governs the declared check applications and their mappings to a distinct `GateDecisionResult`. If the gate supplies an input, first establish that result independently of the readiness check. Keep that result, scope, currentness and qualification window recoverable. Use `DecisionLogRef` when a log supplies the access, audit or replay path or the applicable policy requires it.

#### A.15.5:4.4 - Relation to A.15 Family

| Current claim | Subject pattern |
| --- | --- |
| Intended target work and horizon | `A.15.2 U.WorkPlan`. |
| Planned fillings before work | A.15.3 declaration-local planned-filling content inside the `U.WorkPlan`. |
| Preparation activity that actually happened | `A.15.1 U.Work`. |
| Target work that actually happened | `A.15.1 U.Work`. |
| Readiness before work entry | `A.15.5` local result claim; C.2.1 identifies a result episteme when that content needs its own reference. |
| Resource budgets or reservations before work | `A.15.2` plan content plus the exact predicate and source for the current resource-availability or reservation claim; A.15.5 cites the current claim only when the criterion consumes it. |
| Resource consumption by work | `B.1.6` plus `A.15.1`. |

#### A.15.5:4.5 - Relation to P2W and Pattern Use

When readiness depends on an accepted claim about the problem, show how it changes what must be secured. Return the verdict and its limits to [the decision that needed it](../11-part-e---the-fpf-constitution-and-authoring-guides/57-e-18-1---p2w-problem-to-work-carry-through.md#e18140---p2w-result-without-a-new-relation-species). A failed preparation can rule out one plan while leaving another method or [a change to the creator’s capability](../05-part-a---kernel-architecture-cluster/07-a-1-stm---connect-project-reasoning.md#a1stm411---develop-a-creator-from-the-use-its-products-must-support) open. [Recheck affected conditions](../11-part-e---the-fpf-constitution-and-authoring-guides/57-e-18-1---p2w-problem-to-work-carry-through.md#e18145---return-and-refresh-rule) when the plan changes or the means available to carry it out change. Use E.11.PUR to choose among pattern uses you have inspected.

### A.15.5:5 - Archetypal Grounding - Worked Slices

The following constructed cases stipulate their project facts and illustrate the separate readiness, occurrence and reliance questions.

#### A.15.5:5.1 - Fixture deformation test

**Situation.** Does the planned test meet the entry criterion for the proposed window? To answer from the plan, first find the applicable entry criterion. It determines which actual conditions must hold at the start and what to conclude if a required fact is missing. Its treatment of uncertainty can differ from its treatment of a known failure. Here an accepted cooling-fixture ProblemCard has been carried through E.18.1 into `WorkPlan-LAB-043 : U.WorkPlan`; that P2W carry-through creates neither readiness nor target Work. Its `PlanItem-TEST-043` designates possible future performance `planned-fixture-deformation-test-043`, classifies the intended work as fixture-deformation testing under the plan's current scheme, selects `FixtureDeformationTestMethod-E2 : U.Method`, and relies on `FixtureDeformationTestProcedure-E5 : U.MethodDescription` with that admitted Method as its exact EntityOfConcern and substantive setup-limit claims under A.3.2. The plan records specimen and instrument choices labeled `SFI-043`. To use them as A.15.3 planned-filling rows, recover the selected declaration, its members and their actual-use conditions; until those are recovered, retain the ordinary plan choices and leave their declaration-local filling interpretation unresolved. The plan also records planned resource reservation `FixtureBayReservation-043` and intended performer-system and `FixtureTestTechnicianSystemRole` conditions. These choices remain content of this WorkPlan.

`FixtureTestEntryCriterion-E2` requires, for the proposed 09:00–09:30 UTC start window on 2026-07-27, a resolved specimen identity, a statement of the net rate of heat transfer across the fixture boundary under the conditions of comparison, and an explanation of how the model accounts for it. To assess that input, use the boundary and time basis in [E.18.1 §5.1](../11-part-e---the-fpf-constitution-and-authoring-guides/57-e-18-1---p2w-problem-to-work-carry-through.md#e18151---worked-slices). The criterion also requires a boundary-condition plan, sensor-calibration result, selected fixture-drawing edition, resource-availability claim, and fixture-test-technician assignment, all current for this use. `FixtureTestTechnicianAssignment` is a directly declared `U.SystemRoleAssignment` species. It defines the holder and assigned-kind positions, uses `FixtureTestSystemRoleKindDomain`, requires `FixtureTestTechnicianSystemRole`, and applies to this laboratory test. Its obtaining occurrence `FixtureTestTechnicianAssignment-043` has `FixtureTechnicianSystem-043` as holder and covers the proposed start window. `SFI-043` records the planned specimen and instrument choices; their actual preparation or use needs its own facts. The calibration result, its A.10 evidence path and currentness result, and the E.17 drawing-edition publication use remain separate inputs. The criterion explicitly treats known expiry or a recorded unresolved required-input status as failure and returns `notReady`. Either failure suffices here. For this verdict alone there is then no need to complete the heat balance. If the input or its status cannot be determined and no such failure is established, return `unknown`. A change to a consumed input, assignment coverage, resource availability or start window reopens the affected readiness conclusion; unchanged applicable input results remain reusable.

`LabMetrologySystem-2` and `LabOperationsCoordinatorSystem-1` are independently admitted Systems. For this constructed case, `CalibrationCheckingSystemRole` requires condition-sensitive calibration checking, and `ReadinessCheckingSystemRole` requires selection of readiness/preparation actions against the entry criterion; the stipulated observations support both classifications for this checking scope and window. The directly declared `LabMetrologyAssignment` and `LabOperationsCoordinationAssignment` species establish their holder/kind meanings, and case facts make `RA-LabMetrology-2-E7` and `RA-LabOperationsCoordinator-1-E4` obtain for those Systems and local kinds throughout 08:40–08:50 UTC on 2026-07-27.

The performance history identifies candidate occurrences `CalibrationCurrentnessCheck-043` during 08:40–08:45 and `FixtureEntryReadinessCheck-043` during 08:46–08:50 on that date, following `CalibrationCurrentnessCheckMethod-E1` and `FixtureEntryReadinessEvaluationMethod-E2` respectively. For each complete candidate, this constructed case stipulates the independently established A.1:4.2 construction. The local `LabCheckingWorkOccursWithinService@LAB043` declaration requires the complete checking occurrence to lie within admitted `LabQualityServiceSystem-043`'s declared calibration/readiness-checking boundary throughout its checking interval; the stipulated performance histories satisfy that condition. Together with each performer's established A.13 basis, these premises admit both candidates under A.15.1. Their typed `enactsMethod` and containing-System relations then obtain on those same grounds. Their separate F.6 attributions use the same obtaining assignments and the case's Work-assignment facts. Neither is the intended fixture test.

For this constructed case, the laboratory defines two local evaluation-result predicates. `calibrationExpiryReported(W, X, T)` holds when W's actual performer compares calibration result X's governing validity end with T, determines that it is no later than T, and completes that check by reporting `expired`. `fixtureReadinessReturned(W, R)` holds when W's actual performer evaluates the named plan item and proposed start window under `FixtureTestEntryCriterion-E2`, using the identified input facts, and completes that check by reporting R as its readiness verdict. Each claim concerns one terminal report in one checking episode; a recheck is another episode.

The constructed history stipulates that the calibration result's validity ended at 08:30 UTC on 2026-07-27. During `CalibrationCurrentnessCheck-043`, `LabMetrologySystem-2` makes that comparison and reports `expired` at 08:45. During `FixtureEntryReadinessCheck-043`, `LabOperationsCoordinatorSystem-1` evaluates `PlanItem-TEST-043` in `WorkPlan-LAB-043` for the proposed 09:00–09:30 start window. It uses the established calibration expiry and the recorded unresolved drawing-edition status, applies the criterion's explicit failure rule, and reports `notReady` at 08:50.

The C.2.1 episteme `FixtureTestEntryReadinessResult-E1`, whose exact EntityOfConcern is `WorkPlan-LAB-043`, reports that readiness verdict and its grounds for `PlanItem-TEST-043`: the calibration result is expired and the fixture-drawing edition remains unresolved. Its stop is `do not start planned-fixture-deformation-test-043`; its return condition is `obtain a current calibration result, select the drawing edition, and rerun the readiness check`. The checks occurred. The execution history also establishes that the team did not start the test in that window. No A.21 gate decision or A.2.8.PER permission result follows from this readiness result.

**What changes in practice.** The team withholds the target test and prepares the current calibration and selected drawing. After those inputs are available, it reapplies the criterion and reuses other unchanged applicable grounds. Any assignment of that preparation has its own allocation basis; the readiness result itself supplies no duty or target Work.

#### A.15.5:5.2 - Documentation Repair Probe

An editor wants to check a manual for obsolete advice. Using a read-only copy, an assisting agent can compare the manual’s citations with the current catalogue. For withdrawn entries the catalogue gives no successor. The editor needs the intervening editions from the archive to judge whether the original advice still holds.

[How far can the editor go with this probe](20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15542---readiness-criterion-and-full-kit-inputs)? The editor can already ask for a list of matches, differences and unresolved entries. A changed edition tells the editor where to look. The advice itself may still stand. Even a complete list may leave the repair waiting on archive access. If the editor needs a corrected manual without that interruption, secure access before the comparison starts or make sure the editions can be obtained by the time they are needed. If the editor asks only which edition numbers differ, the comparison finishes that smaller job provided every citation has a comparable catalogue entry.

Use A.15.5 for the probe only if its work-entry decision needs a readiness criterion; an ordinary sufficient reversible probe needs no automatic formal plan or readiness result. When that branch is selected, apply the criterion to the probe's WorkPlan and return the bounded value. If the account later claims the performed probe as a dated Work, recover its A.13 core and independent A.15.1 admission, adding F.6 only for precise attribution. A target-repair readiness question is then evaluated separately; the probe plan, readiness, actual occurrence and target-repair result establish different claims.

#### A.15.5:5.3 - Release screen with separate readiness, gate, and permission windows

At 10:00 UTC on 2026-07-27, the evaluator applies `ReleaseEntryCriterion-E3` to `ReleasePlan-E7` and `PlanItem-Deploy-12`. The result says `ready` for reliance only in `[10:00, 10:30)` and requires recheck when a consumed source, resource, assignment, permission or gate input changes. All times below use UTC on that date.

At `10:05`, the current A.21 application of profile `Release-Core-E4` consumes that readiness result through one identified `GateCheckApplicationResult`, cited by its `GateCheckRef`, among the complete effective check set. The gate returns a `GateDecisionResult` with `decisionValue=pass` for `[10:05, 10:20)`; `DecisionLogRef=ReleaseGateLog-12` cites the separate log recording that result. That gate result is not the readiness result and does not institute permission.

Separately, A.2.8.PER `GrantedPermissionRelation@Context` occurrence `DeployGrant-12` covers the named beneficiary and deployment action for `[09:00, 11:00)`. `DeployNonProhibitionFinding-E2` reports `nonProhibited` from its named current frame, explicitly complete for this use, in evaluation window `[10:00, 10:15)`; it is not the grant. A `PermissionNormConflictFinding@Context`, if an incompatible current norm is established over the same content and window, would be a third permission-side input and an unresolved disposition would stop the use. If policy requires readiness, passage, the grant and non-prohibition at entry, their windows overlap from `10:05` until just before `10:15`. At `10:10` they support that entry check. Entry at `10:15` needs a fresh non-prohibition finding even if the gate pass still holds. Recheck the affected input on expiry or conflict. Check that the grant also covers the full deployment interval. Actual deployment needs its own A.15.1 grounds.

If a dashboard shows green but the required readiness result or its reliance window, the current A.21 profile application and gate result, or the required permission value and qualification window cannot be recovered, resolve the missing basis under its subject pattern before relying on the affected claim. Recover the gate result directly or through `ReleaseGateLog-12`; loss of the log alone need not block reliance on a fully recoverable result. Open the A.10 evidence-provenance and currentness question when that basis for a consumed claim is unresolved.

#### A.15.5:5.4 - Can we use the same capacity twice?

**Who can use the reserved time?** On a shared test rig, list the sessions each required trial could use. Keep a session only if the inputs will be ready, a qualified performer with the necessary permission can use that rig then and the result can reach its user in time. A Tuesday permit cannot cover Monday's booking. Count one rig session once even if several performers qualify.

When each trial needs one session and distinct sessions are compatible, try assigning a different listed session to each trial. If a session may be cancelled, will the team know in time to rearrange the trials? [C.32.MWA.PP §4.7.1](../09-part-c---kernel-extension-specifications/89-c-32-mwa-pp---construct-and-compare-method-performance-and-p.md#c32mwapp471---can-we-assign-the-work-before-we-know-who-will-have-access) shows how to assign the trials and find indispensable sessions.

**When is stock available again?** A workshop is to issue one replacement cartridge to each of two crews on the same day. It has one cartridge and can obtain another only the following morning. Each issue considered alone fits the stock. The first issue exhausts it before the second crew can be served. Under an agreement for just one issue to whichever crew claims it first, that same stock covers the quantity due. Return to the two promised issues. With two cartridges the stock covers both even if they fall due together. If the first crew has already collected one, start the next check with one left and just the second issue due. [Work back from what is due](20-a-15-5---work-entry-readiness-and-full-kit-preparation.md#a15542---readiness-criterion-and-full-kit-inputs) before reserving the stock.

### A.15.5:6 - Bias-Annotation

- **Ready-label bias.** A green tile, ready label, release screen, or commitment board position can look stronger than the recoverable claim. Recover whether the current object is readiness, appearance-based reliance repair under `A.15.4`, gate decision, work authorization, or performed work.
- **Full-kit umbrella bias.** Full-kit preparation can hide planned baselines, performed preparation work, resource readiness, source currentness, and target work. Keep each current value in its subject pattern.
- **Baseline-as-actuals bias.** Planned fillers and readiness references do not prove launch values, performed values, variance, or results.

### A.15.5:7 - Conformance Checklist

| ID | A conforming readiness use... | Check |
| --- | --- | --- |
| `CC-A15.5-1` | gives a criterion for the commissioned range or a verdict for the specified start. | The criterion covers the required contributions and their joint conditions for that range. A verdict identifies the WorkPlan, PlanItem, intended performance, criterion and evaluation time and answers for that criterion. |
| `CC-A15.5-2` | separates readiness from performed work. | No target `U.Work` occurrence is asserted unless dated work evidence is current. |
| `CC-A15.5-3` | separates full-kit inputs, checking results and preparation/checking Work. | A readiness claim need not identify a separate checking Work. Every dated Work it does assert needs A.13 and independent A.15.1 admission; F.6 applies only to a consumed precise assignment-bound claim. |
| `CC-A15.5-4` | preserves the identity and content of any planned baselines it uses. | A.15.3 planned-filling rows remain declaration-local content inside the WorkPlan. |
| `CC-A15.5-5` | keeps gate decisions in A.21. | When the use requires a gate result, establish it through the applicable A.21 profile application over its complete effective check set and mapping rules; readiness may supply one declared check input. Reject a circular dependence on the same gate decision. |
| `CC-A15.5-6` | keeps resource readiness and resource aggregation distinct. | Planned reservations and actual consumption are not merged. |
| `CC-A15.5-7` | states stop, degraded-use, or recheck condition. | Apply the rule to the verdict and remaining gaps. State which next moves it supports and when to stop or recheck. Establish any further conditions for commitment or launch separately (§4.3). |
| `CC-A15.5-8` | keeps prospective and retrospective permission inputs temporally typed and non-productive. | A current grant uses its `validityWindow`; non-prohibition uses its `evaluationWindow`; conflict uses its `overlapWindow` and any subject-pattern resolution `effectiveWindow`. Exercise and non-violation appear only for different dated Work or an explicit post-launch recheck, with their own intervals. None proves another permission value, readiness, gate passage, capability, or target-work performance. |
| `CC-A15.5-9` | keeps the readiness result, domain-local inputs, provenance, assurance, and any inception claim under their subject patterns. | C.2.1 identifies the readiness-result episteme; each measurement, evaluation, resource, permission, gate, or other input keeps its own result algebra; use A.10 for provenance and state any assurance result separately under B.3, and A.15.PROD is opened only for a separately current local entity-identity inception claim. |

### A.15.5:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it fails | Better use |
| --- | --- | --- |
| Ready label as authorization | A label is treated as permission, conflict resolution, work authorization, or gate passage. | Use `A.2.8.PER` for the permission/conflict result, A.21 for gate decision, or A.15.4 when a reliance appearance is being used as a reason for work or reliance before the subject pattern slot, relation, or project-side reference is named. |
| Full kit as work done | Prepared inputs are treated as target work completion. | Keep prepared-input facts separate from target completion. Establish any claimed preparation or target Work under A.15.1, and any completion claim under its applicable criterion and case facts. |
| Baseline as actuals | Planned slot fillers are treated as launch or performed values. | Keep planned fillers in A.15.3. When the receiving question needs a comparison, establish the actual values independently and state the result under the applicable comparison rule. |
| MOVE imported as kind | TameFlow source wording becomes an FPF object. | Recover intended work, commitment, readiness, gate, preparation work, or performed work under FPF patterns. |

### A.15.5:9 - Consequences

Benefits:

- Teams can inspect work-entry readiness without flattening plan, preparation, gate, resource, and performed-work claims.
- The adapted pre-entry Full-Kitting distinctions supply a recognition palette for a local readiness criterion; neither TameFlow nor its source vocabulary governs FPF readiness.
- The result exposes the input claims and qualification intervals on which a later gate or work-entry decision may rely.

Costs:

- Some "ready" claims become incomplete until the target work, missing inputs, and stop condition are named.
- A full-kit check may expose missing preparation Work or inputs that need their own plan, subject-pattern currentness, evidence-provenance, publication, resource, or assignment claims.

### A.15.5:10 - Rationale

Working back from what must be achievable together tells us what to secure at entry and what can wait (§4.2). Applying a criterion in force answers a different question. Does this intended performance satisfy it at the stated time (§4.1)? One local criterion and result claim keep the answer inspectable without collapsing the plan, its inputs, the checking Work, gate, permission, or target Work into one object.

The result depends on the inputs consumed by its criterion. It may use an immediate A.15.4 disposition without making that note a new formal object. Later reliance needs the claim and its grounds recoverable under the relevant access and currentness conditions; a durable representation is one way to provide that access. A missing input may need preparation, clarification or a direct subject-pattern check, rather than automatically becoming a source-repair problem.

### A.15.5:11 - SoTA-Echoing

| Source family | Bounded source contribution | Local adoption |
| --- | --- | --- |
| Steve Tendon, [*The Book of TameFlow*](https://leanpub.com/tameflow), 2022, ch. 11, pp. 173–174 and ch. 14, pp. 225, 230–231 | In knowledge work, Full-Kitting aims to prevent avoidable interruptions through delivery. It can involve arranging joint discovery. Deferring commitment can keep options open and limit work in progress. | §4.2 asks what would suffice for the intended outcome or value and which work to cover. Establish how later inputs can be obtained. A local verdict covers the chosen criterion. §4.3 keeps commitment, permission and gate passage separate. For the source term `MOVE` see E.10.MOVE §5.4. |
| [GitLab, Organizations group process](https://handbook.gitlab.com/handbook/engineering/infrastructure-platforms/tenant-scale/organizations/process/), “Finalizing Refinement” and “Release stages” | The group marks issues ready for development after refinement. Release has its own stages and audiences. | Ask which decision the evidence supports (§4.1) before relying on it further (§4.2). |
| [Toyota, Toyota Production System](https://global.toyota/en/company/vision-and-philosophy/production-system/), Just-in-Time and jidoka | Stock at one process and replenishment upstream support the next withdrawal. Detection of abnormalities can call for stopping production. | Check the timing of replenishment (§4.2). Where a stop protects the result, include the means to detect the trouble and stop. |





### A.15.5:12 - Relations

- **Builds on:** `A.15`, `A.15.1`, `A.15.2`, `A.15.3`, `A.15.4`, `A.21`, `B.1.6`, `E.18`, `E.18.1`, and `E.24`; consumes current `A.2.8.PER` grant/non-prohibition/conflict refs as prospective inputs, and exercise/non-violation refs only as evidence about different dated work or in an explicit post-launch recheck after target work is actual.
- **Coordinates with:** `E.11.PUR` for recommended pattern use before readiness is selected, `E.10.MOVE` for readiness wording repair, `C.32.P2S` when readiness prepares work that realizes architecture-selected structures, and `A.3.4.P` when workflow or process wording is primarily transformation-situation wording.
- **Does not replace:** target `U.WorkPlan`, its declaration-local planned-filling content, `U.Work`, `GateDecisionResult`, the A.15.4 reliance question and note, resource aggregation, or transformation-flow structure.


### A.15.5:End
