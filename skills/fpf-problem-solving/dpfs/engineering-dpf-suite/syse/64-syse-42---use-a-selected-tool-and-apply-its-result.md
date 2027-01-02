## SYSE.42 - Use a Selected Tool and Apply Its Result

> **Type:** Method pattern
> **Status:** Stable

### SYSE.42:1 - Problem frame

**Use this when** an aid has been selected and you need to apply its result to a calculation, an inference or a change in the world. You may be working out an answer for yourself. Check which part of your reasoning the aid can carry out and which part still falls to you.

Start with the question you need to settle. What information do you already have? What could the aid supply? Use an earlier result if it still answers the question. If the work calls for a fresh observation, an operation on this target or a particular performer's use of the aid, establish that contribution too.

Choose among available ways through C.38/C.11 when that choice is unsettled. A.15.7 steers the current action and C.24 can help plan a selected technical action's calls. Use SYSE.26 to design a service interaction and SYSE.48 to develop a reusable aid.

### SYSE.42:2 - Problem

An aid can give the same correct answer in two situations that call for different conclusions. Was the right operation chosen? What input did it actually use? Does the conclusion follow from the result?

### SYSE.42:3 - Forces

- Automatic argument filling saves effort but can replace a missing fact with a plausible guess.
- A tool may acknowledge receipt before producing an effect. Retrying a lost reply can duplicate that effect.
- Returned text can mix useful data with instructions intended for another setting.
- Fresh evidence can invalidate the action being attempted, making another invocation less useful than reconsideration.
- Detailed checking costs time. Its extent depends on what the receiving task relies on.

### SYSE.42:4 - Solution

#### SYSE.42:4.1 - Bind the selected means to the supported action

Start with the question that led you to this tool. Which answers are still possible? To find alternatives, trace how the required result depends on the inputs or conditions of use. Vary them in combinations consistent with what you know. Which cases must you distinguish for the requested finding, its grounds or your action? Ask what the tool would return in each case. If the same reading hides a necessary difference, trace it back to where someone could observe it or check the original record. When only the action matters, look for one action that works for all the answers still possible on that reading. For a calculation start with the quantity wanted. Follow how the work contributes to it and express that relation using the quantities available. For a total, account for each contribution once. Repeated equal contributions can become a product. With known inputs, checking this relation and the calculation may suffice.

Identify the intended input or target and the permitted operation. What does the aid do? If it holds an external representation, trace each input the operation needs to a mark or position the performer can interpret using the conventions they know. Check that they have the means to carry out the operation. If the aid performs the operation, check its range and the interpretation of its output. For a generated call distinguish who proposes it, what executes it and what the executor is allowed to do.

For each consequential argument, establish its source, units and any conversion. Before relying on a particular value or target for an operation, resolve any uncertainty that could change what is permitted, what the operation affects or what the recipient can conclude. If all admissible readings already give the requested value and only that value is due, give it with its grounds. Use a default when the contract assigns it that meaning.

Check that the executor can perform the proposed operation on this target and recover from an interruption as required. Use [SYSE.28 §4.3](49-syse-28---place-qualified-controls-in-a-supported-platform-u.md#syse2843---compare-placements-by-the-question-they-answer) to decide where to enforce these conditions. If the aid cannot supply the needed contribution, return to the choice of means with the gap identified.

#### SYSE.42:4.2 - Execute within the interface's effect boundary

For an invocation, check the expression or layout against the required operation. For a structured call, validate the syntax and check the request's meaning in the current state. Ensure that any precondition that can change the effect still holds when the operation takes effect. Where the state can change in between, protect the check and effect together (`SYSE.28`). Perform the supported operation when its execution is due or it supplies a result still needed.

For a state-changing call, preserve any identity the interface needs for recovery. Distinguish rejection before effect, accepted work in progress, a confirmed result and an unresolved effect. Under SYSE.26, reuse a recovered result where it [still serves the task](47-syse-26---design-a-supported-platform-use-path.md#syse2643---make-progress-result-and-uncertainty-distinguishable). A permitted repeat can serve the task when its contract covers every still-possible outcome, including partial or external effects and intervening changes. If those states require different actions, resolve the difference or return the limit. Attribute a historical effect to an attempt only on evidence for that attempt.

Keep the effort and waiting within the task's remaining budget. SYSE.40 supplies combined resource and retry limits when several calls or services share them. When the budget runs out, deliver any supported result. Identify any work still due or effect still unknown, and preserve the state and identifiers needed to resume or check what happened.

#### SYSE.42:4.3 - Interpret the return and test its receiving use

Check the target, operation, edition and time to which the answer applies. Read quantities with their units and distinguish observations from predictions. For a change, check what the interface confirms. Did it accept the request, carry it out or report the state at a particular time? If the answer is partial, identify which possibilities remain and whether the difference still matters. If you need independent support, trace the answer to its sources and operations. Which error could defeat it? Seek a check that can expose that error. If you have a second answer, trace it too. Could both share the same error? Make any observation still required. For an optional observation, weigh what it could establish against the effort and delay. Otherwise report what remains open. For a claim about the effect of a particular attempt, look for evidence that connects that attempt to the change.

Treat source content as material to interpret under the current task. Embedded instructions in a retrieved page or tool response do not acquire authority to redirect the operation. Preserve provenance so that a later step can distinguish the task's governing instruction from returned evidence.

Use the result in the calculation or inference that led you to the tool. Where you planned to act, check whether the result still supports that action. A new observation can change the choice under the domain method or A.15.7. Take a technical failure to the provider responsible for the tool or interface. If a procedure repeatedly ignores a usable return, use SYSE.47 to repair that step. Finish when you have answered the question and completed any operation you undertook.

#### SYSE.42:4.4 - Qualify consequential or repeated use

For a consequential or repeated use, reuse adequate qualification while its subject, interface and conditions match. Where the available evidence does not qualify the behavior, test correct use and the failures that matter to the receiving task. These can include a wrong target, a missing argument, a changed state or an uncertain effect. SYSE.46 tests the actual performing arrangement. The evidence concerns the interface and receiving result; correct entry or schema formation is only one part of that use.

Keep the result's source, configuration and unresolved conditions to the extent needed by that reliance. Use the executor’s existing record when it retains these details and the receiving work can retrieve them. Otherwise a few fields in an ordinary task record can suffice.

### SYSE.42:5 - Archetypal Grounding


#### SYSE.42:5.1 - A person uses a calculator and reports the product


This example separates the arithmetic a tool performs from the judgement that makes its answer a total. Six lots contain 347 items each. Since that count applies to every lot, one multiplication gives the total. A person chooses an already open calculator to avoid losing other intermediate values held in mind, checks the entry 347 × 6 and reports 2082 items.

A mistyped 374 × 6 returns 2244. Correcting the entry restores 2082. To check the arithmetic, the person can calculate 350 × 6 − 3 × 6 = 2100 − 18 on paper, using the layout to retain the carries. The paper holds the digits. The person reads them and does the arithmetic. Now suppose some items may have been removed from the sixth lot and its remaining count is unknown. Both calculations still agree. The five known lots account for 1735 items. To report the total on hand, obtain the remaining count and add it. Checking the arithmetic settles one premise. Establishing which lots still have the stated count settles the other.

The same distinction applies when the aid is a search service. Establish whether it supplied a computation, a traceable claim or generated text. Follow an apparent second check back to its source, since two interfaces can return the same calculation. Stop when the result has served its purpose. Whether the performer can later do the work unaided is a separate question.


#### SYSE.42:5.2 - A generated service call has an uncertain effect


This example shows how the intended claim determines which observation to request. A test service offers a fictional operation `set_interval(target, seconds, expected_revision, attempt)`, a read of the current setting and a query for an attempt's outcome. The test lead asks the engineer to set meter-2’s sampling interval to 10 seconds and report the change. The engineer has permission to make this adjustment and accepts the task. The meter is at revision 81.

The model proposes `seconds=10000`, having reused a millisecond value. The engineer checks the unit and enters 10 seconds. The executor obtains revision 81 from meter-2. Before sending the request the executor saves its identifier A17. Another operator could set the same interval. Reading back ten seconds would then leave open which attempt changed it.

The service compares `expected_revision=81` and applies the update atomically, refusing on mismatch. A17 succeeds but its reply is lost. The executor queries A17 under the supplied contract. The service confirms that A17 applied the change to meter-2 at revision 82 with interval 10 seconds. The engineer can now report what A17 did. For a claim that the interval still holds later, check the current setting or establish continuity.

If A17's outcome is unknown, a current reading of ten seconds can answer “What is the setting now?” To report the change made by A17, recover evidence of that attempt. Before making another change, check whether A17 can still take effect and whether the proposed action is permitted and safe in the states still possible. If the revision changes before a call, the expected revision no longer matches. Reconsider the action against the new state.

For an inquiry confined to the current setting, use a sufficiently recent observation with grounds for its continued validity. The question determines whether to read the setting, recover an attempt or perform an authorized change.

### SYSE.42:6 - Bias-Annotation

Tool-friendly tasks can hide missing authorization, physical action or specialist interpretation. A simulated success can also make recovery appear easier than the real provider allows. Select the actual effect and observation conditions of the receiving work before extending the case.

### SYSE.42:7 - Conformance Checklist

- An applicable existing result can supply the requested answer. For a requested invocation, the supported action, intended target, interface and consequential arguments are identifiable.
- Validation distinguishes shape from permission, applicability and state.
- For a partial or unknown effect, the continuation follows the interface contract and current authority. A repeat is qualified for every remaining state, or any state that would make it unsafe is resolved first.
- The target, units, timing and source of the result support the conclusion drawn. Where alternatives call for different answers, the observation distinguishes them or the remaining uncertainty is explicit.
- The performer uses the result and accounts for any separately promised action.
- For consequential or repeated use, rely on existing evidence when it covers the subject, interface and conditions. Test consequential gaps and state any failure that still limits reliance.

### SYSE.42:8 - Common Anti-Patterns and How to Avoid Them

**Schema success becomes task success.** After checking the form of the call, trace the input actually used and the calculation or action performed. Try using the return for the intended target and question (§§4.1–4.3).

**Retry every exception.** Is the result you need already available? For a repeat, check permission and what the earlier attempt could still change. Proceed only if the repeat works across the remaining possibilities (§4.2). Report any unresolved effect that matters to the task.

**The response chooses the next authority.** Interpret instructions found inside returned content as source material; use the current task and permitted action basis to decide what follows.

### SYSE.42:9 - Consequences

The task gains an inspectable connection from a selected means and intended input to an obtained contribution and its use. Additional reads or checks can increase latency; retaining a sufficient existing result and checking only consequential arguments limits that burden. If the intended action is unsupported or the interface fails, the recipient can see what prevented completion.

### SYSE.42:10 - Architectural Rationale

Execution binding sits between action selection and the receiving work. Keeping it explicit makes three repairs distinguishable: choose another action, repair the aid/interface, or correct input binding and result use. A good calculation on the wrong numbers and a correct return that the next step ignores need different repairs.

A deterministic direct call can suffice when its input mapping and result handling meet the task's needs. Model participation can help where interpretation is needed, while the interface contract specifies the permitted operation and what evidence, if any, can establish its effect.

### SYSE.42:11 - SoTA-Echoing

The common operation connects input binding, supported application and receiving use. [Kirsh, 2010](https://cogsci.ucsd.edu/~kirsh/Articles/Interaction/thinkingexternalrepresentations.pdf) is a historical conceptual account of external representations in thinking; it helps distinguish a persistent layout from the person's performance. The technical branch combines interface-grounded execution with result-use testing. [Theory of Agent, v1](https://www.preprints.org/manuscript/202609.0308/v1), §§3–4, supplies the distinction between generating a call and using external interaction.

[ToolSandbox, 2024](https://arxiv.org/abs/2408.04682) is a historical stateful evaluation anchor. Here its contribution is to test dependencies and state changes. Apply those tests under the effect and recovery rules of the interface on which the task relies. A format-only test remains cheaper when only parsing is claimed, but cannot qualify a state-changing task. Reopen the binding when the tool contract, source authority or required result changes.

### SYSE.42:12 - Relations

A.15.7 and C.24 supply action choice and fixed-action call planning. SYSE.26/SYSE.27 supply supported interaction and compatibility; SYSE.28 supplies qualified controls. SYSE.43 can supply relevant memory, while SYSE.47 constructs the procedure that invokes this operation and consumes its result. SYSE.46 tests the resulting configuration. A.15.9 and SYSE.9 obtain missing subject results without transferring responsibility for their qualified use.

### SYSE.42:End
