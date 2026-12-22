## C.24 - Plan Tool or Service Calls for a Fixed Action (C.Agent-Tools-CAL)

> **Type:** Calculus (C)
> **Status:** Stable
> **Normativity:** Normative

**Plain-name.** Plan tool or service calls for a fixed action.

**Intent.** Help a practitioner turn an already fixed action or option into a budgeted call plan, then revise that plan or return a bounded checkpoint without confusing planning with selection or execution.

**Depends on.**

- `A.15` and its planning and Work patterns for Methods, descriptions, plans, performed Work, and attribution;
- `A.15.7` for a situation-responsive next-action decision;
- `C.11` for a fixed choice among a current `OptionSet`;
- `C.2.1` when the relied-on decision or checkpoint needs a persistent episteme;
- `C.18` for candidate-generation records;
- `C.19` for live-pool policy;
- `C.19.1` for a scale-based comparison or waiver;
- `C.16` for measured comparison inputs;
- `OPS.11.1:4.2–4.3` for constructing a route from required contributions and reconciling its resource conditions;
- `G.6` when a call trace must remain replayable;
- `B.3` only when a named assurance use needs one bounded assurance result.

**Coordinates with.** `U.PromiseContent` for service acceptance conditions, `C.28` when a planned call is intended to support a causal use, and `E.17`/`E.24.PUB` when an already obtained result is being published or made available.

### C.24:0 - Use this when

Use `A.15.7` first when ongoing Work still needs the next action to be chosen from current facts within a domain Method. Enter `C.24` only after that action is fixed and tool or service calls must be planned. A call plan is neither the situation-responsive decision nor proof that the chosen action was performed.


Once the action is fixed, **what will the performer still be able to do after each call?** Plan the Methods, order, budget and stopping conditions. Return a `CallPlan` or the result of a route probe (`CheckpointReturn`). Keep generation, selection among open options, execution and scoring with their own Methods.

#### C.24:0.1 - What goes wrong if missed

- a route is scheduled by an opaque heuristic, so its budget use and stop conditions are hidden;
- unresolved choice or pool-policy work is hidden in a plan;
- a route description is mistaken for a Method, a plan for performed Work, or a successful probe for a decision to adopt and execute the route; and
- replanning loses the basis that fixed the action and its conditions.

#### C.24:0.2 - What this buys

- one small, tool-neutral plan that cites the accepted action basis;
- visible budgets, stop conditions, and replan triggers before calls are made;
- recoverable call facts and provenance when later use needs an execution account; and
- a checkpoint explaining whether to probe again, stop or proceed along an applicable route, and who still needs to decide.

**Primary working object.** One `ATC.CallPlan : U.WorkPlan`. Each step selects a `U.Method`. A route description may help locate or constrain that Method, but remains a separate `U.MethodDescription`. Actual calls are dated `U.Work` and remain outside this planning result.

**First useful move.** Recover what fixes the action and its completion conditions. An accepted one-off commission may already name the required result and recipient while leaving the route for the planner to choose. Establish which required results are already available and what still has to be done with them. If a usable result can be delivered as ordered, plan its delivery. If the order requires a fresh performance, include it. Reuse an adequate known route for the remaining work.

Otherwise work backwards to admitted Methods and their inputs, then forwards to delivery (§4.1). Return the order, budget and stopping conditions or identify the missing contribution. Cite a route description where it helps resolve the choice.

**Not this pattern when.** Use `C.11` while fixed-option choice is unresolved, `C.19` while treatment of a live pool is unresolved, `G.5` when the current task is selector-facing result declaration, `A.15.5` for work-entry readiness, and `A.15.1` when the question is what Work actually occurred or which Method it enacted.

#### C.24:0.3 - First-minute questions

1. What fixes the action or option, who can change it, and which choices about the route remain yours?
2. What still has to reach the recipient? Work back to the available inputs and choose the admitted Methods whose results can supply the missing contributions.
3. Who pays for checking the route? What must remain available on each answer, even if the check succeeds?
4. What event stops or replans the route?
5. Is the useful output a plan, a checkpoint, or a return to a neighbouring pattern?

#### C.24:0.4 - First output

The first useful output is one of these:

```text
CallPlan:
  actionBasis:
    commissionedAction?:
      operativeInstructionOrCommitmentRef
      actionAndCompletionConditions
    domainPrescribedAction?:
      methodRef
      prescriptionRef
      prescribedAction
      applicabilityAndStop
      intendedWorkPlanRef?
    situationResponsiveDecisionEpistemeRef?  # A.15.7; only when this plan relies on the retained decision
    fixedOptionChoiceResultRef?               # C.11; only a choose-now result
  objective
  plannedCallsInOrder:
    - methodRef
      methodDescriptionRef?          # only when the route description is needed
      dependsOnPlannedStepRefs?      # only when dependency changes the route
      runWhen?                       # earlier observable condition selecting this call on a branching route
      mayRunInParallelWithStepRefs?  # only when safe parallelism matters
  plannedBudgetEnvelope
  stopOrReplan
  nextPlannedAction
```

Reuse the same `actionBasis` in a checkpoint.

```text
CheckpointReturn:
  actionBasis
  objectiveOrTaskFamily
  testedMethodRefs
  testedMethodDescriptionRefs?
  evidenceRefs
  burnedBudget
  residualBudget
  recommendedNextAction
  commitTrigger
```


Give sufficient grounds for the action and state what happens next in the applicable local field. Keep a binding prescription alongside an order when both matter. Add a constraint from §4.4 only while it applies.

When an instruction, prescription or decision changes, establish what still fixes this action under the governing terms. Another sufficient ground can keep the action fixed. A withdrawal that cancels the work calls for stopping it. If a choice reopens, return it to the holder of the commission, the domain Method, A.15.7 or C.11 as appropriate. A changed live-pool branch returns to C.19.

### C.24:1 - Problem frame

A program, an AI agent or a human planner may arrange calls to instruments, robots, people or services. A planner can choose a route without controlling its adoption or running a single step. Recover a role or assignment when the question depends on it.

When planning, revision, or a call is claimed as precise performed Work, recover each performer's identity through A.13 and let A.15.1 independently admit the dated Work from its performer, Method, interval, and containment facts.

Add the exact A.2.1 assignment reference and F.6 only when the plan or receiving use expressly consumes precise assignment-bound attribution through the same obtaining A.13 assignment; F.6 identifies neither assignment nor performer, and missing or failed F.6 attribution alone leaves the Work intact while its independent A.13/A.15.1 grounds still hold.

### C.24:2 - Problem

We need a tool-neutral way to produce or revise one call plan under explicit budgets and policy while keeping Method, route description, plan, performed Work, service promise, trace representation, the action basis that fixed the action, and any assurance result distinct.

### C.24:3 - Forces

| Force | Tension |
| --- | --- |
| General method vs local shortcut | A scalable approach may improve with data or compute, while a narrow route may be safer or cheaper in the present task. |
| Exploration vs delivery | A bounded probe may reduce uncertainty, while service and cost limits constrain which route can be adopted, whether an earlier conditional adoption applies, and when probing must stop. |
| Assurance vs autonomy | A named high-consequence use may need a bounded assurance result, while ordinary planning should not inherit assurance apparatus. |
| Description vs enactment | A callable route description helps planning, but it is not the Method, plan, call, or evidence of performance. |

### C.24:4 - Solution

#### C.24:4.0 - Local objects and boundaries

- `ATC.CallRouteDescription` is a `U.MethodDescription` whose EntityOfConcern is the selected admitted Method and whose claims explain how that Method is carried out through the route, under A.3.2. When it carries vendor-local route data, it states the vendor or source scheme, exact scheme or API edition, intended use, and selected Method ref before any access details, inputs, outputs, or route limits.
- `ATC.CallPlan` is a `U.WorkPlan` for intended calls. Its steps select Methods and may cite route descriptions.
- `ATC.CheckpointReturn` is a C.2.1 result episteme stating what was tested, the budget used, and which route action follows from a prior decision or is recommended to the holder of the outstanding route decision. The probe itself is dated Work.
- `ATC.CallGraphRef` cites the applicable `G.6` trace representation over actual call Work. The representation records or points to facts; it creates none of them.

`actionBasis` identifies the grounds that fix the action in the present conditions. Use the entries the planning decision relies on.

- `commissionedAction` identifies the operative instruction or commitment, what it requires of the performer, and when the recipient can count the order as fulfilled. Where the terms depend on acceptance or delegated authority, establish those facts. A recipient can commission a fixed result while leaving selection of the Methods to the planner.

- `domainPrescribedAction` identifies the applicable domain Method, the exact prescription and its required action, applicability and stop conditions. An optional intended WorkPlan may carry that intention; it establishes neither authority nor permission. No decision wrapper or ongoing Work is required for this branch.
- `situationResponsiveDecisionEpistemeRef` refers to an episteme identified under C.2.1 because the plan relies on an A.15.7 decision. It states the selected action, deciding System, current fact on which the choice depends, relevant Method limit and applicable stop or feedback condition. Preserve who will act or which choice of performer the decision leaves open.
- `fixedOptionChoiceResultRef` refers to a C.11 `ChoiceResult` whose result is `choose now`.

Consuming either decision result here preserves its existing result kind.

There is no catch-all `ATC.PolicyRef`. When a constraint branch is current, cite its object: C.19 `PoolPolicyResult` or `EmitterPolicy`, a C.19.1 probe, comparison, local-policy, or waiver result, or a domain constraint whose kind and defining pattern are named. The plan retains applicable time, compute, cost and risk ceilings and its stop or replan conditions.

#### C.24:4.1 - Owned planning operations

C.24 owns only planning and replanning:

```text
planCalls(
  actionBasis,
  objective,
  admittedMethodRefs,
  routeDescriptionRefs?,
  budget
) -> CallPlan

revisePlan(
  currentCallPlanRef,
  checkpointOrSignalRefs,
  residualBudget
) -> CallPlan | CheckpointReturn | neighborExit
```

Select admitted Methods (A.3.1). An instruction, prescription or decision can fix the action (§4.0) without settling who may perform it. If allocation is open, find the first call that depends on it and any earlier deadline to arrange access. Can the allocator still secure a qualified, authorized performer? Settle a choice due now or identify what blocks it.

C.18 candidates and C.19 pool treatment can inform the choice. Use the selected evaluation Method for comparison and C.19.1 for a scale preference. Only `choose now` among C.11 results fixes an option here. For execution and replay see ATC-5.

To construct the route, use the backward construction and forward check in `OPS.11.1:4.2–4.3` for this fixed action:

1. **Recover usable contributions.** Read the available Methods and any needed route descriptions for the results they supply, required inputs, preconditions, relevant effects and limits. Resolve missing interface meaning from the maintained description or provider. Begin with the action's receiving completion conditions.
2. **Work backwards from the required result.** Establish what must hold for the recipient, including conditions that several services must provide together. Choose admitted Methods for the required contributions. For a missing input, trace it to an available source or a qualified supplying Method. For concurrent provision, establish whether all necessary contributions can be available together for the required interval. If a contribution cannot be supplied, return that particular gap rather than adding an ungrounded call.
3. **Check forwards from the available inputs.** Follow a proposed output to the operation that uses it, and follow jointly required contributions to the condition they establish. Check consequential units, scope, access, timing and other use conditions. Reconcile shared resources and applicable budget. Elapsed time is not the sum of resource expenditure when calls overlap. Reuse established interface and performance bounds where adequate. Check whether the proposed calls and their connections supply the entire result promised to the recipient. If a call only prepares the input for delivery or acceptance, include the work still needed and its time and entry conditions in the plan.
4. **Return the route or the unresolved question.** Give the order, including safe parallelism, the results needed at each handover, shared resources and stop or replan conditions. If this route fails, try another available source or order. How far does the obstacle reach? Rule out the action only if the grounds cover the alternatives. If the action changes, apply §0.4.

**Work back through a check.** What will the authorized chooser know before the next commitment? Group cases by that information, including silence or delay. For a guarantee, find a continuation the chooser can select for the whole group. It may branch again when a later observation permits. Test it in the state the check will leave in each case (C.40.JF:4.3–4.4). Repeat at earlier choices with one common preparation until the answers diverge (C.43:4.3). A permitted stop can protect equipment while leaving the order unfilled. If observing or interrupting competes with doing the work, try moving the observation, saving its result or changing who responds (C.44:4.4).

**What must I observe before it is lost?** For example, read a label before a wash removes it. For a finite set of required one-off checks, draw an arrow from each check to every other one that would make it impossible. Include other fixed precedence requirements. Suppose these are the only restrictions, each check stays possible until a blocking action, and the observations remain usable together. Put any check with no incoming arrow next on the plan. Remove it and its arrows and repeat. If checks remain and none can come first, following predecessors must reach a cycle. No order works. Change the tests or means. If the order exists, also check what must survive for delivery. No permutation can deliver an intact specimen after a destructive test on that sole specimen.

**How much must be free before the call?** For one stock of interchangeable units, suppose calls run in sequence. A call requires `h` initially free units to cover its peak and leaves `d` unavailable throughout the remaining work, `0 ≤ d ≤ h`. More free units cannot hurt. If the rest needs `k` free units, start with

`max(h, d + k)`.

The first term lets the call run. The second leaves at least `k` after release. Work back from the last call, including delivery. For alternative outcomes of one plan take the largest requirement, pairing each outcome's depletion with its own remaining work. Exact needs give a minimum for that plan. Safe upper bounds give sufficient provision. Falling short of a bound can leave feasibility open.

For example, a diagnostic needs eight free blocks and retains one for its report. A smaller diagnostic needs five and retains four. Both give the same usable answer. If a repair needs five more blocks, the routes need eight and nine respectively. With eight free, only the first works. For a repair needing one, the requirements are eight and five. **A lower diagnostic peak can leave less room for repair when more capacity stays occupied.** To compare substitutes across many repairs, use the two extremes in C.25:18.2.

**Can you change the order?** If all calls are required, independent and freely reorderable with fixed pairs, put the largest release `h − d` first, then the next largest. To see why, take adjacent calls A and B. Let A release more. Putting A last needs at least both depletions plus A's release. Putting A first needs at most that amount and leaves the same stock afterwards. Swapping inverted neighbours therefore justifies one sort. This shortcut does not apply across dependencies, overlapping calls or changes to the subject that alter later requirements. Reconstruct the feasible continuations there.


#### C.24:4.2 - Bounded scout or probe cycle

First try the interface description, provider or existing observations. **Before spending the enactment budget**, compare going ahead with the continuations the scout could actually open (§4.1, C.11:4.2.2). Include obtaining the answer, interpreting it, any adoption decision and what the test consumes or changes. Reserve mandatory checks. For an optional check, specify what finding could change the route and whether that gain warrants the cost and risk (C.11.DUA:4.2). Where testing consumes the last usable specimen, can the operation on the specimen itself supply the reading?

- If another probe could still change which option survives the `OptionSet`, the budget remains a C.11 probe budget and planning returns there.
- If changed live facts or domain-Method limits could change an A.15.7 action, return there instead.
- If a commission or prescription ceases to apply, establish whether the action still has a sufficient basis. When it reopens, return to its responsible holder before committing further resources.
- If the action or option remains fixed and only route shape or rollout order is uncertain, the probe uses enactment budget and its checkpoint belongs here.

A `commitTrigger` names the condition for using a specified plan. If the holder reserved adoption, return the evidence and recommendation for that decision. If the holder adopted a conditional route earlier, check that the decision remains in force and all conditions hold. State which applies. Establish permission at work entry. Apply E.16-S1.A where autonomy limits govern.

**When a call gets cheaper**, price the same routes again. Then ask who could change what gets computed, kept or requested. Suppose the repair in §4.1 needs only the verdict and a full report is due afterwards. If the five-block test keeps one block until the repair frees its five and regeneration then needs five free blocks, six initially free blocks suffice, down from nine. Include the extra cost and delay. Can the performer obtain the inputs, version, state and rights to recover the required content? A fresh run can give a useful new answer while leaving what happened in the original run unknown.

If a new Method is needed, return for development and admission (C.40:4.2, A.3.1). Give the developer the rejected route and what ruled it out. Reuse recorded answers under a new order where their validity carries over. Obtain missing grounds where the old order stopped early or the new one changes what is observed.

#### C.24:4.3 - Planning laws

**ATC-1 — Plan the call, not the app.** A plan step selects a Method. A route description, endpoint, service promise, trace row, or response does not become that Method or an actual call.

**ATC-2 — Use the C.19.1 probe.** Plan under the task, budget and guards when no scale claim or generality policy applies. Otherwise establish which scale conclusions are supported, what policy governs the choice and what further comparison or audit the decision requires (C.19.1 §0.4).

A completed comparison of usable responses over the receiving budget range, with uncertainty and applicable floors, may then warrant a bounded preference or `no scale-based preference`. A larger slope alone is insufficient; a generality tie-break needs its separate policy basis.

Keep a `BLP-waiver` separate: it is used only when a declared generality preference would otherwise decide the use, and it records rationale, the admitted review System, the direct waiver-review responsibility or missing governor, and expiry or review.

If comparable evidence is absent, stop the empirical preference; do not invent a slope vector or treat a waiver as evidence.

**ATC-3 — Protect the continuation.** State the ceilings and safety conditions. Before an irreversible call check what it could consume and what must remain. Hold or replan when required grounds are missing. If a limit is breached, stop or replan under the applicable safety rules. Account for actual use at the checkpoint or in the Work record.

**ATC-4 — Keep live-pool exploration declared.** Cite a C.19 `PoolPolicyResult` only while treatment of that still-live pool constrains this plan. Cite its exact `EmitterPolicy` only when the plan uses that profile; then record `explore_share`, including `0` when the current profile explicitly plans none. Do not fabricate either ref after the fixed action or option has made pool treatment irrelevant, and do not silently turn illumination or novelty telemetry into a decision criterion.

**ATC-5 — Follow an answer into use.** For a claim of execution establish the dated call, performer, enacted Method, interval and containing System (A.15.1). To establish use, follow the answer. Who chose the test, representation and rule? Who implemented it in the tool? What ran where? Which answer reached the decision in time? Who applied the rule, assigned the action and carried it out? A controller can use a reading and keep its setting. A disconnected input can leave the same setting. Check the active input path and the rule actually applied. For replay retain the relevant plan, budget change, permitted inputs and outputs, description edition and G.6 trace reference. A trace alone cannot establish these facts.

**ATC-6 — Add assurance only for a named use.** When a planning or rollout decision depends on assurance, name the target claim and use, then cite the B.3 result with its basis, disposition, limits, and reopen condition. No policy label or confidence level substitutes for that result.

**ATC-7 — Bind vendor routes to the selected Method.** Use the edition-specific description in §4.0. If there is an executable adapter, distinguish it from its Method, description, implementing System and any performed Work. A profile, adapter or F.9 Bridge cannot supply the binding. Cite a Bridge only where its relation obtains.

#### C.24:4.4 - Policy and comparison branches

Add only the branch that still constrains this plan:

```text
CallPlan optional branch fields:
  poolPolicyResultRef?             # C.19; only while live-pool treatment still matters
  emitterPolicyRef?                # C.19; only when this exact versioned profile is used
  scaleClaimProbeResultRef?        # C.19.1 conclusions
  scaleComparisonResultRef?        # only when the probe selected a bounded comparison
  scaleAuditResultRef?             # only when the probe selected a full Scale-Audit
  blpLocalPolicyRef?               # C.19.1 local policy or analogy, not empirical evidence
  blpWaiverRef?                    # separate from the comparison result
  explore_share?                   # only with the applicable C.19 branch
  risk_bound
  cost_ceiling
  time_ceiling
  stop_conditions
  tie_breakers?
  comparison_tolerances?
  assuranceResultRef?              # only for a named assurance use
```

Each comparison tolerance names its characteristic, bearer, scale, evidence basis, and window. Graduation, rollout, or widening uses a condition defined by the cited result or direct domain pattern.

Plan-local ceilings and stop conditions need no policy object. If another domain constraint is current, give its field the result-kind name and cite its defining pattern; do not put it in a catch-all constraint ref.

When a condition relies on assurance, cite the exact B.3 result and its supported scope; no universal assurance level is inherited from C.19.

#### C.24:4.5 - Causal action-use field

Add the causal field only for a named causal use in which the planned calls are intended to observe, intervene, collect counterfactual-rung evidence, simulate for a causal claim, condition a counterfactual policy, or evaluate a policy causally:

```text
CallPlan.causalActionUseSpec?:
  causalUseQuestionRef: CausalUseQuestionRef
  targetCausalityLadderRung: CausalityLadderRung
  causalUseClaimKind: CausalUseClaimKind
  causalActionPolicyClass?: CausalActionPolicyClass
  causalEvidenceDesignRef?
  causalSupportComponentRefs?
  causalUseSupportResultRef?: CausalUseSupportResultRef
  supportedUse
  unsupportedUse
```

The field states the planned causal use and any support already consumed. It does not estimate an effect, prove identification, certify fairness, or turn simulation output into realized counterfactual evidence. Use `C.28` for those support questions.

#### C.24:4.6 - Public quick card

*What fixes the action? → What has to reach whom? → Which admitted Methods can supply it together? → What must still be available after each call? → Who can use the answer, proceed, replan or stop?*

An existing plan in ordinary prose can suffice. Include material dependencies, concurrency, budgets, guards and the next action. Bind a route description under ATC-7 when needed. Add policy, assurance, causal-use or provenance references only for the uses in §§4.3–4.5.

#### C.24:4.7 - Closure and worked cases

Close as a `CallPlan` when route order and budgeted enactment are the current question. After a bounded route probe, state in the `CheckpointReturn` whether to probe again, stop, use a previously adopted route whose conditions now hold, or seek the still-required adoption decision. When the action reopens, return to the commission or the corresponding domain prescription, A.15.7 or C.11 decision. Use the applicable neighbouring pattern when pool treatment, selector declaration, readiness, execution or publication becomes the question.

**Domain-prescribed action before Work.**

In a constructed catalogue-maintenance case, CatalogueMethod_3 requires rebuilding a digest when the catalogue’s source checksum changes. That condition is established; no choice of action remains and the rebuild has not begun. Plan the two admitted Methods directly:

```text
CallPlan:
  actionBasis:
    domainPrescribedAction:
      methodRef = CatalogueMethod_3
      prescriptionRef = catalogue_method_v3#changed-source-digest
      prescribedAction = rebuild_digest
      applicabilityAndStop = changed_source_checksum; stop_if_input_version_changes
  objective = digest_for_the_fixed_catalogue_version
  plannedCallsInOrder = [ReadCatalogueMethod_2, BuildDigestMethod_4]
  plannedBudgetEnvelope = {time<=10_minutes, cost<=catalogue_budget, risk<=read_and_derived_file_only}
  stopOrReplan = input_version_changes_or_next_call_cannot_be_kept_within_budget
  nextPlannedAction = confirm_required_entry_permission_then_run_read
```

The prescription fixes the action, while work-entry permission remains separate. If a permitted route probe is needed, its CheckpointReturn retains this same domainPrescribedAction branch and states the tested Methods, findings, spent/residual budget and next action. A changed prescription or input condition reopens the domain basis. Neither form invents an A.15.7 decision or completed Work.

**A.15.7 decision into a known route.**

During ongoing repository-repair Work, changed source facts make `produce_patch_and_verify` the next action under the current repair Method. Using the steering Method in A.15.7, the responsible maintainer makes that decision. The retained decision names the repair agent as intended performer, the changed-source fact, and test failure as the stop and feedback condition. Because the call plan relies on the decision later, the team retains it in one episteme identified under C.2.1. The episteme describes the situation-responsive decision; it is not a C.11 `ChoiceResult`.

```text
CallPlan:
  actionBasis:
    situationResponsiveDecisionEpistemeRef = patch_action_decision_17
  objective = produce_patch_and_verify
  plannedCallsInOrder =
    - methodRef = InspectRepositoryMethod_4
      methodDescriptionRef = inspect_repo_route_v3
    - methodRef = EditCandidateMethod_2
      methodDescriptionRef = edit_candidate_route_v2
    - methodRef = TargetedTestMethod_7
      methodDescriptionRef = targeted_tests_route_v5
  plannedBudgetEnvelope = {time<=45_minutes, compute<=x2, cost<=y2, risk<=r2}
  stopOrReplan = first_targeted_test_failure_or_loss_of_budget_cover
  nextPlannedAction = check_entry_permission_before_inspection
```

If the repair agent runs the tests and the maintainer reads the failure and orders a change, establish those contributions separately (ATC-5).


**Constructing a route from a fixed result.**

The team has accepted a one-off order to deliver this week's report and obtain the recipient's acceptance. That commission fixes the action. The team selects how to carry it out. The maintained interface specifies the timestamp unit, the recipient's week boundary and time zone, and the required report format. Four admitted Methods extract the rows, convert their timestamps, aggregate by week, and render a conforming report. For the specified input size and one sequential performer, they take at most 2, 3, 4 and 1 minutes respectively, including setup and handovers. The team has 12 minutes.

Work backwards from acceptance. The four calls prepare the report in at most 10 minutes. Their outputs establish that it can be ready to send. The recipient also provides an admitted submission Method. Under its stated conditions it delivers a conforming report and returns the recipient's acceptance within 2 minutes including any preparation and handovers. The intended performer has access, the receiver is available for the full interval, and the prepared report meets its entry conditions. The five-call plan therefore fits the 12-minute budget. The time bound warrants adopting the plan under the stated conditions. To close the actual job by its deadline, establish when this recipient accepted this report. Acceptance after the deadline means the commissioned job finished late. Delivery itself may have been on time. An undated acceptance can establish receipt and acceptance while leaving timeliness open.

If the export already supplies compatible timestamps, the remaining calls fit in 9 minutes. If the submission service promises only to queue the file within 2 minutes, the team can promise timely submission on that basis. A deadline for recipient acceptance still depends on what happens after queuing.

If the timestamp unit or week boundary is missing, recover that interface or receiving condition from its authoritative source. The magnitude of sample numbers does not establish a unit. A changed report requirement returns to the action basis before replanning.

**Unfamiliar route.**

In this constructed repair case, `ci_route_choice_09` fixes the action: produce a candidate patch and run the targeted tests. The proposed `ci_patch_plan_09` orders `EditCandidateMethod_2` and `TargetedTestMethod_7`, has an upper duration bound of 25 minutes, and stops for replanning if the reproduction changes or the tests fail twice. Adoption here requires a supported guarantee that the repair fits the enactment time left after route probing.

Before adopting that plan, the maintainer probes whether the failure can be reproduced reliably enough to guide the patch. For this case, `MinimalReproductionMethod_5` requires the same failure in two consecutive runs on the fixed repository revision, with the trace and reproduction evidence collected on that revision. One such run has completed. The enactment budget covers both this route probing and the planned repair.

```text
CheckpointReturn:
  actionBasis:
    fixedOptionChoiceResultRef = ci_route_choice_09
  objectiveOrTaskFamily = unfamiliar_ci_failure
  testedMethodRefs = [LogTraceMethod_2, MinimalReproductionMethod_5]
  evidenceRefs = [trace_result_1, reproduction_result_1]
  burnedBudget = 15_minutes
  residualBudget = 30_minutes
  recommendedNextAction = check_remaining_cover_before_deciding_on_repeat
  commitTrigger = stable_reproduction_and_current_evidence_for_maintainer_review
```

**Before the repeat**, check whether a route needing no repeat could already do the job. For this one reserve 25 minutes for the repair. Can the maintainer arrange the repeat, evidence check, decision and entry within the other five? A bound of three minutes for all four leaves at least 27. If the repeat alone takes six, even an immediate decision leaves at most 24. Seek a tighter bound for the whole route, another qualified route or an authorized budget change. Otherwise stop. If the repeat might fail, account for that branch too before promising completion.

**After the repeat**, use actual remaining time. Stable reproduction with current evidence lets the maintainer consider adoption subject to time, safety and assurance. The repair agent still needs entry permission.

**Two vendor routes with one token.**

Vendor A and Vendor B both publish a route called `search`. `vendor_a_search_v2` states scheme `VendorA API`, edition `2026-07`, intended use `repository text search`, and selected Method `RepositoryTextSearchMethod_3`. `vendor_b_search_v5` states scheme `VendorB agent tools`, edition `2026-08`, intended use `web source retrieval`, and selected Method `WebSourceRetrievalMethod_8`. The shared token identifies neither binding; the description fields do. An executable adapter, if used, remains distinct from the Method it implements, and its execution remains separate Work.

**Scale comparison, when current.**

The cheap C.19.1 probe for `BatchSearchMethod_3` and `IndexedSearchMethod_6` returns `bounded scale comparison` for the same repository-search task and `10k–100k files` window. Suppose time and missed-match rate are the objectives and cost is a ceiling. Within budget, the index is faster with no higher missed-match rate. To prefer it throughout that window, establish that dominance with uncertainty allowed across the window. Results of `repo_search_benchmark_12` at selected sizes alone can leave intermediate sizes open.

If the evidence for one Method covers only small text files and the evidence for the other covers only large mixed repositories, the task difference leaves their relative performance on the receiving workload open. Return `no scale-based preference`. A tie-break written for established equivalent performance does not apply to that finding. The project can use a local policy that covers the actual case or seek a waiver when overriding a preference that would otherwise decide the use.

**Near misses.** A route label with no recovered Method remains probe material. A plan with no Work is still intent. A trace row does not prove performer, assignment, Method, or service acceptance. If the holder reserved a fresh decision, a satisfied `commitTrigger` still leaves adoption open. A standing conditional adoption can already settle the route when its terms hold.

**Transfer examples.** The same result shape works for research assistance, program repair, and lab automation. The Methods and safety conditions differ; the plan/checkpoint boundary does not.

### C.24:6 - Bias-Annotation

Keep notation and vendors out of the conceptual contract. Do not average unlike scales. Do not let a route description, plan, trace, response, or confidence label stand in for a Method, performed Work, evidence result, or assurance result.

### C.24:7 - Conformance Checklist

1. What fixes the action now (§4.0)? Who can adopt the route, has that happened, and what permissions are still needed? A commission or prescription can fix the action while leaving adoption of the route open.
2. Can the selected admitted Methods together deliver the promised result? Keep route descriptions separate. C.18 candidates and C.19 pool results confer no admission.
3. Does each branch preserve the means for its continuation within the stated budgets and safety limits? Identify stop and replan conditions.
4. Can the chooser select that branch with information available at the decision?
5. A scale branch cites the C.19.1 probe conclusions, then any selected comparison or Scale-Audit result; a `BLP-waiver` remains separate from evidence.
6. Every vendor-bound `ATC.CallRouteDescription` identifies source scheme, exact edition, intended use, and selected Method; an arbitrary profile, adapter, or Bridge cannot substitute.
7. Each current policy or constraint ref resolves to its C.19, C.19.1, B.3, or domain-defined object; a plan with no such branch remains valid.
8. A `CheckpointReturn` states tested Methods, evidence, burned and residual budget, next action, and commit trigger.
9. For claims of execution, receipt or use, are the corresponding grounds available (ATC-5), including those for replay if needed?
10. A causal action-use branch uses the current C.28 question, support-component, and support-result contract and grants no downstream authority.
11. The ordinary quick path remains readable without ontology or assurance apparatus.

### C.24:8 - Common Anti-Patterns and How to Avoid Them

- **Planning the whole tool lifecycle.** Keep candidate generation, selection, execution, scoring, and publication outside C.24.
- **Route description as Method.** Recover the Method or keep the route in probe state.
- **Plan as execution.** Put actual burn and call facts in Work-side results and the trace.
- **BLP slogan as comparison.** Use C.19.1's probe and any selected comparison; keep a waiver separate or return no scale claim or no scale-based preference.
- **Catch-all policy or profile ref.** Cite the PoolPolicyResult, EmitterPolicy, C.19.1 result, B.3 result, or domain-defined constraint, or omit the branch.
- **Confidence threshold as assurance.** Use a direct condition and cite B.3 only for a named assurance use.
- **Executable adaptation by implication.** Store the binding in a route description; identify any executable adaptation independently.
- **Successful probe as commitment.** Identify who could adopt the route and what their terms require. A reserved decision remains to be made. Prior conditional adoption can settle the route when its conditions hold. Establish permission to perform the calls at work entry.

### C.24:9 - Consequences

Tool use becomes inspectable before execution: the result shows what fixed the action or option and which route choices remained with the planner, which Methods are planned, what budget is reserved, and what changes the route. Identical vendor tokens remain distinguishable by source scheme, edition, intended use, and selected Method. The cost is explicit Method grounding and branch-specific constraint refs. Heavy assurance, causal, or scale-comparison records appear only when their use justifies them.

### C.24:10 - Rationale and current practice

The planning comparisons below date from August 2026. Revisit them when evidence changes which route, feedback or replanning work is worthwhile. For the stock calculation, compare the following analytical results.

| Contribution | Adopted, adapted, or rejected move | Boundary and trade-off |
| --- | --- | --- |
| [Hoffmann, Das and Weng, resource analysis](https://www.cs.cmu.edu/~janh/papers/HoffmannDW17.pdf#page=5) and [Gottschau et al., budget and return](https://arxiv.org/pdf/1905.13740#page=5) | Adapt sequential composition and ordering to what must remain after a call (§4.1). | The sorting argument here covers freely reorderable calls with nonnegative depletion. The chooser still needs a route compatible with the observations. |
| ToolPlanner, EMNLP 2024, [ToolPlanner: A Tool Augmented LLM for Multi Granularity Instructions with Path Planning and Feedback](https://aclanthology.org/2024.emnlp-main.1018/) | **Adopt:** keep path planning, feedback, and replanning explicit instead of hiding them inside one call loop. | The gain is replayable route revision; the cost is a plan object. The LLM benchmark does not define universal FPF objects. |
| PlanningArena, ACL 2025, [PlanningArena: A Modular Benchmark for Multidimensional Evaluation of Planning and Tool Learning](https://aclanthology.org/2025.acl-long.1499/) | **Adapt:** check tool selection, reasoning, user-input interpretation, and execution-relevant constraints separately instead of treating one aggregate score as plan quality. | Its scenarios do not set universal weights or safety limits. C.24 keeps only the dimensions that change this plan or checkpoint. |
| IBM Research, ECAI 2025, [From Grounding to Planning: Benchmarking Bottlenecks in Web Agents](https://research.ibm.com/publications/from-grounding-to-planning-benchmarking-bottlenecks-in-web-agents) | **Retain:** keep route grounding distinct from plan quality, but reject the claim that planning is always the dominant bottleneck. | This preserves a cheap diagnostic split without hard-coding a web-agent bottleneck order. |
| Aghzal et al., 2026 preprint, [Why Do LLM-based Web Agents Fail? A Hierarchical Planning Perspective](https://arxiv.org/abs/2603.14248) | **Adopt:** separate high-level planning, low-level execution, and replanning; a sound plan does not excuse failed grounding or adaptive control. | The result makes the IBM split conditional. It does not make every web-agent layer mandatory in a known fixed route. |
| DeepPlanning, ACL 2026, [DeepPlanning: Benchmarking Long-Horizon Agentic Planning with Verifiable Constraints](https://aclanthology.org/2026.acl-long.335/) | **Adapt:** retain global budgets, dependencies, or safe parallelism when material, and use the bounded scout and checkpoint cycle for information needed before commitment. | Long-horizon benchmarks expose degradation and efficiency trade-offs, but their task schemas do not belong in every ordinary call plan. |
| `C.19.1` current scale-comparison sources and method | **Adopt conditionally:** use Bitter-Lesson pressure only with the probe and a named bearer, scale window, evidence, cost, safety, and uncertainty. | Generality is not a winner by label; local policy and waiver stay separate from empirical comparison. |

These contributions distinguish route grounding, plan quality, execution and replanning. Keep only fields that change the route, stop, reliance or replay. Reconsider the plan when new knowledge changes one of those decisions; another benchmark alone need not change an adequate plan.

### C.24:12 - Relations

- `A.3.1` supplies admitted Method identity; neither decision branch admits a Method merely by selecting an action.
- The steering Method in `A.15.7` is used to reach the situation-responsive decision cited through `situationResponsiveDecisionEpistemeRef`; when this plan relies on the decision, its episteme has the identity conditions defined in C.2.1.
- A C.11 `ChoiceResult` whose result is `choose now` is cited through `fixedOptionChoiceResultRef`.
- `C.18` supplies generated candidate or front material, and `C.19` supplies `PoolPolicyResult` or `EmitterPolicy` only when live-pool treatment still constrains the plan. Neither admits a Method.
- `C.19.1` supplies the scale-claim probe, any selected comparison or Scale-Audit result, and any separate local policy or `BLP-waiver`.
- `A.15`, `A.15.1`, `A.15.2`, `A.2.1`, and `F.6` keep Method, description, plan, Work, performer, and attribution distinct.
- `G.6` supplies the trace representation cited by `ATC.CallGraphRef`.
- `B.3` supplies one bounded assurance result only when a named assurance use is current.
- `C.28` supplies causal-use support when the plan is used for causal evidence, intervention, policy, fairness, or counterfactual work.
- `C.27` evaluates temporal claims about speed, narrowing, recovery, or stop/replan rate. More calls or faster narrowing is not success by itself.
- `E.23` may use C.24 plans and checkpoints inside improvement Work; C.24 does not restate the improvement loop.
- `E.10.MOVE`, `E.11.PUR`, and `A.15.5` recover project moves, pattern-use recommendations, and work-entry readiness when those questions are not plan-local.

### C.24:End
