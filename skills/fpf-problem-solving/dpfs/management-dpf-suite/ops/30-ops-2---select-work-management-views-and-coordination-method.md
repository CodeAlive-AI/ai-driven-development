## OPS.2 - Select Work-Management Views and Coordination Methods

> **Status:** Stable


### OPS.2:0 - Use This When

Use this pattern when the same continuing Work is being called a project, process, case, workflow, queue, programme, or control loop and that choice changes coordination. Enter when one view hides a decision that another exposes: a process map may not show a permissible next action for an exceptional case, a project plan hides recurring service, a case file hides aggregate load, a queue hides commitments and subject state, or a loop diagram hides the operating account.

Take a choice someone has to make. Identify what they must distinguish and by when. Choose a view that supplies those facts at the needed level of detail and a rule they can apply in time (§4.1). When several views are needed, match the subjects and commitments across them. Establish which rule governs each handover, disputed action and stop (§5.2).

You may select one view or several compatible views, or keep the current arrangement when the existing coordination already answers the question.

A disagreement about how to coordinate the Work or a question the current view cannot answer gives a reason to use this method. Establish the structures, relations, performed Work, plans, control claims, authority, safety or evidence on which the selected decision relies through their applicable FPF or specialist methods.

Do not use OPS.2 to classify Work into a universal natural kind, infer performed Work from a plan, select a structure by diagram appearance, or prescribe one lifecycle. Use `A.22` to identify an already selected structure, `C.29` to check what a mathematical representation supports and `E.17.0` to recognize a view. Use `C.30.ASV` for an architecture structural view and `C.30.LCA` specifically for a control structure.

#### OPS.2:0.1 - Working Distinctions

| Name used here | Meaning |
| --- | --- |
| Work | Actual dated activity under its governing FPF pattern, including the enacted Method. Intended activity belongs to a plan or proposal. A management view describes or coordinates Work; it does not create another Work occurrence. |
| viewpoint question | The question a view must answer for a named user and decision, such as dates and allocation, repeatability, changing subject state, aggregate waiting, or feedback and rate separation. |
| Work-management mode | The selected use of one or more descriptions and coordination Methods for the current Work and questions. The same Work can be coordinated through different views and Methods. |
| project view | A description emphasizing a time-bounded undertaking, commitments, intended results, decisions, dates, WorkPlan content, allocation, dependencies, and closure conditions. |
| programme view | A description coordinating several projects or change commitments and their dependencies or intended contributions. Claims about a containing System, a benefit or decision authority need their own grounds. |
| process view | A description emphasizing a recurring Method, inputs, results, repeated order or constraints, and control points. It does not prove that every occurrence follows the description. |
| case view | A description organized around a changing subject, current facts, commitments, discretionary or constrained next Work, exceptions, and closure conditions. The case is not its file. |
| queueing view | A description of eligible items, membership, order or service relation, waiting, arrival, departure, resource demand, and policy for one receiving question. The queue is not a board column. |
| control-structure view | A current FPF description of one selected control structure and its actual observation, actuation, reference, supervision, feedback, and rate-relevant relations. Use it when the decision depends on identifying that structure and its relations. |
| coordination Method | A reusable way of coordinating the Work under stated conditions. A view can expose what the Method needs without being that Method. |
| mixed-mode decision | An explicit co-use account stating subject correspondence, scope and grain, commitments, handoff or coexistence conditions, decision rules, conflicts, and stops among unlike views and Methods. |

### OPS.2:1 - Problem Frame

Project, process, and case management are often offered as competing descriptions of reality. Operations practice then chooses a tool or school and lets its default object model decide what exists. Yet one release operation can have a project for platform migration, a recurring process for validation, cases for field incidents, a queue for a scarce test rig, and a control view for observation and intervention at unlike rates.

These views are useful when they supply information needed by the receiving decision. Select each for the question it can answer. Where a decision uses more than one view, identify the subjects and relations that correspond across them.

### OPS.2:2 - Problem

Using one view for questions it cannot answer loses information. A process-only account can force evolving cases through a route whose next Work depends on new facts. A case-only account can hide repeatable validation and shared capacity. A project-only account can treat continuing service as a temporary deliverable. A queue-only account can optimize waiting while breaking a commitment. A control-only account can turn observation and actuation into a complete management Method.

The opposite failure is an ungoverned hybrid: every tool and view is kept, but subjects, grains, states, and decisions disagree. Participants spend more effort reconciling records than coordinating Work.

### OPS.2:3 - Forces

| Force | Tension |
| --- | --- |
| Familiar methods | Teams can act quickly with a known project or process Method, while familiarity can hide the wrong question. |
| Several truths | Unlike views can all be useful, while their subjects and state claims may conflict. |
| Runtime discretion | Some Work can be planned, while new facts require case-responsive continuation. |
| Aggregate coordination | Individual cases need attention, while shared queues and resources require a population view. |
| Control language | Feedback and rate distinctions can change coordination, while a loop diagram can overclaim stability, safety, or authority. |
| Affordability | A full multi-model account is expensive, while one view may omit the next decision. |

### OPS.2:4 - Solution

Select views and coordination Methods from the operating questions they must answer. Preserve Work identity across views, select actual structures independently, and combine views when their distinct information can change the decision or what supports it.

#### OPS.2:4.1 - Pattern-Use Unfolding

1. **Recover the operating input.** Start from the OPS.1 operating System, continuing result, commitments, subjects, units, horizon, and decision. Stop if the mode question is only a label preference.
2. **List the viewpoint questions.** Name each user, decision, subject, grain, horizon and any information still needed. Separate planning, recurring execution, case continuation, aggregate waiting/capacity, and control questions.
3. **Identify relevant view candidates.** Use a sufficient current selection directly. For an open choice, compare the incumbent with plausible alternatives, including a simpler view where it can answer the question. Candidate views include project or programme, process, case, queueing and control-structure views. [Identify what each view contributes](30-ops-2---select-work-management-views-and-coordination-method.md#ops251---identify-the-useful-views).
4. **Compare fit to the current Work.** Examine the conditions that distinguish the serious candidates. Consider predictability, recurrence, subject identity, decision latency, runtime discretion, plannability, shared-resource coupling, exception frequency, evidence refresh or authority. Reuse an adequate existing selection when its grounds still hold.
5. **Select the coordination Method separately.** Trace a start or continuation from the applicable instruction to the person or system that acts on it. Check what evidence permits the start, which job the rule selects and when the rule ceases to apply. To identify the rule used, trace what informed the choice. Look for starts, continuations or deferrals on which plausible rules would differ. Keep unresolved alternatives open. For a new operation, work back from what must be ready and by when. Try admitting a job once the required performers, inputs, capacity and permissions are in place. Among ready jobs, try giving precedence to work that would otherwise miss its window. Compare candidate rules on the same competing demands. What is still due in this [case](34-ops-6---continue-cases-and-handle-exceptions.md#ops641---confirm-the-case-and-matching-permission)? Follow a ready step through its automatic start or the decision to begin. After an interruption, use the rule to establish whether the work can resume or has to start again. Apply the rule for closing a stage. Suppose one task has [failed or been disabled](30-ops-2---select-work-management-views-and-coordination-method.md#ops211---sota-echoing). Can the stage still close? Establish separately what was done, what result was obtained and which obligations remain. When choosing or combining rules, [compare](52-ops-17---compare-and-refresh-operations-methods.md#ops1741---frame-the-choice-in-operating-terms) the current rule with its alternatives at the same decision, including the effort to apply and maintain each. Keep an adequate current rule among the options. A change of view can leave that rule intact. What choice or grounds for acting would change under a new rule? What must the agent applying it be able to tell apart, and by when? [Can the view supply that evidence in time?](32-ops-4---keep-current-operating-state-recoverable-across-part.md#ops441---pattern-use-unfolding) If the rule leaves a choice, [look for an action that works across all the cases still possible](28-ops-23---connect-operational-reasoning-the-operational-mantr.md#ops234---solution). If none works, or the rule prescribes incompatible actions on the same evidence, change what the agent can observe, move the decision or secure authority for a workable alternative.
6. **Qualify a selected structure when needed.** Use `A.22` when the decision needs a claim about a selected transformation-flow, queue/resource-dependency, commitment, event, case-state, control or other structure. Match the parts and connections shown on a graph or diagram to the work. For example, if a line means two jobs compete for equipment, check the actual equipment each needs and when. To use a calculation for this decision, try varying what the model leaves open while keeping its inputs fixed. Could that change the action, or what you can establish about the structure or the work? If so, seek the missing facts or limit the conclusion to what still holds (`C.29`).
7. **Follow the decision through the proposed or operating arrangement.** When coordination depends on observation and influence, use `C.43` to connect what participants can learn to what they can decide and carry out in time. For a design, start from the operating commitments. [Work back from when the action must take effect](47-ops-13---align-commitments-resources-and-service-outcomes.md#ops1345---observe-early-enough-to-act). For each participant or control system entrusted with a choice, establish what it must know, when it can use the information and how the action can still affect the work. [Test what local action can secure between changes of plan](28-ops-23---connect-operational-reasoning-the-operational-mantr.md#ops2342---what-can-we-leave-to-local-decisions-between-changes-of-plan). Compare a simpler arrangement if it could meet the same commitments. Use `B.2.5` when the proposed means is supervision or when a claim concerns actual supervision. For the latter, establish what information reached the supervisor, what influence reached the work and how the first informed the second. Use `A.22` and `C.30.LCA` for a needed control structure or view, and `C.27.TA`, `C.27` or `A.3.3` for a rate, timing or dynamics claim.
8. **When views must work together, relate them.** State the shared subjects, relevant grain and horizon, state and evidence correspondence, governing commitments, receiving decisions, handoff and update rules. Establish which work is already under way. Match it and any automatic starts to the commitments and resources they affect. For work ready and permitted to start, [check the possible starts together](52-ops-17---compare-and-refresh-operations-methods.md#ops1744---compose-compatible-moves-and-state-the-usable-result) against those claims, the limit on work in progress and the provision for returns. Rank only feasible alternatives. Where Methods coexist, settle which rule governs a disputed permission, order of service, resource or stop. Keep the other rule where it still applies. Reuse a current composition from OPS.17 §4.4. Return unresolved conflicts to whoever has authority to decide them.
9. **Examine a consequential change when its handling is unresolved.** For a new or changed rule or an uncertain correspondence, change an input the rule uses and apply the resulting permitted action or stop. Keep the work already done. What has been discharged or cancelled, and what becomes due again? If a request can be reinstated, check the terms. Does the old deadline or place in line survive? Where a project milestone depends on that request, work back from the milestone through acceptance and delivery to when each contribution would have to be ready. What can the case still use under the applicable rules? Try fitting the remaining work, shared where allowed (OPS.11.2), into the queue as it would then stand, including bookings made in the meantime. Check the resulting delivery dates against each deadline. Before giving away a slot, include every combination of returns you must honour. At each choice, protect the promises in all the situations the chooser still has to allow for (OPS.23 §4). Compare the cost of keeping these links current with checking the orders and bookings afresh while there is time. Reconsider dependent decisions from the state actually reached. Identify the unaffected work and retain its procedure and plan where they still apply. [Trace what survives when an exception expires](30-ops-2---select-work-management-views-and-coordination-method.md#ops252---choose-and-combine-actual-coordination-rules). Reuse a current qualifying replay or operating observation when it already answers this question. Communicate what the next participant can still rely on.
10. **Return the selection.** State the views and coordination Methods to use, the grounds for a material rejection, and any unresolved correspondence or needed input. A sufficient existing selection can finish the decision. Identify revision conditions when the selection will be maintained or reused.

#### OPS.2:4.2 - Carry the Result

Use the current coordination account when adequate. The following content is needed only for the questions and combinations selected above; retain it in a record when the receiving use or governing requirement needs one.

| Result position | Content for the receiving use |
| --- | --- |
| use boundary | Users, decisions, subjects, grains, horizons, and useful stop. |
| viewpoint questions | The planning, recurrence, case-state, aggregate waiting/capacity, control, or other questions that remain current. |
| candidate views | A sufficient existing selection, or the incumbent and plausible alternatives considered. Give the reasons for the choice, any material rejection and any evidence still missing. |
| coordination Methods | The coordination Methods in use or proposed, their conditions, costs, evidence, authority and stopping rules. |
| selected structures | Exact actual structures and direct relations relied on, plus representation and mathematical-lens boundaries. |
| mixed-mode correspondences | Subjects, grains, commitments, state correspondence, handoffs or conditions of coexistence, update and decision rules, any conflicts and stopping conditions. |
| control branch | Actual information, choice, influence and return needed by the operating question; a selected control view and qualified relation, rate or dynamics claims when that stronger use is needed, or the precise missing result. |
| continuation | Any still-needed subject or state-account input; revision conditions for a maintained or reused selection. |

#### OPS.2:4.3 - What Changes in Practice

Choose descriptions and coordination Methods for the decision, then relate those used together through their subjects and commitments. A view can be added, narrowed, or retired without retyping the Work or rebuilding every other view.

### OPS.2:5 - Archetypal Grounding — PumpWorks Mixed Operating Views

#### OPS.2:5.1 - Identify the useful views

`PumpWorks-ControlServiceOps` coordinates several unlike questions:

| Current question | Useful view | Boundary |
| --- | --- | --- |
| How should `FieldIncident-I73` continue after new field evidence? | Case view over the field installation, incident state, commitments, evidence, authority, and permissible next Work. | The ticket is a record; safety and product decisions retain their owners. |
| How is release evidence repeatedly produced and checked? | Process view of the recurring validation Method and its input/result relations. | A process description does not establish that an occurrence happened or conformed. |
| How is a time-bounded provider-platform migration coordinated? | Project and, when several projects are coordinated, programme views of commitments, WorkPlan content, decisions, allocations, and closure. | The plan is not performed Work, adoption, or benefit. |
| How is scarce rig access coordinated across eligible requests? | Queueing view over request membership, order/service relation, waiting, resource access, and policy. | Establish request membership, service order, and resource access for this queueing view; a board column alone does not establish them. |
| Who could intervene before the next release decision? | Relate field observations to action at the installation, then incident reports to dispatch and release supervision where those connections hold. | A diagram alone establishes neither actual feedback nor its timing. |

The views preserve correspondences to `ReleaseCandidate-R42`, `FieldIncident-I73`, `SafetyQuestion-S19`, `ProviderChange-P8`, the test rig, commitments, evidence results, and decisions. The incident case can request a validation-process occurrence; that occurrence can consume rig capacity; its evidence can inform the weekly release decision; a platform-migration project can change provider access. None of these relations makes the views one structure.

The product-control structure has `FieldPumpInstallation-P4` as plant, `FieldTelemetryObserver-O4`, `DeployedController-C17`, and `FieldModeSupervisor-S1` only where their direct relations obtain. The operating-supervision structure has `ReleaseSupervisorTeam-S2` receive operating-state reports and return release, hold, rollback, or permitted-mode constraints to the operating System. [Which of their decisions can wait for the weekly meeting?](58-ops-application-1---app-ops-01-pumpworks-continuing-control.md) If a rig booking would lapse before the team could meet, could the dispatcher protect it under the present instructions? If the dispatcher cannot protect it in time, work back from the lapse to when the team could still intervene. The two approvals in [§5.2](30-ops-2---select-work-management-views-and-coordination-method.md#ops252---choose-and-combine-actual-coordination-rules) alter the order of work for E18. They confer no right to hold the rig. Establish feedback closure, stability, safety or authority separately when the decision relies on such a claim.

#### OPS.2:5.2 - Choose and combine actual coordination rules

In a constructed 09:00–11:00 window, PumpWorks permits at most two active engineering work packages under its existing staffing and recovery policy. By the [local rule](33-ops-5---admit-work-and-limit-starts.md#ops551---pumpworks-controller-service) a package counts from actual start to completion or a documented safe stop. T8 is already running. The incident log inspection I73-D and the older provider-preparation package P8-P are both ready and permitted. Both would need engineer E18. I73 has a field-contact window closing at 11:00, while P8-P can wait until the afternoon without violating a promise. The recurring T8 validation procedure is adequate and remains unchanged.

The incumbent rule starts the oldest ready package when a slot and performer are free. Its virtue is predictable order with little coordination. The incident rule allows a ready package to precede that order when a named response window would otherwise be lost, provided the incident lead authorizes the exception, the resource owner confirms it, displaced work remains feasible and the active limit is respected. These are supplied local rules, not universal properties of either a case view or Kanban.

Using `OPS.17:4.2`–`OPS.17:4.4`, the coordinator compares the two rules at this decision. Starting the noninterruptible two-hour P8-P would remove E18 from the incident's remaining evidence-and-response interval. The incident lead approves the exception and the resource owner confirms that a 13:00 review of P8-P will still allow it to meet its obligation. E18 can start I73-D alongside T8. The decision to protect the field-contact window costs the approval, confirmation and follow-up on the deferred package. Under the combined rules, readiness and permission govern eligibility, the incident exception governs order among eligible packages, the two-package limit still governs starts, and validation controls its own safe completion. No extra active slot is created.

E18 starts I73-D at 09:05 and finishes the log inspection at 09:25. That frees one active slot without closing the case. T8 finishes at 09:30. At 09:40 the missing fixture check arrives, the rig owner and E17 confirm access and E17 starts the newly admitted T9 lab validation.

At 09:50 the field contact becomes unavailable. The exception no longer justifies reserving E18 for live verification. The incident remains a case with a partial diagnostic result, but the live continuation returns for access and permission. The loss of contact neither invalidates the T8 evidence nor stops T9. The coordinator rechecks P8-P now. Releasing E18 from the reservation does not establish that E18 and an active slot are available together for the full two hours. The resource owner confirms only the afternoon review, so the coordinator keeps it (§4.1, steps 8–9). `OPS.5:5.1`, `OPS.6:5.1` and `OPS.7:5.1` develop the admission, observation and commitment decisions for this same constructed matter. They can also be used independently.

Keep the existing validation process where its rule fits. Add the case, queue or commitment relation when it changes the decision or the grounds for relying on it.

Reopen the mode decision when a new subject cannot be related across views, a plan repeatedly fails after new facts, queue policy changes a commitment, a control relation becomes decisive, or maintaining one view costs more than the decision value it supplies.

### OPS.2:6 - Bias-Annotation

| Recurring bias | Likely drift | Repair |
| --- | --- | --- |
| one-true-kind bias | Work is declared inherently project, process, or case. | Recover the question, subject, and selected view; preserve Work identity. |
| tool ontology bias | The tracker schema decides which objects and states exist. | Identify subjects and relations first; treat the schema as representation. |
| hybrid-label bias | “Hybrid” hides missing correspondences and decision rules. | State subject/grain mappings, commitments, coexistence, conflicts, and stops. |
| process-normality bias | Exceptions are forced back into the designed route. | Use a case view when new facts change permissible next Work. |
| project-temporariness bias | Continuing operation is treated as a project deliverable. | Keep the time-bounded change view separate from ongoing service Work. |
| loop-as-method bias | A feedback diagram becomes the whole Operations Method. | Use the conditional FPF control branch and retain the operating decision separately. |

### OPS.2:7 - Conformance Checklist

- [ ] The decision begins with an OPS.1 operating focus and exact viewpoint questions.
- [ ] Work identity is preserved across every selected view.
- [ ] Project, programme, process, case, queueing, and control are selected for questions rather than declared natural Work kinds.
- [ ] Coordination Methods, views, actual structures, diagrams, and tools remain distinct.
- [ ] Selection uses the conditions that distinguish the serious candidates and reuses an adequate current answer.
- [ ] Every mixed-mode use states subject and grain correspondence, commitments, coexistence or handoff, update and decision rules, any conflicts and stopping conditions.
- [ ] For a proposed supervisory arrangement the design shows how information and influence would serve the operating decision. A claim about supervision in use establishes both relations and their coupling for the work in question. Timing and dynamics claims use their applicable methods.
- [ ] A changed case or cross-view probe can expose a failed selection or correspondence.
- [ ] Any material rejection, unresolved gap or needed continuation is explained. A selection maintained or reused includes the conditions for revision.

### OPS.2:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| “Everything is a process.” | Identify changing subjects and ask whether discretionary or constrained case continuation is needed. |
| “Every initiative is a project.” | Separate time-bounded change commitments from recurring and continuing operation. |
| “Case management means no process.” | Retain reusable Methods and recurring subwork while letting subject state govern permissible next Work. |
| “Put all work in one queue.” | Name eligibility, service/resource relation, commitment effects, and the subjects that must remain separate. |
| “Use one integrated model.” | Keep different views where each contributes. Trace what one view describes to its counterparts in the others, in both directions. A case can need several jobs and one job can serve several cases. Connect the facts the decision or its grounds need (§4.1, step 8). |
| “The loop proves control.” | Check what the controller learned and how that information guided the action that reached the work (§4.1, step 7). Establish rates, dynamics, safety and other assurance claims separately. |

### OPS.2:9 - Consequences

The operation can combine familiar practices while preserving the subjects and results each one addresses. Missing correspondences, duplicated state, disagreements between records, stale mappings and the cost of maintaining them can then affect which views to retain.

The cost is maintaining subject and state correspondence where several views are genuinely useful. Some integrations are rejected because the views answer no different question or cannot preserve identity and commitments reliably.

### OPS.2:10 - Rationale

A view earns its place when it supplies information needed for a decision or for a warranted conclusion about it. Project, process, case, queueing, and control descriptions foreground unlike structures, times, and questions. Treating them as views preserves their strengths and avoids a false taxonomy of Work. Explicit mixed-mode rules then make coexistence testable without requiring one universal model.

### OPS.2:11 - SoTA-Echoing

The question is how to coordinate evolving case work with recurring procedures and shared resources. A strong alternative already integrates them. [CMMN 1.1, §4.1 and §5.4.9](https://www.omg.org/spec/CMMN/1.1/PDF) supports runtime case planning, procedural subwork and authorized planning roles. Under [§8.4.2, Tables 8.7–8.8](https://www.omg.org/spec/CMMN/1.1/PDF#page=132), once an entry criterion holds, a task can await manual activation or start automatically. For stage completion, check the `RequiredRule` against [§8.6.3 and Table 8.12](https://www.omg.org/spec/CMMN/1.1/PDF#page=140). Even a required task in state `Failed` or `Disabled` can satisfy that part of the completion criteria. In §4.1, step 5, find out which promised results still need work when the stage closes. An adaptive project arrangement can likewise revise its plan when facts change. Both can already support coordination that changes with the case.

Try the applicable rules together where they govern the same start (§4.1, steps 5 and 8). Can the participants honour them all and still meet the commitments? At PumpWorks (§5.2), such an arrangement can retain T8's procedure while a case manager selects incident diagnosis. If its case file, resource policy and decision rights also settle the shared E18 allocation and preserve the field-contact window, use it unchanged. OPS adds no gain by displaying the same decision in more tools. The remaining question arises when the case manager's chosen action, the queue's oldest-ready rule and the resource owner's active limit produce incompatible starts. Steps 5 and 8 of §4.1 connect to OPS.17 to recover and compose the actual rules. Section 5.2 makes the incident exception govern order without overriding eligibility or increasing the limit. The changed contact condition retires that exception while recurring validation survives.

This synthesis costs rule recovery, agreement on the one disputed decision, mapping of the shared subject and evidence, and maintenance of that correspondence. It can be more expensive than using a capable integrated case model, especially when one owner already maintains all relevant policies. Its conditional gain is avoiding an unsupported cross-view action when those policies were separately governed. Stop adding views when they cannot change the decision or its grounds. Retire a duplicate view when its continued use no longer warrants the cost of keeping it in agreement.

Dynamic Condition Response graphs specify conditions and responses. Where a case rule uses them, [check what is still pending](45-ops-11-2---decide-which-requests-can-share-a-job.md#ops11211---sota-echoing) when a previously excluded step becomes possible again. For the operating case, use applicable domain evidence and establish any required external authority from the arrangements or decisions that grant it. The [Kanban Guide](https://kanbanguides.org/the-kanban-guide/2025.5/) supplies the bounded flow-policy contribution. FPF `C.43` supplies the ordinary control account. `A.22`, `C.29`, `C.30.LCA` and the applicable temporal patterns govern selected structures, mathematical representations and stronger control claims. Reopen when the integrated incumbent already settles the same conflicts more simply, or a new case defeats a relied-on composition rule.

### OPS.2:12 - Relations

- `OPS.1` supplies the operating System, continuing result, commitments, subjects, units, horizon, and any control concern relevant to the decision.
- `C.43` supplies the ordinary control account. `A.22` governs selected structures; `C.29` governs mathematical-lens use; `C.30.LCA`, `B.2.5`, `C.27.TA`, `C.27` and `A.3.3` govern the corresponding view, supervisor, rate, temporal and dynamics claims when needed.
- `OPS.3` receives selected subjects, grains, view correspondences, direct-relation questions, and representation gaps. `OPS.4` receives the selected participant views and their state-correspondence obligations.
- `OPS.5` later consumes the selected coordination form for admission. `OPS.6` later consumes case-state and continuation needs. `OPS.8`–`OPS.11` can use the selected views to answer queue, constraint, capacity and interacting-structure questions.
- Project Management, case management, BPM, Kanban, SRE, and other practices offer candidate coordination Methods. Select a particular Method using its applicability conditions and evidence.

### OPS.2:End
