## SYSE.36 - Measure User Tasks and Set Software-Service Reliability Objectives

> **Status:** Stable

> **Normativity:** Guidance within the stated software-service measurement use; examples are illustrative.

### SYSE.36:1 - Problem frame

Use this pattern when a software service looks healthy in its infrastructure dashboard while users cannot complete their tasks, or when a reliability target exists without an agreed meaning or response. Start with one named service, its users, configuration and task class, then define what a good result means to those users.

Define each service at its users’ task boundary. If a promise concerns a complete task that uses several services, establish which attempts and outcomes to connect. Ask which decision the measure will inform. Assessing the past period, giving repair work priority and protecting a user at risk now can call for different observations. The result may be a measurement definition, qualified instrumentation or a specific gap. An operative service-level objective also needs an agreed target, time or event basis and applicable response policy.

If adequate measurement and an agreed objective already exist, use them for the relevant decision. A one-off correctness check need not become a permanent SLO. This pattern does not define the application's business meaning, certify every use of the service or turn reliability into a complete measure of user value.

### SYSE.36:2 - Problem

A backend counts only the requests it receives. Failures at the user entry can disappear from its denominator. An HTTP success response can accompany the wrong application result. Metrics collected without version or task attribution can mix unlike uses and conceal the changed behavior.

A displayed target has a different defect when nobody agrees what it protects or what to do when it is missed. The measurement then becomes a reporting number, while engineering priorities remain disconnected from user experience.

### SYSE.36:3 - Forces

| Force | Practical tension |
| --- | --- |
| User meaning and affordable observation | The important result may be harder to observe than an existing server counter. |
| Comparability and diversity | An aggregate aids decisions while task classes, users and configurations can have different needs. |
| Reliability and other value | A more reliable service can still be hard to use, slow to improve or not worth providing. |
| Detail and responsible data use | Diagnosis benefits from context while privacy, access, retention and instrumentation cost constrain collection. |

### SYSE.36:4 - Solution

#### SYSE.36:4.1 - Define the subject and the good task result

Name the service, user population, supported task class and relevant configuration. Check with users what they can do with the result. Establish which conditions the product or practice owner can set and which the parties must agree. A platform team can implement observation without acquiring authority to redefine application behavior.

Define an eligible attempt, its beginning and end, and the condition for a good result. Include timing, correctness, freshness or other properties only as the task needs them. Separate unsupported or invalid requests under a stated rule; do not recategorize a valid but failed attempt merely to improve the denominator.

Distinguish a user attempt from internal retries or backend jobs. Several internal operations can serve one attempt, and a failed attempt may produce no backend job. Decide how cancellation, abandonment and incomplete observation affect the stated question rather than excluding them silently.

#### SYSE.36:4.2 - Separate measurement meaning from implementation

Write the service-level indicator, SLI, specification in terms of the user outcome before choosing a counter or query. Then identify how the available instrumentation could observe that specification and where it would miss or distort it.

For an event-ratio indicator, define both good events and eligible events over the same population and interval. For a time-based indicator, define the evaluated periods and their conditions. Do not combine request counts, user minutes and task outcomes in one ratio without a justified measurement Method.

When observations are incomplete, first check what you can settle about the task. For a single attempt, has any observation already ruled out success? If several properties have to hold together, a known failure of one can settle the outcome while others are still unknown. When a completion report is missing, the report may have been lost even though the result arrived on time. A complete record of delivery through the deadline can distinguish them. For a group, use independent evidence or the bounds in §4.6 to check each decision threshold. Identify the observations still worth recovering for that decision.

#### SYSE.36:4.3 - Construct and exercise the observation path

Place observation where material entry, execution and result failures can be detected. Connect the relevant metrics, logs or traces to the right subject and configuration using sufficient correlation. The [OpenTelemetry signals model](https://opentelemetry.io/docs/concepts/signals/) supplies interoperable signal categories for observing the task. Judge success by what the user needed to accomplish.

For a working measurement, establish how the available observations distinguish the outcomes the claim depends on, including loss of observation. Where relevant, examine failures before a request reaches the backend, and the effects of delays, duplicates, sampling and aggregation. Exercise a case when its outcome is needed or a demonstration is due. For a measurement definition, specify how those outcomes would be observed. Estimating a complete event count from sampled traces requires grounds for that inference.

Keep missing data visible. If eligible attempts are known but their results are not, retain that distinction. If the entry population is unobserved, even the denominator may be unknown. Apply an agreed conservative policy where needed, but distinguish that policy disposition from an observed service failure.

Use the authorized data-handling arrangement. Collect only what the question requires, and avoid exposing secrets or unrestricted personal task content. A correctness check may run within an authorized application boundary and emit a bounded result; it need not export the input values.

#### SYSE.36:4.4 - Agree an objective and its use

To propose a target and period, ask how users cope when the task fails. How many attempts can they repeat, which failures are irreversible and when would several failures together defeat the workaround? Find what service the provider can sustain and what a higher target would displace. An observed rate can guide that estimate. The consequences for users determine whether it is worth seeking a different rate, an individual protection or a change to the service itself.

Use evidence about the work that depends on the service to set a proposed target. Establish who may approve its trade-offs and commit the work required by the response policy. Obtain the agreement of those parties, including a customer or representative when the service terms require their consent. Define the error budget in the same event/time basis and the actions that follow material consumption or exhaustion. Those actions need authority and capacity; a dashboard configuration does not create either.

A policy can prioritize repair, restrict a class of changes or require a decision before further risk. Choose its scope for the task and consequences. The budget is not permission to cause any kind of harm up to a numerical allowance, and it does not cancel independent constraints.

If agreement, meaningful timing or adequate observation is missing, return a proposal and its unresolved condition rather than claiming an operative SLO.

#### SYSE.36:4.5 - Interpret and improve without changing the subject

Report the value or bounds for the stated task, population, interval and coverage. For a target based on the fraction of successful tasks, establish how many attempts qualified and how many succeeded. A response rule can depend on the number already lost, the rate of new failures or a particular failure. Check the evidence each decision uses. Account for any missing observations that could change it. Delivery speed, satisfaction and the value of further improvement need their own grounds.

Give platform-task evidence to those making the corresponding provider or practitioner decision. They can use SYSE.25 when choosing a platform improvement. Send application evidence to its application and exposure owners. For exposure evaluation or an alert, use observations for the service and population in question. Use its objective when the decision depends on one.

When reported reliability and users’ experience diverge, follow the affected attempts. Did the definition count a result the user could not use? Did the instrumentation miss a failure the definition covered? Or did the service deliver exactly what was agreed while the users’ work still suffered? Revise the measure, the observation or the service proposal accordingly. Preserve the old basis for interpreting earlier values. Changes to an agreed target or response go back to the parties entitled to change it.

#### SYSE.36:4.6 - Build a reliability model and an executable policy

Begin with the tasks whose failure changes the user's ability to obtain the service's result. Follow each task from its entry point through dependencies to the result the user receives. Choose an initial set of indicators that distinguishes those failures. Availability and latency may be enough for a simple lookup; a data pipeline can additionally need freshness and correctness. More indicators are useful only when they reveal a different consequential failure or support a different decision. A convenient infrastructure metric can remain a diagnostic signal without becoming another user objective.

Choose aggregation from the tolerated loss. If a global ratio can conceal repeated failure for a supported group that requires its own response, calculate the result for that group or give a distribution that exposes it. Locate the task outcome first, then use component signals to investigate a change. When several properties jointly define a good attempt, count each eligible attempt once under the joint condition.

For example, the service promises a correct response by each request’s deadline. Consider ten identified requests. Nine were correct and nine were timely. If both failures concern one request, nine were both correct and timely. If they concern different requests, eight were. These totals alone establish a minimum of eight. To decide whether at least nine succeeded, determine whether the failures concerned the same request.

Where outcomes are partly unknown but entry is complete, report the possible range before adopting a policy disposition. Let N > 0 be the number of eligible attempts, with G known good, B known bad and U unknown results. If those outcome categories are disjoint and G + B + U = N, the actual good fraction lies between G/N and (G + U)/N. With no eligible attempts, an event ratio for the interval is undefined. The range is an observation bound, not a probability estimate. For example, 1,000 entries with 985 good, 5 bad and 10 unknown give a range of 98.5% to 99.5%. A 99% objective is not decided by those observations. A conservative operational policy can act on the lower bound; it must not describe all ten unknown outcomes as observed failures. If the entry count is missing, obtain independent bounds on eligibility before drawing a conclusion about the whole population.

**Can that range be narrowed?** The unknown outcomes can be related. For example, in the same period a separate counter records one outcome per eligible attempt, with the same definition of success. It covers all 1,000 attempts without duplication and reports seven failures. Five are already identified. Exactly two of the ten unresolved attempts therefore failed. The period had 993 successes. The 99% question is settled. A decision about which users to contact can still depend on identity. For unresolved links between two logs see [SIE.5 §4.1.1](../sie/25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together).

For each decision, work out when its answer changes. With a fixed number of attempts and an agreed minimum success rate, find how many failures the service can have and still meet the target. How few failures could there have been in total? How many at most? Start with the known failures for the lower bound. For the upper bound add every unresolved attempt to that number. Use evidence about the attempts together to tighten either bound. If the agreed rule gives the same action at both bounds, you can decide on that action now. If the actions differ, which further observations could settle the choice? Use this shortcut for a rule that switches once as the count rises. Check other rules on their own terms. A policy can give repairs priority as soon as the last tolerable failure occurs. Missing the target would then take one more failure.

Develop the objective and policy together. Estimate what loss users can tolerate over a meaningful interval, what the provider can supply, and what changes are available when the budget is at risk. Compare a feasible initial objective with a more demanding one by the additional engineering, delay and cost it requires. An aspirational target can guide improvement, but it is not an agreed current service promise merely because it appears on a dashboard. For a new service, use a provisional definition and observed trials to negotiate that promise; retain separately any minimum obligation that already applies.

Make the policy executable through recognizable states. Under ordinary conditions, continue permitted delivery while observing the agreed result. Under material rapid loss, use the available mitigation and response arrangement. For budget exhaustion or repeated misses, agree which response the holder can authorize, such as redirecting capacity to reliability work or restricting changes that add the implicated risk. State how an exception is decided and what evidence permits ordinary operation to resume. Do not automatically ban a repair because it is a change, or freeze an unaffected platform because another application's budget is exhausted. The policy's holder needs authority over the resources and decisions it names.

Exercise that policy on a kind of decision the service faces before treating it as operational. If the last incident had exhausted the proposed budget, which work would have changed, who could have changed it, and would that action have protected the task? If no action follows, either the objective is informational or its decision arrangement is incomplete. If every harmless variation triggers expensive intervention, reconsider the definition, target or response with the affected users; do not quietly hide the observations. Then revise from actual incidents, complaints and changes in supported use.

For example, a nightly accounting export can be available all day while producing yesterday's incomplete result. Define the eligible run, source cutoff, completeness and due time, and observe the delivered output against them. The provider's HTTP availability remains useful for diagnosis, but adding more successful HTTP calls does not improve the export's reliability. If the task changes to an interactive query, build a new timing and event definition instead of carrying over a daily-run percentage.

### SYSE.36:5 - Archetypal Grounding

#### SYSE.36:5.1 - Measure two different software services

In a constructed ParcelWorks example, the platform offers a supported deployment path to developers. It also deploys an address application used by parcel operators. The two services can fail independently.

For the platform, eligible means one authorized request for an already verified artifact/configuration in a supported class. Good means that the requested runtime identity and bounded deployment-test result reach the requester within the response limit agreed for that class. A failure before any backend job exists is still a failed eligible attempt. An unsupported language request remains a separately classified boundary, not a successful deployment.

For application h2/c2, an eligible attempt is an authorized attempt to view, edit and save an address through the changed form. Under the agreement in SYSE.35 the owner counts an attempt as good when the form displays the first line and tail correctly, sends the edit the operator chose, and preserves that text in the acknowledged save within the agreed response time. Under SYSE.34 an empty tail is different from an absent tail.

| Measurement question | Needed observation | Gap that must remain visible |
| --- | --- | --- |
| Did the platform deliver the requested runtime? | User-entry attempt, actual artifact/configuration, bounded test and elapsed response. | No entry observation, unknown target state or missing test result prevents the good claim. |
| Did the new form display the intended address? | Matching form/configuration and its relevant displayed components. | Backend storage success does not show what the user saw. |
| Did the form send the intended edit and did the save preserve it? | Observe the edit and compare it with the submission. Compare the submission with the acknowledged version using a snapshot or controlled read. | If only the submission and saved value are known, the edit itself may have been lost earlier. A later legitimate edit can also change the record. |
| May either result be used for a timeliness objective? | The subject's own agreed response bound and a qualified elapsed-time observation. | Elapsed times can be measured before agreement. They leave compliance with a future objective open. |

The team constructs instrumentation for these definitions and exercises good, failed and missing-observation cases. If it cannot yet observe the form correspondence, it can report backend availability separately, but the application-success measurement remains incomplete.

For an example of counting a complete edit, a controlled test records attempt A17 with h2/c2 and starts its response clock. The form shows `12 Oak St` with the line break selected and an empty tail. The operator changes only 12 to 14. Inside the authorized test environment, the team checks that the submission and the acknowledged version both consist of `14 Oak St` followed by one LF. Later changes to the row leave this comparison intact. The test returns A17, h2/c2, the bounded correctness result and elapsed time, without exporting address text. A qualified internal read retry against that version retains A17. Two read calls and duplicate delivery of the same result do not become additional user attempts. If correctness and the agreed response bound both hold, A17 is one good eligible attempt. For A18 the service has an entry but the completion log has a gap. With no other evidence, its outcome remains unknown. If a complete delivery record later shows that nothing reached the user by the deadline, record that A18 missed the deadline even if its content remains unknown. Record any precaution taken during the gap separately.

Suppose ten observed platform deployment attempts complete correctly within their own agreed response bound. Meanwhile, nine general application requests reach h2/c2 but none uses the changed form. The platform observation is favorable for those ten attempts. The application-form observation remains absent, so it does not supply a favorable exposure result.

In another constructed attempt, h2/c2 is installed correctly but its form hides a non-empty tail. The application condition fails while platform delivery remains correct. Conversely, unavailable CI workers can prevent new developer tasks while the old deployed application continues serving parcel operators successfully. Direct each failure to those responsible for its service. Account for it against that service’s budget when the eligible task and agreed objective apply.

These are invented observations for explaining the Method, not measured service results or proof of production instrumentation.

#### SYSE.36:5.2 - Turn a definition into a decision, not just a percentage

This example illustrates why meeting a target and using the entire allowance are different judgements. A separate service handles 1,000 eligible tasks in each agreed 30-day period. Users have time to repeat ten late or incorrect tasks. The provider can support a target of at most ten failures. Reducing that allowance to five would displace work the parties value more. They agree on at least 99% good results per period. Under their agreement, the service lead has authority over the repair schedule and undertakes to give repairs priority as soon as the allowance is used up. While missing results leave the repair priority open, the lead investigates them and keeps the current schedule. If volume changes, check again whether the percentage still protects the users’ capacity to repeat work.

In a completed period with 995 good and five bad results, the observed ratio is 99.5%. The five failures used half the ten-event budget. For a period still in progress, check whether the agreement fixes the denominator or uses the eventual count. In the latter case, further arrivals can change the allowance. Apply any separate data-integrity rule to the individual results it covers.

Now take another completed period. There are 990 known successes and ten unknown results. The service met the 99% target even if all ten failed. To decide repair priority, the lead needs to know whether all ten did fail. One confirmed success among them would leave at least one unit of the allowance unused. Ten confirmed failures would give repairs priority. The lead checks the missing results before changing the schedule.

In a third period there are 975 known successes, fifteen known failures and ten unknown results. The target is already missed and the repair trigger has been reached. The lead can act before the remaining results arrive. Those results may still matter to the affected users or to a separate reporting obligation.

Choose observations from the decision the service faces. A period total may settle the reliability objective while a current failure calls for a separate response. For example, a service seeing only ten events in an hour needs an alert rule suited to that volume and the harm at stake (SYSE.37).

### SYSE.36:6 - Bias-Annotation

Providers may count only the work their backend accepted, and application teams may choose the easiest available metric. Aggregate success can hide a small population with consistently poor outcomes. Check user-entry failures, task classes and missing semantic observations before accepting an apparently excellent ratio.

### SYSE.36:7 - Conformance Checklist

- The subject, users, configuration and task class are named.
- The good-result definition represents the users’ task. Its basis and the authority for any agreed terms are clear.
- Eligibility and good outcome are defined independently of the convenient telemetry.
- For a working measurement, establish how its observations distinguish good, failed and unobserved outcomes relevant to the claim. Exercise a case where this correspondence needs testing. If some outcomes remain unknown, state which conclusions the available records still support.
- Material pre-backend failures, retries and incomplete outcomes are accounted for.
- For an operative objective, identify who agreed the target, period and response policy. Check when the target is met, when action begins, who can act and what happens while observations are missing.
- Each service measure retains its subject and denominator. An end-to-end claim uses evidence about complete tasks or an explicit relation between the contributing outcomes at that same scope.
- A reliability measure is not presented as complete user value or release authority.

### SYSE.36:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Repair |
| --- | --- |
| Use backend jobs as all user attempts. | Observe or bound failures at the user entry and explain remaining coverage. |
| Treat HTTP 200 as application correctness. | Observe the task result against its acceptance condition or state the missing semantic check. |
| Set a percentage with no agreed consequence. | Base the objective on the users’ tasks. Obtain agreement from those entitled to approve the trade-offs and commit the response. |
| Merge platform and application budgets. | Bind each measurement and policy to its own service and users. |

### SYSE.36:9 - Consequences

Task-grounded measurement can expose failures that infrastructure monitoring misses and make reliability decisions more intelligible. It can require additional instrumentation, data-handling design and agreement. It may initially reduce apparent success because previously invisible failures or gaps become visible.

### SYSE.36:10 - Rationale

A reliability objective guides action when its measurement represents the result that users or downstream services need and its policy tells the responsible parties when to act. Defining meaning before instrumentation protects that connection. Separating subjects prevents success in an enabling service from being mistaken for success in the work it enables.

### SYSE.36:11 - SoTA-Echoing

For user-relevant reliability, **adopt and adapt** the 2018 [SRE Implementing SLOs](https://sre.google/workbook/implementing-slos/) treatment. User journeys, SLI specification versus implementation, feasible objectives and an agreed error-budget policy are part of that approach. Sections 4.1–4.6 develop their use across platform and application tasks, with explicit unknown-outcome bounds and policies tied to the authority and capacity needed to respond.

**Adopt** [OpenTelemetry signal categories](https://opentelemetry.io/docs/concepts/signals/) as observation means where useful, without treating a telemetry model as application acceptance meaning. Compare a few outcome indicators with a larger indicator set by consequential coverage and maintenance cost. A simpler initial implementation can be useful with its limits visible; if you cannot observe a property the user relies on, establish what a proxy tells you about it and leave any stronger claim open.

Reopen the definition or policy when supported tasks, populations, instrumentation coverage, consequences or feasible provision change. Judge a more demanding objective by its benefit for the supported tasks and the cost of the response it would require.

### SYSE.36:12 - Relations

SYSE.25 uses platform-task evidence for improvement choices. SYSE.31 and SYSE.41 provide feedback/deployment observations with their own limits. Use matching task evidence for exposure evaluation under SYSE.35 and for alerts under SYSE.37. A budget-risk alert also needs its service objective. SYSE.38 uses correlated evidence for diagnosis; SYSE.40 makes delayed and rejected work visible. SYSE.4 governs the resulting reliance.

### SYSE.36:End
