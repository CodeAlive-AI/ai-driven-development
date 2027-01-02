## SYSE.51 - Construct Adaptive Control of Reasoning and Tool Effort

> **Type:** Method pattern
> **Status:** Stable

### SYSE.51:1 - Problem frame

**Use this when** you need a rule for deciding whether to spend more effort on a task as you learn about it. Which question is still open? What could another calculation or observation tell you, and would you have time to use the answer? A fixed allowance can leave a difficult choice unresolved or spend the time needed to finish. Decide what further work could contribute before allocating effort to it.

Return a usable allocation rule or the grounds for retaining a sufficient fixed allocation. For an adaptive rule, identify the observable decisions, resources needed for completion and what the performer can still return at a stop. Use whole-task evidence to judge the allocation. The rule guides the next move while enough resources remain to act. For software capacity and aggregate retry limits, use SYSE.40.

Keep a fixed or manually selected allocation when it serves the task adequately. A direct calculation with a known sufficient procedure may need no adaptive allocation. Extra computation cannot replace a missing permission, unreachable current fact or undefined result criterion.

### SYSE.51:2 - Problem

More tokens or branches may repeat the same mistake. A promising intermediate answer may still leave no means to perform the required action and check its effect. Conversely, a uniform cheap route can abandon a comparison that one targeted calculation would settle. Counting expenditure after the attempt does not construct a rule for choosing that calculation.

### SYSE.51:3 - Forces

Additional work can change a decision, strengthen or limit the grounds for it, or add cost without improving the answer. Intermediate evaluators help allocate effort while being fallible and expensive themselves. Parallel branches reduce some waiting but consume aggregate capacity. Reserving means for completion reduces exploratory capacity yet preserves the possibility of delivering the result.

### SYSE.51:4 - Solution

#### SYSE.51:4.1 - Name feasible moves and actual limits

Start from what the recipient needs to decide, do or learn. What can you already give them? Which part still needs work? Identify the effects to preserve or avoid and the means to carry out the chosen action, check its result and report back.

Try finishing with what you have. For each unsupported step, trace the result to its inputs. Vary unsettled inputs, including combinations the work permits, and follow what the recipient could conclude or do. Which answer would change your choice, its justification or what you could tell the recipient? Look for a calculation or observation that could distinguish those answers. If extra work on the same inputs would leave the question open, identify the missing fact or reconsider how to pose the question. A report on why a decision remains open can itself be what the recipient needs.

Match each inquiry to the distinction it can reveal. Sampling a model can reveal variation in its answers. To establish which answer agrees with the current service state, obtain evidence of that state. Check access before counting on a tool or a different model.

Identify which resources each alternative uses, when it needs them and how much the cost can vary. Distinguish a preference for lower cost from an enforced cap. Keep time, attention, fatigue, physical effort, tokens, latency, money, concurrency and call quotas in the measures relevant to the work. Combine costs only where a justified conversion serves the decision.

Use C.11/C.11.DUA to compare the available choices and decide whether to obtain more information. Use CMP.4 to construct a search when search is the chosen method. Include preparation, evaluation and maintenance in the total. When deciding what to do next, account for resources already spent by checking what remains available. Compare how much further work each option would take. SYSE.39 develops the comparison for platform work. Use SYSE.40 to check how long calls already in progress can occupy shared resources and how many attempts remain. These results guide the allocation as work proceeds.

#### SYSE.51:4.2 - Construct observable decision points

Compare a case for finishing now with one in which the inquiry could still help. Trace each through the steps the performer can observe. Try using the first difference available in time as a cue. If none appears, compare the moves still justified across both cases. A comparison might already settle the choice, reveal a disagreement that matters or expose a missing premise. Specify what to do on each return. If the observation calls for a further inquiry, include the cost of that inquiry and check whether its answer could still be used. A decision that comes too late to change the work may still help to explain what happened.

A simple rule can select one cheap attempt, inspect its result, spend one bounded calculation on an unresolved consequential comparison, and otherwise finish or return the missing condition. A person's short rule can be followed from visible conditions without calculating a numerical value of thought. A technical rule may choose model, sample count or branch depth. Preserve the current best supported partial result across those changes.

When search is used, distinguish ordering from exclusion. A heuristic score may choose which branch to inspect next; it cannot prove that an unvisited branch has no feasible solution. Sound exclusion needs the bound or predicate required by the chosen search Method. Several unsuccessful sampled routes show only those failures.

#### SYSE.51:4.3 - Preserve completion and stop on useful sufficiency

Work back from completion for each outcome you plan to handle. If an answer would call for an action, include the resources to act, check the effect and report. If it would rule out action, include the cost of establishing and explaining that result. Allow for uncertainty. When the plan promises completion in all these cases, check that the inquiry and the work that would follow it fit together in each case. Include any deadlines or periods when the performer is already occupied. Until the performer can tell the cases apart, try the same choice in all of them. At each later decision regroup by the information then available and check for a continuation the performer can choose in time, including after a missing reply (C.43 §4.2).

At each choice, remove moves that would breach a hard limit. Where completion is required, allow for the work still due. Reserving enough for the most demanding continuation and admitting optional work from the remainder can suffice. If that excludes a useful inquiry, check which costs can occur together, when each reservation is required and what can be released before the next operation. Compare benefit and burden even for moves that fit. Shorten or decline an optional inquiry that would prevent completion. If required work cannot fit, report the conflict and what can still be done.

Stop optional reasoning when the supported result suffices for the receiving decision, action or requested finding, when no affordable move could improve the result enough to justify its burden, or when changed conditions defeat the intended task. If a required step is no longer possible, report what prevents it. Stopping that reasoning may lead to execution, a needed observation or a usable partial return; it need not mean that the whole task is complete.

Use the selected rule in a practicable instruction or runtime control. Use SYSE.47 if the procedure still needs construction. Use SYSE.40's qualified controls for software capacity and retry limits. A written cue can support a person's allocation; it is not a software-enforced bound on mental activity. A learned preference for cheap trajectories supplies no hard-cap guarantee. If a tool's cost is unbounded or completion uncertainty consumes the reserve, obtain a bounded alternative or return the feasibility gap rather than assuming the reserve will suffice.

#### SYSE.51:4.4 - Qualify allocation on complete attempts

Compare adaptive allocation with feasible fixed or manual alternatives for the same intended result, acceptance conditions and resource accounting. For a guarantee, give one rule the performer can follow in time with the information available at each choice. Show that the whole attempt then meets the joint limits in every covered case (§4.3). For an empirical estimate on new tasks, use final tasks from outside construction and tuning. In that comparison measure receiving success and protected effects alongside total reasoning, evaluation, tool and integration burden in the applicable units. Count failed attempts too. For people, record material differences in prior practice, assistance, fatigue and task order. Repeated use of an already solved case cannot establish the same fresh-task comparison.

Select tasks that can change the useful allocation: an easy task where early stopping is warranted, a harder task where more work can resolve a material choice or establish when an existing choice is supported, or an unresolvable fact or reduced budget within the supported scope. If the rule uses an intermediate evaluator, test whether it rewards plausible but invalid progress. SYSE.49 can supply those distinctions, and SYSE.46 supplies the final configuration evidence.

When several components change together, qualify the whole arrangement unless the comparison isolates an attribution. Return a bad evaluator to its supplier, a lost premise to SYSE.52, a needless help choice to SYSE.50 and an ignored stopping decision to SYSE.47. Stop when the evidence supports the allocation needed for the task, including an existing fixed or manual one. Otherwise return the specific feasibility or evidence gap.

### SYSE.51:5 - Archetypal Grounding

#### SYSE.51:5.1 - Preserve time to complete a human calculation

This example shows why the time of an observation matters when allocating effort. A clerk who can calculate 347 × 6 has agreed to report the stock total while continuing another time-sensitive duty. The source already establishes six lots of 347 items. The supervisor gives the clerk three minutes. The other duty occupies the middle two minutes. The final thirty seconds are reserved for checking the recorded expression and delivering the total. The clerk can use the first thirty seconds for calculation. The assumed local upper bounds are forty-five seconds for the mental procedure and twenty seconds for entering, inspecting and using an already available calculator. Both allowances include recording the expression and the result. The comparison uses these stipulated local durations. For an operating decision, use durations justified for the person and task.

Use a way that preserves time for both the other duty and the final check and delivery. Stop when the checked expression and total suffice for the report. The calculation has to fit the first thirty seconds. The calculator fits with ten seconds to spare. The forty-five-second bound for mental work leaves timely completion uncertain. The person enters 347 × 6, verifies the displayed expression, obtains 2082, records the expression and total, then attends to the other duty. In the final thirty seconds the clerk checks the record against the source and reports the total. Repeating the same calculation after the required check adds no needed contribution. If a complete, checked written calculation already supplies 2082, the same rule delivers it without opening the calculator.

Now suppose the current quantity per lot is missing. The clerk needs it before calculating. If obtaining and checking the quantity takes at most ten seconds, the twenty-second calculator allowance still fits before the other duty begins. If obtaining it takes fifteen seconds, only fifteen seconds remain for calculation and recording. The twenty-second bound leaves timely completion uncertain. Look for an earlier observation or a supported quicker calculation. If the quantity arrives too late, report what is known and which work remains. If it never arrives, report that there are six lots and that the quantity per lot is missing.

In a separate case the other duty is finished, the numbers are available and forty seconds remain. Allowing twenty seconds for the calculator leaves only twenty for the thirty-second check and delivery. Use a checked result already at hand or a supported shorter procedure. If neither is available, say what remains to be done. The check is part of the agreement.

For these limits, subtract occupied time and required checks before comparing the remaining work with each available interval. To estimate how the rule performs in use, use records or trials on fresh, matched cases with complete and missing inputs, an already sufficient result and a reduced time allowance. Compare it with feasible fixed or manually selected ways, including acquisition, checking and interruption costs. If the supplied bounds fail in actual work, revise the route or reserve. Use a separate assessment of the person’s performance if the question concerns learning arithmetic.

#### SYSE.51:5.2 - Allocate technical reasoning and tool work

This example distinguishes a calculation that could settle a choice from other work that would also fit the budget. The service owner asks the agent to choose a maintenance window and apply one update if it can keep the queue within the agreed limit. Otherwise the agent is to report the gap. The owner wants a report of the final state and rules out a second update. Two windows are available. The supplied queue model can compare their consequences. The engineer uses an illustrative remaining allowance of 100 cost units and reserves 30 for the update, effect observation and report.

The first proposal leaves the windows unresolved. One supported queue calculation costs at most 20 units and could separate them. Two speculative model branches would cost up to 40 units each. If each branch must reserve its full allowance, their reservations do not fit the 70 optional units. Without that rule, separate maxima leave the joint demand open. If the only permitted cost pairs are (40,25) and (25,40), both branches fit in 65 units. If (40,40) is possible, completing both within 70 cannot be guaranteed. For this choice only compliance with the queue limit is unsettled. The supplied model can bound the queue in both windows from the available inputs. Neither speculative branch provides additional evidence about the queue. On that basis the rule selects the discriminating calculation even when the budget would cover both branches.

For example, suppose the queue is initially empty, no work is processed during the stop and service restarts at a rate higher than arrivals. The model uses a steady arrival rate of ten jobs per minute. The windows would stop service for two and four minutes respectively. The peak queues of twenty and forty jobs fall on opposite sides of the agreed thirty-job limit. Only the two-minute stop meets the agreed limit. With the model and these inputs accepted for this decision, the controller ends the comparison and selects that window. It retains the reserve for the authorized update, observation and report under SYSE.42.

Now suppose the service rate after restart has neither been observed nor bounded for this configuration. Four minutes still puts forty jobs in the queue before service resumes. Two minutes leaves twenty jobs at restart. Can the queue then grow past thirty? For the same steady arrivals, processing at least as fast as the ten arrivals per minute throughout the remaining period would keep the queue from growing. For each proposed service schedule, add arrivals to the twenty waiting and subtract the jobs leaving the queue up to each time. To guarantee the limit, bound that count of waiting jobs by thirty throughout. An average rate for the whole period can hide an earlier excess. Obtain a supported bound if doing so can settle the choice in time. If the owner also asks when the queue will empty, a rate equal to arrivals keeps the queue length at twenty. If the shorter stop still cannot be justified, report that gap and the reason for ruling out the longer one.

In another case only 40 units remain while the completion reserve is still 30. The twenty-unit upper bound leaves completion within the ten optional units uncertain. If the budget rule reserves the full bound, it excludes this calculation. Otherwise look for a tighter bound for this input. A qualified cheaper calculation or a different supported task arrangement may be usable; otherwise return the unresolved window comparison. Report an update as successful only when its effect is established.

A fixed one-calculation policy and a person selecting the calculation are real comparators. Adaptive control earns its added complexity only if representative tasks need different allocations and the complete comparison supports the gain. The easy case should finish without optional calculation; the hard case should receive useful effort; neither should consume the means needed for a safe completion or usable partial return.

### SYSE.51:6 - Bias-Annotation

A rule trained only on successful trajectories can hide the expenditure and effects of unsuccessful exploration. Easy tasks can favor a uniform cheap policy, and an evaluator sharing the model's false premise can favor more of the same reasoning. Preserve failed attempts. Try a case where the intermediate evaluator could reward a step even if it left the recipient unable to finish. Check the result against evidence independent of the disputed premise.

### SYSE.51:7 - Conformance Checklist

- For each additional inquiry, show what the performer could learn, which decision or explanation would benefit and when the answer is needed.
- Actual caps, cost preferences and accounting units are distinct.
- The allocation rule specifies how an intermediate observation determines whether to continue, stop or change the allocation.
- Check that the inquiry and the work following each relevant answer can fit together, allowing for uncertainty and time already committed. Until the performer can distinguish the answers, can they choose one move that preserves a way to finish in every case covered by the guarantee (§4.3)?
- Useful early stop and infeasible continuation return usable results or identified gaps.
- Final whole-trajectory comparison includes feasible fixed or manual alternatives and failed attempts.
- Heuristic ranking does not become unsupported exclusion.

### SYSE.51:8 - Common Anti-Patterns and How to Avoid Them

**Always use the largest model.** Compare what each available move can resolve in the current task and at its complete cost.

**Continue until the cap.** Stop at sufficient support and preserve the means to perform and check the selected action.

**No sampled route worked, so the task is impossible.** Report the explored routes and unresolved possibility unless a sound exclusion establishes more.

### SYSE.51:9 - Consequences

Useful difficult cases can receive more effort while easy cases stop earlier. The allocation rule and any evaluator it needs add overhead and maintenance. Their value depends on task variation and reliable intermediate evidence; a fixed procedure may remain preferable.

### SYSE.51:10 - Architectural Rationale

Allocating optional reasoning and tool work changes the attempt before exhaustion. It is distinct from deciding whether help is needed, selecting input content and enforcing a cap. These contributions can share one controller while retaining independently changeable rules and tests.

### SYSE.51:11 - SoTA-Echoing

[Russek et al. 2025, introduction and §2.1](https://cocosci.princeton.edu/papers/RussekThinking2025.pdf) gives human chess evidence consistent with time allocation sensitive to the value of further computation. Its computational-level account does not establish that people calculate an explicit value of thought, a shared human–LLM algorithm or a universal effort measure. Use observations of the task’s allocation decisions and the applicable costs when assessing another setting.

[Budget-Aware Agentic Routing v1](https://arxiv.org/html/2602.21227v1) learns from single-model runs and sampled successful mixed routes. Failure among sampled trials leaves untried routes open. Training favours economy. At execution §4.4 limits large-model calls. Equation (9) excludes a call even when it would exactly use up the allowance. The instructions in Appendix G require the small model once no large calls remain. These passages alone do not settle what the implementation does at equality. Specify and test that boundary. To preserve completion (§4.3 here), check the available models and the costs and calls still needed after each possible return.

Compare feasible alternatives, which may include manual allocation or a fixed route. Connect intermediate evidence to a useful, affordable next move. Judge its result and cost on the whole task. Reopen when model/tool costs, task demands, evaluator behavior or conditions for completion change.

### SYSE.51:12 - Relations

C.11/C.11.DUA supply choice and inquiry reasoning; CMP.4 supplies search. SYSE.39 develops the burden comparison for platform work, and SYSE.40 supplies software capacity and retry controls. SYSE.47 implements allocation, SYSE.50 supplies assistance decisions and SYSE.52 constructs inputs. Use SYSE.45 when a model is to learn the selected rule; SYSE.49 supplies informative trajectories and SYSE.46 qualifies whole-task use. Domain calculations and predictions remain with their actual suppliers.

### SYSE.51:End
