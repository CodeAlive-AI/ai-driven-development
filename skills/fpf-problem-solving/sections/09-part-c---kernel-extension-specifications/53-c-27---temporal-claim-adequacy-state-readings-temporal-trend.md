## C.27 - Temporal Claim Adequacy: State Readings, Temporal Trends, and Intervention-Sensitive Change

> **Type:** Claim-adequacy pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.27:0 - Use This When

**What did you measure? What happened in between? What could you change?** Use this assessment when a claim about speed, rhythm, throughput, recovery, convergence, rollout or adoption matters to an explanation or a choice.

A state or rate reading can settle the question. For a limit that must hold throughout a period, try to fit an excursion between observations (§3.5). For an intervention, establish the input, the time it has to work, resistance or cost and the grounds for the predicted change. The result may favour braking, pausing, stabilizing, redirecting or coasting. State any limit on use or condition for reconsideration that matters.

Recover **the claim and its subject** from the plan, report, model or observation. Where its exact identity matters, identify the C.2.1 episteme or use a `ClaimAddress` (edition and intrinsic claim identity in its ClaimGraph). For a separately identified adequacy assertion, the EntityOfConcern is that episteme or addressed claim. The reference designates it. E.24.PUB covers its publication.

**First useful move.** Recover what is claimed at a time or over a period, for which subject and conditions. Use `C.27.TA` when its temporal meaning needs clarification, then classify the claim:

| Reading | What the claim treats as sufficient | Normal result |
| --- | --- | --- |
| Dyn0 | a state or snapshot | ordinary prose; C.16 only when measurement construction matters |
| Dyn1 | a rate, trend, trajectory, flow, throughput, tempo, or cadence | ordinary prose or a C.16 result |
| Dyn2 | effort, input, policy, timing, resistance, feedback, or constraint is claimed to change a rate, rhythm, recovery, or regime | one small C.27 account, in ordinary prose or the card below |

Dyn0, Dyn1, and Dyn2 classify authored claims. They do not classify Systems, teams, services, Methods, or practices as kinds of things.

**Not this pattern when.**

- Would the same observations or totals allow a different order, delay or course of events that changes what you can explain or do (§§3.1, 3.5)? Stop if the timing makes no difference to the required finding or action. To state a temporal property use C.27.TA. To recover what someone could know or prepare in time use [C.27.RTA](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta4---solution).
- For measurement or comparability use C.16. A.3.3 handles dynamics, prediction, simulation and control models, A.3.4 bounded transformations, A.15.2 and A.15.1 planned and performed Work, F.6 attribution.
- For a different question use §5 to find its method. Keep any remaining question about temporal adequacy here. If all you have is a cue such as braking difficulty, mismatched rhythms, queue growth, divergent traces or more activity with no apparent gain, use A.16, A.16.1, B.4.1 or B.5.2.0 until you can state the claim.

### C.27:1 - Problem

> We measured the rate. Do we know how to change it?

The count of cases awaiting review can fall when someone removes duplicates. More reviews can mean more rework. Adding reviewers, data, tokens, calls or model capacity may have little effect on a shared bottleneck. A local gain can vanish across the whole service.

Even a genuine trend leaves open the effect of a change, how long it will last and whether we want it. A forecast used to explore a plan needs more support before it can carry a promise. Sometimes slowing down protects the work.

### C.27:2 - Forces

- A snapshot can be cheap to interpret. Establishing a property over time can require a model of what the instrument missed.
- An impulse, a schedule, a feedback rule and a pause change the work differently. Lag, coordination cost, queue pressure, habit, service demand, technical debt or physical inertia can matter. Use the resistance that operates in the subject.
- Use ordinary actor and practice wording while the reference is clear. Recover exact identities, coupled rhythms and other results where the inference needs them. Cite the contributions once (§5).
- Judge how the course can change separately from which direction or speed is desirable.

### C.27:3 - Solution

Establish the temporal conclusion the recipient needs. An explanation of the observed course can be complete even when the same course of action remains appropriate. A recommendation to change that course also needs grounds for the expected effect.

1. Recover the temporal claim from the available account, keeping its subject, quantity or condition and relevant time explicit. Cite an exact episteme or ClaimAddress when that identity is consumed by the use.
2. Resolve what the timing means: a dated observation, elapsed duration, order, recurring cadence, validity condition or another temporal property. Use `C.27.TA` if this is unclear; a separate temporal-aspect artifact is unnecessary when the claim already states it adequately.
3. Classify the claim as Dyn0, Dyn1 or Dyn2. For a schedule, derive the interval from the events it specifies. To establish when the events occurred, use observations that cover them. Two dated counts of the same stock under the same counting rule can establish its net change. Separate corrections to the record from changes to the stock. To infer one flow from a net change, account for the other flows across that boundary (§3.1). The endpoints alone need not determine the course in between (§3.5). To attribute a change to an action, compare what the relevant quantity would do under that action and under its alternative.
4. For Dyn0 or Dyn1, return an adequately grounded snapshot, duration or rate when that answers the question. For one completed case, compare the established times of the events the deadline refers to with the time allowed. When a shared window or end-to-end guarantee must be derived from the activities, use C.27.TA to relate their timings and handovers to the time promised for the whole. Use C.16 when the measurement is still in question.
5. For Dyn2, connect the proposed input to the claimed temporal effect. Recover the baseline, relevant window and resistance or cost; identify whether the basis is observation, a planning assumption, a model consequence or a causal result. Reuse adequate grounds. When the effect is the unresolved causal question, use C.28 and its construction or mechanism-replacement method as needed.
6. Return the supported conclusion. If resistance or another premise is unknown, narrow the result or keep the question open. Stop when the remaining detail cannot change the answer.

#### C.27:3.1 - A Sufficient Dyn2 Account

A compact account states the input, proposed temporal change, relevant window, resistance or cost and grounds. Its length follows the explanation needed by the receiving use.

**When should we apply the effort?** Work back from what must have been delivered by each deadline. Which rate would have to change, how soon could the effort affect it and what would keep that change going? Compare feasible schedules from the same starting conditions. To see whether the total effort settles the question, move some of it earlier without changing the total. For each deadline, count what the changed rate would let us complete before then. Include work displaced by applying the effort earlier ([A.3.3.TR §§4.1–4.2](../05-part-a---kernel-architecture-cluster/34-a-3-3-tr---construct-a-rule-for-state-change.md#a33tr41---choose-the-state-step-and-inputs)).

Suppose the rate is constant during each period of length `h`. Each unit of effort adds a positive `g` to the rate from the next period onwards. Moving `u` units of effort one period earlier raises the rate by `gu` for one period. Both schedules give the same rate afterwards. With enough work, no other limits and continuous output, the earlier schedule delivers `guh` more by the end of that period. To cover a shortfall at that deadline, divide the shortfall by `gh`. Can we bring that much effort forward one period? If we can only move whole shifts, find the smallest available move that covers the shortfall. Recheck the other deadlines. If the gain fades, saturates or depends on the pace of the effort, trace the change with that response law instead. A rise measured after the effort cannot by itself establish that law.

**Would a higher rate here suffice?** Start from what must have been achieved by the end of the interval. For a backlog, use the recipients’ deadlines or the applicable service rule to determine which items may still wait and how many. If some items have earlier deadlines, apply the count up to each of those deadlines too. Add new entries and returns to the starting count. Subtract items leaving by other routes and the permitted remainder. The positive part is the number of completions required for those flows (C.29.BB). Use one counting rule and flows possible together. If work returns, distinguish completions from distinct items. Can a second visit start only after the first finishes? Counting every permitted withdrawal gives only a lower bound if some may never occur. Recalculate for the proposed intervention if it changes who enters, which work returns or what qualifies as complete. To establish feasibility with different deadlines, check that the same plan completes the right items by each deadline. If each item takes one slot, include every item that must be complete by the end of the period and choose enough of the others to meet any overall target. Match the selected items to distinct slots that start no earlier than readiness and finish by the applicable deadlines. Check the matches together. To rule out meeting the target, show why no permitted selection and assignment works.

**When must the work be ready?** Take a shared stage with a finite schedule of free slots that can all be used together. Each slot can finish one item by the deadline. Any item ready by its start can take it. Ready items can wait. To finish at least `n` distinct items, take the last `n` slots in order of start. Fewer than `n` rules out the target. By the start of the `i`th of those slots, at least `i` items must have become ready, including those already taken. At a tie test the last position with that start. Only `n − i` slots start later, so fewer ready items would leave too few completions. These conditions suffice too. Assign the first `n` items in order of readiness to the chosen slots.

**How many items must become ready sooner?** Let `N ≥ n` be the number of items, including those now due too late. By each tested start count how many would already be ready on the present plan. Subtract that count from the number required by then. Take the greatest shortfall, or zero if all counts suffice. At least that many items must move forward. One changed date can add at most one to the count at the worst shortfall.

Suppose we can freely advance any dates without delaying anything else. Take that many items with the latest readiness dates and have them ready by the first chosen start. At each tested start we gain the full number unless fewer items were due later. In that case all `N` are now ready by then. So the greatest shortfall suffices. Advancing one item can cover shortfalls at several starts ([§4.1](53-c-27---temporal-claim-adequacy-state-readings-temporal-trend.md#c2741---backlog-reduction-planning)). With limits on preparation, different qualifications or competing demands, try the actual feasible assignments (C.39.SA). The shortfalls still give necessary counts for those slots.

Show the planners how many items must be ready by each tested start, how many the current plan would supply by then and where it falls short (C.43 §4.1.1). Can a change still release enough work by the affected starts, or would you have to move the slots themselves? Compare the possible completions under each plan. A forecast returned in time to alter the plan can prevent the predicted shortfall. To attribute the difference to the change, recover what would have happened under the earlier plan (C.28).

The optional record below is useful when separately identified claims must be referenced or reviewed:

~~~text
Dyn2TemporalClaimAdequacyCardClaimContent
sourceTemporalClaimRef:
positiveTemporalAspectClaimRef:
move:
claimedInterventionOrInput:
interventionWindow?:
resistanceOrCost:
reasonForReading:
supportedUse:
unsupportedUse?:
reopenTrigger?:
~~~

When this card identifies a separate assessment, `sourceTemporalClaimRef` designates the claim or episteme assessed (§0). Identify the temporal claim under C.27.TA in `positiveTemporalAspectClaimRef`. In ordinary prose state its content directly.

Name the proposed change (the move) and the input expected to bring it about. Keep actual Work, authority, capability and effect separate. Reuse one window where it suffices. Split sampling, baseline, intervention, rhythm, follow-up and validity when they differ consequentially. Give the intervention window if it differs from the temporal claim's window.

Identify resistance such as lag, stored work, queue pressure, coordination cost or residue. “Unknown” can support a local diagnosis. Forecasting sustained acceleration or making a stronger claim (§5) needs its own grounds. Give the actual basis in `reasonForReading` — an evidence relation, measurement result, model or planning assumption, diagnostic judgement or result from another method. State the supported use. Rule out a plausible misuse if it could affect the conclusion, its grounds or the decision. Give a reason to reopen when later reliance depends on it.

#### C.27:3.2 - Readable Actor and Intervention Boundary

Use the names in the plan, procedure or work record. Trace the action to whoever would carry it out or, for work already done, to the system that performed it. If a role name fits several performers, distinguish them where the claim depends on which one acts. When the wording attributes a change to someone, separate the evidence of what they did from the grounds for attributing that effect to it ([§4.2](53-c-27---temporal-claim-adequacy-state-readings-temporal-trend.md#c2742---braking-to-protect-viability)).

If the receiving claim relies on performed Work, identify the actual System actor, recover its A.13 core, and independently admit the dated Work under A.15.1. Add F.6 afterward only when the temporal claim also needs precise assignment-bound attribution.

If the claim relies on a local system-role kind, System classification, or assignment, add each distinction separately. An assignment does not act and does not supply authority; cite its directly declared relation species and exact obtaining occurrence while still naming the holder System.

For a non-system input, name its actual direct relation to the temporal behavior, or keep it as an unresolved or source-side intervention claim. Keep authority, WorkPlan, capability, performed Work, and claimed effect separate.

#### C.27:3.3 - Rhythm, Coasting, and Reversibility

Observed cadence can remain Dyn1. From the work whose rhythm matters, pick the events to time and the spacing or order to compare (C.27.TA §4.4). To infer independent initiation, establish what prompted those events. A practice schedule can concern different events altogether. Explaining how effort, coordination or recovery changes the rhythm is Dyn2, even when nobody proposes to intervene.

For coasting, find what can keep the work going after the input changes and for how long. Separate what the work could already draw on at the change from what would still arrive afterwards. If each completion consumes one prepared unit, then by any date completions cannot exceed the initial stock plus replenishment less other withdrawals. At the first date the proposed output exceeds that bound, sustaining it requires another supply or a different method. To test whether output could have continued without replenishment, set replenishment to zero and establish which other withdrawals would still occur. Check the bound throughout, in the actual order of use. A shortfall rules out that course. To rule out coasting on the initial stock, exclude every permitted course. If the bound holds, check what else could have limited the work. When practice or skill sustains the rhythm, establish what preserves or erodes it and what would distinguish its contribution from remaining prompts or commitments.

Keep coasting and debt distinct. Coasting describes continued movement or stability. Debt or hysteresis describes what remains and how costly reversal or recovery is. A claim may need both. Rework, service demand, quality loss, burnout, hidden queues, risk, or coordination cost can appear after acceleration. Reversibility may be unknown; that bounds use.

#### C.27:3.4 - Boundary-Crossing Header

An adequate compact account can finish the work. When the receiving use depends on another pattern's result, include its contribution and an exact reference where that identity is required. This optional header can organize separately referable results:

~~~text
Dyn2TemporalClaimProfileClaimContent

sourceTemporalClaimRef:
positiveTemporalAspectClaimRef:
dynOrder: Dyn2
boundaryCrossingUse:
supportedUse:
unsupportedUse?:
validityOrReopenCondition?:
activeNeighborResults:
  - exact result kind and reference supplied by its direct pattern
    contributionToThisUse:
~~~

Identify the assessment's subject as in §3.1. In `activeNeighborResults` give each result's own kind, reference and contribution. Keep a measurement, causal conclusion, parity assessment, operating envelope, Work occurrence, evidence relation or assurance claim identifiable as such (§5).

#### C.27:3.5 - Did the limit hold between readings?

**How far can each reading carry the claim?** Which quantity had to stay within which limit and over what period? A device that records a peak can answer a question that spot readings leave open. Check its response to a short excursion. For spot readings, trace what can change the quantity, such as relative motion of two print units (§4.5). Use the operating constraints or a supported model to bound how much those changes could add up to during the gap. Include effects of sampling itself (C.26.1 §4.4). A slope fitted to the readings needs separate grounds before you can use it as a speed limit.

Suppose an error must stay at or below `B`. It can change in either direction by at most `Lh` in any elapsed time `h`, with `L > 0`. Take a finite record. Each reading at time `s` places the error in a closed range `[l,u]` ([C.16.IR](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir4---solution)). Use the same time reference, units and subject throughout. If the reference signal jumps, check both sides and use the rate bound only where it holds.

**First check that the readings fit together.** Start with the first range. At the next reading, extend the surviving range down and up by `L` times the elapsed time and intersect it with the new range. Repeat in time order. An empty intersection calls for checking the records and the model. Otherwise each surviving value can be reached from some earlier one by a straight segment. With simultaneous readings take their intersection. This test suffices for consistency when those ranges and the rate bound are the only restrictions on the curve. For a nonnegative error keep the ranges nonnegative. If a calibration parameter is unknown but constant across readings, require one value that works throughout.

**Mark the time each reading covers.** Use each report’s own upper end `u` here. Intersections check consistency. A tighter bound derived from several reports needs its premises whenever you use it. At time `t` the error is at most `u + L|t − s|`. For every reading with `u ≤ B`, mark the interval

`[s − R, s + R]     where R = (B − u)/L.`

If the marks cover the required period, the limit held. Include both ends. Sort the intervals by their starts and extend the covered stretch until you finish or find a gap. Consistency and coverage take two linear scans after sorting the readings and the marks in their respective orders. For exact rational data compare endpoints by multiplication if division would round away a gap. With zero possible change, intersect all the ranges once and use that constant range everywhere.

**What does a gap mean?** For a nonempty finite record under just these restrictions, follow the lowest of the upper bounds `u + L|t − s|` at each instant. This curve obeys the rate bound because none of the individual bounds changes faster. At each reading its own bound keeps the curve at or below the upper end. The curve stays above or at the lower end because it dominates every compatible history, and the first check found that one exists. So it is itself possible and exceeds the limit in every gap.

**Was a breach unavoidable?** Use the highest lower bound `maxₛ(lₛ − L|t − s|)` and include zero among the bounds for nonnegative error. By the same argument this is a possible curve below or equal to every compatible history. Over a closed period each term peaks at the point nearest its reading time. If any such bound exceeds `B` there, even a reading outside the period can force a breach. Otherwise the lower curve stays within the limit and a gap leaves both answers possible. Check both curves against any additional restrictions before relying on them.

**Is reaching the limit itself a failure?** If the error must stay strictly below `B`, use the same two curves. Now each reading with `u < B` covers only the open interval `(s − R, s + R)`. That reading’s upper bound reaches `B` at either end. Check the ends of the required period and every point where two open intervals just meet. Unless another reading covers it, even one uncovered instant admits failure. If the lower curve reaches or exceeds `B` anywhere in the period, failure is certain. Otherwise that curve still gives a possible pass.

**How accurately can we report the peak?** Take a nonempty compatible record and a closed, bounded period. When both curves above are possible, their peaks give the smallest and largest possible peak. To find them, check the ends of the period, the reading times inside it and the points where two straight pieces of the bounds cross. Include the zero bound where it applies. Between successive points each curve follows a straight line. If we can report any number, the midpoint of the two peaks minimises the largest possible absolute error. No answer can be closer than half their difference to both extremes. If the display permits only certain values, moving away from the midpoint adds exactly the distance moved to this worst error. Choose a nearest permitted value if there is one.

**When should we take the readings?** We want to estimate the peak over a closed period of length `T > 0` and report a number after the readings. Suppose we can use any sampling times in that period and report any real value. Each reading measures the quantity itself without disturbing it and can err by up to `e ≥ 0` either way. Assume every curve and set of reading errors within this allowance and the rate bound `L > 0` is possible. Take at least one reading. How far in time could a peak be from the **nearest** reading? If there are two or more readings, halve the widest gap between successive readings. At either end count the whole distance to the first or last reading. Take the largest of those distances, `r`.

For spot readings, if the highest reading is `M`, the true peak is at least `M − e`. At any instant the nearest reading puts the quantity at or below `M + e + Lr`. Halfway between those bounds, `M + Lr/2`, gives a worst error of at most `e + Lr/2`. Why allow for **half** the possible rise? A peak can hide between readings, but the largest reading already puts a floor under it.

No rule for reporting the peak can guarantee a smaller error at those times. Take equal readings `M`, with `M ≥ e`. One possible curve stays at `M − e`. Another starts from the value `M + e` at every reading and adds `L` times the distance to the nearest reading at every other instant. That distance changes by at most the elapsed time. Both curves fit the same readings and their peaks differ by `2e + Lr`.

With `n` readings, each can cover at most `2r` of the period. So `r ≥ T/(2n)`. Measure at the centres of `n` equal parts to attain this. Even a rule that chooses the next time from earlier readings has to handle a run of equal readings. Take the times it would choose on that run. The two curves above give it those same answers throughout. Thus the least error we can guarantee with `n` readings is `e + LT/(4n)`. If the agreement requires readings at both ends, use at least two and space them evenly. One of the `n − 1` gaps must be at least `T/(n − 1)`. Equal spacing gives `r = T/(2(n − 1))`.

For a required accuracy, choose the smallest permitted count that makes the appropriate bound fit. For `L > 0`, no finite count here guarantees an error of `e` or less. For a constant quantity one reading already guarantees `e`. If the instrument averages over time or the motion obeys stronger constraints, check what it would actually report and which histories remain possible ([PHY.9 §4.5](../../dpfs/foundational-thinking-dpf-suite/phy/16-phy-9---construct-a-measuring-interaction-for-a-physical-dis.md#phy945---determine-the-distinctions-the-readout-supports)). For a verdict on an actual run use its individual readings and the threshold above. Can we guarantee a correct yes or no in advance? Even exact spot readings can all equal an allowed limit `B`. For `L > 0`, both a constant `B` and the curve starting from that level and rising above it by `L` times the distance to the nearest reading fit that record. Their peaks give opposite verdicts for every finite schedule.

**What would let us promise a verdict?** Suppose we know in advance that the **peak** is at most `a` or at least `b`, with `0 ≤ a < b`. If reaching the limit `B` is allowed, take `a ≤ B < b`. If reaching it fails, take `a < B ≤ b`. First fix the sampling times. For a peak at or below `a`, the highest reading is at most `a + e`. For a peak at or above `b`, a reading within time `r` of the peak must reach at least `b − Lr − e`. If `b − a > 2e + Lr`, the readings distinguish the two cases. Otherwise equal readings `a + e` can come from either a constant `a` or the rising curve from the equal readings argument with `M = a + e`. Its peak is `a + 2e + Lr`. Even equality can conceal the difference. Taking more readings cannot bridge a gap of `2e` or less. If the times depend on earlier readings, follow the rule on repeated answers `a + e`. If the spacing fails the strict test on that branch, both curves give those answers and lead to those same times. When a finite guarantee is possible, even an adaptive rule needs at least as many readings in the worst case as the best fixed schedule. A widely spaced schedule on another branch can still suffice. Even one reading above `a + e` would already settle the question.

Now suppose it is the **quantity at every instant** that must stay out of the open interval between `a` and `b`. The rate bound rules out jumping across that interval. One reading suffices when `b − a > 2e`. For a smaller gap or equality, even the two constant values can give identical records. Before specifying the instrument, find out which exclusion the physical process warrants.

To distinguish two possible histories, look for a time when they give different values. Would the proposed observation, with its actual precision, separate them? To judge the whole period, check the remaining histories against the limit again. Compare the histories in [§4.5](53-c-27---temporal-claim-adequacy-state-readings-temporal-trend.md#c2745---did-the-alignment-hold-between-checks). What extra reading could rule one of them out?

**Back to the work.** A later observation can settle what happened earlier. To find out how long the operator could justify continuing at the time, keep only reports usable by the choice and allow for how long it takes to act ([C.27.RTA §4.4.1](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta441---how-long-can-we-still-wait-for-a-report)). Follow the same readings into [the operator’s choice](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta52---how-late-can-the-printer-accept-a-reading).

### C.27:4 - Archetypal Grounding

#### C.27:4.1 - Backlog Reduction Planning

Source claim: “Adding two reviewers for two sprints will double the backlog-reduction rate.”

For this case, CheckoutReviewSystem-1 is already independently identified under A.1. The source claim is one exact claim about that System and its backlog measure. The planned staffing change is a WorkPlan input; no performed Work or causal effect is asserted.
~~~text
sourceTemporalClaimRef:
  exact ClaimAddress to the backlog-reduction claim
positiveTemporalAspectClaimRef:
  exact C.27.TA claim that states the review System's backlog-reduction
  rate over sprints N and N+1
move:
  accelerate backlog reduction
claimedInterventionOrInput:
  planned addition of two reviewers under the WorkPlan
interventionWindow:
  sprints N and N+1
resistanceOrCost:
  queue coordination and domain ramp-up
reasonForReading:
  an assumed doubling of the reduction rate under the proposed staffing change
supportedUse:
  calculate the backlog if the assumed rate holds and judge whether that scenario would meet the target
unsupportedUse:
  causal proof, long-term capacity model, or benchmark superiority
reopenTrigger:
  work-mix shift, saturation, quality loss, or a measured rate after sprint N that does not match the planning estimate
~~~

Suppose the team needs at most 40 items left at the end of the second one-week sprint. It starts with 120 comparable items, has a baseline net reduction rate of 20 per week, and expects no new arrivals or reopened items. At 40 per week, exactly 40 would remain. This calculation settles whether the proposed rate would be enough. To select extra reviewers on the ground that they can achieve that rate, establish what they can complete and what the shared approval step can absorb. If every one of the 120 items still needs a new approval before it can leave, and the approver can pass only 20 per week, at most 40 can leave in the two weeks. Extra reviewers alone cannot bring the backlog down to 40. With 40 approved items waiting for final review, approving another 40 during the two weeks would supply all 80 for that review. To promise 80, check whether the remaining reviews can all finish by the deadline given the timing of the approvals. An approval at the end of the second week may come too late for the final review. Locate the starting backlog and the timed constraint before deciding where to add capacity.

**How much earlier must approvals come?** Keep the 40 approvals already in hand. Suppose 60 final reviews can start together on the first Friday and 20 on the second Thursday. These are the only starts and all can finish in time. Ten more approvals are due before the first start, another 20 between starts and the last 10 after both. We would have 50 ready for the first 60 places and 70 in all for 80 places. Are we short of 20 early approvals? By [§3.1](53-c-27---temporal-claim-adequacy-state-readings-temporal-trend.md#c2731---a-sufficient-dyn2-account) we must advance at least 10. If the approver can move the last 10 ahead of the first start without displacing any others, those same 10 close both gaps. Moving 10 from the middle to the first batch leaves the second gap open.

If the measured first-sprint reduction is 20, there is progress, but the uniform 40-per-week estimate is not met in that sprint. Reassess ramp-up and the remaining estimate before relying on the second-sprint forecast; the first sprint alone does not determine the two-sprint outcome. No boundary-crossing profile is needed for this local use.

#### C.27:4.2 - Braking to Protect Viability

Source claim: “Slowing rollout for two weeks will keep CheckoutSystem-1 inside its usable envelope.”

Apply §3.1 to the proposed change of setting. Use the exact slow-rollout claim as `sourceTemporalClaimRef`, its two-week cadence claim under C.27.TA as `positiveTemporalAspectClaimRef` and the separate C.26.3 envelope claim for this A.1 System. The proposal delays feature availability. Service demand can continue.

What would establish that “the engineer slowed the rollout”? Find the engineer’s actual change to the release setting and when it took effect. If the claim concerns the pace of deployment, follow the releases too. Could another limit already have held them below the new cap? Compare the observed pace with the pace to expect under the old setting. Check how releases would have been scheduled within that cap and whether demand or other constraints would also have differed (C.28). If the team simply issued the assignment and no one used that setting, the plan can still enter the comparison. The attribution needs its own evidence ([§3.2](53-c-27---temporal-claim-adequacy-state-readings-temporal-trend.md#c2732---readable-actor-and-intervention-boundary)).

The proposal and bounds let the team compare scenarios. To choose this one on the grounds that it preserves viability, establish what the slower rollout does to the constrained quantities **throughout** those weeks, including effects that could defeat it. A C.26.3 analysis can already supply this result. For spot checks try §3.5. Reconsider if demand, disturbances, bounds or the rollout change. If the effect is still uncertain, a limited trial needs its own authority and risk decision.

#### C.27:4.3 - Practice Rhythm

Source claim: “Daily twenty-minute drills stabilize the learner's task rhythm.”

The plan for LearnerSystem-1 prescribes one twenty-minute drill daily for four weeks. The instructor wants to know whether the learner starts comparable work sessions at more regular intervals. The drill schedule and the observed starts of those work sessions concern different activities. Choose the events whose spacing matters, an observation period and a measure of regularity suitable for the work. The same weekly count can describe evenly spaced starts or a cluster. Look for dated starts of comparable sessions and, if unaided initiation matters, what triggered them. A timetable can answer a separate question about the practice the instructor prescribed.

Here `positiveTemporalAspectClaimRef` can identify the prescribed cadence when the question concerns the plan. To assess the claimed stabilisation, also establish which intervals between work sessions are meant and what would count as more regular spacing. For a claim about their effect, consider which conditions could change it, such as fatigue, attention drift, novelty or habit formation. Reopen if retention falls, tasks change or the proxy ceases to track performance.

Comparable records before and during the scheduled period can establish a change in the observed spacing even if every drill was cancelled. To assess the effect of doing the drills, establish which drills took place and for how long. Compare the observed rhythm with what the learner’s work schedule and other conditions support in the absence of those drills. A new duty roster could itself fix session starts. The draft schedule alone gives 560 minutes of proposed practice over 28 days. To repeat the practice, establish what the learner did, which cues or feedback an instructor or device supplied and whether that help will be available. If a reminder prompted each work session, the observations show the rhythm under that condition. To judge whether the learner starts sessions unaided, use evidence that distinguishes the learner’s own initiation from a prompted start.

#### C.27:4.4 - Compact Case Bank

| Question or claim | Where the inference turns | Use |
| --- | --- | --- |
| “120 items today.” “Down 20 a week.” | Dyn0 state or Dyn1 rate. Stop if sufficient. | C.16 for measurement |
| Two reviews take at most two days each. Will the applicant hear back within two days? | Successive reviews can take four days plus handover. For overlap check starts and when both results can be used. | C.27.TA §4.4 for the whole interval and §5.4 for the reviews |
| Will more calls speed debugging? | Who uses which answer, with what resistance? What improves, when do we replan and what would show better reasoning? | C.24 for planning calls after a choice, A.13 and A.15.1 for performed Work, F.6 for attribution to an assignment, C.28 for causal effects and the applicable evaluation for reasoning quality |
| Does A improve faster than B? | Separate trend and intervention, match baselines, effort and windows. Check hidden costs before generalizing. | G.9, C.16, C.28 for cause |
| Equal final scores | How long to adapt, at what cost in effort, rework, recovery and validity? | G.9 |
| Velocity rose after becoming the target | Separate changed work, gaming, selection and proxy divergence. | C.16, E.13, C.28 for cause |
| Does higher team throughput imply organizational agility? | Take a change the organisation needs to handle, such as switching products. Trace an actual or proposed request through the teams. Who can change course, what else must move with them and when can the organisation deliver? Check which work and teams entered each total and how it was formed (§5). Every team can raise output yet be unable to switch products. | §5 on cross-scale transfer. Use C.18.1 if varying a resource or capacity. |
| Adoption after incentives stop | Identify what sustains it, how long and what would defeat it. | §3.3 |
| Transfer a recovery policy | Where do the old and proposed policies overlap? Which responses remain untried? | Evaluation or control |
| Faster processing of orders, invoices, shipments and tickets | Trace interactions and queues before combining rates. | Object-centric evidence |
| Earlier reviews and smoother releases | Match the team's release and review windows. Check transfer delay, queue pressure and rework. | C.27.TA, C.16 and local method |
| Did the playbook shorten recovery? | From detection to mitigation or mitigation to recovery? Check incident mix and coordination costs. | C.28, service and assurance |
| Shortlist arrived earlier | Faster narrowing can lose novelty, diversity or frontier coverage. | C.17–C.19 |
| Will twice the resources double the improvement? | Identify the variable, range, probes, elasticity and parity. | C.18.1, G.9 |
| More releases but worse recovery and higher demand | Check hidden cost and whether to brake. | C.26.3, C.25, harm and safety |
| Can we halve review time for a regulated release? | Check whether the shorter review can still establish each ground for release in time. | Applicable legal provisions, quality and safety criteria, and the release rule |
| “The process is agile.” | Recover the local meaning before asking about braking or redirection. | A.6.P |
| “This chapter accelerates orientation.” | If the claim matters, fix what the reader must locate and the starting knowledge and access. Compare the routes the two texts provide. Fewer necessary steps alone leave actual time open. For a speed claim use comparable timings where available and justify any attribution to the chapter. Otherwise ordinary prose may suffice. | §§0, 3 |
| Dashboards, probes, tokens or active sensing | Start with measurement, planning, evidence and control. | C.26 for a residual QL question |

#### C.27:4.5 - Did the alignment hold between checks?

A printer checks the alignment of two colours. The absolute error can change by at most one micrometre per second. The limit is 10 micrometres. Exact readings of 6 and 8, six seconds apart, cover four seconds from the left and two from the right. Their intervals meet at second 4 ([§3.5](53-c-27---temporal-claim-adequacy-state-readings-temporal-trend.md#c2735---did-the-limit-hold-between-readings)). The limit held throughout. Using only the larger reading and the distance to the nearest sample gives a loose bound of 11 and leaves the question open. Change the last reading to 9. A straight rise from 6 to 9 fits. So does a rise at unit speed to 10.5 at 4.5 seconds followed by a fall at unit speed to 9.

The last two histories agree at both checks and disagree about the breach. A reading at 4.5 seconds could tell these histories apart. To establish compliance from whatever readings we get, check consistency and coverage again. To decide whether to continue before the next reading arrives, [count only what the operator can use then](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta52---how-late-can-the-printer-accept-a-reading).

### C.27:5 - Optional Boundary-Trigger Reference

Skip this section for ordinary local diagnosis and planning. It is a trigger-and-destination map. The examples in each row are representative rather than exhaustive.

| Trigger in the supported use | Distinction C.27 must not hide | Destination |
| --- | --- | --- |
| rate, measure, metric, score, proxy, or base-characteristic wording is not yet recoverable | do not guess the characteristic or measure from a familiar word | C.16.P |
| rate or rate-change measurement | base characteristic, coordinate construction when current, construction method, sampling window, comparability, noise or stability, and evidence legality | A.19 and the exact C.16 result |
| planned versus actual effort | WorkPlan, MethodDescription, resource envelope, performed U.Work or Gamma_work trace, effort window, and evidence remain separate | A.15.2, A.15.1, F.6, B.1.6, and resource patterns |
| temporal slices, phases, Work logs, or resource burn | composition and aggregation do not become acceleration or a transition law | B.1.4 and B.1.6 |
| actor, assignment, authority, or capability | actual System actor; separate local system-role kind, System classification, assignment occurrence, authority, capability, Work, and effect | A.2.1, A.15.1, F.6, and the direct relation patterns |
| resistance used beyond local diagnosis | qualitative judgement, measurement, model assumption, planning assumption, or unknown | exact evidence, C.16, model, planning, or assurance result |
| control or adaptive policy | horizon, feedback update, constraints, uncertainty, stop rule, and policy regime only when current | C.43 §§4.1–4.6, A.3.3, C.19, C.24, or evaluation pattern |
| policy transfer | behavior policy, proposed policy, overlap or transfer risk, uncertainty or bound, and unsafe exploration remain visible | evaluation or control pattern |
| sequential intervention regime | one impulse does not describe a sequence of decision rules | control, policy, or evaluation pattern |
| causal use | intervention, comparator or counterfactual, assignment or time zero, follow-up, outcome, estimand when current, assumptions, rival causes, identification and evidence design | exact C.28 causal-use result |
| dynamic benchmark | Dyn1 versus Dyn2, baseline, sampling, claim, validity, adaptation or effort windows, budget parity, comparator edition, and freshness | G.9 parity plan or report and C.16 |
| metric as target or public signal | measurement, incentive, changed Work, gaming or selection, causal effect, and proxy or utility distortion are different claims | C.16, E.13, C.28 when causal, assurance when current |
| multiple object traces | object bearers, events, interactions, queues, convergence or divergence, and aggregation | object-centric process evidence and aggregation patterns |
| cross-scale transfer | source bearer, target bearer, aggregation, bearer continuity, mix shift, and explicit transfer-use boundary | aggregation, evidence, and architecture patterns |
| changed scale variable | resource or capacity variable, scale window, probes, the supported class (rising, knee, flat or declining) or the reason classification remains open, and parity; this differs from transferring a reading across bearers | C.18.1 and G.9 |
| time-scale choice changes use | spot, episode, sprint, life-cycle, learning-cycle, technoevolution, lifetime, or another temporal scale is named only when it changes bearer, evidence, use, or reopen | C.27.TA and the direct domain pattern |
| task-family adaptation | declared TaskFamily or TaskSignature, usable threshold, time and budget to threshold, prior exposure, transfer, retention, and downside | C.22.1 |
| search speed | narrowing speed differs from novelty, archive growth, illumination, frontier coverage, and search health | C.17, C.18, and C.19 |
| method composition or capability emergence | temporal adequacy does not define method composition, Work enactment, adaptive cycle, or capability emergence | B.1.5 and B.2.4 |
| design/operation comparison, evolution or language-state movement | temporal adequacy qualifies the time claims; it does not perform the comparison, coordinate adaptation, or define cue stabilization, reopening, operationalization or retirement | A.4 for System design/operation comparison; B.4, A.16 and B.4.1 for their separate adaptation and language-state questions |
| autonomy budget or freedom of action | tokens, guards, ledger, depletion, override, pause and resume remain their own claims | E.16 |
| viability regulation | the envelope claim and its exact bearer; cite a separate episteme or ClaimAddress when the receiving use consumes that identity | C.26.3 |
| selected organization as viability bearer | exact constituents, selected obtaining relations, applied constraints, and one selection-use frame; a list of role kinds and assignments is insufficient | A.22 and C.26.3 |
| promise, gate, or high-stakes action | temporal action and window do not establish promise, acceptance, harm, safety, legal, ethical, financial, quality, service, or assurance claims | A.2.3, A.2.8, A.2.9, A.6.C, F.12, and direct assurance or domain patterns |
| evidence path or freshness | path, slice, provenance, assurance, decay, and epistemic debt remain separate from the temporal claim | A.10, G.6, B.3, and B.3.4 |
| dashboard, telemetry, pack, or refresh | health-slot meaning, series and slice construction, publication pins, shipping, and refresh orchestration remain separate | C.21, G.12, G.10, G.11, and G.6 |
| flow, gate, or crossing | selected flow, gate check, decision log, PathSlice, constraint and gate fit, time pins, and crossing remain separate | E.18, A.20, and A.21 |
| unstable publication unit | repair the mixed publication subject before judging any remaining temporal claim | E.17.AUD and E.17.ID.CR |
| a remaining obstacle to a common representation due to probing, frame, order, export or coarsening | ordinary temporal, measurement, Work, benchmark, proxy, scale, adaptation, viability, promise, and evidence questions must already be carried | C.26 |
| formal representation or transformation | represented mathematical structure, bounded transformation, and dynamics model remain distinct from temporal-claim adequacy | C.29, A.3.4, and A.3.3 |
| dynamic quality family | quality-bundle content and endpoint identity remain in the quality claim | C.25 |
| selector or publication availability | selector result, source-backed face, publication occurrence, form, carrier, and audience availability remain separate | G.5, E.17, and E.24.PUB |
| coasting, debt, or hysteresis beyond local use | what continues differs from what remains; reversibility, residue, repayment, braking, and recovery need their direct planning, quality, safety, wellbeing, or assurance claims | direct planning and domain patterns |

#### C.27:5.1 - Pattern-Use Notes

Unknown resistance can support a diagnosis. Before relying on a trend to intervene, justify the expected effect over the relevant horizon under the actual constraints. For feedback control, supply the update rule and any required stability argument. A comparison may still need equal effort and follow-up. If the measure has become a target, check what changed in the work and what changed only in the measure. Use the destination above for any stronger conclusion.

### C.27:6 - Bias-Annotation

- **Onto.** Distinguish the description, its subject, the timing claim, its assessment and any direct relation, even when ordinary words suggest the same referent.
- **Prag.** Stop at an adequate state or rate. For a change recover the input, window, resistance and grounds.
- **Epist.** Check whether an estimate became a fact or an association became a cause in the telling.
- **Arch.** Use §5 for the separate results. Publication can change access while preserving the claim.
- **Gov.** Budget, permission, comparison, promise, public reliance and assurance each need their own grounds.

### C.27:7 - Conformance Checklist

| Check | Requirement |
| --- | --- |
| C27-1 | The temporal distinction matters to the conclusion, explanation or action for which the claim will be used. |
| C27-2 | The source claim and its subject are recoverable. When its independent identity is consumed, cite the exact episteme or ClaimAddress. |
| C27-3 | A separately identified adequacy episteme concerns that source episteme or addressed claim; it does not substitute the described subject or reference value. |
| C27-4 | The positive temporal aspect retains its bearer, predicate, temporal reference and required extent or condition under C.27.TA. A separate exact reference is used only when needed. |
| C27-5 | Dyn0, Dyn1, and Dyn2 classify claims, not Systems or other world objects. |
| C27-6 | Ordinary prose or a record supplies the required explanation. A fuller profile adds only the direct-result references and contributions needed by its use. |
| C27-7 | For Dyn2 the assessment recovers the claimed input, temporal effect, relevant time, resistance or cost, grounds and supported use. State a limitation or reopening condition when it changes what the recipient may conclude or do. |
| C27-8 | Performed Work names the actual System actor, whose A.13 core precedes independent A.15.1 Work admission. F.6 follows only when precise assignment-bound attribution is current. An assignment remains a separate obtaining relation and never acts. |
| C27-9 | A non-system input uses its actual direct relation or remains an unresolved or source-side intervention claim. |
| C27-10 | A viability use retains the C.26.3 envelope claim and the bearer's direct identity; an exact separate claim reference is added when the receiving use requires it. |
| C27-11 | Measurement, dynamics, Work, causality, benchmark, promise, value, quality, viability, scaling, adaptation, search, publication, assurance, and residual QL stay with their direct patterns. |
| C27-12 | A sufficient local use can finish without the optional trigger reference. A dependent use cites the needed neighboring result without copying its schema. |
| C27-13 | A sufficient ordinary, Dyn0 or Dyn1 reading can finish without Dyn2. Braking or coasting is not treated as failed acceleration. |
| C27-14 | Publication occurrence, form, carrier, and availability appear only when they change use and do not reidentify unchanged claim content. |

### C.27:8 - Common Anti-Patterns

| Failure | Repair |
| --- | --- |
| Rate becomes intervention knowledge | Separate the Dyn1 reading from the Dyn2 claim; supply the intervention-sensitive grounds or retain the narrower result. |
| Effort-free acceleration | Name the claimed input, window when different, resistance or cost, and reason for the reading. |
| Past slope becomes control law | Keep it diagnostic or cite the direct dynamics, control, or evaluation result. |
| Rate change after effort becomes causal proof | Keep causal use unsupported or cite the exact C.28 result. |
| Rhythm lacks a bearer or timing | State the bearer, recurrence and timing reference; add coupling and exact claim references when the receiving use depends on them. |
| Metric improvement becomes System improvement | Split measure, target, Work change, gaming or selection, causal claim, and proxy distortion. |
| Local speed becomes aggregate agility | Identify both bearers. Trace the response the whole must make through the work and handovers it needs. Check what the aggregate measures, continuity of the bearers, any change of mix and how far the result transfers. |
| Faster becomes better | Reopen value, harm, quality, promise, safety, legal, ethical, or assurance claims through their direct patterns. |
| Every temporal word gets a profile | Use practical-use relevance, not keyword matching. |
| Influence on the situation is treated as sufficient to identify an actor | Name the actual System actor or the non-system object's direct relation. |
| C.27 profile becomes promise or gate | Keep the unsupported use explicit and cite the direct promise, service, gate, or assurance result. |
| Coasting becomes free evidence of success | State how long the work could continue and on what grounds. Identify assumptions and unknowns. Say when to reconsider if further use depends on it. |
| Reversibility is assumed | State reversible, costly, irreversible in the window, or unknown only when the use relies on it. |
| Probe or active-sensing wording activates QL | After accounting for ordinary effects of measurement and action, what still obstructs the representation the task needs (C.26 §4)? |

### C.27:9 - Consequences and Reopen Conditions

A snapshot or trend can support its original use even after the case for changing the work fails. Keep the assumptions that would change that judgement.

Reconsider when the bearer, rhythm, coupling, clock, proxy or a window for sampling, comparison, effort, follow-up or validity changes. Check changed staffing, tools, assignments, authority, capacity, queues and demand against the claimed resistance. Overshoot, oscillation, stalling, hidden queues, rework, burnout, quality loss and new service or safety demands can expose a missed constraint. Check the evidence again before extending claims about coasting, braking, recovery or stabilization.

Reopen the relevant question in §5 on a change of scale, target, audience, model or use. A transferred claim may need a new validity interval or fresh evidence (B.3.4 on decay and epistemic debt, G.11 on refresh).

### C.27:10 - Rationale

To transfer a practice, can you recover its timing and effort from a sequence of poses? To reproduce a recovery, can you infer the input from the slope? Both questions require the dependency between what someone does and the course of change. That is the step from Dyn1 to Dyn2. Keep the physical interpretation where it applies. Use calculus, control modelling or another subject method when its operations are needed.

### C.27:11 - SoTA-Echoing

**From readings to a limit.** [Hong, Ghoukasian and Kratsios, Appendix B, Definition B.1](https://arxiv.org/pdf/2609.03129#page=24) use the McShane and Whitney bounds in Lipschitz regression. Section 3.5 uses the upper envelope construction with bounded reading errors. To guarantee a ceiling we need the greatest admissible error, even when the best estimate is much lower. The rate constraint needs grounds in the actual process.

The following sources informed the June 2026 account of changes in rate and rhythm. Revisit them when the use or the available methods change.

| Source line | Lesson retained in C.27 | Boundary |
| --- | --- | --- |
| D2-SRC-1 — state, first-derivative, second-derivative, effort intervals, rhythm and practice | ask whether the text reads rate or claims effort changes rate; preserve practice and dance transfer | reject new physical Kernel kinds |
| D2-SRC-2 — learning-based and engineering MPC | horizon, constraints, uncertainty, feedback update, and stability matter only for control-style use | cite dynamics, control, evidence, and assurance results |
| D2-SRC-3 — safe RL, off-policy evaluation, conservative offline RL, and dynamic treatment regimes | behavior policy, proposed policy, overlap, unsafe exploration, nonstationarity, and repeated timing matter for policy transfer | do not transfer one observed slope to another policy |
| D2-SRC-4 — causal inference | intervention, comparator, timing, outcome, estimand, assumptions, rival causes, identification and evidence design distinguish causal use | C.28 carries the causal-use result |
| D2-SRC-5 — performative prediction and Goodhart variants | publication and targets can change behavior; measure, target, Work change, and proxy distortion differ | C.16 and E.13 carry their questions |
| D2-SRC-6 — object-centric process mining | scalar throughput can hide multiple object bearers, event traces, interactions, and aggregation | cite object-centric process evidence |
| D2-SRC-7 — active inference and active sensing | measurement can be action | ordinary measurement, planning, evidence, control, and causal patterns remain primary; QL is not automatic |
| D2-SRC-8 — rhythm, synchronization, groove, and entrainment | bearer, temporal reference, window, evidence, and supported use are primary; coupling is conditional | C.27.TA carries the positive temporal-aspect claim |
| CT-TIME-SRC — constructor theory of time | task or transformation, duration and clock relations, and dynamics remain distinct | A.3.4 carries transformation, C.27.TA the positive aspect, A.3.3 dynamics |

Source references:

- D2-SRC-1: [Statics and the dynamics of the first and second derivatives (in Russian)](https://ailev.livejournal.com/1648977.html).
- D2-SRC-2: [Learning-Based Model Predictive Control: Toward Safe Learning in Control](https://www.annualreviews.org/eprint/2STMCYXGPHBRMTDP9W2D/full/10.1146/annurev-control-090419-075625), [Review on model predictive control: an engineering perspective](https://link.springer.com/article/10.1007/s00170-021-07682-3), and [Goal-oriented safe active learning for predictive control using Bayesian recurrent neural networks](https://arxiv.org/abs/2604.12542).
- D2-SRC-3: [A Survey of Constraint Formulations in Safe Reinforcement Learning](https://www.ijcai.org/proceedings/2024/0913.pdf), [A Review of Off-Policy Evaluation in Reinforcement Learning](https://arxiv.org/pdf/2212.06355), [Conservative Q-Learning for Offline Reinforcement Learning](https://proceedings.neurips.cc/paper/2020/hash/0d2b2061826a5df3221116a5085a6052-Abstract.html), [Methods in dynamic treatment regimens using observational healthcare data](https://www.sciencedirect.com/science/article/pii/S0169260725000756), and [Safe Continual Reinforcement Learning Methods for Nonstationary Environments: Toward a Survey](https://arxiv.org/abs/2601.05152).
- D2-SRC-4: [Causal Inference: What If](https://miguelhernan.org/whatifbook) and [Causal Inference About the Effects of Interventions From Observational Studies in Medical Journals](https://jamanetwork.com/journals/jama/fullarticle/2818746).
- D2-SRC-5: [Performative Prediction](https://proceedings.mlr.press/v119/perdomo20a.html), [Performative Prediction: Past and Future](https://arxiv.org/pdf/2310.16608), and [Categorizing Variants of Goodhart's Law](https://arxiv.org/abs/1803.04585).
- D2-SRC-6: [OCEL 2.0](https://www.ocel-standard.org/) and [Object-Centric Event Logs: Specifications, Comparative Analysis and Refinement](https://arxiv.org/html/2405.12709v1).
- D2-SRC-7: [Active Inference: A Process Theory](https://activeinference.github.io/papers/process_theory.pdf) and [Embodied decisions as active inference](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1013180).
- D2-SRC-8: [Neural entrainment underpins sensorimotor synchronization to dynamic rhythmic stimuli](https://www.sciencedirect.com/science/article/pii/S1053811923003774), [A review of psychological and neuroscientific research on musical groove](https://www.sciencedirect.com/science/article/pii/S0149763423004918), and [Finding the rhythm](https://journals.plos.org/ploscompbiol/article?id=10.1371%2Fjournal.pcbi.1011478).
- CT-TIME-SRC: David Deutsch and Chiara Marletto, [Constructor theory of time](https://arxiv.org/abs/2505.08692v3).

### C.27:12 - Relations

- **C.27.TA** states the temporal property of the bearer. **C.27.RTA** reconstructs timely access and action. For the identity of the source and the assessment see **C.2.1** and **A.7**.
- **C.16.IR** constrains the values compatible with an observation. **A.3.3** supplies a law of change when one is needed. **A.3.4** identifies the transformation. **C.43** connects the decision to a possible effect.
- For the direct results on which a use depends see §5. Include only their relevant contribution (§3.4).

### C.27:End
