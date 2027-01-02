## OPS.10.1 - Construct and Compare Operating Capacity Models

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### OPS.10.1:1 - Problem frame

**Use this when** you know the service question and operating arrangement, but the calculation needed to answer it is missing or misleading. A faster machine produces longer queues. Two staffing plans have the same average hours but different completion risks. A workload controller changes an aggregate smoothly while the customer is waiting for one complete order.

Model how the available resources produce the required result, then calculate the service result under the stated conditions and for any proposed changes. Keep the arrival, service, resource and completion meanings attached to the quantities. The result can be a finite schedule, an obstruction, a mean estimate, a conditional probability or a useful bound.

**First useful move.** Select one result and its time criterion. Recover who or what must serve it, what is already waiting and whether anything prevents the next service from starting. A resource-time shortfall may settle the question immediately.

The reader needs to interpret rates, durations and elementary probability for the branches used. A practitioner can obtain a specialist calculation while retaining the operating assumptions and result interpretation. Use an adequate existing model directly; reconstruct it when a changed resource, arrival process or question invalidates a needed relation. OPS.10 selects the wider capacity/service decision. This method develops the model used in that decision.

### OPS.10.1:2 - Problem

Dividing mean demand by nominal capacity suppresses the arrangement that makes service possible. It can hide shared attention, interrupted availability, burst arrivals and visits that fail to produce a final result. A mean waiting-time formula can then be used to promise a deadline it never calculated.

At the other extreme, a full simulation can consume effort while leaving a simpler decisive bound unused. The difficulty is to model enough of the service process to answer the question and identify which assumption or relation needs revision when the model is insufficient.

### OPS.10.1:3 - Forces

| Force | Practical tension |
| --- | --- |
| Amount and timing | Enough total resource time may exist, yet be unavailable when a job needs it. |
| Detail and useful consequence | A richer model can retain a lost dependency, but also cost more to build and maintain. |
| Average performance and individual service | A mean can compare recurring load without determining a completion probability or hard deadline. |
| Local change and shared work | Speeding one activity can move waiting or consume a resource needed elsewhere. |

### OPS.10.1:4 - Solution

Model how work arrives, uses resources and reaches completion. For a choice between alternatives, calculate the answer to the same service question for each. If an assumption fails, revise it and the results that depend on it. Enter at a later step when its inputs are already adequate.

#### OPS.10.1:4.1 - Define the completion question and its clock

Choose the operating population, arrival event, completion event and horizon. Keep an order, its visits and its accepted result distinct. For each alternative, measure customer waiting from the same event unless the question concerns that starting event.

State the output needed: all listed jobs finished by a date; a mean residence time in a continuing regime; a fraction completed within a duration; a probability under a specified model; or protection against a stated disturbance. Recover the initial unfinished work and its remaining requirements. A system started empty is a different input from a busy operation observed halfway through a shift.

To see why a mean need not settle a deadline question, [compare the two results in §5.2](41-ops-10-1---construct-and-compare-operating-capacity-models.md#ops10152---four-hours-on-average-with-a-missed-deadline-risk).

#### OPS.10.1:4.2 - Construct usable service and a first load bound

Use the operating model to identify the resources needed by each activity, including simultaneous needs. Recover usable calendars, capabilities, access, setup, interruption, restart and return rules. An unattended machine interval may occupy the machine while releasing its operator.

For a finite horizon, sum the required remaining occupancy separately for each resource. Compare it with the time in which that resource can perform this work. If the requirement exceeds that time, the proposed completion is impossible under those inputs. If it fits, timing, precedence or resource compatibility may still prevent a schedule.

**Can we still change how we provide the service?** Count the obligations still in force, including those from earlier deliveries. For one resource let C hours remain in a period after other duties. Suppose each of n active installations needs b hours in that period, b positive, and changing the method takes another h hours then. The change needs n × b + h ≤ C. If h alone fits, subtract h and divide by b: at most ⌊(C − h)/b⌋ installations can be supported during the change. With only this constraint and freely assignable hours the bound is attainable. Compare with ⌊C/b⌋ for support alone. The next installation can fit and still preclude the change ([§5.4](41-ops-10-1---construct-and-compare-operating-capacity-models.md#ops10154---the-next-installation-fits-can-the-service-still-change)).

Work back from [when the change could first relieve the load](../../engineering-dpf-suite/syse/41-syse-55---plan-a-change-to-a-system-in-service.md#syse5546---what-must-this-change-leave-for-the-next-one). Count preparation, trials, handover and any continuing oversight against the resources they use. Deduct work only when it can actually stop. When contributions can serve several recipients, calculate the joint load instead of multiplying by n. [Place the work in time](42-ops-10-2---construct-and-revise-a-feasible-deadline-schedule.md#ops10242---construct-precedence-occupation-and-calendar-conditions) where the hours are not interchangeable.

For recurring demand, a useful first load expression is:

```text
resource demand per unit time =
    sum over arriving classes of
    (class arrival rate * expected resource time used by one arrival)
```

For each class use the arrival rate and the average resource time per arrival under the same demand and service rules, including arrivals that use none of this resource. Include the visits, setups and recovery those orders would require. If several orders share a visit, count its time once. For example, divide that time among the orders it serves before averaging. Include standing duties separately where the calculation has yet to account for them. A return may require another visit without producing another delivered order. If return behavior depends on congestion or policy, recover that dependence before reusing the old expectation.

When the usable resource time supplied per unit time is positive, divide demand by it to obtain an offered-load ratio. With no usable time, any positive demand for that resource exceeds supply. Report the shortfall directly and leave the ratio undefined. A ratio above one means that offered work exceeds this capacity. The observed fraction of time busy remains at most one. Both measures can be useful, but they answer different questions.

Define service time for the chosen server. Include an interruption in effective service when the model treats it as extending that server's service; otherwise represent the unavailable interval separately. Count its loss once. Waiting for another team or for permission is not automatically occupancy of this server. A batch's shared machine time is also different from the sum of its parts' elapsed times. OPS.11.1 and OPS.15.1 supply these resource and event constructions.

#### OPS.10.1:4.3 - Build the finite or changing-regime account

For a continuously available single server with first-come service, known arrivals and service durations, put the jobs in arrival order. Resolve ties by the operating rule. If the order is open, compare the permitted orders that can affect the service result. For each chosen order calculate:

```text
start[i]  = max(arrival[i], finish[i-1])
finish[i] = start[i] + service[i]
wait[i]   = start[i] - arrival[i]
```

Set the initial finish to the time the server becomes free for this list, on the same clock as the arrivals. Starting at zero, use the remaining duration of prior work, or zero if free. This recurrence obtains the earliest schedule under that fixed policy. It does not choose a better job order.

When a job needs an uninterrupted usable interval, replace the proposed start by the first interval that fits its duration and required resources. If work can pause, account for the work completed before each interruption and the permitted restart, including lost setup or recovery. Construct precedence and resource choices explicitly when several activities interact. OPS.10.2 develops this finite schedule, including calendar windows and conditional time reserve. A feasible placement shows that the schedule fits the modeled conditions. Distinguish a search that finds no schedule from a complete valid exclusion of every permitted placement.

For a changing regime, begin with the actual initial state and advance arrivals, completions, failures, returns and control actions using their event rules. A model of continuous aggregate quantities can use fewer variables when amounts and rates are the required outputs: start with the amount left, add what comes in and subtract what goes out over the same interval. Establish how the output rate depends on the work remaining and on available service. Retain any capacity, nonnegativity and delay constraints of that rule. Recover how each plotted value was obtained. Does it measure work left in one run or an average across possible runs? For one initially unfinished job with no further arrivals, cancellations, other exits or returns, the unfinished count is one until completion and zero afterwards. Its expectation is therefore the probability of still being unfinished. For a fixed set of several jobs, keep counting each until completion. At the deadline, any miss leaves at least one and at most the whole set unfinished. So the chance of a miss is at most the expected number left, and at least that number divided by the size of the set. Compare those limits with the risk allowed. They can settle the decision even when the exact chance is still open. Match the event counted to the result the recipient can use. Section 5.3 shows why a proportional outflow and a constant service rate give different completion accounts.

A feedback policy can be part of either an event or continuous model. Its requested capacity change must correspond to an obtainable operating change, such as an available shift, machine setting or additional resource.

#### OPS.10.1:4.4 - Construct a continuing-regime mean when that is the question

First establish the modeled regime: arrival process, service order, number of servers, availability, initial transients, return behavior and relevant dependence. Long-run parameters do not describe an arbitrary finite overload merely because their units fit.

For one continuously available first-come server, consider independent, identically distributed interarrival intervals and independent, identically distributed service times, with the two sequences independent. Let `lambda` be the arrival rate, `E[S]` the mean service duration and `rho = lambda * E[S]`. With positive mean interarrival and service times, finite second moments and `rho < 1`, a useful two-moment approximation is:

```text
mean queue wait ≈ ((ca² + cs²) / 2) * rho / (1-rho) * E[S]
mean residence  ≈ mean queue wait + E[S]
```

Here `ca²` is interarrival variance divided by squared mean interarrival time; `cs²` is service-time variance divided by squared mean service time. The factor `rho/(1-rho)` retains the sharp rise near saturation. Both arrival and service variation matter.

Use this as a qualified mean calculation under those premises. In the Poisson-arrival case, the displayed mean wait equals the established single-server result for a general independent service distribution with finite second moment. Section 5.1 uses that special case. Neither use supplies a wait percentile.

Temporal dependence can defeat a description consisting of two moments. Count arrivals in windows at time scales relevant to the queue; examine whether their variance relative to mean changes with window length. Retain that dependence in a richer queue model or in simulated arrival paths when it matters to the required service result or the choice that depends on it. Dispersion-based queueing analysis supplies one such mean-performance alternative; it retains its own stationarity and service assumptions.

Do not substitute the one-server formula after pooling servers, adding priorities, introducing blocking or changing the dependence. Reconstruct the model of service. A deterministic arrival every hour and a one-hour uninterrupted service can operate continuously without a queue; its feasible timing is not invalidated by a stochastic formula singular at `rho = 1`.

#### OPS.10.1:4.5 - Obtain the needed probability or protective bound

For a finite probability question, specify the joint uncertain inputs, initial state and operating policy. When a policy adapts during execution, base each choice on information available at that time. Separate schedules chosen after each complete outcome is known do not establish one policy that can be executed. State the service event, such as both named orders completing by hour four. Derive its probability directly from the joint model when possible. Alternatively, apply the event rules to enumerated outcomes and sum their probabilities, or to sampled paths and estimate the probability with its sampling uncertainty. MMP.7, MMP.13 and CMP.9 supply observation, inference and sampling methods when those contributions are needed.

Preserve dependence between arrivals, service durations, outages and returns. Equal marginal means or distributions do not make different joint models equivalent. Section 5.2 changes only service dependence and changes the probability while preserving the mean completion time.

A scenario without probabilities supports a conditional consequence. A family of bounded disturbances can support a protective bound if the response is shown to work for every disturbance in that family. One successful replay supplies only its case. In general a mean alone leaves the exact shortage probability open. For nonnegative demand $D$ during replenishment and positive reserve $r$, demand alone exhausts the reserve at $D\ge r$ and exceeds it at $D>r$. Where demand reaches the reserve it contributes at least $r$ to the amount needed. Elsewhere it contributes at least zero. Thus $E[D]\ge r\Pr(D\ge r)$. Divide the mean by $r$ for an upper bound on the chance of using up the reserve. Only a quotient below one improves on the upper bound of one.

Include the starting backlog and horizon for a transient service question. Use a continuing-regime mean only for the mean question it answers. For an empirical claim, interpret source coverage and input/model uncertainty as well as calculation or sampling error. Obtain another observation when it could improve the required service estimate or the decision enough to justify its cost.

#### OPS.10.1:4.6 - Compare operating changes and return their consequences

For each alternative, change how the model represents the work each job takes, resource access, setup, interruption, release, route or policy. If you propose to change what the customer gets, show the effect against the original promise and establish who could agree to the change. Recalculate the affected consequence while preserving unaffected inputs and the common service question.

Compare the relevant results separately: completion, waiting, resource demand, cost, burden and recovery. Use the existing finite-comparison or portfolio methods when these consequences compete. A faster nominal operation can lose to a more predictable one on mean residence, yet remain preferable at another arrival rate or cost.

Distinguish waiting moved before admission from service made faster by reduced interference. The first can improve an internal measure without earlier delivery; the second needs the changed service mechanism in the model. When admission, release, protection or a commitment depends on this result, give its user the conclusion and what could change it. A modeled resource does not establish that it has been provided or authorized.

Give the estimate, comparison, bound or feasibility finding the recipient needs. If you cannot establish it, state what remains unresolved and why. Reopen the affected calculation when arrivals, mix, service, access, dependence or the requested service criterion changes.

### OPS.10.1:5 - Archetypal Grounding

#### OPS.10.1:5.1 - A slower machine gives a better mean, within its capacity

Jobs arrive as a Poisson process at one job per three hours. A continuously available first-come machine serves one job at a time; its service durations are independent across jobs and of arrivals. Service includes all job-specific recovery. There is no other setup, loss, resource or return. These are constructed alternatives.

Machine A takes one hour with probability 0.9 and eleven hours with probability 0.1. Its mean service is two hours, its variance is nine squared hours and `cs² = 2.25`. Machine B always takes 2.2 hours, so its service variance is zero. Poisson arrivals give `ca² = 1`.

| Result | A | B |
| --- | ---: | ---: |
| Mean service, hours | 2 | 2.2 |
| Offered-load ratio | 2/3 | 11/15 |
| Mean queue wait, hours | 6.5 | 3.025 |
| Mean arrival-to-completion time, hours | 8.5 | 5.225 |

For example, A's mean wait is `((1+2.25)/2) * ((2/3)/(1/3)) * 2 = 6.5`. The special-case mean relation applies to these stated service laws. B has the larger mean service duration and higher load ratio, yet the smaller mean residence. Its absence of service variation changes the queue consequence.

If the decision needs a mean residence below six hours, B meets that modeled criterion and A does not. Cost and actual availability still affect the operating choice.

Change the arrival rate to 0.48 jobs per hour. A's mean service rate is 0.5 and B's is about 0.455. A has load ratio 0.96, while B has 1.056. The former comparison cannot justify B for that continuing arrival regime. Review the admission or capacity arrangement at the increased demand. The steady-mean formula used here requires a load ratio below one.

#### OPS.10.1:5.2 - Four hours on average, with a missed-deadline risk

Two independent jobs are ready at time zero. One server processes them in fixed order without interruption. Each service takes one or three hours with probability one half, independently of the other service. Both jobs must be complete by hour four.

| Service durations, hours | Last completion, hour | Probability | Both complete by four? |
| --- | ---: | ---: | --- |
| 1, 1 | 2 | 1/4 | Yes |
| 1, 3 | 4 | 1/4 | Yes |
| 3, 1 | 4 | 1/4 | Yes |
| 3, 3 | 6 | 1/4 | No |

Mean last completion is four hours; the probability of meeting the deadline is three quarters. Replacing both durations by their mean of two hours would produce a single on-time schedule and discard that risk.

An additional independent server capable of the same work would allow both to start at zero and finish by three in every listed case. That is a conditional alternative; obtaining it is another operating action. Without it, a deadline of six covers all cases in this bounded model.

Now keep both marginal service distributions but make their durations equal, perhaps because a shared job condition affects both. The only outcomes are (1,1) and (3,3), each with probability one half. Mean last completion remains four; deadline probability falls to one half. The changed dependence reopens the probability result without changing the two means.

#### OPS.10.1:5.3 - An aggregate curve and a completed job

A controller represents remaining workload `q` in job-equivalents, starting at one with no new arrivals. Its assumed output rate is `k*q`, with `k = 1 per hour`. The balance gives `q(t) = exp(-t)`: after one hour, about 0.368 job-equivalents remain. This model can support an aggregate regulation question where that outflow law fits.

A different operating account says one indivisible job takes exactly one uninterrupted hour on the available resource. Its completion event occurs at hour one. A constant-rate fluid balance, stopped at zero, also gives `q(t) = max(1-t,0)` in job-equivalents, but its intermediate fractions do not make the actual job partially delivered.

Even the exponential curve permits another interpretation under different premises. For one exponentially distributed service duration with mean one hour, it is the expected number of unfinished jobs; completion by one hour then has probability about 0.632. It is not a deterministic promise.

To interpret a curve, trace how its values were obtained. A fraction of the initial load left on one run and the fraction of comparable runs in which a job is unfinished can give the same plotted value. Check what the service actually measures or the model assumes and which event releases the result to the customer. For the fixed one-hour deadline, use the completion event. For aggregate feedback, establish the outflow relation and how a commanded rate change can be realized. A new capacity setting without a corresponding operating mechanism leaves the proposed intervention unsupported.

#### OPS.10.1:5.4 - The next installation fits. Can the service still change?

One team has 30 hours free each week after its other duties. Each installation in service needs three of those hours every week. Introducing a diagnostic aid needs nine hours of the same team's time in one week. Assume the hours can be placed freely. Ten installations fit without the change. With it, seven fit exactly. If an eighth starts this week, support still fits but the team lacks three hours for the change ([§4.2](41-ops-10-1---construct-and-compare-operating-capacity-models.md#ops10142---construct-usable-service-and-a-first-load-bound)).

Suppose an accepted trial and handover this week would cut weekly support to two hours per installation from next week. What could the team promise for next week if there is no further transition work? Support for eight fits even without the saving: 24 hours. For eleven the saving matters: 22 hours with it, 33 without. If the aid frees only bench time while the team must still spend three hours on every installation, the eleventh does not fit.

### OPS.10.1:6 - Bias-Annotation

Nominal speed attracts attention because it is easy to compare. Section 5.1 keeps recovery variation and queue consequences visible. A smooth trajectory can be equally persuasive: section 5.3 recovers what the curve represents before interpreting it as a completed result.

A familiar formula can survive after its regime disappears. Reconstruct the changed arrival, service or dependence relation and recompute the service quantity under the applicable model.

### OPS.10.1:7 - Conformance Checklist

1. Are the completion event, clock and service criterion clear before the calculation?
2. Are usable resources and each job's demands represented, with shared occupancy and losses counted once?
3. Does a finite schedule preserve the initial backlog, policy, calendars and precedence it uses?
4. Does a continuing-regime calculation retain its arrival, service, dependence and stability premises?
5. Is the probability or bound supported under the permitted dependence, and a protective bound from its stated disturbance family?
6. Does the comparison distinguish a changed service mechanism from a changed measurement boundary?
7. Does the calculation answer the service question within its stated limits? Can anyone relying on it for admission, protection or a commitment tell when to revisit it?

**Recognition and assurance.** A reproducible conditional calculation is a model result. For reliance on actual service, establish the resource availability and input assumptions on which the service claim or decision depends, at the assurance level the work requires. Missing information may leave a probability unknown while a resource bound still settles the decision.

### OPS.10.1:8 - Common Anti-Patterns and How to Avoid Them

| Tempting move | Consequence | Repair |
| --- | --- | --- |
| In the mean-wait formula in §4.4 replace the saturation factor by the busy fraction alone. | The rise in waiting near saturation disappears from the mean calculation. | Retain `rho/(1-rho)` in that formula when its assumptions hold. Rebuild the calculation if they fail. |
| Put mean durations into one schedule and report its deadline as assured. | Different uncertain paths collapse into an unrepresentative outcome. | Apply the operating rule to the joint possibilities, using only information available at each choice. Check the event in question, such as delivery of all the orders by the deadline. Use the joint probabilities for a probability claim or a sufficient bound when it settles the question (§§4.5, 5.2). |
| Deduct interruption time after already including it in effective service. | The same capacity loss is counted twice. | Choose a consistent service/availability representation. |
| Apply the old one-server model after pooling resources or changing service dependence. | The mathematical account no longer describes the proposal. | Reconstruct the affected service mechanism before comparing its result. |

### OPS.10.1:9 - Consequences

The practitioner can obtain a capacity comparison from the smallest sufficient construction and see which operating change would alter its conclusion. Mean, scenario, deadline and probability questions remain connected without substituting one answer for another.

The cost grows when dependence, calendars or uncertain service matter. A bounded decision may finish with an elementary obstruction; a probability-sensitive decision may need richer modeling and input support.

### OPS.10.1:10 - Architectural Rationale

To compare capacity choices, explain how available resources perform activities under a policy and produce the required results. Observations, estimates or stipulated case inputs supply the quantities; the mathematical model relates them, and solving it gives the consequences under its premises. Their correspondence to the operating work determines what a calculation answers.

The construction therefore separates what the resources must do, how their service evolves and which result is requested. The same arrangement can need a finite deadline model today and a continuing mean model for another decision. Cases 5.1–5.3 show changes of variation, dependence and interpretation that a single scalar capacity value cannot retain.

Common model construction, inference and comparison remain in their supplying Methods. Use the operating arrangement and evidence to select the service laws and assumptions that the capacity calculation requires.

### OPS.10.1:11 - SoTA-Echoing

For a quick mean comparison of one continuing first-come server, **adopt** the service-process and two-moment construction in [Hopp and Spearman, Factory Physics, third edition](https://www.waveland.com/browse.php?t=587), §8.6.5, equations 8.25–8.26. A utilization-only calculation is cheaper but loses the action-changing service variation in section 5.1. Sections 4.2 and 4.4 retain both variance contributions, the saturation factor and their premises. The formula is a mature approximation with a useful exact Poisson-arrival special case. Its low calculation cost is accepted for the mean question; a changed operating regime or a required deadline probability reopens the choice.

For dependent traffic, **adapt** the richer description developed by [Whitt and You (2022)](https://www.columbia.edu/~ww2040/RQNA_pub.pdf), §§2.1–2.2: count dispersion over time retains variability a fixed two-moment description can lose. This costs additional traffic characterization. Section 4.4 selects that effort when the lost dependence matters. Their robust-queueing construction approximates mean performance in a steady regime under its stationarity and independent-service assumptions. Although the derivation uses a worst-case construction, the returned result estimates a mean; it does not guarantee an upper bound on individual waits. Changed dependence, routing or the requested result reopens that use.

For changing aggregate workload, [Oliveira, Sagawa and Mušič (2025)](https://apem-journal.org/Archives/2025/APEM20-1_029-042.pdf), §§3–4, supplies a current continuous feedback-control alternative. **Adapt** its explicit accumulation and capacity-response account for a suitable aggregate question; **reject** treating continuous versus discrete representation as the test for whether feedback is possible. Sections 4.3 and 5.3 retain the outflow law, completion interpretation and obtainable capacity change. An event model requires individual timing detail and is preferable when that detail decides the deadline. The paper's simulated control response does not establish physical access or every individual completion. Reopen when a changed service law or required completion event invalidates the chosen correspondence.

**Can delivery crowd out improvement?** Adapt [Lubenchenko, *Applied Operations Management Handbook*, OM.M11](https://operationsmanagement.tools/unit/OM.M11?publication=AOM.Library&snapshot=54aee18cb7056d1503a77170b4d2c92b7abb3ac8d7473925d58a5155f7c71a1d) on sharing specialists between delivery and changes in provision. [Google SRE, “Overload”](https://sre.google/workbook/overload/) describes operational work displacing engineering time. A fixed allowance is easy to administer but need not cover the transition. Sections 4.2 and 5.4 derive the limit from continuing duties and the work of changing the service. Recalculate when support can be shared, transferred or retired. The sources supply the mechanism, not the hours or a universal proportion.

The finite probability and changed-dependence case is a direct construction from its stated premises. It avoids a simulation project for four enumerable outcomes. Use a larger probabilistic construction when the joint inputs or the risk question being answered require it.

### OPS.10.1:12 - Relations

OPS.10 selects the capacity/service decision. OPS.10.2 constructs the detailed deadline schedule and its conditional reserve. OPS.11.1 supplies the shared-resource and completion model; OPS.15.1 constructs the operating quantities. OPS.9 diagnoses an unresolved limiting mechanism. OPS.5, OPS.8 and OPS.13 use capacity results in admission, protection and commitments; OPS.19 reconciles simultaneous operating work.

MMP.10 supplies constraint construction, MMP.11 the response formulation and MMP.7 and MMP.13 the observation and inference contributions. CMP.9 supplies a randomized estimator when enumeration is insufficient. C.29 qualifies returning a mathematical result to its operating subject; C.16 preserves quantity meaning, and C.11/C.11.CRC supply common comparison and decision-use discipline.

### OPS.10.1:End
