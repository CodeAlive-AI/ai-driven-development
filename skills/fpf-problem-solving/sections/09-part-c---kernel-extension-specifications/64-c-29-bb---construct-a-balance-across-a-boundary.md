## C.29.BB - Construct a Balance across a Boundary

> **Type:** Method
> **Status:** Stable
> **Normativity:** Normative

### C.29.BB:1 - Problem frame

Use this pattern when you need to relate a total's change over an interval to transfers across a boundary and creation or removal within it. The difficulty may be choosing what belongs inside, combining accounts for parts, or understanding why a balance changes after the boundary is redrawn.

A change in a total can leave open where the amount is held, when it was available and whether the separate records agree. Which of those distinctions does the recipient need?

The Method constructs a balance for an additive quantity over an interval and collection of parts. Its first result can be a predicted total, a bound, a missing-transfer question, or an update whose effect on the total agrees with the transfers, creation and removal specified by the model. The construction may describe a physical region, a defined population or a mathematical partition; identify which one answers the working question.

The reader needs the quantity's meaning and enough arithmetic to combine amounts with signs. A physical application also needs storage and transfer laws. A rate or field calculation needs the calculus used by that model.

If a balance already answers the question, use it. This pattern is useful when the balance itself must be built or revised. Detailed transport laws, reaction models and numerical solvers remain contributions of their respective subject Methods.

### C.29.BB:2 - Problem

An equation such as “change equals input minus output” can leave its subject undecided. The parts may overlap, an intermediate store may be omitted, or two records may count the same transfer at different times. The quantity may also be created or removed within the boundary: the number of unfinished jobs changes when a job is completed, while the amount of a conserved material follows a different law.

Adding local equations works only after their quantities, intervals and shared transfers have been made compatible. Otherwise cancellation can hide a missing store or combine values that cannot be added.

### C.29.BB:3 - Forces

| Force | Tension |
| --- | --- |
| Useful total | A coarse amount can answer a capacity question while hiding the local peak needed by another decision. |
| Boundary choice | A smaller region is easier to observe; a larger one can turn uncertain exchanges into internal transfers. |
| Additivity | Summing parts is simple when the quantity has an additive meaning; overlapping populations or intensive variables require another construction. |
| Incomplete information | A bound may settle the decision even when individual transfers remain unknown. |
| Computational preservation | A model can obey a balance while its implementation uses incompatible transfer amounts. |

### C.29.BB:4 - Solution

*What must we account for, where and when? → Which parts can we add? → What crossed each boundary? → What changed inside? → Which transfers cancel? → Can we recover the requested amount at every required time?*

#### C.29.BB:4.1 - Choose an additive quantity and a common interval

Start from where and when the recipient needs the result. Follow one item or amount to the point of use. Test a doubtful inclusion by tracing who could use it there and when. For a physical inventory or a count specified independently of use, apply its own inclusion rule. Choose the quantity Q, its unit or counting rule and the interval. When the boundary is yours to choose, try treating a consequential exchange as an internal transfer by including both sides. Can you then recover the requested total from the larger amount and what was added? At a smaller boundary, net transfers and internal production or removal can establish the change in stock. To obtain an ending stock from that change, also establish the starting stock or a sufficient bound. An observation of the ending stock can settle the question directly. Choose the boundary whose terms and return to the requested quantity can be established. Let S consist of disjoint included parts, or account for overlap before summing.

For disjoint parts with amounts q_i, additivity means that Q(S) = sum q_i. What warrants adding them? For a count, assign each included member exactly once at the instant in question (§5.2). For physical storage, derive the additive amount from the material, state and physical law (§5.1). For averages, recover the underlying amounts with the appropriate weights (§5.3).

What can a total settle? If the question concerns the largest local value, vary the distribution while keeping the total fixed. Can the maximum change? Obtain the local values, a measurement of the maximum or a relation that determines it. For compliance with a limit everywhere, a justified upper bound may suffice (§5.3).

Keep all amounts on the same interval. A transfer that leaves one store before the endpoint but reaches another afterward requires an in-transit store or separate boundary crossings. For snapshots at different times, first recover their relation to the requested interval.

#### C.29.BB:4.2 - Identify transfers and internal production or removal

For each included part, distinguish the amount crossing into it, the amount crossing out, and the change created or removed within it under the quantity definition.

Orient each transfer once. When a transfer from part i to part j removes amount f from i and adds the same amount to j over the common interval, use -f and +f in their accounts. If a connector stores some of the quantity, its incoming and outgoing amounts can differ; represent that store or retain both crossings.

Production and removal depend on what is counted. Derive them from the physical law or from the conditions for entering and leaving the count. What can change the amount without crossing the chosen boundary? Count each change once. If losing membership already counts as an exit, leave that change out of internal removal (§5.2).

Do not set an unobserved term to zero merely because the first diagram omitted it. Use a supplied law, a justified approximation, a bound, or an unresolved term according to what the answer needs.

#### C.29.BB:4.3 - Combine the local balances

Write each included part's change using the terms. Sum those equations. Matching internal transfers cancel, leaving

    Q(S, t1) - Q(S, t0)
        = total inward transfer - total outward transfer
          + internal production - internal removal.

Where both local balances use the same internal transfer, its two terms cancel even while its value is unknown. Two independently kept records can disagree about that value. To reconcile them, check where each reading was taken and which events it includes. For a total, match the quantity, boundary and interval. For a particular batch or handover, link the records to that event, for instance by matching identifiers and times and accounting for any delay.

The transfer terms are amounts over the interval. A rate must be integrated over that interval, or multiplied by its duration when the rate is constant. The signs follow the boundary.

For a differentiable rate model, the corresponding instantaneous relation is

    dQ(S,t)/dt = inward rate - outward rate + production rate - removal rate.

Use the finite-interval form for discrete events or when a rate description adds no help. For a moving boundary find how fast the material crosses relative to the boundary. In a continuum subtract the boundary velocity from the material velocity, take the outward normal component, multiply by the amount per unit volume and integrate over the surface to obtain the net outward rate carried by the moving material (advection). Use this calculation where the fields are defined. Matching normal velocities make that contribution zero (§5.1). Can the quantity also move relative to the material? Include any such flux, for instance diffusion, under its own transport law.

**How much must we start with?** From the proposed schedule compute the cumulative net change `D(t)` from the start to each time the limits must hold. Include the start with `D = 0` and any intermediate state a transfer can expose. To keep the amount between `L(t)` and `U(t)`, the opening amount must lie in every interval `[L(t) − D(t), U(t) − D(t)]`. This follows by subtracting the same `D(t)` from the two limits on the amount at time `t`. Adding it back proves sufficiency for these limits. With finitely many checks, take the largest lower endpoint and the smallest upper one. Suppose the lower endpoint at `s` exceeds the upper one at `t`. No opening amount can support this schedule. With limits fixed, `D(t) − D(s)` must fall by at least that excess. Only changes between those two times affect the difference. If `t` comes first, increase the net gain from `t` to `s` instead. Check the revised schedule against all the limits. For a given opening amount and fixed changes, work the other way. The least constant upper limit that contains every required state is the opening amount plus the greatest cumulative net increase, or its supremum when there is no greatest one. The bound includes every state, and any smaller bound misses at least one. Check whether each part can realise the proposed schedule (§5.2).

This calculation holds for changes fixed independently of the opening amount. For one opening amount that must work across several such histories, intersect their intervals too. If an action depends on a reading or the stock itself, follow the changes that can actually ensue from each starting amount and available response ([C.43 §4.3](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4343---construct-possible-continuations-including-conditional-future-actions)).

A closed boundary eliminates crossing terms only when the model excludes those exchanges. To conclude that Q stays constant when nothing crosses the boundary, also show that creation and removal inside cancel over every interval in question.

#### C.29.BB:4.4 - Redraw the boundary by reclassifying the same exchanges

When enlarging S, include the added stores and their changes. Transfers between the old and added parts become internal only if both sides now refer to the same amount over the interval. The new exterior crossings remain.

When shrinking S, formerly internal transfers can become inputs or outputs. A direct balance around the smaller region uses those crossings. To recover its amount by subtraction, use the larger total and the amount in the removed region at the same time under compatible counting conventions. A direct reading or a justified bound can also settle what the recipient asks.

In both descriptions the larger total must equal the sum over its disjoint parts. Compare changes after matching transfers cancel. This can expose an omitted store without resolving every internal rate (§5.1).

**Did the quantity move, or did the boundary move?** Compare both scopes at one instant. Their common part cancels in the difference. Add the amount in the new scope alone and subtract the amount in the old scope alone. This can explain a change with no transfer at all.

If both time and scope change, first balance the old scope over the interval. Then apply the scope difference at the end. This requires a reading or reconstruction for both scopes then. If only successive arrangements are known, balance each interval on its own scope and account for each change of membership where it occurred. Establish the order at a boundary change if it affects attribution. The [advective flux relative to a moving boundary](64-c-29-bb---construct-a-balance-across-a-boundary.md#c29bb43---combine-the-local-balances) already includes what the boundary sweeps across. Adding that amount again would count it twice.

#### C.29.BB:4.5 - Use uncertainty or discrepancy to choose the next move

Substitute the available amounts and compute the requested consequence. If some terms are bounded, propagate the bounds through the signed sum. Combining separate extremes can give an outer bound even when those extremes cannot occur together. Use it when it settles the requested threshold. For an attainable value or a guarantee that the outer bound leaves open, use the jointly allowed transfers and stores. A permitted case can refute the guarantee.

For observations, subtract the change predicted by the recorded transfers and internal terms from the observed change in storage. Propagate their uncertainties and shared constraints into a range for this discrepancy. If the range excludes zero, the records and balance cannot agree under those assumptions. If it contains zero, establish whether jointly admissible values actually give zero before claiming agreement is possible. Equal unrecorded inflow and outflow can cancel even when the discrepancy is exactly zero.

**What could settle the discrepancy?** Keep the reported balance fixed. Vary one uncertain contribution and derive the compensating change the other terms would have to supply. Can they supply it together? Eliminate impossible explanations. If the finding, its grounds or the action depends on distinguishing two remaining explanations, try a boundary or an interval that includes one of the compensating changes and excludes the other. If the two always occur together, seek a separate reading of one contribution. Derive the readings each explanation now permits, including measurement errors. Where the ranges are disjoint, a reliable reading can distinguish the two. Where they overlap, work out which conclusions and actions remain justified for a reading in the overlap ([B.5.MPC.R §4.3](../08-part-b---trans-disciplinary-reasoning-cluster/27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr43---locate-the-incompatibility-without-guessing-its-cause)).

Resolve a remaining term when the commission requires it or when it could change the answer enough to justify the work. A bound that settles the decision is a usable result. If only the decision is due and it tolerates the remaining uncertainty, you can leave the cause open. If an explanation is also due, return to the evidence it needs.

#### C.29.BB:4.6 - Check the computed change in the total and use the result

When implementing a partitioned calculation, represent a shared transfer consistently on both sides. Use the same orientation, interval and quantity conversion. Recover total amounts with the cell volumes or population weights before comparing them. To find how much must be kept available at once, include each temporary store from the moment it receives a contribution until it can release it. [Compare keeping, forwarding and regenerating it](../../dpfs/foundational-thinking-dpf-suite/mmp/28-mmp-22---construct-a-way-of-working-through-mathematical-tra.md#mmp2244---construct-the-changed-way-of-working) if the computation can change.

Derive the aggregate change from the proposed updates. If a numerical approximation changes the balance, determine whether the discrepancy fits the receiving use or repair the update. Matching the total change can leave the amounts on both sides of a transfer wrong. To use the local results, also justify the accuracy of the transfer and the local updates.

Return the total, bound or identified missing contribution with the quantity, boundary and assumptions needed to use it. For a further question about a local maximum, delay or available action, retain or recover the component information or other grounds that the new question requires. A direct law or bound can already settle it.

### C.29.BB:5 - Archetypal Grounding

#### C.29.BB:5.1 - A transfer line changes which balance answers the tank question

The operator asks how much liquid the two tanks contain when a delivery ends. Before looking up meter totals, draw the boundary around what the operator wants counted. If the connecting line can itself hold liquid, crossing from a tank into the line is different from arriving at the other tank. A second request for everything in the installation would put that same line inside the boundary. Take one liquid at constant density. Dividing each mass by that same density lets us add volumes in litres (§4.1). At the start, tank A holds 30 L and tank B holds 10 L. During the delivery an external supply adds 12 L to A and an external outlet removes 7 L from B.

First suppose the line transfers 15 L from A to B with no change in its liquid content. Then

    A: 30 + 12 - 15 = 27 L
    B: 10 + 15 - 7 = 18 L
    A+B: 40 + 12 - 7 = 45 L.

The internal 15 L cancels. The larger balance gives the combined amount without needing that internal transfer, while the separate balances give each tank's amount.

Now change the condition: the line begins empty, receives 15 L from A, delivers 13 L to B, and retains 2 L. The results become

    A: 27 L
    B: 10 + 13 - 7 = 16 L
    line: 0 + 15 - 13 = 2 L.

The two tanks contain 43 L. Their boundary excludes the line, so 15 L leaves that boundary and 13 L re-enters. The combined tank change is 12 - 7 - 15 + 13 = 3 L. Including the line gives 45 L and recovers the five-litre increase from the external exchanges alone.

Which account can the operator use (§4.4)? With both line meters, the tank boundary gives 43 L without measuring the amount in the line. With neither meter but a reading of the final line store, subtract 2 L from 45 L. Ignoring both crossings and the store would attribute all 45 L to the tanks.

If a piston moves with the liquid without leakage in a storage chamber, no liquid crosses its moving face. At a fixed section ahead of the piston, liquid can cross while the face is still behind that section. Check which of those boundaries the flow reading refers to before using it (§4.3). Now follow an imaginary surface moving with the liquid inside the chamber. A dissolved dye can diffuse across it when the concentration gradient has a component normal to that surface. A zero reading for bulk flow relative to that surface would leave the dye balance open.

If the line's increase is known only to lie between 0 and 2 L, the final tank total lies between 43 and 45 L. This bound settles a request for at least 42 L in the tanks. The admissible 2 L retained in the line leaves only 43 L in the tanks, which refutes a guarantee of 44 L for every filling allowed here. An empty line would leave 45 L. To decide whether one unknown filling delivered at least 44 L, determine whether the line retained at most 1 L. The 42 L guarantee already holds throughout.

Reverse the question. Suppose the tank measurements show 43 L at the end and the net recorded external inflow was 5 L. Starting from 40 L leaves 2 L to account for outside the tanks. If the line began empty and could have retained 0 to 2 L, unrecorded net outflow from tanks and line together could be anywhere from 0 to 2 L, assuming exact amounts and no production or removal inside. These data rule out unrecorded net outflow above 2 L. They still permit all 2 L to be in the line. To diagnose leakage, distinguish storage and other unrecorded exchanges.

#### C.29.BB:5.2 - Sending a job back changes the stage counts without adding a job

Count accepted jobs that have not yet been completed. Each job occupies one of two stages, including any processing position in that stage. Initially A contains 6 jobs and B contains 4. Counting a completion as an internal removal means we record no second exit for it (§4.2). A different rule is needed in a vessel where a reaction consumes one substance. Its amount can drop without an outlet, even when total mass stays fixed.

During an interval, 12 new jobs arrive at A, 9 move from A to B, and 7 are completed at B. With no other arrivals, completions or membership changes,

    A at end = 6 + 12 - 9 = 9
    B at end = 4 + 9 - 7 = 6
    unfinished total at end = 10 + 12 - 7 = 15.

The two stages can report 15 unfinished jobs from the starting total, arrivals and completions before comparing their handover records. If A logged nine departures and B logged eight receipts, the total still answers the question about unfinished jobs under the stated counting rule. Nine jobs actually crossed in this case, so B's count is short by one. If a counter diagnostic establishes that B missed one receipt and counted the others correctly, its corrected total agrees with the nine transfers. To determine which jobs were received, compare identifiers and handover times or use equivalent evidence for those jobs. The two recorded totals alone leave the cause of the difference open.

A limit of 12 unfinished jobs is therefore exceeded at the endpoint. To locate the first excess or check a specified earlier time, use the event history or a bound on its prefixes.

**What capacity would cover the whole interval?** If all 12 arrivals precede the seven completions, the largest unfinished count is 22. Can the same totals fit a limit of 15? Complete the four jobs at B, move three from A and complete them at B. Three unfinished jobs remain. Admit the twelve arrivals and make the remaining six transfers. The total never exceeds 15 and must reach 15 at the end. With enough room and time at each stage, 15 is therefore the least possible peak. Keeping the first order and a limit of 15 would instead require an opening count of at most three, since the rise is twelve. Starting with ten rules it out (§4.3).

If 2 of B's remaining jobs return to A for rework before the endpoint, the stage totals become 11 and 4; the unfinished total remains 15. The extra work is consequential, but moving the same jobs changes their distribution rather than their count.

If the question instead counts separately created work orders, specify that new population and its creation rule. A parent job and two newly opened orders cannot be mixed into the earlier job count without changing its meaning. The next operations-management question may need workload or completion-time modeling in addition to this balance.

#### C.29.BB:5.3 - Two wrong local amounts can give the right total

Two computational cells store amounts 10 and 20. One step adds 5 from outside to cell A, removes 2 from cell B, and transfers 3 from A to B. Using one transfer amount gives

    A' = 10 + 5 - 3 = 12
    B' = 20 + 3 - 2 = 21
    A' + B' = 33 = 30 + 5 - 2.

Suppose A subtracts 3 but B adds 2.9. The resulting total is 32.9; the inconsistent interface updates lose 0.1 in that step. Repairing the shared amount restores the aggregate balance. Whether the transfer approximates the intended transport well remains a separate question.

Now let both sides use 2.9. The result is A'=12.1, B'=20.9 and total 33. The aggregate balance holds, but the supplied transfer of 3 requires the local values 12 and 21. The two entries for the internal transfer cancel in the sum even when both are wrong. To check the local results, compare each entry with the specified transfer.

If the cells store average densities, first multiply by their volumes to obtain the amounts. Summing unequal-volume cells' densities would test another quantity.

A total can settle a different question from the one asked (§4.1). Take two equal samples heated separately, each with the same constant heat capacity and no other changes in stored energy. The change in their combined stored energy is proportional to the sum of their temperature changes. Rises of 2 and 2 degrees, or 1 and 3 degrees, give the same sum. Only the first pair meets a limit of 2 degrees on every rise. We need more than the sum to assure that limit.

### C.29.BB:6 - Bias-Annotation

The storage examples make additivity easy to see. Apply it elsewhere only with a corresponding quantity definition. For a count of file copies inside the boundary, making one additional copy adds one through internal production.

The job example is a pathwise counting account. It introduces no arrival distribution, steady-state condition or claim that all jobs require equal effort. Those assumptions become relevant only for further questions that use them.

### C.29.BB:7 - Conformance Checklist

- [ ] The quantity, units or counting rule, included parts and common interval are sufficient to identify the requested total.
- [ ] Additivity is justified for those parts, with overlap or in-transit storage accounted for where present.
- [ ] Each crossing and internal production or removal term has its meaning and sign; only matching internal transfers cancel.
- [ ] A changed boundary includes the added or removed stores and reclassifies the affected exchanges.
- [ ] The returned value or bound supports the stated question. Any unresolved discrepancy retains its uncertainty instead of being assigned an unsupported cause.
- [ ] When a computation is used, its aggregate update has been derived with the correct weights and shared transfers.

### C.29.BB:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Repair |
| --- | --- |
| **The connector disappears.** The tanks are combined while the line's changing content is omitted. | Keep the two crossings distinct, or include the line and subtract its contents at the required time to recover the tank total (§4.4). |
| **Similar numbers are added.** Temperatures or overlapping job populations are summed as a stored amount. | Construct an additive quantity or retain the local values required by the question. |
| **A discrepancy is named a leak.** Incompatible endpoints or transfer observations are never examined. | Vary one contribution and work out what would have to offset it (§4.5). Where the distinction matters, try a boundary, interval or separate reading that could distinguish the explanations even allowing for error. |
| **Local updates disagree.** The two sides of a computational interface use different transferred amounts. | Share the amount or provide a compatible conversion, then derive the aggregate update again. |

### C.29.BB:9 - Consequences

A boundary can remove the need to know complicated internal exchanges. A second boundary can locate where missing storage or transfer information matters. The same construction supports physical balances, defined counts and numerical preservation tests.

The total compresses information. Local capacity, spatial extremes, causal response and completion time can remain unresolved even when the aggregate balance is sufficient for its own question. Retaining the component account makes those further inquiries possible.

### C.29.BB:10 - Architectural Rationale

The difficulty is constructing what is added and what cancels. Once compatible local equations are supplied, summing them is elementary; selecting parts, quantities and shared exchanges is the work that makes the sum useful.

A.3.3.TR constructs state-change rules and demonstrates cancellation of internal forces. This pattern develops the choice and revision of a balance boundary across different quantities and descriptions. C.29.1 handles result transfer between mathematical accounts. Here we establish which amounts can be added, why the internal transfers cancel and what further information the smaller region requires.

The finite-interval relation is the first construction because it works for discrete events as well as physical storage. Differential and field forms require the subject's regularity and transport assumptions. This separation keeps an elementary count accessible while leaving richer physical and numerical constructions available.

### C.29.BB:11 - SoTA-Echoing

[OpenStax, University Physics Volume 1, §14.5](https://openstax.org/books/university-physics-volume-1/pages/14-5-fluid-dynamics) derives fluid continuity from mass flow and uses constant density to pass to volume flow. In §5.1 one constant density makes volume proportional to mass throughout. Retain any change in storage when comparing the two flows (§§4.1–4.3).

[Sonin, On Choosing and Using Control Volumes (2001), Methods 1–6](https://ocw.mit.edu/courses/2-25-advanced-fluid-mechanics-fall-2013/1657c64b3737c8d35e5905ea21702c6b_MIT2_25F13_On_Choo_and_Usi.pdf) compares fixed and moving boundaries for the same piston-driven flow. The constructions obtain the same exit speed while changing accumulation and crossing terms. A boundary through the piston makes one formulation require a density-discontinuity treatment. We **adopt** the relative normal speed for advection in §4.3. For the mass of one species, [MIT, Transport Processes in the Environment, §2, equation 4](https://ocw.mit.edu/courses/1-061-transport-processes-in-the-environment-fall-2008/5536a0bf7f3bd0b21fde2169b93a4b5a_lec_02.pdf#page=4) separates advection and diffusion. On moving the control surface, adjust the velocity in the first term. The second still measures transport relative to the fluid. When the available data are transfers over an interval, the finite sum also works for counts and computational updates.

[Ketcheson, LeVeque and del Razo, Riemann Problems and Jupyter Solutions, “Finite volume methods”](https://www.clawpack.org/riemann_book/html/Approximate_solvers.html#Finite-volume-methods) obtains aggregate conservation by weighting cell averages and canceling neighboring fluxes. We **adopt** that shared transfer in §4.6. In §5.3 both updates can agree on the wrong amount. The book's approximate-solver construction supplies transport and approximation methods beyond this balance test.

**Which boundary saves work?** If the two crossings are available, the smaller balance can settle the question without observing the intervening store. If only the outside exchanges and the store are known, expand the boundary and recover the smaller total by subtraction (§§4.4, 5.1). Either route can save a measurement. An end balance alone can miss a peak that changes the required capacity (§§4.3, 5.2).

**Change the boundary, keep the exchange.** Cancel matching internal transfers in an additive balance. For material in transit include its store or keep the two crossings distinct (§4.2). To recover the smaller total subtract the added stores at the same instant. In a numerical update use the same transfer on both sides (§§4.3–4.6). The balance leaves the rates of transport, reaction or processing to their subject Methods.

Reconsider the quantity, boundary or balance form when membership changes, needed storage information is unavailable, boundary motion changes the crossing law, or a cheaper adequate construction becomes available.

### C.29.BB:12 - Relations

- **C.29 - Mathematical Lens Use:** identifies the subject correspondence and the consequences that may be carried back from the mathematical balance.
- **A.3.3.TR - Construct a Rule for State Change:** supplies the broader construction of state evolution; this pattern develops an additive change account.
- **C.29.1 - Mathematical Result Transfer:** determines whether a calculation in one account answers a question posed in another, even when a total is available and the local values have been lost.
- **C.29.2 - Computational Formulation:** constructs the computation and its approximation conditions; the balance test here checks its aggregate update.
- **B.5.MPC.R:** coordinates a changed question across physical, mathematical and computational accounts when revising the balance requires more than an arithmetic update.
- **E.18.2 - Transformation Flow Mathematical Description:** applies when the balance mathematically describes a transformation-flow structure or network.
- **C.11.DUA:** distinguishes required investigation from further work justified by what it could add to the explanation or decision (§4.2).

### C.29.BB:End
