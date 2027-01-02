## ECO.11 - Set Contributions When Participants Can Leave Together

> **Type:** Method pattern
> **Status:** Stable

### ECO.11:1 - Problem frame

Use this when several parties could share the cost of a service, facility or development, but some of them could also arrange it together on their own. Can you cover the bill without giving any such group a cheaper way to get the same result by leaving? You may need to test one proposal, find a division that works or decide what would have to change.

If you only need to know who owes what under an existing rule, use the agreement and [assign the charges](../management-dpf-suite/ma/10-ma-3---assign-shared-costs-for-the-stated-use.md#ma34---solution). If the difficulty is providing enough service for all the choices promised, [establish that capacity](../management-dpf-suite/str/34-str-16---construct-a-feasible-portfolio-with-shared-or-branc.md#str16441---what-can-each-branch-change-on-its-own) before treating it as available.

### ECO.11:2 - Problem

Each member would pay more alone. Even splitting the entire undertaking among several providers could cost more in total. Yet two members could order together elsewhere and leave the others to bear the cost of running a smaller service. Lowering one member’s charge to keep that pair can give a different pair reason to leave.

### ECO.11:3 - Forces

Joint preparation can make both the service and a later departure cheaper. Members may be able to divide a saving but unable to transfer a qualification, a licence or the right to direct the next change. An offer to a few participants may expire before they can act together.

### ECO.11:4 - Solution

*What would each member keep by staying? → Who could leave together, when and with what? → Which payments would they escape? → What would the same result cost them instead? → Can members share the saving in time? → If so, what can we charge the group in total? → If not, who would gain or lose? → Can one division cover the bill? → Would it still work after the first payment? → Which terms would we have to change?*

#### ECO.11:4.1 - Find the alternatives open to a group

Start at a decision to join, renew or leave. Establish the work and payments still at stake. For each participant keep the result, date, support and future choices the comparison must preserve. Which participants can agree, obtain the means and act by that date? Include anyone who can act alone and, if possible, everyone changing supplier together. Try combinations across the existing units. A group able to act together is often called a *coalition*.

For each such group, look for its least costly way to secure those results outside the arrangement. Include the work of finding and agreeing terms, the changeover, any settlement and the cost of replacing lost support. Which preparations can they take with them? Could the supplier deliver to this group without the other orders? If the others can respond, establish which response the comparison assumes. A quote conditional on their cooperation may be useless without it. If you need just one cheaper exit, stop at the first one that works. If costs have no attainable minimum, use a tight lower bound for ruling out a cheaper exit. For an actual departure, find terms the group can obtain.

Compare the two courses from the same position. Set aside payments the group must make either way. Count a refund once. Include the future consequences of leaving when judging whether to leave now. Costs displaced onto outsiders can matter to the decision even if those leaving would escape them.

#### ECO.11:4.2 - Turn each alternative into a limit on contributions

Suppose the results are equivalent for each member and the relevant differences can be settled in money on the same basis. The group can redistribute payments and savings freely, including compensating a member who would otherwise lose and dividing any positive saving so every member gets a positive share. Establish that the money could reach that member in time.

Compare what the group would **avoid paying** by leaving with what it would **have to pay instead**. If the first amount is greater, the members can cover the second and divide the difference so that each gains. Conversely, adding up individual savings cancels the transfers within the group. If the first amount is no greater, no division of the outside cost can leave every member paying less. A tie still permits departure.

**Given a proposed division**, one attainable cheaper exit refutes it. To establish that no group can do better this way, cover all the exits in question. Even a rough lower bound on the outside cost can suffice if it is at least what the group would avoid. One expensive quote gives no such bound.

**Where sharing is restricted**, try the transfers actually available. Does one attainable alternative leave every member better off after those transfers? With all amounts in whole units, a strict monetary saving for each member takes at least as many units of total saving as there are members. That much suffices if the only restriction is whole units and the members can make any corresponding transfers in time. Give each member one unit of the saving, distribute the remainder and settle the differences with the actual payments. If leaving requires only one gain with nobody worse off, use that test instead. Keep differences in service or control with the people who value them. A group saving alone no longer settles the question (§5).

#### ECO.11:4.3 - Find one division that covers the bill

Take a finite set of participants and possible groups with known outside costs. The amount to recover is fixed. Each member pays a nonnegative, divisible share that they could avoid in full by leaving. Start with the free sharing of savings in §4.2. Keep the outside costs and opportunities fixed while varying the shares.

Give each member **one** unknown share. Require the shares to add up to the bill. For each group, require the sum of its members’ shares to be at most its outside cost. Include any further limits on the shares. [Use the same shares throughout](../foundational-thinking-dpf-suite/mmp/12-mmp-10---construct-and-revise-a-mathematical-constraint-form.md#mmp1043---derive-the-rules-for-assignments-and-express-the-constraints-on-the-objects). The groups can overlap even if only one will leave. A division satisfying all these conditions works by §4.2. Any division meeting the requirement has to satisfy every one.

**Try the limits together.** Multiply group limits by nonnegative weights and add. If each member is counted at least once, nonnegative shares imply that the weighted sum of the outside costs must cover the bill. More generally, sum the weights of the groups containing each member. If the least such sum is positive, the weighted costs must cover the bill times that least sum. Any shortfall rules out a division (§5).

**For three members** with divisible shares and just these group limits and a cost for each single member and each pair, first check any limit on the whole group. Each member must pay at least what remains of the bill after allowing the other two their joint limit, and at least zero. Each can pay at most their own outside cost. These bounds and the total express all the group limits. Check that each interval is nonempty and the bill lies between the sums of the lower and upper ends. Start everyone at their lower end. Distribute the rest without exceeding anyone’s upper end. The combined room suffices by the second check. With more members a pair can still have a limit that no individual bound captures.

**For a finite list of linear limits on real shares**, suppose each limit allows equality. Write every required equality, including the total, as both a lower and an upper limit. Pick a share and rearrange each condition involving it as a lower or an upper bound on that share in terms of the others. Divide by its coefficient, reversing the inequality for a negative coefficient. Keep every condition that omits it. Replace the rest with the requirement that each lower bound fit under each upper bound. Repeat with the remaining shares.

A false numerical comparison rules out a division. Trace the bounds that produced it to the conflicting terms. Otherwise go back in reverse order. Insert the amounts already chosen and pick any value in the interval left for that share. Respect a one-sided bound if that is all that remains. If there is no bound left, any value works. Such a choice exists because every lower bound fits under every upper bound. This explains both why elimination works and how to recover a proposal. For many groups a linear programming solver may save work. Check the resulting charges against the original terms.

**What changes with whole units?** To rule out any cheaper group purchase, keep the outside cost as the limit. Suppose instead that we need to prevent an exit that makes **every** member strictly better off. Let all amounts be in whole units and let members make any transfers in those units in time. Keep the equivalent results and common basis of comparison in §4.2. By §4.2, all *k* members can gain exactly when the group can save at least *k* units. So their avoidable payments may exceed the least attainable outside cost by at most *k* − 1 units. Use that limit for this group. In either problem find shares in whole units by solving with that restriction or trying the permitted divisions. Rounding a real solution can break a limit (§5).

#### ECO.11:4.4 - Return to the decision after the first payment

Which amounts have become unavoidable? What can the group now obtain elsewhere using the results it helped pay for? Apply §4.2 again to the remaining choice.

**How much cheaper could leaving become?** Subtract the payments the group could avoid by leaving from the cost of obtaining the same result elsewhere. Recalculate this margin after the first payment. A negative margin means leaving is cheaper. To explain the change, start with the earlier margin. Add the fall in avoidable payments and subtract the fall in outside cost. Treat each increase as a negative fall. If the whole charge was avoidable, its amount is unchanged and only the first payment has become unavoidable, add just that payment before allowing for the change in outside cost. Use comparable amounts throughout (§5).

**Choose the first terms with the later choice in view.** Suppose the original shares will stand. Each member’s initial payment is fixed, counts towards their share and cannot be recovered. Require each member’s original share to be at least their initial payment. Suppose they can avoid the balance in full. To keep a later departure from being cheaper, limit each group’s original total to its later outside cost **plus** its members’ initial payments. Apply these limits alongside the original ones in §4.3. Where the same terms must work under several possible outcomes, keep the limits for all of them.

**How much would have to be committed early?** For a proposed division, subtract the group’s later outside cost from its original total charge. At least that much must already be unavoidable for that group. Try to cover those requirements together within what the members can pay and agree to commit. Include the cost of paying early if it matters. A schedule that takes away a promised choice is a different offer.

**What if we can revise the charges?** Who has the right to set them? What could the party setting the charges learn in time, including by asking others? Take finitely many possible outcomes and suppose we want a guarantee at both decisions in every outcome. Start with comparable amounts and the free sharing of savings in §4.2. Keep the bill, outside offers, rights and sources of information in each outcome fixed while varying the charges.

Choose nonnegative initial payments once, payable on joining and beyond recovery. Suppose a single decision maker can set the remaining charges. Treat everything available to them at that choice as one report. Include what silence would tell them. Use what access and the reporting rules establish. For this calculation the same reports must remain possible in each outcome as we vary the charges. Who would still find it worth checking or reporting the facts if a report changed their bill? If that changes, derive the reports afresh under each proposal, or seek a source independent of those charges. A reply need not reveal the underlying outcome (§4.1 and ECO.5). For each report, retain all outcomes that could produce it. To use the finite calculation in §4.3, group reports with the same possible outcomes when they also impose the same limits and permit the same choices. One feasible response then serves each report in the group if no other condition links those responses. Check that only finitely many different cases remain before using the finite procedure. For each possible report set one further nonnegative charge per member, avoidable in full on departure. Use those charges in every outcome that can give that report. In each outcome require the initial and further payments together to cover the bill exactly. Keep all agreed limits, including any charges already promised and the funding needed up front.

- For each group able to order separately at the start, limit its combined initial and further payments to the cost of that alternative.
- For each group able to leave later, limit its further payments to the cost of leaving then.

Solve all these conditions together as in §4.3. A solution tells you what to ask for now and how to respond to each report. Conversely, a guarantee on these terms must meet every limit. A division that works at the later decision may leave no acceptable way to collect the initial payments (§5). Only a conflict that excludes all the permitted schedules rules out agreement. If participants judge entry by expected costs, use their expectations and treatment of risk instead.

For whole units, decide again which exits we are trying to rule out (§4.3). If the test is a strict gain for every member and whole units are the only restriction on transfers, add *k* − 1 to the outside cost for a group of *k* at the decision in question. Apply the limit to what the group can still avoid paying then. For fixed shares, subtract the later limit from the original group charge to find how much must already be unavoidable, taking zero if the difference is negative. For revisable charges, impose the corresponding limit at each decision and solve for one schedule in whole units.

**Who else can decide?** If decisions are distributed, [link each participant’s choices](../../sections/09-part-c---kernel-extension-specifications/80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) wherever that participant cannot tell the outcomes apart in time. Test the resulting choices together. When someone must remain free to choose, cover [every combination the parties may choose together](../management-dpf-suite/str/34-str-16---construct-a-feasible-portfolio-with-shared-or-branc.md#str16441---what-can-each-branch-change-on-its-own).

If a refund depends on who leaves together, calculate the amount the group escapes under that clause. It may no longer be the sum of separately avoidable charges. If different terms change who could leave, what they could use or how others would respond, rebuild the affected comparisons. A comparison against leaving immediately can miss a cheaper course that starts by joining and taking the preparation.

#### ECO.11:4.5 - Revise the proposal

If a particular division fails, which members could bear more without making another exit cheaper? Try a new division under all the limits. If the bill itself cannot be recovered, use the conflicting limits to locate what needs to change. Trace the bill to the preparation or service it pays for. Where several members need the same work, check whether doing it once for them would reduce the bill. Follow the use of the service beyond the group to find others who might benefit enough to contribute. Check what they could offer and on what terms. What rights and capabilities must participants keep even if that makes departure easier? Recalculate what the parties could do under the revised terms.

Return the proposal, the reason no permitted division works or the unresolved alternative that could change the answer. Establish separately who accepts, who can pay and what makes the terms effective. If some could leave, can those remaining still meet their commitments?

### ECO.11:5 - Archetypal Grounding

**Three workshops share a training programme.** In this illustration the same training by the same date costs 80 for one workshop, 100 for any pair and 160 for all three. Any group can order elsewhere and divide its bill freely. A pair and a single workshop would spend 180. Yet no division of 160 works. Apply §4.3 and add the three pair limits. They count each workshop twice, so twice the bill would have to fit within 300. Twice 160 is 320. Even charging every workshop less than 80 cannot close the gap.

If the supplier cuts the joint price to 150 without changing the other prices, contributions of 50 each meet all the limits for an immediate separate order. Under §4.3 each workshop must cover at least 150 − 100 = 50, so this is the only division. Each workshop could initially avoid all 50 by leaving. Now each pays 20 irrevocably towards preparation. The remaining charge of 30 each can be avoided in full by leaving. Suppose the least outside cost is still 80 for any one workshop and 100 for any pair. At 30 each, staying still costs less. If the workshops can reuse the preparation outside, suppose the cheapest attainable alternatives cost 45 for any one workshop and 50 for any pair. Assume that obtaining the same results elsewhere would cost all three together at least 150 initially and at least 90 after preparation, whether each pays 20 or 25 in advance.

With reuse, staying at 30 still beats buying alone at 45. Each pair could avoid 60 and buy for 50. Before preparation the pair could avoid 100 and would pay 100 elsewhere, a margin of zero (§4.4). The fall in avoidable payments adds 40 and the fall in outside cost takes away 50, leaving −10. Even redistributing the remaining 90 cannot work. The three pair limits now allow at most 75 in total. At 25 each for the remaining work, no group has a cheaper exit. This raises 75. Who else might pay the missing 15, and would those terms change anyone’s alternatives?

Could the workshops have arranged it without an outside contribution? To prevent a cheaper exit both initially and after reuse, with the original shares fixed at 50 each and all later payments avoidable, every pair would have to commit at least 50 between them before receiving the preparation. Adding again gives a lower limit of 75 on the total committed early. With 25 each up front and 25 each later, any pair could avoid 50 by leaving and would have to pay 50 elsewhere. A single workshop could avoid 25 and would pay 45. All three could avoid 150 at entry and 75 after paying the advance. Neither exceeds their corresponding outside cost. This requires that the workshops can and will commit that much, their rights and quotes persist and paying early has no extra cost. Neither this nor the previous calculation tells us whether a workshop would leave on a tie.

**Could both members of a pair pay less if they saved just one unit?** Change the outside price for two workshops to 59. Each can avoid paying 30. If payments and transfers must be in whole units, the two members need at least two units of saving for both to gain. Dividing 59 into 29 and 30 benefits only one workshop. A joint purchase would be cheaper. Yet the 60 they can avoid paying just meets the limit of 59 + 2 − 1 for preventing a strict gain for both (§§4.3–4). With divisible payments, 29.5 each works (§4.2).

**What could go wrong if we divided the later bill first?** Two workshops need to cover 10 and would each pay 1 up front. Separate offers of 4 for the first and 10 for the second expire before the next decision. At that point each could buy separately for 8. Suppose these are the only alternatives and payments are comparable throughout. Later charges of 7 and 1 beat both later offers. But the first workshop would have paid 8 in all for a result available from the start at 4. It can pay at most 3 after its first payment. Collecting 3 and 5 later meets both sets of limits. The same proposal must survive both comparisons (§4.4).

### ECO.11:6 - Bias-Annotation

People negotiating the joint order may know little about what smaller groups could arrange. Those arguing for separation may leave out the work others now perform for them. Ask who could supply that work on the terms used in each calculation.

### ECO.11:7 - Conformance Checklist

Which groups could obtain the promised results elsewhere, on what terms and at which decisions? What can their members actually redistribute? Does one attainable proposal cover the bill and all the required comparisons? For an impossibility claim, what excludes every permitted division? What could change after payment?

### ECO.11:8 - Common Anti-Patterns and How to Avoid Them

- **Every member saves, so the agreement will hold.** Try members who can leave together.
- **The charge is the saving.** Identify what would still be payable on departure.
- **Calling the division fair because no exit is cheaper.** Return to the parties’ grounds for sharing benefits and burdens.

### ECO.11:9 - Consequences

The parties may find several divisions, or a limit on what they can recover from participants. An arrangement that passes the cost comparison can still fail through a late payment, loss of control or refusal to participate.

### ECO.11:10 - Architectural Rationale

Accounting can assign the entire cost while leaving the price of departure open. Conversely, even with every alternative priced, choosing a single set of contributions requires comparing overlapping groups. A change in the rights to earlier work affects both the alternatives and the terms that could support the next undertaking.

### ECO.11:11 - SoTA-Echoing

[Caprara and Letchford, §1, equations (1)–(3)](https://www.lancaster.ac.uk/staff/letchfoa/articles/2010-cost-shares.pdf#page=2) give the cost sharing game with transferable utility. The *core* consists of the divisions that meet all coalition limits (1) and cover the bill exactly (2). With the coalition limits in place, (3) maximises the amount recoverable, as in the calculation of 75 for the remaining work in §5. Section 4.3 requires nonnegative charges and constructs a division by [Fourier–Motzkin elimination](https://simons.berkeley.edu/sites/default/files/docs/17492/erikaabrahamtfcsjointslides.pdf#page=41).

[Lehrer and Scarsini](https://arxiv.org/abs/1203.2832) study departures that change future opportunities. Section 4.4 compares the payments and alternatives at specified decisions. It leaves open whether a departing group would itself remain together. [Bimonte, Senatore and Tramontano, §1](https://link.springer.com/article/10.1007/s10479-024-06192-1) explain why the actions of those outside a group can change what it can secure. Revisit the assumed outside cost when those actions matter.

### ECO.11:12 - Relations

Use [MA.3](../management-dpf-suite/ma/10-ma-3---assign-shared-costs-for-the-stated-use.md#ma343---make-a-necessary-convention-explicit) for the assignment of shared costs. ECO.3 develops other exchanges. ECO.5 covers private information and incentives to perform, ECO.6 the alternatives after dedicated investment and ECO.7 continued access to shared means. Return the required contributions and rights to [the portfolio decision](../management-dpf-suite/str/34-str-16---construct-a-feasible-portfolio-with-shared-or-branc.md#str16441---what-can-each-branch-change-on-its-own).

### ECO.11:End
