## MA.2 - Explain the Cost and Use of Capacity

**Type:** Architectural

**Status:** Stable

### MA.2:0 - Use this when

Use this pattern when paid capacity, used capacity and apparently idle capacity have been treated as the same thing. A proposed efficiency saving, staff reduction or extra workload often exposes the difference.

Use the account to explain a payment, determine how much work the resource can support or assess a proposed change. The terms of a paid shift may already settle its price. A promise about the same shift can depend on who may call on it and how soon it can be made available. If a unit cost rises when a team works faster, reconstruct the rate and follow the cost of unused time (§4.4).

Use an adequate capacity account directly. Use the relevant [OPS][OPS] method when deciding about the constraint, reserve or feasible schedule.

### MA.2:1 - Problem frame

A team pays for a resource arrangement that supplies capability over time. Some provision can be unavailable for the relevant service; some usable capacity can support actual work; some can protect the service against variation. A remaining unused portion may offer another use or a possible supply change.

These quantities do not have one monetary meaning. Released time can increase available capability without changing the current payment. A supply reduction can save money while also removing capacity needed in another time window.

### MA.2:2 - Problem

An account that prices every unused hour as waste invites a reduction that may damage service. An account that treats every paid hour as available can promise work the resource cannot perform.

For a question about payment, establish what the supply terms charge. For a question about use or a further commitment, establish the relevant operating conditions. A proposed saving may require both accounts.

### MA.2:3 - Forces

A simple utilization ratio is easy to communicate. Its denominator can hide unavailability, capability differences and reserve. A very detailed capacity account can become expensive while still failing to establish a feasible schedule.

A reserve can displace other valuable work. Count the opportunity forgone when that work could have used the capacity and the reserve prevents it. Some arrangements permit work that can release the resource in time. Consider that use when judging how much reserve to protect and for how long.

### MA.2:4 - Solution

#### MA.2:4.1 - Define the resource and relevant capacity quantity

Name the resource arrangement, capability, time window and receiving question. Recover the supplied quantity, the unit and the conditions under which it can serve the relevant work. Distinguish staff attendance, machine occupation and elapsed time.

Use the operating account for availability, commitments and reserve when the conclusion depends on them. A fixed charge can already be settled by the terms of supply and evidence that the charge has fallen due ([§5](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma25---archetypal-grounding)).

#### MA.2:4.2 - Explain the supplied, used and unused portions

Reconcile supplied time by counting each interval once. Establish what happened in it when use matters. A reservation also says who can call on the resource and with what notice. Is other work allowed while the reservation stands? Can it be interrupted, the resource released in time for a call and the other work still completed on its promised terms? Check both promises without adding the hours of the reservation to the work done during them ([§5](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma25---archetypal-grounding)).

To explain apparent idleness, match an unused interval to the requests then waiting, the skills and equipment available and any reservation or minimum purchase. Check which requests could actually have been served then. It may reflect demand variation, a necessary skill mix, downtime, a minimum supplier block or inadequate demand. If the cause is in dispute, say what remains unresolved.

**How much more could we promise before we know the demand?** Start with a single pool of hours under our control in one period. Name the obligations and whose call takes priority. Suppose the hours are interchangeable and total time is the only remaining limit. Keep one workable plan for meeting our existing obligations. Include the bookings needed before we learn the load. The buyer must be able to make those choices on the information available then (MA.10 §4.2.1). For each of a finite, nonempty set of possible situations, subtract everything that plan needs from the hours available. Protect required reserves, counting the same hour only once. How much of the remainder could we commit in advance if the new work takes a fixed time and changes nothing else?

Take the **smallest remainder**. This is the most we can guarantee under that plan. Any larger commitment fails in at least one situation. That amount fits in all of them. Do the same for a proposed change, including the work of making it. If the new plan cannot meet existing obligations, [locate its shortfalls](17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md#ma10421---which-work-would-we-have-to-cut-to-take-another-order) first. Otherwise subtract the old minimum from the new one. This is the change in what we can guarantee. Different situations may set the two limits ([§5](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma25---archetypal-grounding)).

**Where would cutting work help?** Compare two feasible plans with the same supply and rights. Pair the workloads that can arise under the same outside conditions, including changes in use. If several responses remain possible, keep all the relevant pairs. In each situation find how much the old remainder exceeds the old guaranteed amount. That much time is already free there above the guarantee. To raise the guarantee by `g` hours, the reduction in hours needed in that situation must be at least `g` minus that excess. The saving plus that excess must cover the increase, and any amount beyond it can stay free. If the excess is greater than `g`, work in that situation can grow by up to the excess minus `g`. Each situation must pass, including any in which the old plan had no time to spare above its guarantee.

**Must the extra hours come from savings alone?** Suppose the recipient wants `g` extra hours while keeping every hour the old plan would have left free in each situation. The new remainder must exceed the old one by at least `g` in **each** situation. This is a stricter test wherever the old plan left more than its guaranteed amount ([§5](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma25---archetypal-grounding)). When the offer [changes demand](../../eco/21-eco-10---trace-efficiency-savings-through-demand-responses.md#eco1042---follow-the-responses-that-can-change-the-answer) or who may call on the resource, establish the [loads the offer would bring](../suite-reference/05-management-reference-4---development-shared-support-and-effe.md#managementreference41---shared-support-connects-branches-without-merging-their-purposes) before promising it. If supply or rights change, compare the remainders afresh. To establish that **no previous plan** could support the order, [rule out every previously available arrangement](17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md#ma10421---which-work-would-we-have-to-cut-to-take-another-order), including a change of schedule.

#### MA.2:4.3 - Connect a capacity change to a supply action

Ask what action would change resource supply and on what terms. Recover notice periods, minimum blocks, alternative uses and consequential payments for the stated horizon.

A saved hour can be used elsewhere if capability and scheduling permit it. A payment saving requires an avoided or reduced payment within the stated horizon. A smaller assigned share of unchanged payroll establishes neither.

When the last available hour has competing uses, compare the best attainable alternatives with and without the claim on it. Include the receipts lost and payments avoided on displaced work. If the work can move or a replacement can be hired, include that alternative with the cost and timing of the change. Use [OPS.14][OPS] where the comparison is unresolved. For a package of hours, repeat the comparison for the package. The first hour may displace nothing and the last may cost a whole order.

**How many blocks must we keep or buy?** Take one pool of interchangeable units in one window. Suppose only the total matters, each whole block adds the same positive amount of usable capacity and the work and all other supply stay the same as we vary the number of blocks. Fix the plan and the situations one booking must cover. Set aside the blocks under review.

In each situation subtract the capacity that would remain **in that situation** from the load the plan must serve. A surplus leaves a shortfall of zero. If the remaining capacity is fixed, subtract it once from the greatest load, or from the least upper bound on loads if that is finite but never reached. Take any positive difference. If the remaining capacity varies, a lower load can leave a larger shortfall.

If there is a **greatest shortfall**, divide it by the usable amount per block and round up. That many blocks cover every shortfall if available. With a positive greatest shortfall, one fewer would fail where the gap is greatest. With no shortfall we need no blocks for capacity. If there is no greatest shortfall, try an upper bound. If shortfalls are unbounded, no finite booking covers them. For a finite least upper bound, divide by the capacity per block and round up as before. One fewer block, when the count is positive, would provide less than that bound and so could not cover every shortfall. A looser bound can still establish sufficient cover. To claim a positive minimum, establish also that one fewer would fail in a possible situation. The bound itself need never occur.

Compare the number of blocks already booked with a count shown to cover the work. If we booked at least that many, our capacity is sufficient even if we release the excess above that count. If we booked fewer, buying the difference would suffice. When the count is the proven minimum for this plan, the difference gives the fewest extra blocks we need or the most we can release. Apply contractual minima, check availability and cancellation terms, then compare the payments ([§5](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma25---archetypal-grounding)). If the buyer can act on a later report, repeat the calculation for the situations consistent with each reply. If the report could be late, do the same for no reply by the booking or cancellation deadline. Include what we must secure first to make those later choices available ([MA.10 §4.2.1](17-ma-10---work-back-from-economic-limits-and-targets-to-a-feas.md#ma10421---which-work-would-we-have-to-cut-to-take-another-order)). Where blocks add different amounts or compete for supply, test the obtainable combinations. [MA.1](08-ma-1---build-the-resource-consumption-and-cost-model.md) supplies the demand model and [MA.1 §4.5](08-ma-1---build-the-resource-consumption-and-cost-model.md#ma145---choose-the-detail-that-can-change-the-answer) shows when bounds suffice.

Check what replaces a charge that disappears. A supplier may charge for actual use and for the unused balance of a reservation. At the same unit rate, releasing one reserved hour of work then moves the charge from use to the unused balance. Releasing the reservation too can avoid it. Compare the invoices including any cancellation fee and any later commitment needed to restore cover.

#### MA.2:4.4 - Return the capacity and monetary account

**What explains the cost per hour?** Match the period’s cost of supplying a pool to the capacity it buys. Separate inputs incurred with actual work. Choose the denominator for the question. If the shift price is all we need, stop at the terms and the event that incurred the charge.

- For the price per scheduled hour, divide the fixed cost by the scheduled hours bought. Trace paid losses of availability separately if the buyer needs to know what became of those hours.
- To compare the time different jobs use at a common rate, estimate what the pool can ordinarily deliver. Allow for normal breaks, maintenance and other time unavailable for that work. Check records of sustainable operation at high demand. A quiet month may tell us little about this **practical capacity**. Keep exceptional losses visible. Divide the cost of keeping the pool available by this capacity. Multiply by the hours each job occupies. At the same rate, account for the remaining hours, distinguishing protection from other unused time. With this denominator the cost of normal unavailability is already spread over the practical hours.
- To recover the whole amount from this period’s jobs in proportion to use, divide by actual hours used. With a fixed positive bill, a fall in use raises this rate even if every job requires the same effort as before. If the report uses only productive hours, establish which work qualifies and show whose charges now absorb the cost of other occupied time, such as rework. With no use there are no hours to carry the bill. Keep the amount with the service or use another agreed basis (MA.3).

Use a positive denominator in each calculation. Where actual use exceeds estimated practical capacity, check overtime, the interval records and the capacity estimate before interpreting a negative balance. Keep standby rights visible even if other work filled the time. If a recipient pays separately for standby, reconcile the charges to the same supply cost before claiming recovery.

To explain a change on a consistent basis, first apply the earlier rate to the new hours (MA.7). At that rate the difference from the old amount follows from use. Repricing those same hours at the new rate gives the rest. Check the cost and the denominator behind the rate before attributing the change to a supplier or a team. Return the requested amount and the conditions that support it.

Supply the supported quantities and payment conditions to OPS for the capacity or incremental decision. Keep uncertainty about the operating reserve separate from uncertainty about a supplier's terms.

### MA.2:5 - Archetypal Grounding

**What do we know from payment?** Under [§4.1](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma241---define-the-resource-and-relevant-capacity-quantity) a completed shift payable at a fixed 1,000 costs 1,000 even if use of its two reserve hours was never recorded. May we promise two hours of work in the same reserve on the next shift? Staff can do work they are allowed and able to interrupt if the call can still be served and the other work can wait. We cannot promise two uninterrupted hours in that time if a call can cut them short ([§4.2](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma242---explain-the-supplied-used-and-unused-portions)).

**Which change affects the payment?** A service purchases 100 scheduled qualified staff-hours for 2,400 in a period. An adequate supplied operating account identifies 20 hours unavailable for the service, 50 used on service work, 10 held idle as justified reserve and 20 otherwise unused usable hours. The account reconciles **20 + 50 + 10 + 20 = 100**.

The price per scheduled hour is 2,400 / 100 = **24**. Suppose the twenty unavailable hours are normal breaks and training, and the remaining eighty are the practical capacity for this service. At **30** per practical hour, the jobs use 1,500 of capacity, the idle reserve accounts for 300 and the other unused hours for 600. That accounts for 2,400. Charging the whole bill to the fifty hours worked instead gives **48** per hour (§4.4).

A faster method delivers the same work in 48 hours. Pay remains 2,400. At 30, the cost of capacity used falls by 60 to 1,440 and the cost of the other unused time rises to 660. Under full recovery the rate **rises to 50**. At the previous rate of 48 the jobs would carry 2,304. The rate increase adds back 96. No money has been released. Whether the two hours can be used elsewhere depends on the schedule.

Consider an extra request under the original arrangement, before the method change. It needs 25 hours in the same window. The supplied operating account permits ordinary commitment of only the 20 unused hours while retaining the reserve. A feasible additional block of 20 hours costs 500 under the supplied terms. The model returns the five-hour gap and the block's payment, or the question whether OPS should change the reserve or option. The existing reserve stays protected unless the operating decision changes it. Cutting five service hours without taking the order would leave the original 2,400 due. Adding five hours beyond the unused 20 incurs the block charge if we take the order on the stated plan ([§4.3](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma243---connect-a-capacity-change-to-a-supply-action)). If blocks are sold as 20 scheduled hours but only 4 are usable for this service in the period, one such block cannot fill the five-hour gap. With two such blocks available and no further constraint, we need two. Use the hours we can actually deploy. Conversely, suppose we have the 20 free hours plus two cancellable blocks of ten usable hours each. With no other constraints, a new order taking 29 hours lets us drop one block. An order taking 31 requires both. Each fits the initial 40 (§4.3).

**What if the five hours displace another job?** Plan the next period with the same 25-hour request, twenty hours free and the same block price. Suppose five of the fifty planned service hours belong to one job we may turn down. On that job we would collect 460 and pay 110 for material. Giving it up would cost 350 of contribution. If the only other way to accept the request is to buy the block for 500, giving up the job costs 150 less, with all else equal. If we have already promised that job, withdrawing it may be outside our choices altogether (§4.3).

**What can we promise before we know the demand?** For a comparison under [§4.2](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma242---explain-the-supplied-used-and-unused-portions), suppose the service has two possible loads in a working week, the period of supply. In a week of routine work the plan leaves those 20 hours free after reserve. With urgent work it leaves only 12. A proposed change saves four hours in an urgent week but takes six extra hours in a routine week, all other claims and supply unchanged. The remainders become 14 hours in the routine week and 16 in the urgent week. With hours interchangeable we can raise the advance offer from 12 to 14. The routine week had eight hours above the old guarantee. It can absorb six more hours of work **and** the two additional hours promised. We could not promise two hours out of savings alone. In that week there was no saving.

**What if supply changes with demand?** Under another contract we have booked three blocks of five usable hours each. Only the total hours matter. We can cancel whole blocks for a full refund by noon. After noon we pay in full for all the blocks we kept. The only possibilities for the period are 40 hours of work with 38 hours available apart from the blocks, or 35 with 28. The shortfalls are 2 and 7 hours. If we must decide before learning which applies, keep two blocks and cancel one ([§4.3](09-ma-2---explain-the-cost-and-use-of-capacity.md#ma243---connect-a-capacity-change-to-a-supply-action)). One block leaves two hours uncovered in the second case. Three would cover a gap of twelve hours obtained by pairing 40 with 28, a combination we never face. If the buyer learns that the first case applies in time to act by noon, we can cancel two. A report after noon leaves the bill unchanged.

### MA.2:6 - Bias-Annotation

A high-utilization target can conceal the value of protective capacity; the label “reserve” can conceal unnecessary provision. Examine whether the service needs the reserve and what would happen if it were reduced.

The period account does not establish a long-run staffing result. A later horizon can change demand, terms and the feasible supply action.

### MA.2:7 - Conformance Checklist

What settles the recipient’s question about the specified resource and period? Check a payment against its terms and a total of supplied time against distinct intervals. Where the same interval is reserved and partly occupied, examine both facts for a capacity claim. For an additional commitment, check who may release the resource, how quickly and which promises still hold after an interruption. If the plan changes, what limits the amount we could promise in advance under each plan? Does the recipient need the extra time guaranteed by the plan or the saving guaranteed in each situation?

For one booking, have we matched each load to the capacity available with it? Which shortfall determines the purchase? Could the buyer release another block by the cutoff while covering all the work still possible? What refund or further charge would follow?

For a rate, use the denominator and charges shown to the recipient to reconcile the cost of the time supplied. Where does the rate already absorb unavailability? Which occupied or unused hours carry the rest (§4.4)? Which charge, alternative use or entitlement would change if the work stopped?

These checks assess the explanation. The existence of paid capacity does not establish a feasible schedule or the adequacy of a reserve.

### MA.2:8 - Common Anti-Patterns and How to Avoid Them

**Booking every released hour as a saving.** Find the payment or opportunity that actually changes.

**Removing reserve because it appears unused.** Obtain the operational consequence of removing it, including the variation it was intended to absorb.

**Comparing utilization rates with different denominators.** Recover what each denominator includes before judging a difference.

### MA.2:9 - Consequences

The user can distinguish an efficiency improvement, unused provision and an avoidable payment. Supply those distinctions to whoever makes the capacity decision.

The account may leave the operating choice unresolved. That is useful when its remaining question is explicit, such as the needed reserve or the feasibility of a replacement block.

### MA.2:10 - Architectural Rationale

Supply, capability and consumption are separated because each responds differently to action. A single hourly rate can support a defined account, but cannot carry all three meanings.

The accounting method explains quantities and money. Those responsible for operations use OPS to decide what service the available resources can safely provide. The chosen utilization denominator does not establish that capacity.

### MA.2:11 - SoTA-Echoing

The selected line combines resource-based managerial costing with the distinction between productive, protective and excess capacity discussed in Tendon and Doiron's *Tame your Work Flow* (2020), chapter 7. In the operating account, a claim about the protection a reserve affords needs grounds for that protection. A fixed shift charge can be known from the terms of supply. Elapsed flow time alone does not identify a constrained resource. In [Amazon RDS capacity reservations](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/capacity-reservations.pricing-billing.html), a matching running instance incurs its own charge. The reservation charge covers the unused portion. Check both portions before counting a saving from stopping an instance (§4.3). Other suppliers can charge differently.

In the historical fixture example in Caspari and Caspari's *Management Dynamics* (2004), a fixture transfers work between stations: it saves five minutes per unit at one station but adds two at the station that limits production. Total processing time falls from 55 to 52 minutes, while wages remain unchanged. When demand uses the limiting station's capacity, increasing its work from 25 to 27 minutes per unit reduces possible output. These contributions inform §§4.2–4.3 and the released-hours example.

[IMA’s comparison of costing models][IMA2019] distinguishes capacity bases and the visibility of idle cost. [Kaplan and Anderson][TDABC] estimate the cost per time unit at practical capacity. Section 4.4 uses that denominator to compare consumption at a common rate. It also retains the paid-hours calculation for buying time and the actual-use calculation for a full charge. Whether we can release any money depends on the supply terms in §4.3.

[EPRI on effective load-carrying capability](https://msites.epri.com/resource-adequacy/resource-acredidation/resource-accreditation-methods) asks how much load a power system can add while maintaining a specified level of adequacy. Section 4.2 borrows the question about extra load. It works out the increase for two plans that must meet every specified demand, rather than matching a given risk of shortage.

Reconciling one resource pool exposes distinctions a utilization percentage hides. Supply the detail the account requires, including any prescribed observations. For optional tracking, weigh what a sharper distinction in capability or timing could add to the explanation or the decision against the work it would take. Reopen the account when those conditions or the supply terms change.

### MA.2:12 - Relations

MA.1 supplies resource demand. MA.3 uses adequate pool meanings for shared assignment; MA.4 reconciles monetary views. OPS supplies constraint, reserve, schedule and capacity decisions and consumes this account's supported quantities.

### MA.2:End
