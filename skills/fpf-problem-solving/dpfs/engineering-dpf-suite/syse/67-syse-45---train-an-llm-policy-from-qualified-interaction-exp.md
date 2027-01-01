## SYSE.45 - Train an LLM Policy from Qualified Interaction Experience

> **Type:** Method pattern
> **Status:** Stable

### SYSE.45:1 - Problem frame

**Use this when** you are considering changing model parameters or an adapter for recurring work, or assessing the resulting policy for later use. Which operation could the agent learn to perform with the information it will have? What would still have to come from a current source, an instrument or another agent? Repeated guidance may be costly, or the agent may keep making a consequential mistake.

The subject is the trained policy candidate and the experience, learning mechanism and retained support that make its changed behavior interpretable. A training trial returns the changed policy candidate and a comparison within the intended use, or identifies the data, training or evaluation condition still missing. An adequate existing comparison may justify retaining the current policy or its external support.

Compare training with retaining help, improving retrieval, constructing a tool or repairing the external controller. Selecting or transforming the next input belongs to SYSE.52, routing and return consumption to SYSE.47, and external recording to SYSE.43. Use a feasible alternative directly when training is unavailable or its expected contribution does not justify the change. Human practice and learning use E.23.CDI/HCD with their own mechanisms. This pattern supplies a bounded machine-policy intervention; foundation-model pretraining and the receiving domain's correctness criterion remain external.

### SYSE.45:2 - Problem

A successful trajectory can contain incidental values, unnecessary steps or a hidden external contribution. Training on it can reproduce the answer while losing the conditions for success. Removing guidance may then look like internalization even though the agent has simply stopped obtaining necessary evidence.

### SYSE.45:3 - Forces

Stable knowledge may be cheaper to use through a trained policy, but changing interfaces make that knowledge costly to maintain. Successful demonstrations give a target, while informative failures reveal its limits. Feedback can reward an observable proxy rather than the required result. Training and validation share a budget. Repeated selection on the same validation cases can make their performance estimate optimistic. Keep independent final cases outside candidate selection.

### SYSE.45:4 - Solution

#### SYSE.45:4.1 - Fix the target and retained configuration

Follow one recurring task back from the result. Look for a choice the agent got wrong, needed help with or could make at less cost. To locate help even after success, compare what the agent proposed with what the executor actually did. Recover the information available just before the agent chose and the result that mattered afterwards. Compare the actions that would serve the task across the situations consistent with that information (§4.2). If none works throughout, check first whether every situation has an action that would work. If even one has none, find what means, authority or change of task it would require. For the rest, what could the agent learn in time to choose? The useful target may be recognizing when to ask for that observation and how to use it.

For a disappointing result after earlier success, compare the present attempt with the earlier one before training (E.23.CAE). Check that they called for the same capability. Use an adequate existing comparison when available. Where appropriate, restore a missing fact, make a tool available or restore the earlier procedure, varying one suspected cause at a time. If that suffices, include the repaired arrangement among your alternatives. If the agent had the needed information but chose poorly, compare changing the choice rule with teaching the agent how to choose. If it chose well but its return went unused, inspect the procedure that received it.

For a training candidate, identify the base model and the parameter or adapter set to update. Separate that change from context, memory, tool, controller and environment changes. When the target is assistance selection, use SYSE.50 to establish when help is useful, what the agent can observe and how to proceed if help is unavailable. For learned effort control, use SYSE.51 to compare feasible actions and their costs at the time of choice. Reserve the effort needed to complete the task and retain externally enforced limits.

Specify the external contributions that remain: execution, current observations, access permissions, retrieval when facts change and independent checking where the claim needs it. Compare complete later configurations through C.38/C.11.CRC and C.11. Include stability of the proposed mapping, expected recurrence, target preparation, training, independent qualification, maintenance and the fallback after a failed trial. Count a saving only if the configuration still supplies the result and protections the task requires. The [Reference comparison (Engineering.Reference:19.7)](../suite-reference/21-engineering-reference-19---make-an-available-contribution-wo.md#engineeringreference197---develop-the-arrangement-across-attempts) shows how to distinguish a poor choice of assistance from failure to obtain or use it. Compare the work of deciding manually, supplying a rule and training the policy over the uses each can still serve before another change.

Keep an unchanged baseline and the means to restore it. Establish the task-family boundary and what finding would make training no longer worthwhile.

#### SYSE.45:4.2 - Obtain experience with interpretable feedback

For a selected training trial, use or obtain observation/action trajectories whose inputs, source, configuration and outcomes can be recovered. Include successful alternatives, informative failures, required restraint and changed-condition cases. Use SYSE.49 when the needed experience must be constructed; qualify its feedback before using it as a training signal.

Separate actions chosen by the agent, observations obtained from tools and judgements made afterwards. For each training target, establish what makes the action appropriate. Vary a fact known only afterwards. Compare which actions would still work using only what was available to the agent. Where several actions would serve, keep those alternatives available when judging the result. If only the evaluator knew which action would work, find a way for the agent to obtain the missing evidence or choose an action supported across the cases it cannot tell apart. A failed attempt can supply a corrected decision or a reason to stop.

Trace how examples were made. Link those from which an answer could be carried across, including shared scenarios, source instances and near-duplicate trajectories. Keep linked groups together when dividing examples between construction, adaptive validation and final evaluation. If one group spans the material, seek independent cases or limit the claim. Keep the final cases outside training and repeated candidate selection. Generated labels remain provisional until their result meaning is qualified.

#### SYSE.45:4.3 - Select and execute the learning mechanism

Choose how to turn the available experience into a target for the behavior being trained. Give that target to the selected learning algorithm.

| Available experience and intended change | Construct the signal | Further-use question and return |
| --- | --- | --- |
| A qualified action sequence demonstrates the needed behavior | Pair each retained decision history with the agent action it warrants. Keep tool observations as inputs, and fit only the intended agent outputs. Vary target identifiers and values across applicable examples while preserving their correct binding in each target action. | Does the policy choose the action on a new applicable input and abstain on an unsupported one? An unqualified successful transcript returns to result/trajectory assessment. |
| A recorded decision is wrong or unnecessarily costly | An experience-informed teacher proposes a corrected next action at that history. Qualify it against the task, interface and facts the student will actually have. Train the student on that history/action pair without the teacher's extra experience. | Does the correction remain warranted without hidden teacher facts? Obtain a needed fact or retain support if it does not. The old next observation follows the old action, not the proposed correction. |
| A search or deliberation procedure finds useful candidates | Preserve selected candidate comparisons, evaluation grounds and backtracking decisions as targets where their signals are available to the student. Distillation can transfer how candidates are generated or compared. | Test unseen alternatives and defeated evaluator premises. Imitating a planner's trace does not transfer its proof or guarantee. |
| Actual attempts supply outcome or process feedback | Bind feedback to the required result and protected conditions. When a final reward leaves the responsible decision unclear, use a qualified intermediate state or a discriminating action contrast to localize the target. Keep an uncertain credit assignment at that evidential strength. | Test the actual result and the relevant intermediate behavior separately. A higher reward cannot justify using a policy that duplicates an effect or loses access the task requires. |
| Qualified comparative judgements express a preference | Name whose preference, the task/context, the compared action or answer pair and the grounds for its ordering. Give those pairs to a supported preference-training Method and implementation; return a missing judgement or implementation. | Preferred behavior still needs independent factual, permission and protected-result grounds. Establish any claimed effect from evidence of what happened. |

**Match the update to that signal.** Supervised learning fits qualified actions or corrected continuations; reinforcement learning uses attempted actions and qualified reward; distillation transfers the selected teacher or search behavior. CMP.7 supplies learner construction and the distinction between obtaining data, fit and further use. The selected implementation supplies the exact update algorithm, tokenizer and trainable parameters. Bind them to these data transformations and the later input format. Keep the configuration that actually produced each comparison.

For decisions separated by tool observations, [Engineering.Reference:26.4.1](../suite-reference/28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2641---learn-from-interleaved-actions-and-observations) constructs the learning histories, selects generated positions, calculates an outcome update and uses the changed policy with its retained tool. It explains how annotated calls, prepared demonstrations, justified preferences or changing stage objectives change the required input and what the update can teach. A useful call followed by a failed answer makes the limits of terminal credit visible.

When additional training attempts compete for a limited budget, [Engineering.Reference:26.4.2](../suite-reference/28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2642---allocate-training-attempts-and-select-the-update) obtains a probability measure, allocates and executes continuations, and consumes their qualified feedback in an update. It separates the allocation rule, entropy modulation and a selected backward operation, with explicit returns for missing probability access and changed resource or clipping conditions.

For an explicit strategy followed by conditional execution, [Engineering.Reference:26.4.3](../suite-reference/28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2643---learn-a-strategy-together-with-its-execution) constructs separate comparison groups, updates both choices and tests whether favorable outcomes are controllable by learning. When an action changes memory retained across sessions, [26.4.4 (Engineering.Reference:26.4.4)](../suite-reference/28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2644---learn-actions-whose-value-persists-across-sessions) obtains continuation credit, updates the present choice and consumes the retained information later. It compares value estimates, a recurrence heuristic and controlled memory-editing trials, with returns for changed recurrence or unreliable help.

When an external procedure supplies useful demonstrations, [Engineering.Reference:26.4.5](../suite-reference/28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2645---transfer-a-procedure-through-teacher-guided-learning) explains how to select hard targets, teacher distributions or outcome feedback, compute a first update and execute the changed policy after a fresh observation. It also compares three responses to inadequate guidance: change its weight, obtain better evidence for the teacher, or adapt the teacher itself.

To choose which recurring guidance to learn or retain, [Engineering.Reference:26.4.6](../suite-reference/28-engineering-reference-26---construct-a-guard-a-learning-upda.md#engineeringreference2646---select-what-to-learn-and-reassess-the-support-that-remains) constructs the intervention, qualified target, first updates and subsequent joint support arrangement. It shows why removing either guide alone can preserve the result while removing both loses it, how a new fact changes the next assistance decision, and when keeping an aid or obtaining a converter is preferable.

**Which part of tool use needs training?** In Tool-Internalized Reasoning, the model learns to identify a tool from its description, reconstruct the description from its token and associate the tool with requests it can serve. To teach when to call it, give the history up to each decision and demonstrate the warranted action. Use later feedback to refine tool and argument choices only when it distinguishes those choices. Check the service effect separately.

In the reported two-step setup the model selects tool tokens, receives documentation for the selected tools and then generates arguments. If you adopt this arrangement, keep that lookup and verify that the description matches the interface the executor will use. Test selection before lookup and argument construction afterwards. Could retaining an explicit description or a converter do the job at lower cost?

When reducing repeated procedural guidance, vary only the contribution intended to become unnecessary. Keep execution and current observations available. Vary the interface while keeping the remaining input fixed. If the same input would require incompatible calls and there is no way to learn which interface applies before calling, no policy on that input can guarantee a correct call. For a stable mapping with sufficient inputs, check how reliably the policy actually applies it. Restore needed support rather than rewarding unsupported fluency.

**Bound repeated and episode-local updates.** Identify the state or parameters being changed, the qualified signal that permits an update, the experience retained, and the lifetime/reset rule. An episode-local adapter may be discarded at the end; durable shared parameters need a recoverable baseline and regression tests across later tasks. A runtime hidden state or learned memory token is not automatically either shared-parameter learning or an external text record. SYSE.52 prepares the exposed working representation, SYSE.43 maintains separately persisted episodes, and this Method governs selected parameter learning. Specialized backbone or latent-memory-module construction remains with its direct implementation.

Choose update extent and stop from applicable held-out behavior and the available means. Test older useful restraint and correct actions alongside the new target. A recurring failed attempt can identify a behavior to correct. Treat it as a positive example only if the selected target, such as appropriate restraint, was itself warranted. Reset, revert or return the unqualified signal when the update destroys earlier required behavior.

#### SYSE.45:4.4 - Compare the intended later use

Use SYSE.46 to make the comparison that answers the engineering question. To find what training changed, compare the original and trained policies on comparable work with the same access to support and the same rules for providing it. The policies may [elicit different help](68-syse-46---test-an-agent-and-its-support-in-representative-wo.md#syse4643---observe-attempts-and-localize-failures). Before removing an aid, trace how the agent would still obtain each indispensable input (§4.3). Where withdrawal remains possible, use existing evidence or compare work with and without the aid, keeping the policy fixed and retaining the other support intended for use. Where several aids supply the same operation, try the combination you intend to keep. Removing either aid alone can leave the other doing the work.

To choose what to put into use, compare the complete alternatives. Check results, necessary access and use, warranted restraint, side effects and total effort. A trained policy may improve on the original when both work without guidance while the original with guidance still gives better results. A decision to change the arrangement depends on which results are acceptable, who decides and what the change costs. Use separate evidence for work beyond the cases used to choose a candidate. For a fixed finite set, an independent criterion applied to every member can settle a property for that set.

Test delayed or shifted use when the claimed benefit includes persistence or adaptation. Identify intervening model, memory, controller or source changes before attributing a difference to training. A policy that uses fewer tools while missing a newly changed fact fails that receiving use.

Retain, revise or reject the candidate according to the comparison. Return bad feedback to its supplier, unsupported transfer to the training question and runtime routing defects to SYSE.47. A learned predictor or auxiliary target retains its MMP/CMP meaning; correct predictions alone do not establish a useful acting policy.

### SYSE.45:5 - Archetypal Grounding


#### SYSE.45:5.1 - A converter, a learned interpretation and two failed withdrawals


This example separates a calculation the agent could entrust to a converter, a choice it might learn and facts it will have to obtain at the time. A service accepts an interval in seconds. The engineer uses the current interface to establish the target, revision and actual effect. For already structured input `duration_ms=12000`, a deterministic conversion returns `seconds=12`. Under the supplied conditions that small controller is adequate and cheaper to construct and qualify than an adapter. Stable recurrence alone supplies no reason to replace it.

Now consider requests for the sampling schedule. “Take one reading every twenty seconds” specifies the interval. “Take three readings each minute” specifies a count. A reading every twenty seconds gives three in each full minute of uninterrupted operation when readings at the start count and those at the end belong to the next minute. Check the start and boundary rule. Uneven spacing can also give three. Find out what the readings are for. If the requester leaves spacing to the engineer and even spacing serves the use, the engineer can choose twenty seconds. If the requester needs observations at three particular times, obtain those times and check whether this service can provide that schedule. For an inquiry about an existing setting, read the setting.

The converter still works once a duration is known. Compare a phrase-rule parser, continued specialist help, and an adapter with the same converter, current interface and executor. In this constructed case, representative source examples establish that a small phrase rule leaves many intended forms unsupported. Over the expected request volume both expanding the rule and continuing case-by-case specialist interpretation cost more in the engineer’s estimate than the trial with subsequent supported use. This estimate includes preparing targets, running tests, keeping specialist help for exceptions and falling back to the current arrangement if the trial fails. On these grounds, the engineer uses C.11 to select the bounded adapter trial. If the choice turns on how often the parser fails, a sample of actual requests can guide that estimate. Where training is unavailable, use a suitable parser or retain specialist help.

Training histories include the request, any instructions about timing, the applicable tool definition, the current target and revision and the observations available before a call. Vary the phrases, rates, durations and identifiers. Include the same request for three readings with different instructions about timing. When the agent lacks a unit or a choice of spacing that matters, teach it to obtain the missing information unless an agreed convention or delegated choice settles it. With discretion over spacing, allow any schedule the service can provide that serves the same use. The executor checks permission, binds the operation to current state and verifies the result. Preparing the learner on tool meanings and demonstrating when to call the tool address different failures. Judge any subsequent reward against the operation, its arguments and the results to protect.

The trial above keeps the converter. In a separate experiment the engineer asks which of two contributions could safely be withdrawn. In the first case the policy must convert a duration unaided. In the second it must choose the current argument name without the updated interface description. Suppose the interface could require either `seconds` or `duration_ms` for the same request, with only that name accepted and no other evidence of which applies. The policy cannot guarantee the right name from the request alone. To see what this policy actually proposes after each withdrawal, the engineer inspects its calls on held-out inputs. The executor checks the first duration against the request and the second argument name against the current interface. It rejects both calls.

| Input and condition | Candidate output and observed defect | Supported repair |
| --- | --- | --- |
| `duration_ms=12000`; the applicable definition still says the argument is seconds, and current target/revision are present | `seconds=12000` instead of 12. The stable conversion is wrong despite sufficient inputs. | Retain the small converter or restore guidance; if learning that mapping remains worthwhile, repair its targets and test new values. Another current-state lookup cannot supply the missing transformation. |
| The provider changed to a millisecond argument, but the new definition was omitted from the input; the old call uses `seconds=12` | The call no longer matches the current interface. Restoring the fresh definition, with the same weights, yields the supported `duration_ms=12000` call. | Retain the required interface observation and repair its retrieval/input path. Training on old documentation cannot supply an unobserved future contract. |

The first case calls for a reliable conversion, the second for access to a changed definition. To assess whether the agent learned to interpret requests, compare its choices before and after training with the converter and current interface available in both. Include fresh requests with ambiguous timing, unsupported units and an earlier attempt whose reply was lost. Keep the initial choice visible even if the executor later prevents an error. Record intervening changes to the adapter, provider, controller and memory before attributing a delayed benefit.


#### SYSE.45:5.2 - Construct a corrected continuation from a recorded history


This example shows how to use knowledge gained after a mistake to teach a choice the agent can make before it knows the outcome. A recorded history H contains the permitted outcome-lookup operation, the original attempt A17, an acknowledgement followed by a lost reply, and the customer's limit of one effect across all attempts on this request. The interface gives no guarantee against a second effect on repetition. The recorded next action was an unsafe repeat of the mutation. An experience-informed teacher, using that failure and other qualified episodes, proposes `lookup_outcome(attempt=A17)`.

The engineer checks that the learner will have the attempt identity, the permitted lookup and evidence that the effect is unresolved. A17 could have taken effect or it could still be pending. Looking up A17 is useful in both situations. Give the learner H without the teacher's later experience and train it to choose the lookup. Keep the old next observation with the repeated mutation that produced it. To judge what the lookup returns, exercise it in a separate test or use applicable evidence about the service.

The training example fits only the corrected agent action. If H had lost A17 or the lookup contract, restore that input or target obtaining the missing contribution instead. A final success reward alone would not identify whether safe recovery or a lucky duplicate caused the result; the supplied intermediate attempt/effect state localizes the unsafe replay decision. For a contrast try a response that rules out both a past effect and any later one. Compare the feedback with what the agent could infer from each reply. A hidden difference in outcome alone cannot justify different choices at the same visible history.

For a preference branch, the service owner may compare two factually supported reports and prefer one that exposes unresolved status before optional explanation. Record that owner, task and report pair with the judgement. Before using the pair for that preference, check that both reports describe the facts and any unresolved outcome accurately and that the work kept to the agreed effect limit.

Compare the trained policy with the baseline on histories held out of training and selection. Hold out all related variants of those histories too (§4.2). Vary attempt identities and include known and unknown outcomes, a missing lookup and situations in which the earlier policy rightly declined a repeat. For an episode-local update, state when the adapter resets. For a durable update, test whether the policy still exhibits the required earlier behavior after learning the new target. The result is a candidate and bounded evidence, not an inferred successful deployment.

### SYSE.45:6 - Bias-Annotation

Training sources often favor tasks with cheap, automatically scored outcomes. A high reward can conceal poor currentness, unsupported actions or a narrow domain. Keep specialist criteria and the external contributions of the intended work visible throughout selection and qualification.

### SYSE.45:7 - Conformance Checklist

- For a training candidate, identify the decision to improve, the information available then, the baseline and the parameters or adapter to change.
- For an improvement attributed to training, compare policies under the same conditions for obtaining support. For a proposed withdrawal, check the combination that will remain with the chosen policy.
- Experience and feedback have qualified result meaning, including useful failures and restraint.
- The experience transformation and learning mechanism match the target and available feedback; corrected targets are warranted by the student's available history.
- Update lifetime, retained/reset state and regression checks are explicit where repeated learning is used.
- Construction, adaptive validation and final comparison remain distinguishable.
- The evidence for later use supports the claimed change, supports keeping the current arrangement, or identifies what qualification is still missing.

### SYSE.45:8 - Common Anti-Patterns and How to Avoid Them

**Train on every successful transcript.** Trace the result back through any corrections to what the agent could observe before each choice (§4.2). What did the agent do and what did others supply? Where the evidence leaves their contributions unclear, limit what you attribute to the agent. Exclude incidental answers and unsupported labels.

**Reward fewer calls.** Preserve actual task success and required fresh access.

**Distil away the checker.** Establish what the policy can do with the help that will remain (§4.4). Retain independent checking where the claim or the terms call for it, as well as any needed current evidence and permission.

### SYSE.45:9 - Consequences

The policy can make a stable contribution with less repeated guidance or deliberation. Training introduces data, computation, maintenance and regression costs. A retained tool, source lookup or human contribution may remain the better complete arrangement.

### SYSE.45:10 - Architectural Rationale

Changing parameters is a distinct development intervention. Separating it from memory and controller construction permits a fair comparison of means and a useful return when training is unavailable. The policy's later behavior is evaluated together with its retained execution arrangement because the task depends on both.

### SYSE.45:11 - SoTA-Echoing

The practice question is which stable contribution can be learned without losing necessary external support. [Tool-Internalized Reasoning, ACL 2026](https://aclanthology.org/2026.acl-long.2077.pdf), §§3.3–3.5, separates tool-semantics acquisition, trajectory warm-up and tool-reasoning optimization. This Method uses that distinction to diagnose what the learner must acquire; its specialized tokens and reward design remain optional direct implementations, and real-tool coverage and functionally equivalent tool labels limit the reported reach. The general statement in §3.6 about inference without external documentation does not describe all the reported steps. See the [two steps on p. 4](https://aclanthology.org/2026.acl-long.2077.pdf#page=4), the [tool-update test on p. 9](https://aclanthology.org/2026.acl-long.2077.pdf#page=9) and the [instruction on p. 15](https://aclanthology.org/2026.acl-long.2077.pdf#page=15). The test varies tool descriptions and names. Establishing which edition is in force at execution is a separate engineering task.

[Skill0 v2](https://arxiv.org/html/2604.02268v2) supplies a guidance curriculum whose budget ultimately reaches zero, with execution retained. [SLIM v2](https://arxiv.org/pdf/2605.10923v2) offers contribution-based retention and retirement. The connected Reference application selects the actual intervention and rechecks the joint support after learning or removal.

[Sample-Efficient Learning from Agent Experience v1](https://arxiv.org/html/2607.21051v1), §3, supplies the teacher-at-recorded-history construction above. Its useful target can avoid new interaction during target production, while the recorded successor still belongs to the original action. Generated corrections require qualification; task-specific consolidation and cross-task transfer remain different evidence claims.

Choose the contribution to train and the external support that later work will still need. Compare a fixed-model controller or retained guidance on the same whole-task cost basis. The exact learning algorithm and its evidence stay within the selected source edition; a changed interface or a failed untouched use reopens that reliance.

### SYSE.45:12 - Relations

E.23.CDI frames development for later work and E.10.LRN identifies the changed subject. CMP.7 supplies learner construction. SYSE.49 supplies missing qualified interaction experience; SYSE.46 supplies configuration and longitudinal comparisons. SYSE.42 preserves actual execution, SYSE.43 supplies retained context, and SYSE.47 supplies the separate controller intervention. MMP.8.SD/MMP.17 govern decision-model or surrogate targets when those are selected.

### SYSE.45:End
