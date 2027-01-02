## A.6.CO.RE - Decide What to Rely On and What to Check

**Type:** Method
**Status:** Stable

### A.6.CO.RE:1 - Problem frame

An agent has a record of keeping a promise. You could count on that agent, inspect the contribution, keep a substitute ready or arrange the work differently. The record came from work done under the old arrangements. If no undertaking is known, [find what the conduct alone supports](../07-cluster-a-v---constitutional-principles-of-the-kernel/13-a-13-ip---infer-an-agent-s-policy-or-aim-from-its-actions.md#a13ip4---solution) before judging performance against a promise.

### A.6.CO.RE:2 - Problem

Which reliance is warranted for the next use? What would you lose by dispensing with a check, even when the last checks changed no decision?

### A.6.CO.RE:3 - Forces

Success can conceal a failing contribution if someone else made good the loss. Highly regarded sources can all be passing on the same report. A check can affect what it measures.

### A.6.CO.RE:4 - Solution

Start where failure of the contribution could change what you do, achieve or have grounds to claim. What must this agent supply, on which occasions, for whose use? What could still be done if it failed, by whom and until when? Work back to the evidence for this particular reliance. Then take away the proposed check or substitute in the account of how the work succeeds. What else changes?

#### A.6.CO.RE:4.1 - What did the record establish?

Recover the occasions **before** selection by the provider, recipient or observer. For fulfilment, derive the covered occasions from the undertaking. To judge help or reliance, even without an undertaking, start from occasions when the contribution could matter to the work. Look for them where the need arose, independently of any log of help given. For each, connect the offer, provision, uptake, other help, result and record that belong together. Follow each occasion through its own period for performance, allowing for results still to come. Who would notice a failure? Could they classify and report it? Would the record survive that very failure? [What does the reading establish](../../dpfs/engineering-dpf-suite/syse/58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3642---separate-measurement-meaning-from-implementation)? [Where could the observation itself be lost](../../dpfs/engineering-dpf-suite/syse/58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3643---construct-and-exercise-the-observation-path)?

Separate three judgements. Did the operation succeed? Did the agent do what it undertook? Was the observer in a position to tell? Success with a substitute may settle the first and even the second if substitution was allowed. It need not show that the operation could succeed without help. Distinguish an absent record from a known failure and from an occasion on which nothing was due. For a fixed total of eligible occasions, count known successes, then add every unresolved occasion for an upper limit. [Use any further joint constraints](../../dpfs/engineering-dpf-suite/syse/58-syse-36---measure-user-tasks-and-set-software-service-reliab.md#syse3646---build-a-reliability-model-and-an-executable-policy) before asking for more evidence.

Follow each recommendation back to the original observations. Can you rely on the observer to judge **this kind of performance**, on the intermediary to relay that judgement, and on the provider to perform? Test these separately. Repeated reports of one event give no additional trials of the provider. [Check for common sources of error](../../dpfs/rmp/38-rmp-7---synthesize-a-research-evidence-corpus.md#rmp744---perform-the-synthesis-the-question-permits).

**Are we comparing providers or deliveries?** Use the same success test on a nonempty set of deliveries, each by one provider. To give each provider who delivered equal weight, average their success rates. To find the share of successful deliveries, multiply each rate by the provider’s share of deliveries and add. When do these answers agree whatever the outcomes? Equal counts suffice. With unequal counts and unrestricted outcomes, let all deliveries by one of the busiest providers succeed and all the others fail. That provider’s share of deliveries exceeds its equal share among providers. For a new allocation, [reconsider both the shares and the rates](10-a-6-co-re---decide-what-to-rely-on-and-what-to-check.md#a6core42---what-carries-over-to-the-next-use). For a promise to serve all requests, go back to the requests, including any with no delivery.

A ranking can help decide whom to examine first. It can omit the very scale needed to dispense with a substitute. Suppose each agent receives the sum of others’ ratings of it, weighted by their own standing, with the standings normalised to sum to one. Halve every rating. The weighted sums halve too, so normalising can leave every standing unchanged. Go back to the performance and its conditions for a judgement of sufficiency.

#### A.6.CO.RE:4.2 - What carries over to the next use?

Compare the old and proposed work where the agent chooses, acts and receives help. What differences can change performance, or change whether it will be recognised? Compare like occasions for each relevant difference. Where only observation changed, can you judge the same work by both procedures? Where selection, preparation or help changed, [go back before the first effect](../09-part-c---kernel-extension-specifications/154-c-46---choose-and-revise-help-by-what-it-makes-possible.md#c4642---go-back-to-the-first-difference-the-offer-could-make). Merely deleting the occasions on which help was given can discard precisely the work at risk.

If only the mix changes, start with differences in the work, selection or help that could change the chance of success. Use their relevant combinations to divide the new occasions into disjoint kinds covering them all. For each kind multiply its share **among the new occasions** by the chance of success on that kind. Add the products: each product counts that kind’s successes as a share of the whole. If the new mix comes from selecting cases in an earlier population, the chance of selection **within** a kind is not that kind’s share among those selected. Multiply each original share by the chance of selection within that kind. Divide each product by their sum to get the new shares. If the sum is zero, there is no selected population to assess. Check for selection on success even within a kind. Transfer a rate only where the conditions supporting it hold. If you have limits, weight the lower and upper limits separately. Leave an unsupported chance between zero and one. Shared constraints can narrow the resulting range.

If outcomes matter differently, compare consequences within each kind before combining. Can you tell the kind and choose provision in time? If so, compare that policy with selecting one provider for the whole mix. [Charge for obtaining and using the distinction](05-a-6-co---design-cooperation-between-autonomous-agents.md#a6co44---decide-where-a-distinction-is-worth-making).

#### A.6.CO.RE:4.3 - Would changing the check change performance?

Ask what saving, opportunity or other consequence an agent could obtain by changing its behaviour. Follow the difference forward. Who would notice, report, believe and respond? What would the acting agent then gain or lose, relative to performing? Is there a reason for each of the others to play their part? Repeat with the proposed arrangement, including what the agent would learn about it before deciding. To examine the [effect of checking](../09-part-c---kernel-extension-specifications/57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm43---propose-mechanisms-and-serious-alternatives), distinguish not being checked on one occasion from knowing in advance that no checks will be made.

Suppose performance secures a benefit of value b at the next encounter. The chance w of that encounter stays the same if the agent withholds. In that case the benefit is lost exactly when the encounter occurs and the other party responds by withholding the benefit. For w > 0 let q be the chance of this response **given** the encounter after withholding. The expected loss from withholding is then wqb. With no chance of another encounter the loss through this route is zero. For an agent comparing expected payoffs, this one difference outweighs a saving c when wqb > c. Where reputation affects other partners, they may respond without another encounter with the original partner. [Compare actual continuations](../../dpfs/eco/15-eco-5---choose-exchange-terms-for-private-information-and-ef.md#eco542---construct-terms-from-the-choices-they-must-change), allowing for overlap. Do not multiply the chances of alternative routes as if both were necessary.

**Will cover change the reason to perform?** Suppose an agent deciding whether to do the work values a later opportunity at `b > 0`. In the situation as that agent knows it, doing the work would cost an extra `c`. The agent compares expected gains. Suppose the only other difference is the chance of losing that opportunity. Find this chance after withholding and after performing. Follow both routes through detection, any replacement, the information reaching the party who controls the opportunity and that party’s response. If losing it depends on a later encounter, include the chance of that encounter. For a forecast, state what supports the expectations you attribute to the agent. For a past choice look for evidence of what that agent expected at the time.

Subtract the chance of loss after performing from the chance after withholding. Each extra chance of retaining the opportunity is worth that fraction of b. So performance pays strictly better when the difference exceeds `c/b`. At equality it may pay just as well to withhold. The calculation above is the case of no such loss after performance. Where a substitute masks every failure and the later decision uses only completion, the difference can fall to zero. Could a permitted report of who actually did the work preserve the reason to perform while retaining cover? Would that report change the reason for anyone else to contribute? Where other gains or losses change too, compare the full alternatives again.

**What must the intermediary be able to report?** Could we keep the substitute and still give the provider a reason to perform? First locate the choice. Who could withhold the work and who would gain or lose the opportunity? For a service following a fixed rule, check who can change it and what that change would cost them. Use the comparison below for a provider that can choose either action and weighs its own expected gains. Only the extra cost `c` of performing and the chance of gaining an opportunity worth `b > 0` affect that comparison. Suppose the party controlling the opportunity can commit in advance to grant or withhold it on what it can learn by decision time. The provider knows that rule and expects it to take effect. Treat everything the decision maker can tell by then as one report. Include silence where possible. Suppose there are finitely many such reports. Follow each of the provider’s choices through possible substitution to the report that would reach that decision. For this comparison suppose the rule leaves the report probabilities under each choice unchanged.

For each possible report, subtract its probability after withholding from its probability after performing. Use the probabilities the provider expects when deciding whether to perform. What would let the party setting the rule establish those expectations? If the rule grants the opportunity on this report, that difference counts towards the extra chance of getting it by performing. If the decisions on the reports can be made independently, find the greatest advantage as follows. Add the differences wherever a grant is required. Where the choice is free, grant on positive differences and withhold on negative ones. Either decision works at zero. A required refusal adds nothing. This gives the largest attainable difference `D` in the chance of a grant. Multiply this difference by `b` to find what the extra chance is worth to the provider. Performance can therefore pay strictly better exactly when `bD > c`. With equality even the best rule leaves a tie.

**Can we send less?** Suppose the decision maker learns only a summary. Use one fixed rule that sends each possible report to just one summary. Which reports does it put together? Is there at least one permitted decision common to all of them? A duty to grant in one case and refuse in another already rules out relying on this summary alone. For a group with a common decision, add the differences before choosing. Apply any obligations to the whole group.

What if the choice is free on every report? With separate reports we can keep all the positive differences. For each summary we can keep only the part of the sum that remains positive. What do we lose for that group? If positive differences outweigh negative ones, we lose the magnitude of the negative total. Otherwise we lose the positive total. Either way it is the smaller amount. Add these losses across groups. Could the intermediary reliably and permissibly tell the decision maker just whether the difference is positive? That preserves the maximum if the intermediary can make that distinction and the change affects only what reaches the decision maker. The same signal may give no way to [decide whether a substitute should act](07-a-6-co-al---align-what-participants-can-conclude-about-an-un.md#a6coal42---what-is-missing-from-the-local-account) or establish who did the work.

Check who may make the offer, [why the intermediary would still obtain and send the evidence](../../dpfs/management-dpf-suite/str/34-str-16---construct-a-feasible-portfolio-with-shared-or-branc.md#str16441---what-can-each-branch-change-on-its-own) and [whether the parties would take part](../../dpfs/eco/15-eco-5---choose-exchange-terms-for-private-information-and-ef.md#eco542---construct-terms-from-the-choices-they-must-change). If the decisions are linked, compare permitted rules as wholes. Could two summaries allow separate decisions but require different settings of one device? Compare rules that can actually be put into effect. If changing the rule changes reporting, derive the chances again for each rule. With more alternatives, the same rule has to work against each.

#### A.6.CO.RE:4.4 - Decide how far to rely

Keep any required check and reject arrangements that leave no permitted response to a failure the work must withstand. [Work back from that response](../09-part-c---kernel-extension-specifications/52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or42---what-can-we-still-do-on-this-report) to what must become known in time. For discretionary checks compare the alternatives with and without the check, including its influence on conduct, recovery, evidence needed later and other work it displaces.

**How often?** Suppose failures persist until detected, their timing is independent of a regular inspection schedule with uniform phase, and the next inspection always detects them. At frequency f the mean delay is half the interval, 1/(2f). At a constant failure rate r, cost k per inspection and loss c per undetected failure per unit time, with additive losses, the variable cost per unit time is kf + rc/(2f). How does the cost change as we inspect more often? For positive costs and failure rate, write the inspection cost as x = kf and the expected loss as y = rc/(2f). Their product stays fixed as f varies. Write the sum as `2√(xy) + (√x − √y)²`. The square vanishes when the two costs are equal, at f = √(rc/(2k)). Beyond this frequency x grows and y falls, so the square increases.

**Can that schedule protect the service?** Suppose recovery takes a fixed time a from detection and must finish within D of failure. Include any delay in reporting and obtaining authority in a. If a ≥ D, no positive inspection interval works for failures at arbitrary times. Otherwise the time left for detection is D − a. Under the regular schedule the wait can approach a full interval, 1/f, from below and never exceeds it. When finishing at D counts, require 1/f ≤ D − a. If free to choose, use the larger of the cost minimiser and 1/(D − a). Below the minimiser the square in the cost calculation shrinks as f rises. Above it the square grows.

**What if recovery must finish earlier?** At equality could a failure remain undetected for the full interval? Establish which failures the inspection at that instant covers. If a failure exactly at inspection always registers at that check, every wait is shorter than an interval. Equality of the interval and the allowance still works. If the rules allow a failure at the same recorded instant to miss that check and wait a full interval, equality can fail. Require f strictly above 1/(D − a). If that excludes the unconstrained minimiser and every frequency above the bound is available, there is no cheapest admissible frequency. Moving partway towards the limit always lowers the cost. Compare the schedules actually available. Even a coincidence with probability zero under a continuous timing model can matter to a promise covering every permitted order of events.

**What if a failure can escape inspection?** If checking changes r or can miss a failure, follow a failure through each possible series of inspections to detection, including any possibility of never detecting it. For a mean delay under a fixed regular schedule with these persistent failures, start with the mean wait to the first inspection. Each inspection missed adds another interval. Add one interval times the chance of missing the failure at that inspection, another times the chance of missing it at both of the first two inspections, and so on. Use the chances of those sequences, even when missing once changes the next chance. Check whether the sum is finite. For a deadline, could all inspections that leave enough time for recovery miss the same failure? Include any delay before the inspection result can be used. A finite mean delay can coexist with a possible late recovery. Compare delays and losses under each schedule, using its own failure rate.

Where estimates remain open, compare the alternatives on the **same** possible circumstances. Can the unknown reverse the choice or put an obligation at risk? If so, seek [an observation that could settle that difference](../09-part-c---kernel-extension-specifications/24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua423---which-uncertainty-should-we-investigate-first), keep a fallback or limit the reliance. Reconsider when the work offered, accepted or observed changes.

### A.6.CO.RE:5 - Archetypal Grounding

#### A.6.CO.RE:5.1 - A switch without a decline in performance

A provider succeeds with probabilities 1 and ½ on two kinds of work. An alternative succeeds with probability ¾ on either. All other consequences are equal. At a mix of four of the first kind to one of the second, the first provider gives 0.9 overall. At one to four it gives 0.6. With one choice for the new mix take the alternative. If the kind is known before assignment at no extra cost, use the first provider for the first kind and the alternative for the second. This gives 0.8 on the new mix.

#### A.6.CO.RE:5.2 - A reserve that never seems necessary

All 100 deliveries arrived on time. In 80 cases the courier’s own delivery is confirmed. A dispatcher could have sent a replacement on any of the other 20. The service met the arrival target. The courier could have made 80 to 100 timely deliveries. If the underlying question is whether to eliminate the dispatcher, establish also who arranged the routes for the 80 and what the courier knew about the protection. Knowing who drove the last leg cannot settle either question.

### A.6.CO.RE:6 - Bias-Annotation

Records kept to settle complaints may omit both successes and failures for which nobody could complain. A provider may also have been selected for unusually hard work. Return to the eligible occasions before comparing.

### A.6.CO.RE:7 - Conformance Checklist

* Whose performance, under what provision and help, did each observer assess?
* What changes in the work and in the agents’ reasons to act if the proposed reliance replaces the old arrangement?
* Can the remaining protection detect and remedy the relevant failures in time?

### A.6.CO.RE:8 - Common Anti-Patterns and How to Avoid Them

**Mistake: count endorsements as performances.** Trace their evidence. Distinct opinions can concern the same event.

**Mistake: withdraw every check that never changed acceptance.** Establish whether the prospect of checking changed the work.

### A.6.CO.RE:9 - Consequences

You can change the mix of providers, the evidence to collect or the protection to retain without assigning anyone a single general level of trust.

### A.6.CO.RE:10 - Rationale

Reliance is a choice about future work. It can change both the behaviour on which the choice rested and which outcomes it will be possible to observe afterwards.

### A.6.CO.RE:11 - SoTA-Echoing

[Bergstra and Burgess, §§6–8 and Definition 7](https://arxiv.org/pdf/0912.4637#page=12) distinguish local trust in performance of a promise from reputation derived from others’ judgements. [Burgess, *Quantitative Promise Theory*, §§II–III](https://arxiv.org/html/2606.08552v1) makes assessment a local act. In §III.G, [PDF (51)](https://arxiv.org/pdf/2606.08552#page=14), HTML (53), marginalising over classes c within b requires their shares P(c | b), not the printed P(b | c). Section 4.2 derives the weights by counting within the population of interest.

[Nowak, Fig. 3 and Table 1](https://people.bu.edu/msoren/Nowak.pdf#page=3), distinguishes direct and indirect reciprocity. A future encounter and a reputation reaching other partners can support different responses. Section 4.3 considers the distinct case in which a later encounter and an effective response are *both* needed. [Burgess on monitoring, §V.B (29)–(34)](https://arxiv.org/html/2604.10505v1) balances effort and value under a quadratic assumption. The optimum in §4.4 follows instead from an explicit cost of delayed discovery.

[Saig, Talgam-Cohen and Rosenfeld, *Delegated Classification*, §3.3, Theorem 1](https://papers.neurips.cc/paper_files/paper/2023/file/2aab664e0d1656e8b56c74f868e1ea69-Paper-Conference.pdf#page=6) find a minimum payment ceiling for two actions. Section 4.3 fixes the value of a later opportunity and asks which decisions the available reports can support. With a free choice for each report, `D` is the total variation distance between the two report distributions. Their differences add to zero, so the positive ones sum to half the total absolute difference. A duty to grant or withhold can reduce the attainable advantage. For several actions and uncertain costs, [*Incentivizing Quality Text Generation via Statistical Contracts*, Theorem 1](https://papers.neurips.cc/paper_files/paper/2024/file/5b93ce41ac6de2bf9aca7e4ba5ba01d5-Paper-Conference.pdf#page=6) compares tests against the alternatives under a common cost bound.

### A.6.CO.RE:12 - Relations

[A.6.CO](05-a-6-co---design-cooperation-between-autonomous-agents.md#a6co4---solution) connects provision to use. [A.6.CO.AL](07-a-6-co-al---align-what-participants-can-conclude-about-an-un.md#a6coal4---solution) designs the exchanges that let the relevant parties judge what has happened. [C.2.2](../09-part-c---kernel-extension-specifications/04-c-2-2---reliability-r-in-the-f-g-r-triad.md#c2243---dependence-sensitive-support-composition) examines dependence among sources of evidence.

### A.6.CO.RE:End
