## SYSE.47 - Construct and Revise an Agent's Execution Procedure

> **Type:** Method pattern
> **Status:** Stable

### SYSE.47:1 - Problem frame

**Use this when** you need a way to connect available operations or a procedure repeatedly loses a result needed later. Start with what the work is meant to accomplish. Which decisions or calculations need intermediate results? Can the performer recognize those results, get them in time and use them?

The subject is the operative sequence and its conditions for progress, recovery and stop. It may be a written procedure enacted by a person, a supervised sequence or a software controller that prepares requests and consumes returns. A new procedure must be usable under its stated conditions and give the performer a way to recover or report an unfinished step. The result can also be evidence for retaining the current procedure or a specific condition that prevents use or construction.

Keep an adequate simple procedure. A person supervising a short model/tool loop may already supply the needed control. A missing domain operation, unknown success predicate or unsupported permission cannot be repaired by adding controller branches.

### SYSE.47:2 - Problem

Available knowledge, tools and performer ability do not themselves connect the steps. The next action needs the right contribution in usable form, and the procedure must distinguish a supplied premise from an unresolved one. Instructions to “check and continue” are ineffective when the executor permits repetition, loses uncertain effects or accepts the model's claim of completion without the required observation.

### SYSE.47:3 - Forces

Explicit control makes consequential conditions observable but adds complexity. Flexible generation can find useful continuations while producing unsupported proposals. More context can expose needed evidence or obscure it. A narrow state machine can be dependable for its task yet fail on a changed task. Cheap repetition may still exhaust the time needed for the actual action.

### SYSE.47:4 - Solution

#### SYSE.47:4.1 - Recover the task and the permitted construction

Locate the step where the recipient needs an answer, evidence or an effect. Compare what would let them proceed with any request or standing instruction. Try supplying the missing contribution, using the exact result specified where one is due. Compare what that would settle with what would still be due, including any specified performance. Use the difference to decide what would count as completion. Identify the available operations, the terms of use and the limits on who may act. For a repair, follow an attempt from what was needed to what arrived, how the performer used it and where progress stopped. Distinguish a missing or incorrect result from a failure to use a good one.

Choose the actual performer and implementation: written instructions with usable observations, a supervised sequence, or executable transitions. Establish who can inspect each condition and perform each operation. The procedure connects supplied operations; it cannot create missing arithmetic, domain judgement or bodily ability by naming another step. SYSE.52 constructs the actual next input and tool view; consume its selected evidence, provenance and reconstruction triggers rather than treating context assembly as an unexplained transition. Persisted memory construction belongs to SYSE.43; model parameter or adapter training to SYSE.45; a reusable operator to SYSE.48. Use those contributions if the proposed procedure depends on them.

When selecting a procedure, compare the feasible arrangements, including an existing or simpler one when available. Use an adequate existing comparison. State which task, performer conditions, contracts and supports the comparison preserves; include model/settings when an LLM is used. If the result criterion is unclear, use an applicable domain determination or obtain the missing contribution through SYSE.9 before implementing a test that depends on it.

#### SYSE.47:4.2 - Build the steps and their usable inputs

Work back from what the recipient will use. Which operation could deliver it? Which inputs can the performer obtain here? For each missing input find a way to supply it and a way for the performer to tell when it is ready. Continue until you reach available facts and actions or identify the missing capability. If a chain comes back to an input still missing, look for another source or a way to start the cycle. The dependence alone supplies no first value.

Now work forward. Put a producer before the operation that uses its result. Check whether either action can invalidate an input the other needs. Some operations can proceed independently. Preserve that freedom where the result permits it. Where order matters, identify what has to be ready before proceeding and what to do if it changes.

At each choice, distinguish what the procedure settles from what the performer will decide. For a choice left to the performer, supply the grounds for choosing. Check which distinctions the performer needs to keep the promised options or give the required reasons. Make any necessary distinction available in time. Where any one way to finish will do, a common step can suffice. For a choice made by the controller, identify the observation it uses. When a performer or controller cannot tell situations apart, try one first step for them all. Follow each possible outcome. At the next choice regroup by what the participant making it can tell then. Check that a permitted continuation still fits the task and its deadline (C.43 §4.2). Where a later choice is promised, work forward from the same preparation until that choice can guide the work. Can the participants still carry out each promised option in time? Where different responses are necessary, obtain a distinguishing observation, refer the choice to someone who can resolve it or hold the dependent action.

Specify what the performer may do and which result the next operation uses. Apply an available operation directly when it suffices. When a step calls a model, give it the task, relevant evidence and a view of the available tools that explains their arguments and effects.

Select evidence for its next use. Retain source, subject, time or edition and applicability where those distinctions affect the decision, the answer or the grounds the recipient needs. Keep governing instructions separate from retrieved content; a document or tool response supplies data, not permission to rewrite the task. A compact summary must preserve the qualification on which the next action relies. Use SYSE.52 when that selection, compression or tool view needs construction. Pass it the receiving step and actual per-attempt state, consume the resulting input, and preserve its raw-evidence return and recovery operations.

Use per-attempt state only where a transition needs it: outstanding premises, supplied contributions, current target observations, unresolved execution attempts and remaining budget. Keep state across tasks only when later work needs it. Invoke SYSE.43 or SYSE.44 only when retained context or divided contributions are needed.

#### SYSE.47:4.3 - Implement observable continuations

For each fact an instruction requires, how will the performer establish it at the point of use? Distinguish the edition in hand from the one governing this work. Check the former against the assignment or the source that identifies the latter. For a fact that can change, establish how long the observation holds or how to check again.

When the choice of help is unsettled, use SYSE.50 to relate what the performer can observe to the appropriate response and fallback. Obtain current facts, permission and evidence of earlier effects where needed. A direct rule can prescribe a fresh observation without estimating confidence.

Use the applicable rows together. Keep each unresolved effect identifiable even when the procedure must stop. Proceed only if the combined conditions permit the next action, including the resources it needs.

| Observed condition | Continuation to implement |
| --- | --- |
| A qualified contribution supplies the needed premise | Record it as supplied and pass its usable result to the dependent action. If recording can be interrupted, mark the step complete only once its result is recoverable. Before redoing an unmarked step, check what it could already have changed. |
| A fact is missing, contradicted or no longer applies | Trace the disputed premise to the action, source or calculation it describes. Compare what would be observable under the competing accounts and seek a difference that would settle the needed answer. Carry out required checks within your authority or report what prevents them. Choose further inquiry where its value warrants the effort. Keep the reason for checking again. |
| Repeating the inquiry would leave the evidence and the decision unchanged. No further check is due. | Use another supported way to proceed or report what remains open. |
| A proposal has malformed or unsupported arguments | Return the binding defect through SYSE.42 before execution. |
| An invocation may have effects but its response is missing | Preserve the identity needed by the contract. Recover an available outcome through SYSE.26 and SYSE.42, or use a permitted repeat qualified for all remaining states. Hold a repeat whose safety depends on an unresolved effect. |
| The observations establish the result needed for the task and all other work due for this task is complete | Return the result in a form the recipient can use, even if the last permitted operation supplied it. |
| Required work remains unfinished, and either the budget is exhausted or no permitted useful continuation remains | Return the supported work and identify what is unfinished. If an effect is uncertain, preserve what is needed for recovery. |

When further reasoning or tool work needs adaptive allocation, consume SYSE.51's rule before another calculation, source inspection, sample, branch or model call. Pass it the actual intermediate result and remaining resources; enforce its completion reserve and sufficient-result stop. A cap alone does not choose a useful move before exhaustion.

Put consequential limits in the actual controlling means. For software, enforce the permitted tool set, attempt budget and uncertain-effect branch outside model-generated narrative. A human procedure requires usable cues and feasible checking; a written instruction alone does not guarantee that the person performs it. Use SYSE.26–SYSE.28 for applicable platform interaction, interface and control questions, and SYSE.40 for software capacity and retry limits.

Implement the chosen transitions in their supported form: a usable written sequence, supervised enactment, code or workflow definition. Connect the inputs and returns each transition needs, including the recovery and stop paths. Trace the implemented rules with the inputs the performer can obtain (§4.2). For claims about actual execution, use records under the intended conditions and run a trial where required or where it can settle a remaining question.

Where it pays to search for a better workflow, keep the operations and their connections executable. Try alternatives from the same starting procedure. For instance, look for a choice where needed inputs arrive too late or different results get the same response. Try moving their source before that choice, carrying a distinction through the intervening steps, or moving the choice to where the results become distinguishable. Can a simpler procedure use the same response throughout? Check each proposal through the later use and any interruption it must survive. Use the outcome and trace of each trial to decide what still needs revision. Keep the earlier variants available for comparison or a different change ([AFlow](https://arxiv.org/html/2410.10762v2)). For a performance estimate beyond that search, test the selected procedure on independent work (§4.5).

#### SYSE.47:4.4 - Bind predictions without substituting them for observations

When the next action needs a prediction, check the evidence for using it (SYSE.10). Use MMP.8.SD if you need to model a choice with later consequences and MMP.17 if you need to replace selected responses of a source model or assess that substitution. Bind the response to the current action, horizon, source conditions and error limit. Use A.15.7/C.11 when a choice depends on the prediction. Use SYSE.42 for a required external action. If the action may already have occurred, use the interface’s recovery rule before acting again. A historical claim about that attempt needs evidence tied to it. To use the resulting state, establish the relevant effect through observation or an authoritative result.

If the current state, model premise or error bound is defeated, return to the named model or observation supplier. Do not invent dynamics in the controller or promote a predicted state into an observed result.

#### SYSE.47:4.5 - Exercise the candidate and retain only useful control

Where a change of circumstances calls for a different action, trace the difference to a signal the performer can obtain and use before committing. If the signal would come too late, a choice that requires it cannot be guaranteed. Check actual recognition separately. Where a variation leaves the right action unchanged, check whether the grounds or the evidence due should change. Compare the responses with simply repeating the order of the first successful attempt. Use SYSE.46 to qualify the procedure on representative tasks. A comparison with another arrangement needs a feasible baseline. Reuse applicable test results. Include an adequate contribution, a missing premise, changed relevant information and an uncertain effect when those branches are relied on. Use SYSE.49 when informative conditions must be constructed.

Check the result in use. Was it correct? Compare the access needed with the access used. Assess restraint, unresolved effects and total effort. For a general claim, check which tasks and arrangements the argument covers. If relying on an invariant, show why it holds initially, how each permitted transition preserves it and what follows at completion. For a promised completion, rule out an early stop and an endless continuation. Which work must each step finish? Try counting the items still to process. If each step ends and strictly reduces this nonnegative integer, the procedure must stop. If a step can add work, find another decreasing count or another reason for the work to end. Check what each possible stop returns. Reaching a cap with unfinished work can satisfy a duty to report the gap while failing a promise to deliver the result. For a finite set of states use SYSE.33 §4.6. Check any deadline separately. To estimate performance beyond tuning, use independent final cases (SYSE.46 §§4.2, 4.5). For persistence compare later use. For transfer compare use under changed conditions. Identify the configuration and support in each comparison.

Retain a procedure that meets the required result at a justified total burden. When a completion test admits unfinished work or rejects a sufficient result, show the case to whoever sets the acceptance condition. Return failed execution to SYSE.42, and misleading feedback to SYSE.49. If both procedures serve the same purpose equally well and cost decides the choice, prefer the one with lower total cost. Stop with a procedure the performer can use for the stated task or identify the first operation they cannot yet perform or judge and what is missing there.

### SYSE.47:5 - Archetypal Grounding


#### SYSE.47:5.1 - Connect supplied arithmetic, recording and checking


This example shows how a later operation determines what to keep at an interruption. A person repeatedly loses carries when resuming short multiplications for a stock report. The reporting agreement calls for the exact product. The next person on shift also needs to resume from completed columns, so the supervisor asks for a recoverable intermediate record. The clerk can already multiply and has a suitable worksheet. The two shifts need a way to tell how far the calculation got. Ordinary uninterrupted mental work remains the simpler way when those conditions do not call for the new procedure.

Each higher column consumes the carry from the column to its right. If work stops before a carry is written, that column may have to be done again. Write the stock expression in the worksheet. Record each result digit and its carry in their next-use positions before marking the column complete. On resuming, find the last column marked complete and use its carry in the next column. Start over at the units if none is complete. Clear only the unfinished working, keeping the incoming carry recorded by the last completed column. If its position is doubtful, recover it as below. Once all columns are complete, check and report the product. For 347 × 6, the person writes units 2 and carry 4 after 7 × 6 = 42, then tens 8 and carry 2 after 4 × 6 + 4 = 28, and obtains 20 from 3 × 6 + 2. The record and report give 2082.

If a carry's position is lost, retrieve the intact record under SYSE.43 or redo the affected operations. For example, if the carry out of the tens column is missing, recompute 4 × 6 + 4 using the recorded carry from the units. This restores the value for continuing. For an account of the earlier entry, recover the original evidence or identify the gap. SYSE.52 prepares a readable layout and writing means. With a calculator, use SYSE.42 to inspect the expression, correct a mistyped 374 × 6 and use the display. Finish when the record and reported product serve the agreed purpose.

At an interruption the last completed column supplies the carry for the next one, provided the marks are correct. A misplaced carry can look complete. To detect it, check the recorded position and value against the preceding calculation, working back to a trusted column or the original expression if necessary. Use records or an exercise to assess how the shifts actually recover. Compare recovery and total burden with the incumbent. If assistance choices repeatedly fail, use a rule from SYSE.50 to guide them. SYSE.51 can help allocate time to further checking while preserving time to report. Those constructors are unnecessary when the short supplied rules already suffice. The result is a usable sequence with bounded performance evidence, not an assertion of acquired unaided skill.


#### SYSE.47:5.2 - Repair a fixed-model controller that ignores a usable return


This example shows how to avoid repeatedly fetching information while retaining a way to detect a change. One engineering agent repeatedly retrieves an applicable maintenance procedure until its budget expires. The trace shows that the controller never records the returned rule as supplying the outstanding premise. The engineer can change the external controller, but cannot train the model.

Suppose the service identifies the procedure edition governing each update and keeps that designation valid for the update. The controller records the assignment and the edition of the procedure it retrieved. When the editions match and the instructions cover the target, it passes those instructions to the existing action step. The next operation obtains the current target state. Repeating the procedure lookup would add nothing.

On a later update the service identifies a different edition. The controller obtains its instructions and checks what has changed. If the new procedure adds a capacity check, obtain the current capacity before acting. If the designation is missing, consult the authoritative source where possible. When the service can change the applicable edition during an update, use the service's validity check at the point of action or hold the change until applicability is established.

In this comparison the service already supplies the designation. The model and its settings, instruction templates, tool contracts, permissions and persistent memory policy and store stay fixed. Changing how the controller passes a result to the next step changes what reaches the model.

Use SYSE.46 to compare ordinary progress, missing information, a changed edition and an interrupted operation. If the last permitted call gets no reply and its effect remains unknown, check that the controller reports the attempt as unresolved and preserves its identity for recovery. If the reply completes all the work, check that the controller delivers the result even at that limit. Fewer lookups are a gain when the controller still obtains new information where needed and completes the permitted work. The two returns follow from the stop rules in §4.3. Check the implemented transitions against them and use execution evidence for actual delivery.

### SYSE.47:6 - Bias-Annotation

A controller designer can mistake the successful trace's incidental order for the only valid route. A fixed benchmark can reward a memorized branch. Preserve alternative successful continuations and test whether the procedure responds to a changed premise when reliance depends on it. A reworded task with the same premise cannot establish that response.

### SYSE.47:7 - Conformance Checklist

- Identify the intended use, available operations and observations that establish completion.
- For each consequential choice, identify who makes it, on what evidence and under what authority. Check that the result reaches the next operation or recipient in time and in usable form.
- Parameter, persistent-memory and execution changes remain distinguishable.
- Missing evidence, malformed proposals, uncertain effects and completion lead to appropriate continuations.
- Consequential limits and observations are implemented by the actual executor or practicable human control; their performance is tested.
- The performer can execute the selected procedure under the stated conditions. When choosing between arrangements, a comparison on the required result supports the choice.
- For a blocked step, keep the useful partial results and identify the missing operation, permission or evidence. If someone can supply it, tell them which step depends on it.

### SYSE.47:8 - Common Anti-Patterns and How to Avoid Them

**Add “think again” after every failure.** Work back from the required result. At each step, compare the input the performer needed with what arrived. How did the performer use it (§4.1)? Give the performer a way to obtain and recognise a usable input, change how the work proceeds from it or state what still blocks progress (§§4.2–4.3).

**Treat every tool return as progress.** Test whether it supplies the premise the next action actually needs.

**Encode an invented success rule.** Obtain domain acceptance meaning; syntactic completion or an agent's declaration cannot replace it.

### SYSE.47:9 - Consequences

An available contribution can enter actual work, and recurring failures become localizable. Explicit transitions and observations add implementation and maintenance cost. The result remains bounded by the supported task, predicates and external operations; it does not supply every skill used within that task.

### SYSE.47:10 - Architectural Rationale

The procedure connects operations into actual progress. A person can have the needed arithmetic and aid yet lose their result between steps; a fixed model can succeed or fail with different surrounding control. Separating proposals, effects and usable returns makes that intervention testable. Preserving the domain and interface suppliers prevents the controller from silently defining its own task and success.

### SYSE.47:11 - SoTA-Echoing

For the technical realization, [AFlow v2](https://arxiv.org/html/2410.10762v2) supplies one optional construction mechanism: search over executable prompt/code workflows with fixed model parameters. For a state-changing operation, qualify its effects separately from the answer-task evaluations reported in that work. The [simple supervised loop](https://www.anthropic.com/engineering/building-effective-agents) is a feasible comparison option when it supplies the required control.

Select workflow search only when its construction cost is justified. A manually constructed procedure is also suitable when the performer can execute its steps and the evidence supports the intended use. A comparison with a real alternative is needed to claim an advantage. Reopen the procedure when task semantics, tool behavior or the evidence required for a transition changes.

### SYSE.47:12 - Relations

SYSE.25 diagnoses the failed continuation in a platform path. SYSE.9 obtains missing subject results. Use SYSE.26–SYSE.28 for applicable platform interaction, interface and control questions, and SYSE.40 for software capacity and retry limits. SYSE.42 executes calls, SYSE.43 supplies memory, SYSE.44 supplies divided contributions, and SYSE.48 supplies reusable operators. SYSE.49 constructs missing experience and SYSE.46 tests the configuration. MMP.8.SD/MMP.17 supply qualified predictive contributions. Use SYSE.45 when parameter learning is selected. SYSE.50 constructs the assistance rule and SYSE.51 the adaptive effort rule that this procedure implements. SYSE.52 constructs the actual next input and tool view; the procedure keeps these distinct from its own per-attempt state.

### SYSE.47:End
