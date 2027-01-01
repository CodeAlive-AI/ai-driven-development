## SYSE.36 - Measure User Tasks and Set Software-Service Reliability Objectives

> **Status:** Stable

> **Normativity:** Guidance within the stated software-service measurement use; examples are illustrative.

### SYSE.36:1 - Problem frame

Use this when the infrastructure dashboard is green but a task still fails, when a service reports success but the caller cannot use the result, or when it is unclear what a reliability target protects. Pick one task. What would count as success, under which conditions and by when?

**First move.** Could an attempt fail before the request reaches the service? Find where you could observe it starting. Could it fail after a successful reply? Follow that reply to the operation that needs it. Try a failure that could go uncounted. Ask who would act on the difference. Helping someone complete an interrupted task, deciding whether to change the service and settling last month’s figures can require different observations.

Stop at a definition if all you need is to specify the measure. For a measurement, establish what the observations warrant and what remains unknown. For a service-level objective (SLO) to guide the work, agree on a target, a period and how to respond. Reuse adequate arrangements. A single acceptance test need not become a standing objective. Reliability alone cannot establish the value of the service.

### SYSE.36:2 - Problem

Service records can omit the very attempts most likely to fail. Several services can each meet their targets on different attempts. Even a complete record of successful calls can miss a failure to deliver what the next operation needs.

Which results can we establish in time to act, and how much loss can the work tolerate? A reported percentage alone gives neither the authority nor the means to protect the work.

### SYSE.36:3 - Forces

| Force | Practical tension |
| --- | --- |
| Task result and affordable observation | The result needed for the next operation may cost more to observe than a server response. |
| Comparability and diversity | An aggregate can hide a failure concentrated in one task class, population or configuration. |
| Reliability and other value | A more reliable service can still be hard to use, slow to improve or not worth providing. |
| Detail and responsible data use | Diagnosis benefits from context while privacy, access, retention and instrumentation cost constrain collection. |

### SYSE.36:4 - Solution

#### SYSE.36:4.1 - Define the subject and the good task result

**Start with the [acceptance test](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd).** In monitoring, operation supplies the conditions. Use records of assignments, starts or conditions independent of the outcome report to look for situations from the test programme, including ones the observer could have missed. Distinguish a known omission from a situation whose occurrence is still unknown. Compare the observed behaviour with the expectation for each. If the decision still depends on how the service would behave under an unobserved condition, check what the design and earlier results already establish. Reproduce the condition separately if a trial can settle the remaining question. That trial can test the design. It cannot tell you how often the condition arose in service.

What can you do with the result? Trace the next operation to what it needs from the service. Compare that with what a successful test establishes. If actual use matters, look for evidence from the step itself. If a consequential question remains, could observing another attempt answer it? Observe where it could, and keep any uncertainty about the earlier use explicit. Who starts the task and who or what uses the result? Name the service, configuration and population. Follow the contribution into the larger task. Where a platform helps produce another service, test both at their own boundaries ([§5.1](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3651---measure-two-different-software-services)). If [the task fails despite good figures](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3645---interpret-and-improve-without-changing-the-subject), check the observation, the test and what success in the larger task depends on. Establish who may specify the result or change an agreement. Providing the instrumentation gives no authority to change the promise.

**What counts once?** Start with one request or occasion on which a result is due. Trace it to fulfilment, withdrawal or expiry. Try a repeated submission. Does it seek the same result or create another obligation? Use that distinction and the terms of service to define the eligible attempt, its start and end, and what makes it good. Include correctness, timing, freshness and other properties as needed. If they must hold together, on which delivered result? Can another reply still serve? Decide what cancellation or abandonment means for this task. Apply the eligibility rule even to attempts that never reach the service. Classify unsupported requests separately. Count internal retries as part of the attempt they serve. If agents share a result, recover each task it had to serve.

#### SYSE.36:4.2 - Separate measurement meaning from implementation

Write the service-level indicator (SLI) in terms of that result. For a fraction of good attempts use the same population and interval for numerator and denominator. For a time measure identify the intervals to assess and what must hold during each. Weighting by attempts, affected agents or time can give different answers. Choose by the loss the decision concerns.

Where could a counter stand in for that observation? Can the task fail with every reported value unchanged? Can a reported fault leave the task successful? Test both directions. A necessary condition can reveal a failure, a sufficient one can confirm success. Use [§4.6](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3646---build-a-reliability-model-and-an-executable-policy) if only totals are available.

**If news is missing**, did the result fail to arrive or only the report? One known breach of a necessary condition can already settle failure. Where independent evidence could change the action, the finding or its required grounds, check what it establishes about delivery, including whether the result arrived in time ([§5.1](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3651---measure-two-different-software-services)).

#### SYSE.36:4.3 - Construct and exercise the observation path

**Where to observe?** Work back to the [first point that could omit an attempt](../../../sections/06-cluster-a-iv-a---signature-stack-boundary-discipline/01-a-6---signature-stack-classify-and-place-boundary-claims.md#a6411---assurancelane-skeleton-informative). A service can report promptly on what reached it. The calling agent may see the eventual result across retries but be unable to report during the very failure we need to count. For work continuing elsewhere, identify what would connect the entry, execution and delivered effect across systems. Align clocks or bound the timing error. Can a cheaper observation settle the decision soon enough?

**Find which calls matter.** Trace an eligible attempt from entry to the task result. Follow the rules for waiting, retry and substitution to see which calls the task needs by its deadline. Check the route and version against available records. If actual dependence still needs testing, run the task end to end and record what ran. For such a trial, hold other conditions fixed where possible and delay, omit or change a contribution. Check the effect at the receiving end against the same test. A substitute may take over. Challenge combinations that could defeat the substitutes together. Check that the change, not an unrelated failure, accounts for the difference. One successful route does not qualify all routes. When configuration or behaviour changes, check whether the earlier trials still cover the relevant routes, substitutes and timing, even if the list of calls is unchanged ([§5.3](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3653---which-observation-would-settle-the-question)). Where the earlier trials leave a gap, find out which additional run would show how the task fares on an affected route. Repeat an earlier trial if it can settle that question or devise a trial that covers the missing case. Also repeat any trial prescribed for this change by a rule, agreement or assignment. State what remains untested.

**Test the observer.** Choose [metrics, traces or logs](https://opentelemetry.io/docs/concepts/signals/) for the distinctions needed. Give the measuring system known good and failed attempts. Include loss before entry to the backend, repeated delivery and delayed or missing reports. What can it establish by the decision time? Test loss of its own dependencies along with loss of service. If it must give a partial answer, establish what that answer still warrants. An agreed precaution on missing evidence does not turn an unknown result into an observed failure.

For a proposed measure specify how to make these observations. Before relying on it check what sampling and aggregation preserve. Establish the basis for any inference from a sample to the population. Use authorised access and retain only what is needed. Could the application check the result locally and disclose only the verdict? Check what even that verdict could reveal.

#### SYSE.36:4.4 - Agree an objective and its use

**Which losses can the work stand?** When would recovery still let each recipient do the work that depends on it? Would completion at the limit count? Work back through repeat attempts and support, allowing for competing work. What preparations must serve several possible losses? Could each participant choose in time using only the information available then, even with a report missing? Try losses together, in quick succession and on a single agent. Compare feasible recovery plans with the deadlines, costs and other agreed limits. For a proposed allowance check all loss patterns it permits or explain the gap. Check any promise to each recipient or on every occasion against the results due to that recipient or on that occasion, even when the overall target is met. Keep separate protection for an irreversible loss or for a group that a global fraction can leave unserved.

Choose the period for that question. A calendar period can govern a planning decision. If every interval of a given length must be protected, test a moving window. Losses on either side of a calendar boundary can defeat that protection even when both periods pass. Work out the allowance on the chosen basis ([§4.6](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3646---build-a-reliability-model-and-an-executable-policy)).

What service can the provider sustain? Compare the proposed target with a higher one. What changes would it take and what work would they displace? Use trials and observed performance to inform the choice. Keep a proposed improvement separate from what is promised now. If [existing provision cannot meet the need](../../management-dpf-suite/ops/40-ops-10---qualify-operating-capacity-under-variability.md#ops1042---recover-usable-time-and-required-load), [find what to change and test](02-syse-reference-1---choose-a-useful-result-and-combine-its-ne.md#sysereference12---one-capability-two-decisions) to provide the capability.

Agree with those entitled to set the terms and commit the response, including the customer where required. Which loss consumes the error budget, when will somebody act and with what authority and means? Check the policy before relying on the objective. If agreement, observation or timing is missing, return the proposal with that gap. No allowance waives a separate obligation.

#### SYSE.36:4.5 - Interpret and improve without changing the subject

Report the result or bounds for the stated task, configuration, population, interval and coverage. Who needs to act now? Send the relevant outcomes to those responsible for [improving the platform](46-syse-25---decide-whether-and-how-to-improve-a-platform-from.md#syse254---solution), operating the application or [changing exposure](57-syse-35---control-software-release-exposure-with-user-releva.md#syse354---solution). Keep delivery speed, satisfaction and the value of further improvement on their own evidence.

If the figures look good while the work suffers, follow the affected attempts. Did the observation miss a failure covered by the test? Did the test count an unusable result as good? Did the service meet the agreed expectation but the larger task still fail? Correct the observation, revise the test or reconsider the contribution needed. Preserve the old basis for interpreting past results. Renew any agreement that changes.

#### SYSE.36:4.6 - Build a reliability model and an executable policy

**What needs its own indicator?** Follow the task through its dependencies. Which failures can the current measures miss? Would distinguishing them change what we do or what we can establish? Keep a separate measure where the task or a required finding needs it. A component signal useful for diagnosis need not become an objective. If several conditions must hold on one result, test them on that same result. Count the attempt once.

**Which way does the inference run?** Suppose the task can tolerate at most B failures among N attempts. Express each component test on those attempts, allowing for retries and other routes. Use [C.25 §19.3](../../../sections/09-part-c---kernel-extension-specifications/47-c-25---q-bundle-express-a-quality-claim-as-one-characteristi.md#c25193---roll-up-caution) for the overlap of failures. [Matching attempts](../sie/25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together) may narrow the range.

- If a condition is necessary, each attempt that breaches it fails. More than B breaches of that condition rule out the target. Meeting every separate limit can still leave more than B distinct tasks lost.
- If the conditions together suffice, every lost task must breach at least one. Limits on breach counts adding to at most B therefore suffice. Compare divisions of the allowance by what it would take to meet them. With a larger sum, establish how many distinct attempts could be affected. Forced overlap can permit more generous limits.
- To turn the count passing all tests into the exact task count, justify both directions. For timing, establish the elapsed time along the actual route, including waits and transfers. When results arrive in parallel, which required result becomes usable last? On the same attempts, at most the smallest timely count can have met all the local deadlines. This many meet them all if the smallest set is contained in every other. Do those deadlines together imply timely completion? Are they necessary?

**When can we multiply success fractions?** On one obligatory route let each stage receive exactly the attempts passing all earlier stages. Count each once and settle every outcome. Multiply each pass fraction by the number entering its stage to obtain the next count. The product of those fractions therefore gives the fraction passing the route. If a stage has no successes, none complete the route. Do not divide by an empty population. For separate fractions on the original population, multiplication needs further grounds. As a probability model it works under mutual independence. That model does not establish an observed count. See [§5.3](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3653---which-observation-would-settle-the-question).

**What can we decide without the missing reports?** For a minimum good fraction p from 0 to 1 on N > 0 eligible attempts, allow B = floor(N × (1 − p)) failures. For no eligible attempts the ratio is undefined. If G attempts are known good, F known bad and U unresolved, with each attempt in exactly one group, the fraction lies between G/N and (G + U)/N. Failures number from F to F + U. These are bounds, not estimated probabilities. Tighten them with any evidence about outcomes together.

**If entries can be missing**, take N, G, F and U for the recorded attempts only, each counted once and known eligible. Look upstream of the possible loss, for example at dispatches. If every eligible attempt must use a distinct dispatch and the dispatch record is complete, subtract the accounted dispatches and count the rest as possible omissions. Use this or another justified upper bound M on omitted attempts. Adding only failures lowers the good fraction most. Adding only successes raises it most. Use G/(N + M) and (G + U + M)/(N + M) as outer bounds. Apply these bounds only for a nonempty population. Recalculate the allowance with each possible total. Without grounds for limiting omissions, avoid reporting the observed fraction as the service result.

**Would another count settle it?** Return to a complete entry count. Check that both sources cover the same population and definition without duplication. If the second source gives the exact number of failed attempts, subtract the F already known. The difference must lie between zero and U. Otherwise investigate the discrepancy. A consistent total can settle the period while leaving open which attempts need help. [Match the records](../sie/25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together) before directing a remedy to an affected party and check authority to do so.

For fixed N and a rule that switches once as failures rise, compare the actions at both bounds. If they agree, act. If not, what could distinguish the remaining cases in time? Check other rules over the possibilities they depend on. For B > 0 the B-th failure uses the last whole failure allowed. Missing the target takes one more, possible only if B < N. Agree when to act even if no failures are allowed ([§5.2](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3652---turn-a-definition-into-a-decision-not-just-a-percentage)).

**How long can we wait?** The period for judging service does not set the frequency of control. For each loss that requires action, find [when the response could still help](../../management-dpf-suite/ops/28-ops-23---connect-operational-reasoning-the-operational-mantr.md#ops2342---what-can-we-leave-to-local-decisions-between-changes-of-plan). Work back through execution, decision and delivery to an observation the responder could use in time. Keep any strict limit. Could the loss begin just after a reading? If a report could go missing, when could the responder learn enough from another source, or what could they do without it? Include the age of the readings, action already in progress and competing calls on the same resources.

For a fixed set of attempts and allowance B, how many other distinct attempts could already have failed or fail before the correction takes effect? If at most q in addition to the F known failures, then F + q ≤ B protects against a miss until then. Use F + q < B to guard against exhaustion. If a loose bound fails, check which losses could actually coincide. Where entries are still arriving or leaving the window, follow eligible attempts and failures together through each change. Do not wait for the final count to deal with a loss that calls for individual action.

**Exercise the policy.** Reconstruct an incident with the information then available. To test possible responses, use that history or a permitted pattern of losses from §4.4 and vary report delays within their limits. At each decision time apply the rule above using only the reports then available to that participant. Which work would the responsible agent change? When can it establish that the trigger was reached? What may it do before then? [Choose an action that works across the remaining possibilities](../../../sections/09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c4342---build-the-account-of-the-situation-needed-for-the-choice) or obtain the distinction in time. Check records of the actual response and recovery on subsequent tasks. Exercise the response where required or where it can resolve a remaining doubt about execution. Give [SYSE.37](59-syse-37---alert-on-actionable-software-service-reliability-r.md#syse3741---choose-the-loss-and-the-needed-response) the condition, deadline and response.

Agree who can grant exceptions and on what evidence normal work can resume. A response may restrict implicated changes while admitting repairs and unaffected work. If the rule changes nothing, decide whether it was only for reporting or lacks the means to act. If it repeatedly prompts needless intervention, revisit the observation, target and policy with the parties. After a change of use, [which old verdicts hold under the new test](23-syse-2---develop-linked-use-and-system-concepts.md#syse246---return-the-linked-concept-to-its-receiving-decision-and-reopen-from-failed-support)?

### SYSE.36:5 - Archetypal Grounding

#### SYSE.36:5.1 - Measure two different software services

ParcelWorks offers a deployment service. A build agent submits a release on a developer’s behalf. The developer needs to know which version is running and how its test turned out. The release holder decides on exposure. One deployed application lets parcel operators edit delivery addresses. Either service can fail while the other succeeds.

Count one eligible deployment attempt from the agent’s authorised submission for a verified artefact and configuration in a supported class. For success the requested version must run and the developer must receive its identity and the agreed test result within that class’s time limit. A submission lost before any backend job exists still counts. An unsupported language is outside this offer.

For application h2/c2, an eligible attempt is an authorized attempt to view, edit and save an address through the changed form. Under the agreement in SYSE.35 the owner counts an attempt as good when the form displays the first line and tail correctly, sends the edit the operator chose, and preserves that text in the acknowledged save within the agreed response time. Under SYSE.34 an empty tail is different from an absent tail.

| Measurement question | Needed observation | Gap that must remain visible |
| --- | --- | --- |
| Did the platform deliver the requested runtime? | Agent’s submission, actual artefact and configuration, test of the installation and elapsed time through delivery to the developer. | Without independent evidence, a missing entry, unknown target or missing test leaves success unconfirmed. |
| Did the new form display the intended address? | Matching form/configuration and its relevant displayed components. | Backend storage success does not show what the operator saw. |
| Did the form send the intended edit and did the save preserve it? | Observe the edit and compare it with the submission. Compare the submission with the acknowledged version using a snapshot or controlled read. | If only the submission and saved value are known, the edit itself may have been lost earlier. A later legitimate edit can also change the record. |
| May either result be used for a timeliness objective? | The subject's own agreed response bound and a qualified elapsed-time observation. | Elapsed times can be measured before agreement. They leave compliance with a future objective open. |

Test the measurement with successes, failures and gaps. Without a check of the form, report backend availability separately.

**A17 tests the observer** ([§§4.2–4.3](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3642---separate-measurement-meaning-from-implementation)). The test opens the form under h2/c2 and starts the clock. It shows `12 Oak St` with a line break selected and an empty tail. The operator changes only 12 to 14. Inside the authorised environment compare both submission and acknowledged version with `14 Oak St` followed by one LF. A later edit leaves that comparison intact. Return A17, h2/c2, the verdict and elapsed time without exporting address text. Count one timely, correct edit once even on a repeated read of that version or a duplicate report. Keep the trial out of the ordinary service count.

**A18 represents an edit in service.** Entry is recorded but the completion log has a gap. Mark the outcome unknown. If a complete delivery record shows nothing reached the operator by the deadline, A18 failed even if its content remains unknown. Keep any precaution taken during the gap separate.

For each of the ten eligible deployment attempts reported in SYSE.35, the requested version runs and the developer receives its identity and the agreed test result in time. Nine general requests reach h2/c2. None exercises the form. Leave that exposure decision open.

Now the installation succeeds but the form hides a non-empty tail. The application fails its test. Conversely, losing the build workers can prevent new deployments while the previous installation still serves parcel operators. Charge each loss to the service and task its objective covers.

These constructed observations illustrate the decisions. They do not qualify production instrumentation.

#### SYSE.36:5.2 - Turn a definition into a decision, not just a percentage

In each 30-day period a service receives exactly 1,000 eligible tasks. The receiving team can repeat ten late or incorrect tasks even if they come together. The provider can undertake to keep failures to ten or fewer. Reducing the limit to five would displace work the parties value more. They agree on at least 99% success. The service lead must give repairs priority as soon as the evidence establishes at least ten failures. Until then the lead may investigate and switch to a standby service but needs the scheduler’s agreement to change priorities ([§4.6](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3646---build-a-reliability-model-and-an-executable-policy)).

A period with 995 successes and five failures used half the allowance. Keep any separate integrity rule for individual results. If volume changes, check whether 99% would still protect the team’s capacity to repeat work.

With 990 successes and ten unknown outcomes the target is met. Confirming one more success rules out the trigger for that period. Ten confirmed failures would trigger it without missing the target.

**How much warning do repairs need?** In another period we know of eight failures. One earlier result could still be bad. At most one more attempt can fail before a switch started now takes effect. That covers the limit of ten but could exhaust it. If waiting for the next review would admit a further failure, could all eleven losses occur together? If so, waiting cannot protect the target. Switch now if the standby can serve the rest without loss. If it needs work first, [allow for the delay](59-syse-37---alert-on-actionable-software-service-reliability-r.md#syse3741---choose-the-loss-and-the-needed-response) and seek the scheduler’s agreement early enough. Priority at ten confirmed failures does not guarantee recovery in time.

With 975 successes, fifteen failures and ten unresolved, both decisions are settled. The lead acts now. Outcomes may still matter to recipients or for reporting.

[SYSE.37](59-syse-37---alert-on-actionable-software-service-reliability-r.md#syse3743---qualify-low-traffic-and-missing-data-behavior) shows why a failure among ten events in an hour can need its own response.

#### SYSE.36:5.3 - Which observation would settle the question?

**Was each designated reply both correct and timely?** Suppose the service promises a correct response by each request’s deadline. Each of ten identified requests has one designated reply. Assess that reply for both conditions. Nine replies were correct and nine were timely. Even one late reply breaks the promise to answer every request correctly and on time. To count the successes, find out whether the late reply was also the incorrect one. If both failures concern one request, nine were both correct and timely. If they concern different requests, eight were. These totals alone establish a minimum of eight. To decide whether at least nine succeeded, that one fact about the failures suffices. To name the successes, recover the identities of the failed requests and the full list.

If these two checks together decide the task, separate allowances of one failure each cannot guarantee nine successes. Allow at most one failure between the checks unless there are grounds that their failures must coincide. Multiplying 0.9 by 0.9 does not count the attempts. By contrast, if only the nine correct replies advance to a second check and eight pass it, the whole fraction is (9/10) × (8/9) = 8/10 ([§4.6](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3646---build-a-reliability-model-and-an-executable-policy)).

**What can a second counter add?** Apply [§4.6](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3646---build-a-reliability-model-and-an-executable-policy) to a different service. 1,000 entries with 985 good, 5 bad and 10 unknown give a range of 98.5% to 99.5%. A 99% objective is not decided by those observations. A conservative operational policy can act on the lower bound; it must not describe all ten unknown outcomes as observed failures.

**When would a total suffice?** A separate counter using the same test covers the 1,000 entries once each and reports seven failures. Two of the ten unresolved attempts failed. The 993 successes settle the 99% question. Which attempts need help? [SIE.5 §4.1.1](../sie/25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together) applies to uncertain matches.

**What if whole attempts are missing?** Return to the separate period with 990 successes and ten unresolved attempts in [§5.2](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3652---turn-a-definition-into-a-decision-not-just-a-percentage). Change the premise: the count of 1,000 now comes only from the service. An independent dispatch record permits one more submission that could have failed before reaching it. The rate could be as low as 990/1,001, below 99%. Recover that submission or rule it out. Confirming one more success among the ten would also settle the target, since 991/1,001 exceeds 99%.

**Would the same indicator work for another task?** Availability and latency may suffice for a simple lookup of a fixed value. A data pipeline can also need freshness and completeness. A nightly accounting export can be available all day while producing yesterday's incomplete result. Define the eligible run, source cutoff, completeness and due time, and observe the delivered output against them. The provider's HTTP availability remains useful for diagnosis, but adding more successful HTTP calls does not improve the export's reliability. For an interactive query redefine the event and timing.

**Which calls still matter?** A reconciliation agent imports that export. Run its acceptance test. In one configuration it consults the ledger directly. Withhold the reply. The close misses its deadline. In another configuration it can use a replica. Withhold each reply separately and then both. If either source alone suffices and losing both defeats the close, counting a single unavailable source as a failed close would misstate service. Try a stale replica too. Revisit [§4.3](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3643---construct-and-exercise-the-observation-path) when the route or the cutoff changes.

### SYSE.36:6 - Bias-Annotation

Providers may count only the work their backend accepted, and application teams may choose the easiest available metric. Aggregate success can hide a small population with consistently poor outcomes. Check failures at the point of submission, task classes and missing semantic observations before accepting an apparently excellent ratio.

### SYSE.36:7 - Conformance Checklist

- The service, initiating and receiving roles, configuration and task class are named.
- The test states what the receiving operation needs. Its basis and the authority for any agreed terms are clear.
- Eligibility and good outcome are defined independently of the convenient telemetry.
- For a working measurement, establish how its observations distinguish good, failed and unobserved outcomes relevant to the claim. Exercise a case where this correspondence needs testing. If some outcomes remain unknown, state which conclusions the available records still support.
- Material pre-backend failures, retries and incomplete outcomes are accounted for.
- For an operative objective, identify who agreed the target, period and response policy. Check when the target is met, when action begins, who can act and what happens while observations are missing.
- Each service measure retains its subject and denominator. An end-to-end claim uses evidence about complete tasks or an explicit relation between the contributing outcomes at that same scope.
- Measurement of reliability establishes neither the whole value of a service nor authority to release it.

### SYSE.36:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Count backend jobs as attempts at the task. | Establish which submissions and retries concern the same result due (§4.1). Account also for eligible attempts that may never have reached the service (§4.6). |
| Treat HTTP 200 as application correctness. | Observe the task result against its acceptance condition or state the missing semantic check. |
| Set a percentage with no agreed consequence. | Base the objective on the tasks that depend on the service. Obtain agreement from those entitled to approve the trade-offs and commit the response. |
| Merge platform and application budgets. | Bind each measurement and policy to the service and attempts it covers. |

### SYSE.36:9 - Consequences

Task-grounded measurement can expose failures that infrastructure monitoring misses and make reliability decisions more intelligible. It can require additional instrumentation, data-handling design and agreement. It may initially reduce apparent success because previously invisible failures or gaps become visible.

### SYSE.36:10 - Rationale

A reliability objective guides action when its measurement represents the result that the next agents need and its policy tells the responsible parties when to act. Defining meaning before instrumentation protects that connection. Separating subjects prevents success in an enabling service from being mistaken for success in the work it enables.

### SYSE.36:11 - SoTA-Echoing

**What is being tested?** Adopt R8, ch. 8, “Tests are measurements”: monitoring tests the system under conditions that arise in operation (§4.1). Adapt [Google SRE, “Implementing SLOs”](https://sre.google/workbook/implementing-slos/). Define the indicator before choosing its implementation. Choose the window and agree on a feasible response (§§4.2, 4.4–6). The [example policy](https://sre.google/workbook/error-budget-policy/) allows ordinary releases at the target. Our [§5.2](58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3652---turn-a-definition-into-a-decision-not-just-a-percentage) shows when action starts earlier. Review the choice if the ability to recover changes.

**Can the service see enough?** Adapt [Google, “Product-Focused Reliability for SRE”, §3](https://sre.google/resources/practices-and-processes/product-focused-reliability-for-sre/). Use prompt service observations where adequate. Measuring at the client or joining reports across systems can recover effects the service misses at a cost in work, delay or coverage. Adopt [OpenTelemetry](https://opentelemetry.io/docs/concepts/signals/) as a choice of observation means. It does not define success. In §4.3 test which decisions remain possible on partial evidence, a choice sharpened by [Datadog’s account of losing timely results while waiting for complete data](https://www.datadoghq.com/blog/engineering/rethinking-reliability/).

**Which component results carry over?** Adapt [Mercari’s trials of calls during end-to-end tests](https://engineering.mercari.com/en/blog/entry/20241204-keeping-user-journey-slos-up-to-date-with-e2e-testing-in-a-microservices-architecture/) in §§4.3 and 5.3. When the route changes, check which dependencies the earlier trials still cover (§4.3). The trials expose dependencies, not frequencies in operation. Mercari uses a product of availability rates and the lowest rate of meeting latency targets as indicators. Reject either as a general count of successful tasks. Section 4.6 derives when component results suffice and when the whole needs its own observation.

### SYSE.36:12 - Relations

SYSE.25 uses platform-task evidence for improvement choices. SYSE.31 and SYSE.41 provide feedback/deployment observations with their own limits. Use matching task evidence for exposure evaluation under SYSE.35 and for alerts under SYSE.37. A budget-risk alert also needs its service objective. SYSE.38 uses correlated evidence for diagnosis; SYSE.40 makes delayed and rejected work visible. SYSE.4 governs the resulting reliance.

### SYSE.36:End
