## MNT.12 - Maintain Maintenance Information and Configuration Continuity

> **Type:** Method
> **Status:** Stable

### MNT.12:1 - Problem frame

Use this pattern when you need to connect service history to the correct unit, installed part, configuration or applicable description. The work log says a bearing was replaced, the stock system says it was returned and the condition trend still carries the previous unit's identifier.

Connect events and exposure to the equipment in place at the time. When an investigation starts after the work, ask which histories could still explain what was recorded. Use [SYSE.13](../syse/38-syse-13---establish-configuration-identity-variants-and-effe.md) to identify the configuration and which descriptions applied at the time. When a small reconciliation answers the question, you can use it without rebuilding the information system or surveying the plant.

For practice with entry dates, replacement events and component intervals, use [the first-use task](23-mnt-12---maintain-maintenance-information-and-configuration.md#mnt1241---first-use-with-a-replacement-history).

### MNT.12:2 - Problem

The same part number can identify a design used by many physical units. A new document edition can exist while the installed machine remains unchanged. A planned replacement can appear in a system before the work occurs. Treating those entries as one current configuration can attach evidence to the wrong subject.

History can also lose the difference between failure, inspection, preventive removal and restoration. A later policy comparison then counts unlike events or assigns exposure to a component after it was removed.

### MNT.12:3 - Forces

More detail supports future analysis but burdens those recording work under time pressure. A unified schema can aid retrieval while concealing meaningful local distinctions. Preserving provenance helps resolve disagreement, but retaining obsolete duplicated “current” records creates another disagreement. Keep one usable account for the question at hand and retain its supporting sources where needed.

### MNT.12:4 - Solution

What does the recipient need to establish from the history, and which records, if any, must you correct? A spare-applicability question needs different history from a recurrence study or a hand-back. Select the unit, constituent histories or population and the times relevant to each result. Where several installation histories remain possible, use what all of them establish. Try the alternative identities or event times still consistent with the evidence. If they change the answer, identify the distinction still needed. Check separately the precision specified for the finding or record by applicable rules, procedures or the terms of the job.

Recover the configuration basis under SYSE.13. Distinguish actual, intended and unknown installed state; part or variant descriptions; document editions; and the conditions under which a description applies. A date or shared label cannot establish those correspondences by itself.

**Which component was installed?** Use the installation and removal evidence for the position concerned, including the unit in place at the start of the period. Place each observation and intervention at the time it occurred. Distinguish the time of the event, the time someone detected it and the time of entry. Preserve the sources for material changes of condition, inspections, interventions and restoration. Establish what was in place before and after each change, including intervals with the position empty. When events have the same recorded time, check their actual order if it affects attribution. A stopped meter can show the same reading before removal and after installation. For a test run, establish the configuration over the required interval. Split the interval at any change that affects the claim.

**How much exposure belongs to it?** Choose the measure relevant to the failure mechanism or service question. For running hours, establish when the component in that position was actually running. Before using an equipment meter, check what makes it count. If it includes periods when the component stood idle or misses some of its operation, use other operating evidence to correct or bound the hours. Intersect the relevant operating intervals with that individual’s installed intervals and the period under study. Split them where a material load or operating condition changes. Sum the durations within the conditions being compared. For failures on demand, assign the relevant demands to the unit called on. For deterioration during disuse, include the relevant time and conditions in standby or storage. Follow an individual across positions and through earlier service when its accumulated exposure matters. A change of position alone does not reset its age. A different unit installed in its place does not inherit that age.

For uncertain times, use [SYSE.13 §§4.4–4.4.1](../syse/38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1344---use-a-record-for-one-configuration-dependent-claim). Keep the same possible event times for all components and observations in each history. An increase in time assigned to one unit may reduce the time available to another. Use a total or bound shared by the possible histories when it settles the question. If the answers differ, identify what evidence of the event or its timing could distinguish them. You may only need to establish which event came first.

**What can a later investigation still establish?** Could the surviving evidence fit histories that answer the question differently? If so, compare what the crew could have seen and done in each. If you rely on their choice of work or the order in which they did it, work out which rules, choices and departures could still account for that work. If all imply the same finding, you may already have it. Establish which rule they used when that is itself in question or the inference depends on it ([MNT.3 §4.1](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md#mnt341---how-far-should-the-diagnosis-go)). If the crew took an action only when a particular fault was detected, that action can reveal what they detected. The same action taken regardless of the finding tells you less. Which observations, retained items or records could separate the histories? Check which unit the evidence concerns, the order of events and what else could have changed between observations. Evidence can survive even when nobody planned the investigation.

Exclude only histories inconsistent with the evidence. If none remain, check the apparent conflict in the records and the assumptions used to interpret them. Report what cannot be reconciled. If at least one history fits and all that fit give the same answer, report it. If the histories give different answers, report what they do establish, what remains unknown and which decisions, if any, depend on it. A new inspection can settle a present condition without recovering a past one ([MNT.9 §4](20-mnt-9---perform-and-record-the-maintenance-intervention.md#mnt94---solution)).

An instruction to check a condition can help you locate a record. It does not tell you what anyone observed. The [recorder investigation in §5.3](23-mnt-12---maintain-maintenance-information-and-configuration.md#mnt1253---what-the-reset-log-can-tell-us) shows when the order of work can supply the missing evidence.

Resolve contradictions according to their consequence. A stock return may refer to unused material while the intervention record identifies the installed part. Resolve each identifier under the assignment or local rule in force at the time of the event. Compare what the two records say about the identified items and events before treating the records as inconsistent. If they conflict, check whether an existing observation or a report from someone who can account for the event settles the question.

**Is it worth finding out more?** First establish what the order and applicable rules require. If a required finding is still missing, obtain the evidence needed or report what prevents completion. For an optional inquiry, compare the value of the distinction you could actually establish with the cost of recovering and interpreting the evidence. If the question remains open, say what is still uncertain. Use only what the evidence supports.

Start with the identifiers or dates available to the intended user. Follow the records they can access and the meanings the codes had when entered. Check whether every history those records permit supports the result you are passing on. Use the existing work log, engineering system or maintenance database when it can carry the necessary relations. Avoid copying one mutable current-state claim across several manually edited files. A source history can remain historical while one current account describes the relevant installed state.

Keep corrections distinguishable from new physical events. Correcting a mistaken serial number changes the account; replacing the component changes the machine. A Method or software change can also alter the meaning of a code without changing earlier events. Preserve the interpretation needed for comparison instead of silently recoding the past as if the categories were always identical.

**Can the histories be compared?** For a comparison across a fleet or across periods on one machine, choose the event definition and, where needed, the exposure measure that answer the question. Recover what each local code meant when it was used. Use the observations to determine which events meet that definition. If a unit was removed, check the reason when it affects classification. A failure repaired in place can also qualify. Match reports to occurrences by the affected unit, sequence of events and any intervening restoration. Several orders can concern one failure and one order can cover several. Count the qualifying occurrences. Check which events could have gone undetected and why observation ended. Separate unlike histories when pooling would change the answer.

For an observed failure rate, include the exposure of units under observation even when they had no failures. Under each plausible interpretation, keep each count with the corresponding duty and exposure ([MNT.3 §4.2](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md#mnt342---how-much-evidence-does-this-use-need)). Divide the count by the exposure in that case, which must be positive. Give an exact observed rate if the evidence admits at least one case and every case gives the same rate. A bound or a stable ordering may settle a narrower question.

Give the answer with its sources, limits and any uncertainty that matters to its use. If this meets the request and no other work is due, stop. For a required correction, use the evidence for the event to establish what the entry should say. Where the evidence suffices, make or arrange the correction under the applicable procedure and verify it in the records users rely on. Identify any correction that still lacks grounds. Consider further data repair where its use warrants the work. Follow the applicable retention and access requirements.

#### MNT.12:4.1 - First use with a replacement history

Use this practice when you can read maintenance records but still need to distinguish an entry date, an actual replacement and the interval belonging to each component. Start with the [event and exposure task in §5.1](23-mnt-12---maintain-maintenance-information-and-configuration.md#mnt1251---event-and-exposure-task). Keep your own answer and grounds before consulting the discussion. For each observation, which part was installed? How long did each part run? State which record or observation supports each answer.

Returning from SYSE.13? Use the same [task](23-mnt-12---maintain-maintenance-information-and-configuration.md#mnt1251---event-and-exposure-task) and compare your intervals, event times and any unresolved attribution with the [worked calculation in §5.2](23-mnt-12---maintain-maintenance-information-and-configuration.md#mnt1252---worked-calculation-and-variations). Change one premise at a time. Keep every part of your answer whose grounds still hold.

### MNT.12:5 - Archetypal Grounding

#### MNT.12:5.1 - Event and exposure task

For this exercise use exact readings of the PS17 pump train’s running-hours meter. The bearing in the operating position runs whenever the train runs. The meter stops during replacement. Elapsed calendar time would include the shutdown. The duty is the same throughout the recorded hours of operation.

**Make a first attempt.** In `[6,12)`, configuration C41 contains bearing R551 until its replacement at 8. C42 contains R607 from 8 onward. The replacement account was entered at 10. There is a condition observation at 7 and a single reading from a functioning test at 9. The test record identifies PS17 but gives no independent evidence of the bearing's serial number. Allocate the exposure in this window and use the installation history to identify the configuration for each observation. State the grounds for each attribution.

After your attempt, choose an available edition containing [Use a record for one configuration-dependent claim (SYSE.13:4.4)](../syse/38-syse-13---establish-configuration-identity-variants-and-effe.md#syse1344---use-a-record-for-one-configuration-dependent-claim), including its uncertain-time explanation, and keep that copy available for the exercise. Read §§4.4–4.4.1 with your attempted answer in view. Return to [§4.1](23-mnt-12---maintain-maintenance-information-and-configuration.md#mnt1241---first-use-with-a-replacement-history) with the intervals and event times you can establish and any attribution still in doubt. You need another part of [SYSE.13](../syse/38-syse-13---establish-configuration-identity-variants-and-effe.md) only if another configuration question requires it.

#### MNT.12:5.2 - Worked calculation and variations

**Compare your reasoning.** R551 accumulates `8−6=2` running hours and R607 accumulates `12−8=4`, totaling 6. The observation at 7 concerns C41 and the test reading at 9 concerns C42. Entry at 10 does not move the replacement from 8 to 10. Preserve R551's earlier history. R607 does not inherit its predecessor's exposure.

Revise the part of your answer whose grounds differ. Try each changed premise below before reading its discussion.

**Corrected event account.** Reconciliation of the original evidence establishes that replacement occurred at 10. The former boundary at 8 was an error in the account. Its supported correction was entered at 11. What changes?

**Discussion.** R551 now has 4 running hours and R607 has 2, still totaling 6. The test reading at 9 preceded replacement and concerns R551 in C41. The reconciled evidence supports moving the boundary. A later entry date alone would not. The correction records no second replacement. It neither verifies C42 ([MNT.10](21-mnt-10---verify-restored-functioning-after-maintenance.md)) nor authorizes its use ([MNT.11](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md)).

**Uncertain event time.** For a separate variation, replace the exact replacement time with evidence of one transition `τ∈[8,10]` in the same `[6,12)` operating window. Suppose the test procedure and its execution record establish that if replacement and the test reading share a meter value, the reading follows installation. There are no other changes or gaps in the running hours. How much exposure can you attribute to each bearing? Which bearing does the test reading concern?

**Discussion.** R551 has `τ−6` running hours and R607 has `12−τ`. Each lies between 2 and 4. Each extra hour for R551 leaves one less for R607. The possible splits include `(2,4)` at `τ=8`, `(3,3)` at `τ=9` and `(4,2)` at `τ=10`. The total remains 6 for every admissible time. Adding the two minima or the two maxima would combine different histories. The observation at 7 still concerns C41. The test reading concerns R607 if `τ ≤ 9` and R551 if `τ > 9`. Both remain possible. At `τ=9` the evidence of event order assigns the reading to R607. Now suppose we know `τ=9` but lack that evidence. The meter could also show 9 just before removal. The split is still `(3,3)` even though we cannot tell which bearing the reading concerns. If the meter log rounded times, use the range each entry could represent before repeating the calculation.

Return the result at the scope the receiving question needs. For the total, report six running hours. A question about one component’s running time or restored functioning may require the actual boundary or separate evidence about the new component. Look first for a record identifying the bearing during that test or an account by someone who saw the installation and the reading in order. Even the order alone can settle attribution without an exact replacement time. Seek the evidence if required, or if the expected benefit warrants the effort. You may leave an optional inquiry there if its cost outweighs its value. If the attribution remains open, give the supported bounds and leave the reading unassigned. Preserve unaffected history.

For practice on another history, start with a question from your work and select a relevant event record. If none is available, have a colleague provide a permitted case without the worked answer. Identify a premise that could change your answer and try changing it. If you need help after that attempt, vary the replacement time or what the meter recorded. Use the explanations to correct your reading. The exercise supplies the time window, configuration history and attribution question. Match your intervals to the installation events and your readings to the order of events. The total hours alone cannot show which bearing was in place. To assess your own choice of boundaries or evidence, use work in which you made that choice before receiving the answer. An earlier comparable record can suffice when it shows what you decided and what help you had. If that evidence is missing, try a suitable record with the assistance allowed for the task, leaving the choice under assessment to you. To credit the practice with a gain, compare what you could do before and can do now under relevant conditions. Establish what the practice contributed and obtain competent feedback where its contribution remains uncertain.

**Which installation did the crew test?** Return to the completed intervention in [APP-MNT-01](28-mnt-application-1---app-mnt-01-ps17-advice-selected-interven.md). The pre-intervention configuration C41 contains bearing R551. The crew removes R551 and installs compatible bearing R607. C42 identifies the resulting installed configuration under the same approved design basis.

The work record describes those events. The condition account before the intervention concerns C41; the functioning test after it concerns C42. The change of record alone would not have established that installation. Retain the failure history of R551. During the outage neither bearing accumulates running hours while the train is stopped. If the comparison includes the test run, count that run for R607.

Suppose the stock system also lists R607 as returned. Does the entry refer to this individual? Establish what physical movement took place and when. If R607 went back to stores before the test, check whether anyone installed it between that return and the test. A spare returned unused could have been issued again and fitted for the first time. A confirmed return followed by no installation before the test rules out attributing the test to R607. If the accounts conflict, what evidence would identify the bearing in place during the test? Use §4 to decide whether to pursue it. Leave the attribution open while it lacks support.

A return to stores after the test can leave the attribution intact. If the installation changed before hand-back, check which findings still apply to the equipment being returned to service ([MNT.10 §4](21-mnt-10---verify-restored-functioning-after-maintenance.md#mnt104---solution), [MNT.11 §4](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md#mnt114---solution)).

#### MNT.12:5.3 - What the reset log can tell us

In the [recorder case in MNT.3 §5](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md#mnt35---archetypal-grounding), both modules were reset and the recorder passed. Did both originally have a fault? If the crew reset only faulty modules and we know they followed that rule, both did.

If both resets were compulsory, find out how the crew chose their order. Suppose the crew used MNT.3’s rule only to choose the first module, resetting the input module first exactly when its indication showed a fault. With reliable indications, storage first identifies a storage fault alone. Input first establishes an input fault. In that input-first branch, a functional test between resets settles the storage question. A pass means input alone was faulty. A failure means both were faulty.

If the crew could start with either module regardless of the indications, a failed test between resets still identifies a fault in the module reset second. Without the order we cannot name it from that failure alone. For the first module, look for a retained reading or an account by someone who inspected its indication before reset. A reading taken after the reset concerns a state the crew may already have changed. Use §4 to decide whether to seek it.

#### MNT.12:5.4 - Classifying removals

In one branch of the [fleet comparison](29-mnt-application-2---app-mnt-02-a-fleet-comparison-that-rever.md), the inspection findings and reasons for removal establish that two units were removed preventively while still meeting the required duty. Correcting their classification reduces the count of failures from six to four. It creates no new event. Operating records independently establish the same 56,000 hours under observation in both accounts. If the corrected histories also changed which intervals were under observation, the team would have to recompute exposure with the count.

### MNT.12:6 - Bias-Annotation

A central database may seem more authoritative than an inconvenient local observation. Conversely, a practitioner's recollection can override a traceable record without adequate evidence. Use the claim's subject and evidential support, not the prestige of its storage location.

### MNT.12:7 - Conformance Checklist

Use the records available to the recipient. Could a different unit or configuration fit them at the time of the event and change the answer (§4)? Are intended, observed and unknown states distinguishable? Are part individuals, descriptions and editions kept separate where they affect applicability? When recorded times coincide, what establishes the order needed for attribution? Which configuration did each part of a test run cover? Which operating periods or demands belong to each unit? For each comparison, does the event definition answer the question? Are events counted on the same basis? If a rate or proportion is needed, does the denominator measure the relevant exposure or opportunities? Do the count and denominator cover the same units, conditions and observation periods?

When a question arises later, which surviving evidence distinguishes the histories that would change the answer? Judge completeness against the receiving use. State the uncertainty that matters to that use, even when a current-status field conceals it. Which checks are required, and what could an optional inquiry settle at what cost? A later question may need more information.

### MNT.12:8 - Common Anti-Patterns and How to Avoid Them

The equipment tag is treated as a lifetime identifier for every replaceable component. Identify the component involved in the event. When the claim depends on exposure, trace that component’s installed intervals and the exposure it actually accumulated. A planned configuration is marked current before installation. Establish the actual state separately.

Every record discrepancy triggers a new digital-twin project. Start with the discrepancy that matters to the question. Complete any corrections due and consider a wider change to the information system separately.

### MNT.12:9 - Consequences

Condition, policy and hand-back decisions can refer to the same actual maintenance history without confusing records with the machine. Some data remains qualified or incomplete. The cost of maintaining useful correspondence is concentrated on the distinctions that affect use.

### MNT.12:10 - Architectural Rationale

General configuration identity belongs in SYSE.13. Maintenance adds event meaning, exposure intervals and continuity across service replacements. Fleet learning needs those distinctions to interpret work-order counts.

### MNT.12:11 - SoTA-Echoing

Which maintenance history does the recipient need? [SYSE.13](../syse/38-syse-13---establish-configuration-identity-variants-and-effe.md) relates observations to installed configurations and applicable descriptions. [GFMAM §6.8](https://www.gfmam.org/sites/default/files/2021-02/GFMAM%20Maintenance%20Framework%20-%202nd%20Edition%20Final.pdf#page=32) identifies maintenance and operating data needed for decisions. [ISO 14224:2016](https://www.iso.org/standard/64076.html) distinguishes equipment, failure and maintenance data in the petroleum, petrochemical and natural gas industries. Use that distinction when several records describe one occurrence. The exposure measure here depends on the question about failure or use. Trace only the intervals and event definitions that could affect the answer or are expressly required. If the question or the installed configuration changes, check which attributions still hold. Recalculate affected comparisons when the event definition, exposure measure or intervals change.

### MNT.12:12 - Relations

[SYSE.13](../syse/38-syse-13---establish-configuration-identity-variants-and-effe.md) supplies configuration identity and effectivity. [MNT.3](14-mnt-3---establish-degradation-and-failure-evidence-for-maint.md) and [MNT.4](15-mnt-4---monitor-and-interpret-system-condition-for-maintenan.md) consume failure and condition history; [MNT.5](16-mnt-5---prepare-maintenance-service-capability-spares-tools.md) uses applicability; [MNT.9](20-mnt-9---perform-and-record-the-maintenance-intervention.md)–[MNT.11](22-mnt-11---hand-back-and-authorize-resumed-use-after-maintenan.md) supply intervention, functioning and hand-back facts. [MNT.13](24-mnt-13---coordinate-the-maintenance-programme-and-fleet-lear.md) uses comparable population history. [FPF A.10](../../../sections/07-cluster-a-v---constitutional-principles-of-the-kernel/07-a-10---evidence-graph-referring-claim-bound-evidence-and-pro.md) supports evidential qualification.

### MNT.12:End
