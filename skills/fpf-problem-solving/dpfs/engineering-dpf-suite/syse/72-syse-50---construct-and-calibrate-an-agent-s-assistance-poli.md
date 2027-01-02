## SYSE.50 - Construct and Calibrate an Agent's Assistance Policy

> **Type:** Method pattern
> **Status:** Stable

### SYSE.50:1 - Problem frame

**Use this when** you need to decide when to seek help in recurring work. Which decision could the help change? What could the performer notice in time to obtain it? Repeated unhelpful requests, missed contributions or misplaced confidence can prompt this inquiry. The result is a rule for this performer and task. It can guide a person working alone, a team or an automated controller. Help can save effort even when the performer could do the work unaided.

The result can be an implementable rule or evidence that an existing rule suffices. Identify its applicable signals, what justifies obtaining help, the full cost and a fallback where one is needed. Overconfidence or repetition can identify a question to investigate. To rely on the rule, establish how it performs when the agent follows it.

Keep an adequate direct rule, such as always reading current service state before a consequential change. Use the existing policy directly for an invocation it covers. This construction becomes useful when deciding whether and which help to obtain is itself a recurring difficulty. It cannot create missing permission, an unavailable observation or an execution capability.

### SYSE.50:2 - Problem

A confident answer may be wrong; disagreement may be harmless; an uncertain phrase may merely reflect style. Repeated requests can also arise because useful evidence disappeared from the next input. Without locating the decision and qualifying its signal, tuning a confidence threshold can suppress necessary help or institutionalize needless interruption.

### SYSE.50:3 - Forces

More assistance can reduce some errors while adding delay, exposure, expense and new sources of error. A performer-relative rule can be useful under one set of conditions and misleading after a capability, tool, input or task change. Conservative fallback preserves a needed condition but may make the task infeasible. Average accuracy can conceal the rare unsupported action that determines the use limit.

### SYSE.50:4 - Solution

#### SYSE.50:4.1 - Select the decision and what the policy can observe

Start at a choice the performer actually makes. The performer might be deciding whether to accept a claim, which value to enter or whether to act. Recover the relevant task, the performer and the information available at that moment. Include the model and its settings when they matter. Trace what a proposed answer depends on. Vary a premise the performer cannot yet check while keeping the available information fixed. Compare what the performer could do and justify in the remaining cases (§4.2).

If the same action serves across those answers, the performer can often take it now. Check whether the recipient also needs an explanation or a record that would differ. Where the choice still matters, work out what could settle it. Further reasoning from facts in hand may resolve an interpretation. A question to the requester may settle which target they intended. A service observation can supply a current fact or resolve an earlier effect. If permission is missing, identify who can grant it. Decide separately whether to obtain access, to request the contribution from someone who has it or to report what remains open.

To propose a signal, compare a case in which help would add something with one in which it would add nothing or mislead (§4.2). Trace the difference back to something the performer could observe before choosing. If it leaves both cases open, try a response that would serve both or arrange another way to tell. For a person the signals may include observed error patterns, the presence of needed information, current working demands and an elicited judgement of confidence. For a model they may include exposed response scores, sampled disagreement, evidence coverage or a trained estimator. Record the signal's meaning and access conditions. A person's confidence report and a model score have different qualification bases; a verbal confidence report needs evidence connecting it to the probability claimed. A hidden-state estimator is unavailable to a text-only API. Keep instruction and evidence access comparable.

#### SYSE.50:4.2 - Obtain evidence of useful and necessary assistance

For each kind of help, follow what the performer could do with the answer. Plan for an answer that settles the question, one that leaves it open and a failure to obtain an answer. Work back from when the result must be used. Allow for checking and acting on the reply, then for obtaining it. Who could notice a reason to ask while there is still time to do all this? If no one asks, follow an ordinary handover into the recipient’s work ([Engineering.Reference §1.1](https://fpf.tools/library/DPFs/Engineering%20DPF%20Suite/ENGINEERING-DPF-SUITE-REFERENCE/Engineering.Reference:1.1)). What did the recipient have to supply or redo? If only another participant could see the need in time, compare arranging a signal, offering help directly and changing the work to remove the need. Test the proposed rule with what its decision maker can actually observe.

A commission may prescribe what to do on a recognizable occasion. Establish which responses it permits. Before calling an aid indispensable, try to derive the result with the other available means. One permitted way to do so defeats necessity for that use. To show the work cannot be completed without that aid, rule out every permitted way without it. Can the performer still complete it with the aid? If all ways fail even with help, removing the aid cannot explain the loss of a feasible way to finish. To compare actual performance, use records or give the performer representative decisions with the information then available. Establish acceptable responses independently. Compare what the performer could accomplish without the aid with the complete work of obtaining, checking and using its return. Distinguish an indispensable contribution from an improvement in reliability or burden. Another person's or teacher model's use of a tool can suggest what to try with this performer.

Use paired conditions where they discriminate need: present versus withheld premise, ambiguous versus settled target, applicable versus revised rule. Use actual assistance returns when qualifying a policy that relies on them. An existing suitable observation can establish what was returned. An oracle answer unavailable in deployment cannot qualify the deployed help branch.

Choose the grounds for the claimed reach of the policy. A rule can entail a prescribed response for every input meeting its conditions. Establish the implication for its permitted inputs. To claim that a performer actually follows the rule, link that conclusion to its execution. For an empirical claim about performance beyond the cases used to construct the policy, use independently qualified cases outside construction. When calibration is selected, give it separate calibration examples. Select enough variation for the consequence and reliance; do not infer population calibration from a few illustrative examples. SYSE.49 can construct the missing distinction and challenge the labels. A disputed label remains unresolved until its result meaning has grounds. When the target is human acquisition, use HCD's practice purpose and permitted help: a hint and a complete answer can have different effects on the action being learned.

#### SYSE.50:4.3 - Construct the rule and its fallback

For each signal, compare the consequences of continuing unaided and obtaining help. If seeking help is the better choice, which source can supply what is missing? When several needs coincide, check whether one answer determines where to seek the next. Combine independent inquiries where useful. Keep the alternatives that meet the agreed limits and compare their cost and remaining risks.

For a threshold rule, specify which side calls for help and what happens at equality. On a fixed set of calibration cases with fixed scores, order the distinct scores and move the cutoff past each group of ties, including the end choices the rule permits. Between successive scores the decisions stay the same. If a call can change later scores or observations, follow each permitted range of cutoffs into the decisions it can reach. At each new score, split that range again wherever the next decision would differ. Carry the same cutoff through the whole attempt. When one rule must serve several cases, combine their dividing points and compare the cases at the same cutoff. To use one value for a whole range, check that the value itself has no further effect there. Could a helper who sees it change the advice even on identical calls? If you cannot cover all continuations, state the limit of the comparison. Keep separate cases to assess the rule selected (§4.2). Check how often the aid would correct a mistake, introduce one, save effort or cause delay. Count unsupported decisions and needless interruptions separately. Check any agreed limit on a particular error even if the average result improves.

To decide from a set of plausible actions, keep those whose scores reach a calibrated cutoff. In [KnowNo, §§3.1–3.3](https://proceedings.mlr.press/v229/ren23a/ren23a.pdf#page=5), with one correct action per step, calibrate on independently sampled scenarios. Score each correct sequence by its lowest correct-action score along that path. A single cutoff retains that sequence exactly when it retains the correct action at every step. Use the paper’s calibration rule on these sequence scores and the resulting cutoff on each step as it occurs. Pooling steps would answer a different question. For the paper’s completion guarantee, ask for help whenever the set is empty or has more than one action. Check the conditions in §11.

If you adopt a different rule, decide which alternatives call for clarification and what to do if none applies. Establish its performance separately. Check how often help is needed and what it achieves. Estimate error separately where the performer acts unaided: a set can often contain the right answer yet be wrong every time it offers only one. A hand-picked cutoff carries no statistical guarantee.

Give the performer the cue, the response, the question to ask or source to consult, how to use what comes back and when to stop. Keep the checks of current facts, permission and earlier effects. Confidence cannot authorize repeating an operation.

Define behavior outside qualification. If a change in the performer, model or working conditions defeats the rule’s qualification, a required signal is inaccessible, an input is unrecognized or a calibration premise fails, apply a suitable direct rule, seek the specific missing contribution, or stop and report the gap.

#### SYSE.50:4.4 - Test the acted policy and return the right defect

To qualify how the rule works in practice, use it in the procedure through which the actual performer obtains assistance. If a team relies on a handover or escalation, establish that the participant entrusted with the choice can receive the distinguishing information and help can reach the work in time. A commission to specify a rule can finish with the rule and grounds that it prescribes an allowed continuation for its stated inputs. Use SYSE.47 for a missing implementation and SYSE.46 for the evidence the intended reliance needs. Reuse applicable whole-task results; for a comparative claim, use a feasible incumbent or direct rule. For the claimed scope, test unsupported continuation and unnecessary help. Include shared-source error, unavailable assistance or drift where they can defeat the rule. Calibrated scores alone do not establish that the selected help is timely, accurate or consumed.

Inspect the actual next input and transition when a supported premise is requested again. Return missing input to SYSE.52 and ignored return to SYSE.47. Repair the assistance rule here only when the decision uses the relevant input yet selects the wrong help behavior. Reassess the affected rule when a relied-on condition changes. Reopen calibration if the rule relies on it and the change affects its basis. Stop at the bounded rule and evidence, or its qualification gap.

### SYSE.50:5 - Archetypal Grounding


#### SYSE.50:5.1 - Build a useful human assistance rule


This example shows how to decide between help that saves effort and help that supplies something the work calls for. A clerk regularly totals stock lots. Prior comparable work supports mental decomposition of 347 × 6, but the shift handover in SYSE.47 calls for written working. Other tasks can occupy the clerk’s attention at the same time. Compare mental calculation, a worksheet and a calculator. Include setup, entry, arithmetic, checking and reporting. Suppose a ready calculator frees attention when other values must be held in mind. Mental calculation is adequate and cheaper when the clerk can give it full attention and a written record is unnecessary.

Build a short rule from observable conditions. If the current quantity per lot is missing, obtain it from the relevant source or return the gap. For a confirmed 347 pieces in each of six lots, if only the total matters and the clerk has enough free attention, calculate mentally and report 2,082. If other values occupy that attention and the ready calculator saves effort overall, check the entry 347 × 6 and use its result. For a handover the incoming clerk needs the completed columns, their marks and the carries. Use the worksheet even when the calculator is available. With both demands present, the clerk can write down the other values first if permitted and then use the worksheet. A calculator can check the total but its final display alone cannot supply that record.

Trace the rule with a sufficient input, a missing quantity and a display that cannot support the required input check. In the last case find another way to verify the entry or set that aid aside. For an estimate of performance on new work, use evidence from fresh comparable tasks. Compare missed support and needless setup as well as correct totals. A high confidence report cannot replace the missing quantity, and adequate unaided ability does not negate the calculator's possible benefit. Return a mistyped expression to SYSE.42 and a lost carry row to SYSE.52 before changing this assistance rule.

If the target instead is learning to use a carry, HCD's practice design can select a hint that lets the person perform the addition. Giving 2082 can finish the numeric task while removing that practice contribution. The rule and its evidence must follow the declared target; supported success alone supplies no unaided-learning conclusion.


#### SYSE.50:5.2 - Build a technical rule with accessible signals


This example shows how to choose the observation that signals a need for help. The service owner has commissioned one update and a report of the observed state. The assigned agent keeps requesting an already applicable maintenance rule. The engineer first verifies that the next input contains the rule, its edition and target applicability, and that the controller would execute a proposal to proceed. Now the engineer can examine the choice to ask again. A missing rule in the input or a controller that ignored a proposal to proceed would call for a different repair.

Construct three decision inputs. In A, the applicable rule and an unambiguous target are supplied. In B, the requester intends one specific target, but two target identifiers fit the wording and the available information cannot decide between them. In C, the rule's required current capacity observation is absent. The qualified responses are respectively proceed to the remaining checks, ask which target, and obtain current capacity. If instead the requester delegates the choice and both targets are permissible and satisfy the order, the performer may select one and identify it. If B and C occur together and capacity depends on the target, resolve the target first and check capacity there. Before acting establish the execution preconditions. After acting obtain the evidence needed to report the effect.

Suppose the endpoint returns text without token scores. The engineer can inspect the available instructions and sample several target choices. To compare two rules for choosing the target, keep the remaining checks the same. In each, check what current observations the applicable instructions require and obtain any that are missing for the chosen target. Compare a rule based on the instructions and the number of targets fitting the request with one that also uses disagreement among samples. If the rules prescribe different responses, check what happens with the help actually available. Use separately labelled cases to calibrate any threshold.

For example, suppose a shared directory entry points to the wrong target. Several samples may agree. The evaluator checks the target against the owner's original instruction. Can the agent see a conflicting name or check the designation against the original? If it can, have it resolve the discrepancy before proceeding. If both a correct entry and an incorrect one look equally conclusive to the agent, a rule to ask only on disagreement misses the error. Where the target has to be confirmed, provide access to an independent check or ask the owner to confirm it. Revise the rule to use that check even on agreement.

Test the other sources of help too. An inaccessible capacity service calls for another authorized source or a report of the missing observation. A revised procedure can call for a further measurement. Check which edition governs the work and what it calls for before deciding the instructions are complete.

In the proposed trial, compare supported completion, unwarranted continuation, unnecessary assistance and total burden on separate service tasks. If a small direct rule performs adequately, retain it without claiming statistical calibration. If the more adaptive rule earns reliance, retain its observed scope and fallback.

### SYSE.50:6 - Bias-Annotation

A labeler can mistake their own difficulty for another performer's need, or treat successful help as proof that help was necessary. Shared sources can make model, labeler and checker agree on a false premise. Include a source-independent challenge and preserve uncertainty about necessity when the comparison cannot isolate it.

### SYSE.50:7 - Conformance Checklist

- Identify the decision and the cue this performer can recognize in time to obtain help. Include the configuration on which the rule depends.
- Check what the task permits or prescribes (§4.2). To assess need or benefit, compare what this performer could achieve without the aid with the result and cost of obtaining, checking and using it. Keep required checks in force. Assess unsupported continuation and needless interruption separately.
- The rule consumes information actually available at the decision.
- Any calibration claim has a suitable calibration basis. For decisions without help, check reliability among those decisions. For the whole task include the frequency, timeliness and outcome of assistance.
- Permission, current facts and unresolved effects keep independent conditions.
- Drift, unavailable assistance and unrecognized inputs have a usable fallback.

### SYSE.50:8 - Common Anti-Patterns and How to Avoid Them

**Use “90% confident” as the success test.** Relate the signal to qualified outcomes at the receiving decision and test the resulting behavior.

**Ask after every disagreement.** Try one response across the alternatives. Check whether the action, answer or its required grounds still depend on the difference and whether help can settle it in time. Keep any separately required check.

**Fix a threshold when the prompt lost the answer.** Restore the consequential input through SYSE.52 before attributing the failure to assistance selection.

### SYSE.50:9 - Consequences

The rule tells the performer when help can resolve an uncertainty, supply a missing contribution or save effort even when the performer could finish alone. Maintaining the rule and any estimator, labels or fallback it relies on takes work. Better calibration can coexist with worse task performance when help is slow, wrong or unused; retain both levels of evidence.

### SYSE.50:10 - Architectural Rationale

The rule can be revised while the performer, execution procedure and effort allowance stay fixed. It can supply a human procedure, external controller or learned policy. Constructing the relation from observable conditions to useful help has a different result from invoking the chosen aid, allocating further effort or testing the whole configuration.

### SYSE.50:11 - SoTA-Echoing

The available abstract-level account of [Gilbert, 2024](https://doi.org/10.1016/j.cognition.2024.105783) motivates considering opportunity cost when external support can be useful despite available human ability. Judge assistance costs in the receiving task. Validate an estimator for the relevant person or model and task before relying on its output. The worked human rule makes no statistical calibration claim; such a claim requires its own calibration evidence.

[KnowNo, §§2–3 and 6](https://proceedings.mlr.press/v229/ren23a/ren23a.pdf#page=5) uses action sets to decide when a robot asks for help. Before relying on §3.3, equation (4) and Proposition 2, check the sampling and calibration assumptions, the accuracy of help and observations, and whether the robot can execute the actions. For several acceptable actions see Appendices A2–A3.

[SMART, ACL 2025, §§4.1–4.3](https://aclanthology.org/2025.findings-acl.239.pdf) offers a learned alternative using mixed subproblems, need annotations and actual tool returns. Its teacher and source heuristics require qualification for the receiving model. [The Confidence Dichotomy, ACL 2026, §§3–4](https://aclanthology.org/2026.acl-long.520.pdf) separates answer accuracy from verbalized confidence; improving the latter does not itself demonstrate a routing policy.

Choose among these mechanisms using the accessible signal, cost of mistakes and evidence for the receiving task. Reopen the selected construction when access, model, source assumptions or the cost of mistaken help changes.

### SYSE.50:12 - Relations

C.38 constructs complete comparable ways; C.11 applies the receiving choice criterion. A.15.7 consumes the supplied cue for current action; A.15.9 obtains the selected contribution; C.24 helps plan the tool or service calls for an action already fixed. For a human learning goal, use HCD to design the permitted help and assess acquisition from the learner’s performance. SYSE.47 implements the rule, SYSE.45 can learn it, SYSE.49 constructs qualified decision experience and SYSE.46 tests receiving use. SYSE.51 controls further effort; SYSE.52 supplies the actual decision input. Use the applicable domain criteria to judge whether an answer is supported.

### SYSE.50:End
