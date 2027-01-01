## OPS.18 - Control Operating Quality and Reliability

> **Status:** Stable


### OPS.18:1 - Problem frame

**Use this when** a product may fall outside its specification, a service objective or promise is at risk, failures exceed the agreed allowance, a recurring process changes, a lot needs acceptance or an incident raises a containment, recovery or recurrence-prevention question.

Begin with the result at risk, the affected population or configuration and how you will judge the result. Use evidence suited to the question. State what it establishes, including any scope or uncertainty. If a response is needed, identify the available action, authority and conditions, or what prevents a decision.

This pattern governs operating decisions about quality and reliability. A monitoring account is one input. An applicable product specification, clinical decision, statistical method or engineering acceptance result may be another. If the question is only how to define and reconcile observations, use OPS.15. If a current response policy and adequate evidence already settle the action, apply them directly.

For example, twelve nonconforming items in a sample can trigger investigation under a process-monitoring rule. A lot-disposition decision still needs its own acceptance basis. Under a different policy, exceeding a software service's error budget can pause discretionary changes while urgent restoration continues under the responsible authority.

### OPS.18:2 - Problem

Different quality questions are often compressed into one status: the process looks stable, the customer objective was met, the lot passed or the service is restored. Each statement needs different evidence and supports a different action.

A dashboard can therefore look satisfactory while the actual service remains impaired. The opposite failure reacts to every fluctuation as a process change, consuming effort and destabilizing work without a suitable monitoring basis.

### OPS.18:3 - Forces

| Force | Practical tension |
| --- | --- |
| prompt response and false signals | Earlier detection can help containment while unsuitable thresholds create unnecessary interventions. |
| stability and acceptability | A stable process can repeatedly produce output outside specification. |
| aggregate service and local consequence | A good average can hide an affected customer group or a short severe incident. |
| restoration and causal understanding | Service may be recoverable before the cause is fully established, while recurrence prevention still needs investigation. |
| continuity and protected conditions | Urgent recovery work requires the capability, authority and protections of its actual operation. |

### OPS.18:4 - Solution

#### OPS.18:4.1 - Identify the result at risk, how to judge it and who can act

Identify the result at risk. Does the question concern conformity of the output, correct responses, timely service, availability or restoration? Establish the population, configuration, period and consequence of failure. Identify who can decide on continuation, containment, acceptance and restart.

Find the source of each criterion. A product specification gives the acceptable characteristics of the output. A service objective gives a target for the eligible work. Use OPS.13 to check which result the provider actually promised and to whom. A statistical control limit helps detect a departure from the behavior expected under a model. For each finding, look up the response that the operating policy permits or calls for.

If the observation already calls for protective action, act within your authority or alert whoever can act in time. Continue any investigation or recovery work still needed.

#### OPS.18:4.2 - Select the evidence branch

| Current question | Evidence method | First operating use |
| --- | --- | --- |
| Has a recurring process changed from its established behavior? | A suitable statistical monitor with a qualified baseline, sampling rule and response policy. | Continue observation or investigate and contain the affected process/result. |
| Is event-based service meeting its objective? | Definitions of good and eligible events, observation coverage, reporting window and permitted loss. | Report the result against the objective. When a response is needed, apply the authorized policy or identify the missing decision. |
| Should a particular lot or result be accepted? | The applicable acceptance terms and evidence for that lot or result. For sampling, include the qualified plan, defect definitions and risks. | Accept, reject, segregate, rework or obtain the missing acceptance result. |
| Can an impaired service be restored or restarted? | Evidence of the failure, containment or repair, and the required restart conditions. | Restore service when its conditions hold under the appropriate authority. Continue an investigation if the remaining question requires it. |
| What prevention does an incident or near miss need? | Reconstructed events, material explanations and sufficient support for feasible protective measures. | Select and verify prevention under :4.4, retaining the limits on the causal conclusion. |

Use the branches that bear on the requested finding, the response or the grounds for either. A monitoring signal, lot acceptance and authorization to restart each need evidence for that particular conclusion.

For recurring variation, check that the observations are comparable, the baseline is appropriate and the model fits the data. Changing sample size, seasonality, clustering, rare events or dependence can change the required monitor. When a simple chart is inadequate, use an applicable qualified design, develop one within your competence or obtain specialist help. Establish the defect or result definition, sampling, grouping, time order, baseline, plausible dependence or drift, costs of false and missed signals, and when each response could still help. Allow for the time to act and establish whether finishing at the limit would suffice. A usable design identifies its population and model, detection and false-signal performance at specified changes, observation burden, and the rule the operator can execute.

If one signal starts an investigation, compare the chances of at least one signal in time to act under each rule. Do this at the baseline and for the change of interest. For a fixed set of independent checks under the model in question, multiply the probabilities of no timely signal and subtract that product from one. For a nonempty list, even if the checks are dependent, the chance of at least one timely signal is at least the largest of their individual chances and at most their sum or one, whichever is less. Every such signal counts for the event, but a sum can count the same run several times. For a fixed list the sum is the expected number of checks that signal in time. For an exact chance or a tighter comparison when needed, account for how the checks depend on one another. If the schedule adapts, include whether each check occurs at all. For staffing, also count false, late and repeated alerts that need a response.

For an event-based service, define the good and eligible events at the service boundary that matters to the recipient. Check omitted events, important subgroups and observation delay. A fast failure can require a timely alert before an end-of-window aggregate is available.

For acceptance, identify the item or result, the governing criterion and the evidence or act it calls for. A qualified statement tied to one item can suffice under its terms. For a lot accepted by sampling, recover the lot boundary, defect definitions, sampling rule and consequences of erroneous acceptance or rejection. Use the qualified plan already available or obtain the relevant expert contribution.

#### OPS.18:4.3 - Interpret the observation within its evidence limits

Apply the criterion for the finding in question (§4.2). Where it calls for a quantity, calculate the measure or establish a bound for the relevant population. Use OPS.15 when event identity, coverage, timing or missing observations affect the answer. Check what the policy accepts as grounds to act and whether the remaining uncertainty could change the response.

A process signal can warrant investigation or containment under the monitoring policy. A causal claim calls for evidence from that investigation. For conformity, compare the output with its specification even when the chart shows ordinary variation. To assess process capability, establish the stability of the process and relate its variation to the specification limits.

**Which results would changing the setting improve?** Take the action due on the affected item or service. For a change to subsequent work, establish what the observation predicts over the time the new setting would actually apply. Separate the contribution of the previous setting from the disturbance. [Compare corrections at the available times](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c43451---coordinate-recurring-work-and-separately-timed-actions), including the cost of changing and what else would have to wait. A defect can need immediate attention even when the best setting for the next job stays the same.

An error budget expresses the service loss allowed by an objective for a particular population and period. For a known number of eligible events, confirmed losses alone can put the service over budget. If the number can still change, check whether the losses exceed even the largest possible allowance before declaring a breach on that evidence alone. Look separately for a need to act on a rapid rise in failures. Apply the policy for the affected service. Safety, human and clinical protections still apply within budget.

Use a sample acceptance result for the lot and decision covered by its plan. Check what risk of accepting a defective lot the sampling plan allows. Sampling can leave individual defects undetected. Process stability and the effect of a correction each need their own evidence.

#### OPS.18:4.4 - Carry out containment or recovery and preserve continuing service

Select an action within the available authority: continue with observation, segregate affected output, pause a risky change, adjust admission, restore a known workable configuration, rework a lot or request the needed professional decision. State the affected scope and any service that must continue.

Establish that the required capability, access and human protections are in place. Obtain any missing contribution before starting work that relies on it. Use OPS.12 and OPS.13 if recovery competes with existing service or relies on extra cover. An urgent label can identify priority; the actual assignment and authority determine who may act.

Where containment restores service before the cause is known, state what remains unresolved. Enter the following inquiry when prevention still needs an explanation. Extending a correction to new operating conditions requires support for its protective effect there; a stronger causal claim needs evidence for that claim. Reuse sufficient existing results, and apply a qualified correction directly when they settle the action.

1. **Reconstruct the incident.** Compare what happened with the service promise, product specification or protection at issue. For a near miss, identify what was at risk. Establish which occurrences and configurations were affected, the sequence, the effects and any containment already performed. Use sources that cover the events in question, such as observations, permitted records or participants’ accounts. Seek a missing contribution when the reconstruction needs it. Distinguish observations from inferred links and identify missing facts that could matter to prevention.
2. **Develop the material explanations.** Follow contributing conditions beyond the immediate symptom, allowing several interacting conditions or rival accounts. Use B.5.2 when plausible explanations still need to be developed. For a disputed link, identify the existing observation, established mechanism or attainable test that could support or challenge it. C.28 helps qualify the causal conclusion; domain knowledge and evidence must supply the links in this incident.
3. **Choose supported prevention.** Trace each remaining explanation up to the point at which harm could still be prevented. Look for a way to remove a contributing condition or to detect it and intervene in time. Try a single safeguard wherever the paths meet. Compare retaining adequate protection, a narrow configuration or access correction, a change to the reusable way of working and a larger redesign where these are credible alternatives. Assess future exposure and avoidable consequences together with the full effort, delay, displaced service and other burden of each change. C.11 governs the choice; use C.11.CRC when the contribution of a finite change to the present arrangement needs that comparison. Zero loss in a near miss does not remove the exposed future consequence.
4. **Assign and verify the chosen change.** If a change is selected, name who will deliver it, the required result and its completion conditions. A recurring operating Method change belongs to OPS.16; choosing among ways to retain in an operating repertoire belongs to OPS.17. A local configuration, access or maintenance correction can finish as that correction. Verify completion separately from the restart conditions and later recurrence observations in :4.5.

Check how the proposed protection would work under each explanation that still fits the evidence. If they all support the same available correction, choosing a final causal account is unnecessary for that prevention decision. Retain the unresolved explanation wherever it limits a claim or later use. Obtain another observation when it can change the prevention, its permissibility or burden, or what the evidence warrants saying. If the worth or feasibility of that inquiry is itself unsettled, use C.11.DUA. Keep the protections in force and obtain any evidence the applicable procedure calls for.

#### OPS.18:4.5 - Verify restart and choose the next observation

Recover the condition under which service, normal production or discretionary change may resume. Use current evidence that establishes the required condition, or obtain the missing result. Depending on the condition, the basis can be applicable test evidence, a confirmed working configuration, restored service behavior, qualified acceptance or another required result.

Check the observation's scope and time. A restarted process, a new reporting period or an empty incident queue is not itself evidence that the defect was corrected. Preserve residual uncertainty and a response if the condition fails again.

Choose follow-up from how soon the operation needs to detect a change and what a delay would cost. A large isolated departure, a small persistent drift and a rapid incident can call for different observations. Before ending a recurring observation, use OPS.15:4.5 to check what other decisions, reports, assurance or recovery depend on it. If no use remains, end collection within your authority or propose the change to whoever can authorize it.

Return the supported quality or reliability conclusion, its evidence and the affected population or configuration. If an operating response is required, state the action, its authority and any restart or monitoring conditions. The existing account or display can carry the result.

### OPS.18:5 - Archetypal Grounding

#### OPS.18:5.1 - A process signal calls for containment and investigation

In this constructed recurring inspection operation, the supplied stable reference proportion of nonconforming items is p₀ = 0.02. Samples contain n = 200 independent, comparable items under the stated binomial basis. The local monitoring policy uses a three-standard-deviation p-chart rule and calls for segregation of the affected output and investigation when the upper limit is exceeded.

The upper limit is p₀ + 3√(p₀(1 − p₀)/n) = 0.02 + 3√(0.02 × 0.98 / 200), approximately **0.0497**, or 4.97%. The corresponding lower value is negative and is truncated to zero.

The next sample contains twelve nonconforming items: 12 / 200 = **0.06**, or 6%. This exceeds the specified upper limit. The practitioner applies the policy's containment and investigation response and identifies the sampled output, source process and current configuration.

The arithmetic establishes the signal under that rule. It does not identify why the items failed, determine another lot's disposition or show that the process is capable of meeting a product specification. The three-standard-deviation calculation defines the limit for this rule; it does not supply an exact confidence or false-alarm probability. With this low reference rate, a claim about false-alarm or missed-detection probability needs an appropriately qualified binomial or other statistical design.

Suppose the investigation finds a changed setup condition. Returning to the earlier setup and obtaining the required process and output evidence can support restart under the responsible authority. A single subsequent point below the limit is insufficient to establish every one of those claims. A persistent smaller shift may call for a monitor such as an exponentially weighted moving average (EWMA), which retains information from successive observations, if its detection properties fit the need.

Change the sampling premise. The 200 inspected items now come as fifty groups of four, sharing one setup within each group. In this constructed return, the qualified statistical supplier establishes a bounded model for the defect being monitored: all four items in a group share its conforming/nonconforming state; different sampled groups are independent; the stable reference probability is 0.02 per group. The sample's twelve defects occupy three groups. The count is therefore 3 of 50 independent group outcomes, not 12 of 200 independent item outcomes. The original 4.97% limit is inapplicable. With this model, its apparent trigger would correspond to at least three defective groups, with a baseline false-signal probability of about 7.84% per sample.

The operating owner needs to protect this finite campaign and decide whether a recurring-shift monitor adds a useful further result. The current product rule already holds any known defective group's output. The supplier is asked to compare early detection with the available inspection and response time, including a persistent rise from 2% to 6% defective groups. It returns these two explicit candidate rules under the stated independent-group model and fixed baseline:

| Candidate monitoring rule | Baseline false-signal probability | Detection probability if the group rate is 6% throughout the tested observations | Delay and use |
| --- | --- | --- | --- |
| Investigate at five or more defective groups in one fixed sample of 50. | approximately 0.321% per sample | approximately 17.94% per sample | Available after that sample; often misses this small persistent shift. |
| Investigate at ten or more in one prespecified, nonoverlapping block of four such samples, 200 different groups in total. | approximately 0.748% per block | approximately 76.57% per block | Uses four rounds of evidence; it does not provide an earlier warning. |

These exact-binomial tail calculations are a constructed statistical return, conditional on the supplied model; they are not lifetime false-alarm guarantees. For the chance of at least one signal in four independent rounds of the first rule, multiply the four probabilities of no signal and subtract the product from one. At the fixed rates above this gives about 1.28% for a false signal and 54.66% for detection. Compare those with the four-round block and note when the signal could arrive. Repeated blocks create repeated opportunities to signal. They do not authorize changing the baseline after seeing unfavorable observations or treating overlapping blocks as independent.

Suppose the next four rounds contain three defective groups each. No individual sample triggers the first rule; twelve of 200 groups triggers the second at the fourth round. The authorized response is a wider process investigation and containment at the supported scope. Each known defective group was held when found under the independent product rule; waiting for the fourth-round monitoring result cannot authorize its release. Unaffected output still uses its own acceptance basis.

Include the whole price and reuse observations already obtained. In this finite campaign each round's fifty groups are all its output. A qualified full screen costs forty staff-minutes per round, 160 over four rounds, and fits the service window. That adequate product-protection rule applies with or without a process monitor; the monitoring rule does not replace it. Its observations already supply the group outcomes, so do not charge for a second sample. The monitor adds two minutes per round for group/time reconciliation, 120 once for qualification/setup and twenty for the wider investigation in the supplied signal trace: 148 additional minutes, or 308 including inspection, apart from protective handling common to both alternatives. Retain direct protection alone for this one-off use when no continuing exposure, decision or separate request for evidence calls for the recurring-shift answer or the monitoring itself. Where that answer is useful, compare its expected contribution with these added costs, actual signal workload and missed-loss consequences. The full screen protects this output without itself establishing the process-change claim. For earlier intervention, compare detection and false alarms over the available rounds. A fixed sample may suffice. Qualify a sequential design for these rare grouped counts if needed. Correlation between groups, a changed defect mechanism or an unrepresentative baseline reopens this statistical return without canceling already supported containment.

#### OPS.18:5.2 - Service loss exceeds the agreed budget

This example separates the service target from the policy for pausing releases. A software service aims for **at least 99.9% successful requests** in a reporting window. At the end of the window the team counts 1,000,000 eligible requests at the service boundary relevant to users. The service team calculates the allowance and compares it with the losses.

- 1,000,000 × (1 − 0.999) = **1,000 unsuccessful requests**.
- observed unsuccessful requests = **1,500**.
- budget consumed = 1,500 / 1,000 = **150%**.

The observed success proportion is 99.85%. The service has exceeded the stated allowance by 500 unsuccessful requests.

The local policy instructs the release manager to pause discretionary feature releases as soon as confirmed failures exceed the allowance. It permits specified urgent recovery and security work and assigns the service team to investigate. The manager pauses discretionary releases for the affected service. For a different service check both the objective and the policy.

Consider what the release manager could have decided before the final count. Suppose the team already knew which million requests were eligible and had confirmed 1,001 failures. The policy already called for the pause. Compare another window of the same size under that policy. With 1,000 confirmed failures, 998,999 successes and one unknown outcome, that last outcome determines whether to pause. If the team promised to report the number of failures, it still owes that count. For containment, check when failures surged or which user groups they affected.

Return to the service with 1,500 failures. Suppose the failing request path remains impaired as a new reporting window opens. The operation still lacks restoration evidence. Later, the recovery team restores a known working configuration, verifies the previously failing user path and obtains the live observations required by the agreed restart criteria. The responsible service owner can then decide whether to resume discretionary changes. Keep any unresolved causal or recurrence question visible.

The responsible owner uses budget consumption in the stated service policy. Independent safety and acceptance conditions still apply, and recovery work requires a qualified, authorized performer for each action.

#### OPS.18:5.3 - The lot decision uses its own plan

A separate constructed supplier lot arrives after the process signal above. The supplied product-acceptance plan defines the lot, defects, sampling and disposition authority. For this illustration, it specifies a random sample of fifty items and acceptance only if at most one is nonconforming. Its qualification for the actual product and producer/consumer risks belongs to the supplied plan.

The sample contains two nonconforming items. The acceptance practitioner rejects or segregates the lot as the plan requires and obtains the prescribed rework or supplier response. Even if a process chart for that producer has no current signal, the lot fails this stated acceptance rule.

If the lot had passed, the result would support its disposition under the plan's risks. It would not settle the earlier process investigation. If the plan or its risk qualification is missing for the actual use, obtain that result before relying on this sample rule; these illustrative numbers do not provide a general acceptance plan.

#### OPS.18:5.4 - Human service and AI assistance need their actual result

A missed service deadline can remain in the account even when a new clinical priority changes which response is permissible. Check each outstanding case against its clinical decision and the current service authority. Choose only among changes the coordinator may make under those conditions. After intervention, check the actual service and support work, including the burden of recovery (OPS.12). A health outcome needs its own evidence.

Another example concerns a change in who gets counted. An assisted production service detects fewer defects after a model change, but the current sample excludes difficult requests. Establish which requests the comparison covers and bound the effect of the missing group. If it could erase or reverse the result, recover the missing evidence before claiming service-wide improvement. Apply the acceptance criteria for the outputs and the policy for continuing or containing the affected use.

A changed model can also alter the relevant failure modes. Qualification of the current acceptance method, actual accepted results and any affected customer promises may therefore need reconsideration. A passed sample from the earlier version is reusable only for the claims and conditions it still supports.

#### OPS.18:5.5 - An unresolved cause need not delay a supported correction

In this constructed print-shop incident, the customer approved proof P2, but the booklets reproduce P1. Records and participant accounts establish that the operator followed the work card containing P1; P2 was unavailable at the station, and the admission check asked only whether a proof was attached. The quality rule requires the affected order to be held.

Trace how P1 reached the station and why P2 was unavailable. Two explanations remain plausible: the preparer copied the earlier attachment, or the station received it from a stale synchronized folder. The records do not distinguish those paths. Both leave the same exposed condition: production can start without checking the proof against the customer's approved edition.

For this case, a qualified proof-control procedure is available for both paths: retrieve the approved proof through the authorized source, check its edition at the station and require first-article acceptance before releasing the order. The responsible production manager has authority and the necessary staff and access to apply it; its effort fits the continuing service commitments.

The manager applies that correction. Staff verify that P2 is available, perform the edition check and obtain the required first-article acceptance for restart. Selecting between the copying and synchronization explanations is not a prerequisite to this adequately supported response. Their difference would become relevant if, for example, a proposed automatic retrieval change protected only one path; that proposal would need the missing discrimination or a protection covering both.

OPS.16 addresses any resulting decision to change the recurring operating Method; OPS.17 is needed only for a repertoire choice among competing ways. Completion of the proof-control change is observed separately from recurrence over the later orders and exposure that the prevention claim covers. A clean first article does not establish a long-term recurrence rate.

If the edition check catches P1 before printing, no booklets are spoiled: the check has protected this order. Whether further change is needed depends on the remaining exposure and available protection.

### OPS.18:6 - Bias-Annotation

Visible control limits can look authoritative even when their model or baseline does not fit the operation. Keep the required product or service result beside the monitoring claim and inspect the assumptions before extending its use.

A recent repair can also encourage early closure. Verify restored service at the affected scope, and distinguish that result from identification of the cause and evidence about recurrence.

### OPS.18:7 - Conformance Checklist

| Check | Evidence sufficient for the declared use |
| --- | --- |
| The requested result is clear. | The account identifies the criterion and its source, the population or configuration and the consequence of failure. For a response, identify who can act or which decision is missing. |
| The evidence method answers that question. | Monitoring, service-objective, acceptance, recovery and prevention uses retain their distinct bases. |
| The observation supports the conclusion. | Baseline, sample or event population, coverage, time and model fit the claim. The decision accounts for any outcome that could still change the response. |
| Any selected action follows the applicable rule. | Continuation, containment, acceptance, restoration or Method change uses the actual policy and protected conditions. |
| Any restart is supported. | Evidence or a qualified result establishes the required condition at the relevant scope and time. A reporting reset alone cannot support restart. |
| Remaining work has a purpose. | Identify who needs a cause, recurrence estimate, professional judgement or revised method, and why. Any change to observation duties preserves continuing uses and has the necessary authority. |
| Prevention has sufficient support. | Check whether the proposed correction works for the explanations that still fit the evidence. Identify what a further inquiry could change about protection, permission, cost or a conclusion still owed. |

### OPS.18:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Working repair |
| --- | --- |
| Treat statistical stability as product conformity. | Compare output with its specification and obtain the applicable capability or acceptance result. |
| Use a chart signal as proof of a specific cause. | Contain as required. Pursue a causal investigation when its result is needed. |
| Let an error budget authorize every kind of loss. | Preserve independent safety, human, clinical and acceptance conditions. |
| Accept a lot because the process chart looks normal. | Apply the lot's qualified acceptance plan and risks. |
| Resume normal work when the reporting window resets. | Verify the actual restart conditions and use the applicable continuation authority, obtaining a decision when the conditions require one. |
| Reuse an old monitor after the population or failure modes change. | Requalify the affected observation and detection method for the new use. |

### OPS.18:9 - Consequences

The practitioner can connect quality and reliability evidence to a concrete operating response. The action remains scoped to the affected output, service or configuration, while necessary service can continue under its own conditions.

Monitoring and acceptance can incur false alarms, missed failures, inspection cost or delayed service. Recovery can restore operation while leaving a cause unresolved. Selecting the method and evidence by consequence makes these trade-offs visible for the operating question.

### OPS.18:10 - Rationale

Monitoring, acceptance, restoration and prevention answer different questions. Trace each decision to the evidence it needs. For example, a departure from a statistical baseline can call for investigation while the output still meets its specification. The grounds for investigating the process and for accepting the output can both hold at once.

The separation between containment, restored service and causal knowledge also supports proportionate action. A practitioner can act on sufficient operating evidence while obtaining the stronger result needed for prevention, wider use or a more consequential commitment.

### OPS.18:11 - SoTA-Echoing

Select quality and reliability evidence for the question being answered. A monitoring rule signals observations that meet its criterion under the stated model, a service indicator measures the agreed outcome, and acceptance and restart each require their own criteria. These distinctions determine what follows in the worked cases.

| Source and practice question | Selected move and alternative | Operative contribution and limit |
| --- | --- | --- |
| [NIST proportions control charts](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc332.htm) and [process stability](https://www.itl.nist.gov/div898/handbook/ppc/section4/ppc45.htm) | Use a monitor suited to recurring variation, instead of reacting to every raw fluctuation. | Sections 4.2–4.3 and 5.1 preserve baseline, population and model. The original three-sigma signal and the changed group-count return answer different sampling conditions; exact tail risks are stated only for the latter's supplied model. |
| [NIST EWMA guidance](https://www.itl.nist.gov/div898/handbook/pmc/section3/pmc324.htm) | Consider a memory-bearing monitor when persistent small shifts matter more than one large point. | Sections 4.5 and 5.1 retain detection delay and assumptions as reasons to change the method. NIST's ordinary EWMA limits assume independent data and their tabulated design assumes normality; grouped rare-event monitoring needs a qualified design, not merely the chart name. |
| [NIST process capability](https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm) and [acceptance sampling](https://www.itl.nist.gov/div898/handbook/pmc/section2/pmc21.htm) | Select specification/capability or lot-disposition evidence for that question, instead of reusing a monitoring verdict. | Sections 4.2–4.3 and 5.3 keep the lot, defect and producer/consumer risk basis separate. |
| [SRE service objectives](https://sre.google/workbook/implementing-slos/), [error-budget policy](https://sre.google/workbook/error-budget-policy/) and [alerting on SLOs](https://sre.google/workbook/alerting-on-slos/) | Relate user-relevant observed loss to an agreed action and timely detection, instead of using infrastructure availability alone. | The service case adopts the loss calculation and policy relation. Local targets, exceptions, authority and restart evidence are supplied for the actual service. |
| Ries, *The Lean Startup* (2011), chapter 11; [Lean Enterprise Institute, Five Whys](https://www.lean.org/lexicon-terms/5-whys/); [Google SRE, Postmortem Culture](https://sre.google/sre-book/postmortem-culture/) (2016) | Recover contributing conditions and assign supported prevention, instead of stopping at the first symptom or treating a question count as causal proof. | Sections 4.4 and 5.5 adapt incident reconstruction, knowledgeable participation, countermeasure selection and follow-up. The historical accounts and practice guidance do not prove a particular causal chain or a recurrence reduction; those claims need their own evidence. |

The NIST handbook provides standing technical models. The SRE Workbook supplies software-service guidance and a dated 2018 policy example.

For an individual known failure, immediate qualified containment can be the stronger response than developing a new statistical monitor. For recurring uncertain behavior, a designed monitor can reduce reactive disturbance and improve timely detection. Reopen the selected method when the population, baseline, loss consequence, detection need or authorized policy changes.

### OPS.18:12 - Relations

OPS.15 helps construct the observation account when its subjects, coverage or definitions are unresolved. OPS.4 guides shared attention to qualified operating state. OPS.5–OPS.7 guide admission, continuation and attention to aging work when those actions depend on the control result.

Use OPS.12 for human conditions and OPS.13 for service commitments and resource choices affected by containment or recovery. OPS.14 helps compare consequential operating and financial alternatives. OPS.16 evaluates a change to an operating Method; OPS.17 compares and refreshes the repertoire of ways available for operating work.

B.5.2 helps develop rival explanations of the incident; C.28 qualifies their causal support. C.11 and C.11.CRC support the choice and whole-burden comparison of preventive changes. C.11.DUA enters only when the contribution or feasibility of a requested inquiry remains in question.

Use FPF C.16 for measurement and A.10 for evidence use. Check the assumptions of the statistical method you rely on. Follow the rules and agreements that already govern acceptance, protection, restoration and evidence, including what to monitor, record or report. Use A.11.OP to decide whether to require further monitoring or records and what result, decision, assurance or recovery would depend on them. Use the qualified acceptance, protection or restoration result for the domain. Obtain it from the appropriate source when it is missing.

### OPS.18:End
