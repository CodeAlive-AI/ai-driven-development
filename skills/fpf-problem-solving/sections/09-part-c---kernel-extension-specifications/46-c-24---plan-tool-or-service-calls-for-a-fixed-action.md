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


Once the action is fixed, **what can you still do after each call?** Plan the Methods, their order, budget and stopping conditions. Return a `CallPlan` or the result of a route probe (`CheckpointReturn`). If the price of a call changes, [which other routes become possible](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c2442---bounded-scout-or-probe-cycle)?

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

Give the plan or the result of a bounded probe below. If you cannot yet give either, state what is missing or which decision has reopened (§4.1).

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

C.24 covers planning and replanning. The signatures below describe successful returns. If no route is established, report the obstacle and its reach (step 4).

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

**Who needs to know while the route can still change?** Trace what proposing, reserving and calling would each commit, including capacity other work would lose. Bring the consequences back to the planner and to anyone whose earlier choice is needed ([C.43 §4.1.1](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality)). If their response changes the route or another commitment, work out the consequences again from what is now committed. Keep this projection available for comparison with what happens. A report of execution needs the grounds in ATC-5.

**Work back through a check.** What will the authorized chooser know before the next commitment? Group cases by that information, including silence or delay. For a guarantee, find a continuation the chooser can select for the whole group. It may branch again when a later observation permits. Test it in the state the check will leave in each case (C.40.JF:4.3–4.4). Work back to the preparation needed before the answers arrive (C.43:4.3). Then follow the calls forward again. At each handover bring together all the cases that still look alike to the next chooser, even if earlier callers could tell them apart. Can that chooser get what they need and make the same justified choice throughout each such group? Where decisions depend on one another, [try the choices together](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence). A permitted stop can protect equipment while leaving the order unfilled. If observing or interrupting competes with doing the work, try moving the observation, saving its result or changing who responds (C.44:4.4).

For a serial route with time `T` left, pair the time to get and act on each possible reply with the time its continuation requires. Include review, permission and entry exactly once. Each pair must fit in `T`. A uniform allowance for the check and decision is `T` less a sufficient bound on the remaining work across replies. Exceeding that allowance can still fit when the slower replies leave less work. Use the joint bounds before rejecting the route. If a reply can fail to arrive, derive when to stop waiting from the time needed to act without it.

**What must I observe before it is lost?** For a finite set of required one-off checks, draw an arrow from each check to every other one that would make it impossible. Add fixed precedence requirements. Suppose these are the only restrictions. Each check stays possible until a blocking action and the results remain usable together. Put any check with no incoming arrow next. Remove it and its arrows and repeat. If checks remain but none can come first, following predecessors must reach a cycle. No order works. Change the tests or means. Also check what must survive for delivery. If every permitted order destroys it, change the route or [revisit what was commissioned](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c245---archetypal-grounding).

**How much must be free before the call?** For one stock of interchangeable units, suppose calls run in sequence. A call requires `h` initially free units to cover its peak and leaves `d` unavailable throughout the remaining work, `0 ≤ d ≤ h`. More free units cannot hurt. If the rest needs `k` free units, start with

`max(h, d + k)`.

The first term lets the call run. The second leaves at least `k` after release. Work back from the last call, including delivery. For alternative outcomes of one plan take the largest requirement, pairing each outcome's depletion with its own remaining work. Exact needs give a minimum for that plan. Safe upper bounds give sufficient provision. Falling short of a bound can leave feasibility open.

**Which call leaves room for the next?** A lower peak can cost more overall if more remains in use. Check the two terms above. To compare substitutes over a range of continuations, [find the extremes that can decide the comparison](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c25182---narrow-slice-versus-whole-family). If the peak is manageable but retention rules out the route, [what could we recover later](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c2442---bounded-scout-or-probe-cycle)?

**Can you change the order?** If all calls are required, independent and freely reorderable with fixed pairs, put the largest release `h − d` first, then the next largest. To see why, take adjacent calls A and B. Let A release more. Putting A last needs at least both depletions plus A's release. Putting A first needs at most that amount and leaves the same stock afterwards. Swapping inverted neighbours therefore justifies one sort. This shortcut does not apply across dependencies, overlapping calls or changes to the subject that alter later requirements. Reconstruct the feasible continuations there.


#### C.24:4.2 - Bounded scout or probe cycle

First try the interface description, provider or existing observations. **Before spending the enactment budget**, compare going ahead with the continuations the probe could open (§4.1, C.11:4.2.2). Include interpretation, adoption and what the probe consumes or changes. Could the operation itself supply the observation? Reserve mandatory checks. For an optional check, what finding could change the route, its warranted use or the grounds you can give for it? Would the gain [justify the cost and risk](24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua42---compare-attainable-inquiry-with-its-receiving-value)?

- If another probe could still change which option survives the `OptionSet`, the budget remains a C.11 probe budget and planning returns there.
- If changed live facts or domain-Method limits could change an A.15.7 action, return there instead.
- If a commission or prescription ceases to apply, establish whether the action still has a sufficient basis. When it reopens, return to its responsible holder before committing further resources.
- If the action or option remains fixed and the uncertainty concerns the route, rollout order or grounds for using that route, the probe uses enactment budget and its checkpoint belongs here.

What changes when the `commitTrigger` is met? Identify the proposed plan and who can adopt it. If the decision holder reserved adoption, meeting the trigger brings the plan to them for a decision. Return the evidence and recommendation. If a prior decision adopted the route conditionally, check that the decision still applies and its conditions hold. In both cases account for the budget spent and what remains. State which decision, if any, is still due. For bounded specialization scouting under E.16-S1.A, establish the explicit checkpoint decision through the declared guard or override path before leaving the probe state. A prior choice of route can leave this decision outstanding. Apply the autonomy limits in force. Establish permission at work entry.

**When a call gets cheaper**, price the same routes again. Then ask who can change what is requested, computed, retained or repeated. Which possibilities were set aside because the call cost too much? Reconsider them even if the current plan still works. Hold the commissioned result fixed. Take a proposed change to that result back to whoever can authorise it.

**How cheap would the call have to be?** For a fixed plan and a single price per call, subtract all other costs from the budget on each possible course of execution. Divide the remainder by the number of chargeable calls on that course. For a guarantee meet every such limit. Where no chargeable call is made the other costs must fit on their own. This assumes the price alone changes. With fixed fees, discounts or shared calls, use the actual charge for the whole course. Recheck the other limits ([§5](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c245---archetypal-grounding)).

**Can I defer producing part of the answer?** Separate what the next operation needs from what a later recipient requires. What could I release now and recover after peak demand? Include the inputs, rights, version and state needed for recovery. Compare both orders by [§4.1](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c2441---owned-planning-operations), charging the recovery time and cost. A fresh run can give a usable new answer while leaving the original outcome unknown. If the job requires that earlier observation, establish how to recover it.

**When the plan fails, what needs changing?** Recover the instruction and the state reached. Would the intended calls, correctly executed, have supplied what was ordered? Use the instructions, interface edition and conventions available to the performer at the time. Trace each planned call to the operation and inputs they specify. Where several readings fit, follow each to the required result. Check what actually ran and whether the result reached its next use (ATC-5). At a departure from the plan, what could the performer recognise and still change? Revise from the state left by the attempt. If repetition could break a commitment, hold the repeat. Use a receipt, a status check tied to that request or evidence of the effect itself to establish what has already taken effect and what the provider could still do. Acceptance alone can leave both open. While the effect remains uncertain, look for a permitted route that works in all remaining cases, including partial completion, a late success or no reply (§4.1).

When no admitted route fits, return the rejected choices and the binding constraint. Did [selection discard a usable route](122-c-40---develop-branching-search-from-reusable-material.md#c404210---where-did-an-option-disappear-and-how-could-we-get-it-back)? If each situation admits a route but you cannot tell which to take, [design a probe that leaves a usable route for each possible reply](106-c-39-inv---invent-a-method.md#c39inv431---how-could-i-make-the-difference-observable). If even full knowledge leaves a situation without a route, [work out what operation could connect a reachable start to a feasible finish](106-c-39-inv---invent-a-method.md#c39inv441---what-would-a-new-operation-have-to-do). Submit any new Method for admission (A.3.1). Reuse recorded answers under a new order where their validity carries over. Obtain missing grounds where the old order stopped early or the new one changes what is observed.

#### C.24:4.3 - Planning laws

**ATC-1 — Plan the call, not the app.** A plan step selects a Method. A route description, endpoint, service promise, trace row, or response does not become that Method or an actual call.

**ATC-2 — Use the C.19.1 probe for a scale claim or a generality policy.** Plan under the task, budget and guards when no scale claim or generality policy applies. Otherwise establish which scale conclusions are supported, what policy governs the choice and what further comparison or audit the decision requires (C.19.1 §0.4).

A completed comparison of usable responses over the receiving budget range, with uncertainty and applicable floors, may then warrant a bounded preference or `no scale-based preference`. A larger slope alone is insufficient; a generality tie-break needs its separate policy basis.

Keep a `BLP-waiver` separate: it is used only when a declared generality preference would otherwise decide the use, and it records rationale, the admitted review System, the direct waiver-review responsibility or missing governor, and expiry or review.

If comparable evidence is absent, stop the empirical preference; do not invent a slope vector or treat a waiver as evidence.

**ATC-3 — Protect the continuation.** State the ceilings and safety conditions. Before an irreversible call check what it could consume and what must remain. Hold or replan when required grounds are missing. If a limit is breached, stop or replan under the applicable safety rules. Account for actual use at the checkpoint or in the Work record.

**ATC-4 — Keep live-pool exploration declared.** Cite a C.19 `PoolPolicyResult` only while treatment of that still-live pool constrains this plan. Cite its exact `EmitterPolicy` only when the plan uses that profile; then record `explore_share`, including `0` when the current profile explicitly plans none. Do not fabricate either ref after the fixed action or option has made pool treatment irrelevant, and do not silently turn illumination or novelty telemetry into a decision criterion.

**ATC-5 — Follow an answer into use.** For a claim of execution establish the dated call, performer, enacted Method, interval and containing System (A.15.1). To establish use, follow the answer. Who chose the test, representation and rule? Who implemented it in the tool? What ran where? Which answer reached the decision in time? Who applied the rule, assigned the action and carried it out? An unchanged output can hide both use and non-use. Check the active input path and the rule applied ([§5](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c245---archetypal-grounding)). For replay retain the relevant plan, budget change, permitted inputs and outputs, description edition and G.6 trace reference. A trace alone cannot establish these facts.

**ATC-6 — Add assurance only for a named use.** When a planning or rollout decision depends on assurance, name the target claim and use, then cite the B.3 result with its basis, disposition, limits, and reopen condition. No policy label or confidence level substitutes for that result.

**ATC-7 — Bind vendor routes to the selected Method.** Use the edition-specific description in §4.0. If there is an executable adapter, distinguish it from its Method, description, implementing System and any performed Work. A profile, adapter or F.9 Bridge cannot supply the binding. Cite a Bridge only where its relation obtains.

#### C.24:4.4 - Policy and comparison branches

Include all and only the constraints still in force. Check that the route can meet them together:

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

Recover what fixes the action. Work back from what must reach the recipient to admitted Methods and their inputs. Then follow each possible outcome forward. Check that the chooser can tell which call to make in time and that the earlier calls leave the means to finish (§4.1). Identify who can proceed, replan or stop.

An existing plan in ordinary prose can suffice. Include material dependencies, concurrency, budgets, guards and the next action. Bind a route description under ATC-7 when needed. Add policy, assurance, causal-use or provenance references only for the uses in §§4.3–4.5.

#### C.24:4.7 - Closure and worked cases

When asked for a plan, return a `CallPlan` with an order and budgeted route that can complete the specified action within its applicable limits, or report what prevents you from offering one (§4.1). After a bounded route probe, state in the `CheckpointReturn` whether to probe again, stop, use a previously adopted route whose conditions now hold, or seek the still-required adoption decision. Identify any separate decision needed to leave the probe under §4.2. When the action reopens, return to the commission or the corresponding domain prescription, A.15.7 or C.11 decision. Use the applicable neighbouring pattern when pool treatment, selector declaration, readiness, execution or publication becomes the question.

### C.24:5 - Archetypal Grounding

**What does a cheaper call make possible?** In [C.25 §5](47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c255---archetypal-grounding) the smaller diagnostic peaks at five blocks and retains four. The repair needs five more. With only six blocks available, retaining the report leaves the team three blocks short even if the provider waives the fee. The other diagnostic peaks at eight blocks and cannot finish within the allowance.

The repair needs only the verdict. The full report is due afterwards. The provider offers a version of the smaller diagnostic that still peaks at five blocks. Assume one block preserves the verdict and all state needed to regenerate the report. The repair releases all five blocks before regeneration, which needs five free blocks. With six, the team can now perform all three operations ([§4.1](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c2441---owned-planning-operations)).

Each diagnostic or regeneration costs the same fee. Other costs total one credit and the budget is five. Both calls fit at a fee of at most two credits each. A fall from three to two opens this route if the report still arrives in time and satisfies the order. Merely repricing the old plan would miss it ([§4.2](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c2442---bounded-scout-or-probe-cycle)).

**Can the observation wait?** Read a specimen’s label before washing removes it. If a required test consumes the only specimen and delivery calls for that specimen intact, reading first saves the observation but leaves the order impossible by that route.

**Did the reading reach the decision?** A controller keeps its setting both with a reading inside the tolerance and with its input disconnected. For the earlier run, trace which value, if any, reached the active decision rule and when it was sampled. Check whether the comparison with the limit governed the setting. A controller might use a stored reading after disconnection or make that comparison only for a display. Check the active mode and timing. If only the unchanged setting survives, leave both explanations open. A new trial can settle how it responds now ([ATC-5](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c2443---planning-laws)).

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

The agent reports a failed test. If the agent ran the wrong test, check how it matched the intended operation to an entry in the current catalogue. If the intended test ran, did the maintainer see the failure and order a change? Establish each contribution ([ATC-5](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c2443---planning-laws)). If the failure reveals an assumption the plan needs, [replan from the changed repository](46-c-24---plan-tool-or-service-calls-for-a-fixed-action.md#c2442---bounded-scout-or-probe-cycle).


**Constructing a route from a fixed result.**

The team has accepted a one-off order to deliver this week's report and obtain the recipient's acceptance. That commission fixes the action. The team selects how to carry it out. The maintained interface specifies the timestamp unit, the recipient's week boundary and time zone, and the required report format. Four admitted Methods extract the rows, convert their timestamps, aggregate by week, and render a conforming report. For the specified input size and one sequential performer, they take at most 2, 3, 4 and 1 minutes respectively, including setup and handovers. The team has 12 minutes.

Work backwards from acceptance. The four calls prepare the report in at most 10 minutes. Their outputs establish that it can be ready to send. The recipient also provides an admitted submission Method. Under its stated conditions it delivers a conforming report and returns the recipient's acceptance within 2 minutes including any preparation and handovers. The intended performer has access, the receiver is available for the full interval, and the prepared report meets its entry conditions. The five-call plan therefore fits the 12-minute budget. The time bound warrants adopting the plan under the stated conditions. To close the actual job by its deadline, establish when this recipient accepted this report. Acceptance after the deadline means the commissioned job finished late. Delivery itself may have been on time. An undated acceptance can establish receipt and acceptance while leaving timeliness open.

If the export already supplies compatible timestamps, the remaining calls fit in 9 minutes. If the submission service promises only to queue the file within 2 minutes, the time budget covers entry into the queue on those terms. Check which event the order counts as delivery. For any later delivery or acceptance, include the remaining steps and their times before promising to meet the deadline.

If the timestamp unit or week boundary is missing, recover that interface or receiving condition from its authoritative source. The magnitude of sample numbers does not establish a unit. If the recipient now needs a different report, check what the order still covers before replanning. A change in the export format alone may call for a different conversion under the same order.

**Unfamiliar route.**

In this constructed repair case, `ci_route_choice_09` fixes the action: produce a candidate patch and run the targeted tests. The proposed `ci_patch_plan_09` orders `EditCandidateMethod_2` and `TargetedTestMethod_7`, has an upper duration bound of 25 minutes, and stops for replanning if the reproduction changes or the tests fail twice. Adoption here requires a supported guarantee that the repair fits the enactment time left after route probing.

Before adopting that plan, the maintainer checks what counts as reproducing the failure. For this case, `MinimalReproductionMethod_5` requires the same failure in two consecutive runs on the fixed repository revision, with the trace and reproduction evidence collected on that revision. One such run has completed. Another matching run would meet this condition if it is the next run. To count on the failure recurring during the repair, find what produces it and whether those conditions will still hold then. The enactment budget covers both this route probing and the planned repair.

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
8. A `CheckpointReturn` states tested Methods, evidence, burned and residual budget, next action, and commit trigger. From the terms of adoption and any applicable guard, what does meeting the trigger settle and which decision, if any, is still due (§4.2)?
9. For claims of execution, receipt or use, are the corresponding grounds available (ATC-5), including those for replay if needed?
10. A causal action-use branch uses the current C.28 question, support-component, and support-result contract and grants no downstream authority.
11. From the quick card (§4.6) and the stated terms of the job, recover what fixes the action, how the calls can deliver it within the limits and who can act on the replies. Trace any missing step to §4.1. For an ordinary plan this should require no separate ontology or assurance account.

### C.24:8 - Common Anti-Patterns and How to Avoid Them

- **Planning the whole tool lifecycle.** Keep candidate generation, selection, execution, scoring, and publication outside C.24.
- **Route description as Method.** Recover the Method or keep the route in probe state.
- **Plan as execution.** Put actual burn and call facts in Work-side results and the trace.
- **BLP slogan as comparison.** Use C.19.1's probe and any selected comparison; keep a waiver separate or return no scale claim or no scale-based preference.
- **Catch-all policy or profile ref.** Cite the PoolPolicyResult, EmitterPolicy, C.19.1 result, B.3 result, or domain-defined constraint, or omit the branch.
- **Confidence threshold as assurance.** Use a direct condition and cite B.3 only for a named assurance use.
- **Executable adaptation by implication.** Store the binding in a route description; identify any executable adaptation independently.
- **Successful probe as commitment.** Identify who could adopt the route and what their terms require. A reserved decision remains to be made. Prior conditional adoption can settle the route when its conditions hold. Check any separate obligation to decide whether to leave the probe (§4.2). Establish permission to perform the calls at work entry.

### C.24:9 - Consequences

Tool use becomes inspectable before execution: the result shows what fixed the action or option and which route choices remained with the planner, which Methods are planned, what budget is reserved, and what changes the route. Identical vendor tokens remain distinguishable by source scheme, edition, intended use, and selected Method. The cost is explicit Method grounding and branch-specific constraint refs. Heavy assurance, causal, or scale-comparison records appear only when their use justifies them.

### C.24:10 - Rationale and current practice

A call can supply the right answer and still leave no feasible way to finish the job. Check what each outcome lets the chooser know and what means it leaves for the rest of the work. A change in price may open a different route, including one that recovers a result later (§4.2). An end result can conceal whether the route was adequate, whether the intended call ran and whether anyone could respond to a surprise.

### C.24:11 - SoTA-Echoing

**Which calls can we afford together and what should we change after a failure?**

| Contribution | Adopted, adapted, or rejected move | Boundary and trade-off |
| --- | --- | --- |
| [Hoffmann, Das and Weng, operational cost semantics, p. 5](https://www.cs.cmu.edu/~janh/papers/HoffmannDW17.pdf#page=5) and [Gottschau et al., Observation 6](https://arxiv.org/pdf/1905.13740#page=5) | Adapt the peak and release calculation to a call and the work still due (§4.1). | Sorting by release here assumes free order and nonnegative depletion. Recompute for dependencies or competing uses. |
| [PyTorch, selective activation checkpointing](https://pytorch.org/blog/activation-checkpointing-techniques/) | Adapt the choice between retaining a value and recomputing it. In §4.2 reopen that choice when the price changes. | Reproduction costs time and may depend on state or access no longer available. An order for evidence of a past event may rule it out. |
| [Wu et al., ToolPlanner](https://aclanthology.org/2024.emnlp-main.1018/), EMNLP 2024 | Adapt the separate checks on task completion and following the instruction (§§4.0–4.2). | Their training feedback leaves open who may adopt a revised plan during work. |
| [Zheng et al., PlanningArena](https://aclanthology.org/2025.acl-long.1499/), ACL 2025 | Adapt the separation of instruction interpretation, tool selection and reasoning to locate the first failed connection (§4.2). | Simulated applications expose different failures. They supply no priorities for this user. |
| [IBM Research, From Grounding to Planning](https://research.ibm.com/publications/from-grounding-to-planning-benchmarking-bottlenecks-in-web-agents), ECAI 2025 | In Mind2Web experiments planning was the larger obstacle. Adopt the separate test of what the plan would achieve (§4.2). | Do not assume the same ordering of difficulties on a live service. |
| [Aghzal et al., Why Do LLM-based Web Agents Fail?](https://arxiv.org/abs/2603.14248), 2026 preprint, §§2–3 | Low-level execution limited their agents on Mind2Web-Live. Check the actual operation and scope for recovery separately (§§4.2–4.3). | Different tasks and interventions leave the cause of a local failure open. |
| [DeepPlanning](https://aclanthology.org/2026.acl-long.335/), ACL 2026 | Adapt the joint treatment of acquiring information, local constraints and the budget for the whole task. Test what remains possible after a probe (§§4.1–4.2). | Weigh an optional probe’s contribution to the plan or its justification against cost, delay and risk. Keep required checks. |
| `C.19.1` current scale-comparison sources and method | **Adopt conditionally:** use Bitter-Lesson pressure only with the probe and a named bearer, scale window, evidence, cost, safety, and uncertainty. | Generality is not a winner by label; local policy and waiver stay separate from empirical comparison. |

Reopen the route when a changed instruction, interface, price, outcome or ability to recover can change the next choice. In the route description, keep only information that affects planning, stopping, reliance or replay.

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
