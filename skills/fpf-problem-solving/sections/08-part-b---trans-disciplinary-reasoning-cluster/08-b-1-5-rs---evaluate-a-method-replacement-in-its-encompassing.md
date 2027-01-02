## B.1.5.RS - Evaluate a Method Replacement in Its Encompassing Uses

> **Type:** Method pattern
> **Status:** Stable

### B.1.5.RS:1 - Problem frame

Use this pattern when a constituent Method could be replaced, simplified or implemented differently and you need to know which encompassing uses remain possible. A faster check returns the same answer on familiar inputs but no longer exposes information another part needs. An error bound can preserve the order of well-separated options while leaving a value near a decision threshold unresolved. The same bound can settle a threshold when the entire interval falls on one side of it.

Start with the direction of replacement and the practical gain sought. Ask: **“What do the receiving wholes rely on, and does this candidate still supply it under their conditions?”**

Identify uses preserved, uses needing adaptation or restriction and those incompatible or unresolved. A compatibility judgement may suffice. Choosing and introducing a replacement can be a further assignment. A trial commissioned separately remains due on its agreed terms.

Find the receiving Methods by their construction rules (B.1.5 §4.1) and the actual uses in a job by B.1.5.EW §4.3. For a change confined to a description or diagram check how it represents its Method. For an entire standalone Method use the relevant fit and choice Methods.

### B.1.5.RS:2 - Problem

Local adequacy does not establish substitutability. The whole can depend on output meaning, intermediate interactions, order, timing, recoverability or resource demand that a local comparison omitted. A shared constituent can satisfy one whole and fail another.

The opposite failure is to demand that every internal detail remain identical. This prevents useful replacement even when the receiving work does not depend on that detail. The preservation question must come from the use.

### B.1.5.RS:3 - Forces

- A local gain can remove a contribution needed elsewhere.
- Several uses may require different guarantees from the same constituent.
- Simplification saves effort when its lost detail is irrelevant to the receiving action.
- Strong evidence can be expensive; a bounded argument or counterexample may already settle the next move.
- A common replacement can reduce maintenance, while separate variants can preserve otherwise incompatible uses.
- Method identity, description correspondence and performance evidence answer different questions.

### B.1.5.RS:4 - Solution

*What do we hope to gain by the change? Which methods use this operation, and which only need its result? What choice could change first? For each use, what may each participant choose? Will they be able to make that choice in time? Can one arrangement serve all those uses? Where does the replacement work as it stands, where would we need an adaptation and what would that cost?*

Compare the candidate against what the encompassing work needs, then carry the changed contribution through that work. State the direction and conditions of the result.

#### B.1.5.RS:4.1 - Name the proposed change

Identify the constituent and its candidate replacement. Locate the effect the change is meant to improve in the work of each intended beneficiary. Derive any minimum gain from what that person or system could then do, or use the target they give you. If the aim is simply to preserve a result, establish what would count as the same result in that use. State what changes in the operation, its inputs, outputs, interactions or realization.

Distinguish a proposal from a change already made. [What does the method allow](../05-part-a---kernel-architecture-cluster/21-a-3-1---u-method-reusable-way-of-doing-with-explicit-applica.md#a3147---semantic-identity-and-variants)? A clearer description can reveal an existing operation. A different implementation can fall within the variation it allows.

**Which method would change?** Suppose the proposed substitute is a different method. Does the [rule for combining the parts](06-b-1-5---gamma-method---order-sensitive-method-composition-an.md#b1541---recover-parts-before-composition) already admit both for this contribution? Choosing between them under that rule can preserve the encompassing method. If admitting the substitute requires a different rule, identify the resulting method anew. The same applies when the rule changes to exclude a previously admissible method. A supplier can withdraw an offer while the rule continues to allow that method. If the rule is unclear, leave that judgement open. When we only need a supplied result, a change in how the supplier obtains it can affect availability or fitness without changing our method. Check those effects too.

**Who gets to choose the submethod?** Find the choices the provider can narrow and the choices the caller retains. If the rule for the whole gives the caller the right to choose on each occasion, providing just one of several permitted methods can violate that rule. If only a separate agreement confers that right, the provider could follow the method and still break the agreement. For every choice that must stay open, trace what the provider would need to supply and work back to what they would have to prepare before learning the caller’s decision. Can one preparation support them all (§5.1)?

#### B.1.5.RS:4.2 - Recover the receiving wholes

Follow the change to each use in scope. An intermediate result can stay the same while its timing or explanation changes. Even for one use, trace effects on others through shared resources, commitments and interfaces.

For wider adoption, justify coverage. An interface rule guaranteeing every needed contribution may cover unnamed users. Where a gap matters, restrict adoption or establish the missing condition.

For each whole, recover:

- what it supplies or assumes at the constituent's entry;
- what result or interaction it needs from the constituent;
- timing, ordering, coordination and resource conditions that affect this use;
- what variation or loss it can tolerate.

Use plain statements or an existing interface or contract that lets you make the comparison.

#### B.1.5.RS:4.3 - Compare the contribution under those conditions

When could the replacement first change a choice? Start there, even if the only change so far is an estimate made during planning (C.43 §4.1.1). Follow the responses it could prompt, including any reservations and changes to what others will see. Compare what each arrangement could deliver under the same initial commitments. For a change during work, begin with the actual commitments still in force.

Use an available argument, calculation or counterexample when it settles the decision. One violation defeats a guarantee. A targeted trial may resolve a remaining question or show how to do the job in that case.

**Can a faster operation slow the job?** Suppose two operations run back to back and their only interaction is shared preparation. For each feasible pair subtract the preparation time saved from the sum of their separate times. With partner J fixed, replacing B by A takes no longer exactly when

`time(B) − time(A) ≥ saving(B,J) − saving(A,J)`.

Check feasibility for every required J. If the saving lost with any such partner is bounded by the gain in isolation, the time guarantee holds throughout (§5.3). If the only added delay is a wait before J, use each pair’s net saving, the setup time still saved after waiting minus the wait. If you can change the partner too, compare the attainable combinations (C.18 §4.4.3). [Compare the same two operations with different partners](../09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c1863---what-did-the-slower-test-leave-ready).

**Can we keep the way the recipient decides?** A replacement may tell the recipient enough to succeed and still cause a failure with the rule now in use. For one decision, suppose the reports can vary with the situation but the recipient’s rule does not affect which reports arrive. Group the cases possible after replacement by what the recipient can distinguish in time (C.27.RTA §4.3). Include what they remember and the timing or absence of an expected report. Which actions can the recipient take in time that work in every case in the group? An empty set rules out a guarantee. Otherwise check whether the recipient can implement one rule that makes a suitable choice in each group. This answers whether a way exists.

For a known rule, follow what it prescribes in each group. If several rules fit the record, keep each one whole. On an input missing from the record, allow every response still consistent with the implementation and the earlier observations, including a missed deadline or no response where possible. Check that at least one rule fits and that the alternatives cover the behaviour in question. For a guarantee without changing or identifying the rule, follow each one through the cases possible with it. One possible failure defeats that guarantee. Whether the actual recipient will fail may remain open. Different actions can all work. Conversely, picking a suitable action from one rule here and another there may silently design a new rule.

**Does receiving a report earlier always help?** For each possible finding trace when its report could reach the recipient under the old arrangement. Include silence at the moment of choice. Derive what each time alone could rule out. Repeat for the replacement and keep the combinations of time and content newly possible at that choice. Under the replacement, derive how the active rule treats each newly possible combination. A recipient free to change rules can still use an old distinction if the new information lets them recover it in time. An unchanged rule can respond to the new input in a way the earlier arrangement precluded (§5.4).

**What would we learn from another trial?** First compare the possible rules on the situations the replacement admits. If their implications differ, what decision still depends on which rule is active? The disagreement itself can already rule out relying on an unchanged procedure without further grounds. An adaptation below might work with every rule. If identifying the active rule still matters, look for an input on which the difference in action could be observed. What rules would each possible observation leave open? Can you use the answer in time? Inspect the procedure or earlier records first. Arrange a safe trial if required or if its expected value justifies it (§4.4). If the new setting also changes the recipient’s behaviour, establish what can carry over before using the old records.

**Can we adapt the input when we cannot inspect the rule?** Group the cases by what the adapter can tell apart in time. Include a missing report where possible. For each group try a signal the adapter is allowed and able to deliver in time throughout that group.

In each case follow that signal to the recipient. What else does the recipient know then from memory or independent observations? Take each rule possible in that case and derive what the recipient could do then, including a late or missing response. Keep the signal only if all those outcomes are acceptable for the receiving use in the cases where they occur.

The same signal may therefore work across cases in which the recipient must act differently. What distinguishes those cases for the recipient? When would they learn it? Recheck the signal if that information can arrive late (§5.4).

Can one adapter make a suitable choice in time for every group? Check constraints shared across groups and other uses of the same information. For a conversion meant to serve a whole class of jobs, see C.32.LCA §4.4.1.

If a request affects what arrives, follow each rule through the requests and responses it can produce. For later choices, carry forward the same rule, including how it learns or adapts (C.43 §4.3).

**When can we retain a specified alternative if reports arrive in a different order?** Take the alternatives still eligible for selection, the comparisons that exclude an alternative and the occasions on which selection is allowed. In choosing a parent for a further proposal, the alternatives are the candidate methods. Compare the orders of arrival under each service. Suppose a developer chooses which candidate methods to develop further after receiving k of n test reports. For each service assume the same eligible candidates, one report each, and allow exactly the orders respecting required precedence, without ties (B.1.4 §2.1). Establish that the requirements admit an order. Keep the preference between candidates fixed. Among candidates reported so far select all undominated ones, or the best under a total ranking with ties settled. For a particular parent X, identify every rival that beats X under that rule (C.18 §4.4).

Use the next three tests with **that fixed ranking**. In each, X is selected exactly when its report has arrived and no report of a rival that beats it has arrived. Only the order can vary (§5.5).

* **Possible at k?** Require X among the first k and exclude every such rival. Try exactly those requirements in B.1.4 §2.1. Even one rival can make selection impossible if its report must precede X’s.
* **Certain at k?** Let L be the latest position of X and F the earliest of any such rival, or n + 1 if none (B.1.4 §2.1). X is selected in every order exactly for `L ≤ k < F`. Outside those bounds some order leaves X out or lets a rival in.
* **Can we decide when to stop as reports arrive?** Suppose we can stop after any count from a through b (1 ≤ a ≤ b ≤ n), recognize X on receipt and keep every result in play. We need `L ≤ b` and `a < F`. Otherwise X can arrive too late or a rival by the first permitted stop. X must also precede each such rival in **arrival**. Otherwise some allowed order puts a rival before X. No stop in that order selects X. Together these conditions suffice. Stop as soon as at least a reports are in and X is present. No such rival can be present at a or arrive while we wait for X.

**What if the ranking could depend on arrival?** For a fixed count, take each feasible combination of order and findings. At the decision, can X be absent or any candidate present outrank it under the comparisons that then apply? Either possibility defeats the guarantee. Testing more combinations than can occur gives a sufficient test for preservation. A failure needs a feasible combination to establish a loss (§5.5).

**Could a different stopping rule preserve X?** Use the streams of reports and findings that can actually occur. Required precedences alone may admit too many (§5.5). Let one participant decide after each report from a through b. Suppose they remember what they have learned, know the count and can only stop or wait. Waiting allows the same stream of reports to continue. For each history they could observe at an allowed stop, ask whether stopping would select X in **every** situation still possible on that history. If someone else selects the parent, first fix how they respond to a stop. Apply that rule to what **they** can tell when they must choose. Include every response it leaves open.

Try stopping at the first such opportunity. Does every possible stream reach one by b? If so, this rule works. Otherwise, along a stream with none, any stop by b would also stop in a situation where X could be lost. An opportunity on each stream, identifiable only afterwards, would not suffice. If the participant sees the selection that would follow a stop, they can act the first time that selection includes X. If seeking more results can alter the stream, follow each request through its consequences (C.43 §4.3, C.27.RTA §4.4).

**Who can use the stop as a signal?** If we can choose both rules, take each possible stopping rule based on what the first participant can tell. Follow it through all possible streams. Group the resulting stops by what the selector can tell, including the time or count at the stop if available. Even different beginnings may look the same now. For each group, which permitted selections would keep X in every situation in it? If there is no common selection, try another stopping rule. Changing when the signal arrives may distinguish the situations (§5.5).

If the choices for different groups are independent, one such selection per group supplies the second rule. Otherwise find choices that also meet the shared conditions. This search covers every solution for finite histories and choices. Any successful pair uses one of the stopping rules and must give compatible responses on the groups that rule produces.

**Back to replacement.** With a fixed acceptance threshold, a candidate assessed in both arrangements keeps its verdict if its result stays on the same side under the stated equality rule. Early stopping can leave it unassessed. If arrival order can change the result, check that verdict too, even when the parent stays the same. Check the cost and authority to change the stopping rule (§§4.4–4.5), including any deadline in clock time. To try the other parent, restore the state before the first changed observation or choice (C.40 §4.8.3). If the parent was already lost there, go back to where it could still be kept or regenerated. Can the successor vary it and test the new child? Rescoring the old children leaves that open.

**How accurate must the replacement be?** Work back from the decision. For “strictly above a limit”, a lower bound above it establishes yes, an upper bound at or below it establishes no. For a strict ordering bound the **difference** under the same conditions. If the estimates have absolute error bounds `a` and `b`, subtracting can put the two errors in opposite directions. An estimated lead greater than `a + b` guarantees a positive lead. At equality a tie is still possible if the opposing extremes can occur together. A shared error can cancel. Where the bounds leave two decisions open, check which joint values are attainable before requiring a more expensive estimate (§5.2).

For each combination of uses allowed over time, check what each caller must get and when. Account for resources they draw on together. Even successive uses can exhaust a supply. Can one configuration serve them all? If an authorized participant must choose, what will they know before committing? For a single use, follow the dependencies it needs.

#### B.1.5.RS:4.4 - Classify the replacement by use

| Comparison result | What can follow |
| --- | --- |
| The needed contribution and conditions are preserved. | Report that the replacement is compatible with that use under the established conditions. |
| Preservation holds only under a narrower condition. | Identify the condition of compatibility and the uses requiring another solution. |
| An adapter or changed combination can restore the needed contribution. | Treat that adaptation as part of the candidate and check its burden and behavior. |
| A required contribution is lost. | Reject the replacement for that whole, seek an authorised change to what that whole must supply or how it can operate, or choose another candidate. |
| Information does not distinguish compatibility from failure. | State what the supplied evidence establishes and which condition would decide compatibility. Obtain any evidence required. Weigh further inquiry by what it could add to the finding or decision and what it would cost (C.11.DUA §4.2). |

This is a directed conclusion. Replacing A by B in one use does not show that A can replace B, that they are the same Method, or that B is preferable in all uses.

#### B.1.5.RS:4.5 - Adopt or retain alternatives

If you are commissioned to recommend or choose an alternative, compare the compatible options at the supported scope, including adaptation, learning, operation and maintenance costs. Separate variants can be worthwhile when their different strengths justify their cost. Return a commissioned recommendation to its intended recipient. For adoption, establish who may decide and whether an existing authorization already covers the replacement. A service acting under that authorization can introduce the change when its conditions hold.

For an ongoing operation, use its ordinary rules for introducing change and retaining continuity. If users may switch at different times, establish which combinations of versions and unfinished requests can arise. Follow what each side can send, accept and still do together, including with results in transit. Cover the permitted transitions with a common argument or by tracing the possible orders. If an order or a temporary connection is necessary, who can secure it (C.32 §4)? State the condition that would require reconsideration: changed inputs, another receiving whole, a tighter timing limit, lost support or a newly relevant result property.

Return the decision in the form its receiver needs. Where the conclusion is only recognition of a plausible substitute, say so. A claim of guaranteed preservation needs an argument appropriate to that claim. Use B.3 when a named assurance claim about its support is current; a local decision under uncertainty uses C.11 and C.11.DUA.

### B.1.5.RS:5 - Archetypal Grounding

#### B.1.5.RS:5.1 - Faster ordering in two encompassing uses

A team proposes replacing a stable sorting Method with a faster one that need not preserve the input order of equal keys.

One whole counts records at each key. Internal order among equal keys leaves those counts unchanged. Check the remaining input and performance conditions.

Another whole orders requests by arrival and then stably sorts by priority. The second sort must preserve arrival order at equal priority. One permitted reversal of two such requests with different arrival times defeats the guarantee. The implementation might pass every random benchmark.

Keep the stable sort or try one sort on a compound key. Compare priority first, breaking ties by position in the original arrival sequence. Given that sequence, this puts each request where the two sorts would put it. Using timestamps alone to break ties could leave the order of two equal-priority requests open if they share a timestamp. Does the encompassing method allow any way to produce the required order, or does it call for the two specified operations? In the latter case adopting the single sort would change the method even if every request kept the same position. Compare the cost of obtaining the positions as well as the cost of sorting.

Now suppose both implementations meet every result and timing requirement, including the time to obtain the positions. If both the method and the agreement leave the choice to the service, it may use the faster implementation throughout. If the agreement gives each caller the choice, withdrawing the two sorts breaks the agreement even if the ordered requests remain the same. To leave that choice open, can the service keep both implementations available and preserve the arrival sequence until the caller decides (§4.1)?

#### B.1.5.RS:5.2 - A bounded estimate and a threshold decision

A constituent estimates a quantity with absolute error at most 2. A receiving whole can establish a strict ordering between two alternatives when their estimated values differ by more than 4 and both estimates satisfy that bound.

Another whole must decide whether the quantity exceeds 100. At an estimate of 99 the error bound alone gives the enclosing interval [97, 101]. It leaves the decision open. A separate bound on admissible values may settle the threshold even without a more accurate estimate. At an estimate of 95, the same error bound puts the whole interval below 100 and can settle that decision.

The change from “estimate the quantity” to “support this decision” makes the scope of replacement explicit. The threshold is stipulated in this constructed example; the pattern does not supply a rule for choosing it. Return to §4.3 to decide how much accuracy the next use requires.

#### B.1.5.RS:5.3 - A quicker observation during coordinated work

Could snapshots replace continuous observation as a group responds to its leader? A snapshot can show the pose at the instant of capture. Establishing that the group held it throughout the interval requires further grounds.

Could a cue appear and its response window close between snapshots? For the proposed schedule, identify what the participant must decide at each opportunity, including whether to wait. Which possible courses could give the participant the same snapshots and timing information by then? What response, including any permitted wait, could still work in time on every one of those courses? If none works throughout, those observations alone cannot guarantee coordination. Two possible courses requiring incompatible responses suffice to show this, but even if every pair admits a response the whole group may admit none. Check that the participants can carry out their choices together (§4.3). A difference visible only after the window closes may still explain a failure. Check for synchronization or another timely source. Try a shorter interval or revise the sequence. Extending the cue can help only if a snapshot can still reveal it in time. For each replacement, check both what the participants could coordinate in time and what the observations would still establish about their performance (§4.3).

Suppose either way of observing the group gives the evidence needed. Recording snapshots saves one minute in isolation. But continuous recording leaves the camera ready for the next test, saving five minutes of setup there. With the tests back to back and no other change, switching to snapshots costs four minutes overall. If the next test uses another camera either way, the one-minute saving remains. Which test must follow (§4.3)?

#### B.1.5.RS:5.4 - Can a faster report spoil a correct decision?

For example, a print shop inspects every proof before ten. At ten the automatic controller must start the press if the current proof passed and hold it if it failed. It reads one input at that instant, either the current verdict or a blank. For each of the three possible inputs it always issues the same command, start or hold. Under the old delivery method every pass arrived before ten and every failure later. The logs show starts on passes and holds on blanks, with both inputs observed. Exactly two rules fit every entry. One starts on any verdict. The other starts only on a pass.

The proposed method delivers every verdict before ten. The controller could now decide by the verdict. Can the shop leave its rule unchanged? The new input is a timely failure. The first rule starts the press on that input, the second holds it. The record alone therefore gives no guarantee for the unchanged controller. If we need to know which rule is active, check its instructions or a record of its response to a timely failure. If still needed, supply that input in a rehearsal with the press disconnected and the same decision logic, and inspect the command. Another timely pass would leave both predictions intact.

Suppose instead that the shop can adapt the input but cannot inspect or test the controller. The input may stay blank when there is no permission to start. Pass a positive verdict through and leave the input blank on failure. Both rules now work. Keep the actual verdict and time in the inspection record. If the controller itself has to display every verdict as soon as it arrives, this adapter fails that second use.

Now allow either verdict to arrive late, with no earlier clue to the outcome. A blank would require a start in one case and a hold in the other. Even rewriting the rule could not guarantee both.

A successor who inherits only “all failed proofs were held” may repeat every recorded test without ever trying the new input. Preserve what the recipient could observe at commitment, what made other inputs impossible and what was learned later. When that earlier restriction changes, try to generate a case it used to exclude (C.40 §4.2).

**Must the adapter send different messages (§4.3)?** Suppose instead that the controller starts a check on receiving a completion notice and reads the verdict directly from the inspection record. One notice can serve both results if that record already holds the current verdict and the controller acts on it correctly. If the same notice and an empty record at ten are possible on both a pass and a failure, with no other clue, the notice alone cannot tell it which command to issue.

#### B.1.5.RS:5.5 - Which parent can we keep when the reports arrive in a different order?

A developer will use one candidate method as the parent of the next proposal. Rank four candidates A, B, C, D from best to worst. Choose after two reports. B must arrive before A and D, and C before A. B has two required successors, so it is certain by two. A has two required predecessors, so it cannot arrive before three. B wins.

Now remove just the requirement that B precede D. The latest B and earliest A now both have position three, in different orders. No fixed count guarantees B. In the order C, D, B, A the first two give C. In B, C, A, D the first three give A. Yet choosing at two if B is present and at three otherwise guarantees B. Since B still precedes A, we can stop as soon as B is present at an allowed count (§4.3).

Could two observers of the same stream have found C best at two and A best at three? No. If C won at two, C and D arrived first. B must then arrive before A, leaving A fourth. To check several claims about one stream, use B.1.4 §2.1.

**Could the stop itself guide a second participant (§4.3)?** Keep the ranking. Suppose only B, C, A, D and C, B, D, A can occur. The developer sees the names and may stop at two or three. Only a colleague can choose the parent. The colleague knows the two possible orders and sees the count at the stop, but has to choose by position without seeing the names or learning anything else about the order. As before, the choice must be the highest ranked candidate then present, and we want to keep B.

Stopping at two whenever B is present would always stop at two. B could be first or second. Instead stop at two if B came first, at three otherwise. In the second order A is still absent at three. The colleague takes the first report at two and the second at three. Now admit C, B, A, D as well. In this order and in B, C, A, D we must stop at two to keep B. No choice of position on that signal can work in both. The colleague needs another distinction or the team must change the arrangement.

**When does the order affect the ranking itself?** Consider three reports. X must precede B and always beats B. A beats X if it arrives last and loses to X otherwise. After two reports X must be present. If A is present then, it cannot be last and X beats it. X therefore wins at two. Treating an early A and its best result as independently available would have ruled out this guarantee (§4.3).

### B.1.5.RS:6 - Bias-Annotation

The participant proposing a replacement often sees its local saving more clearly than the costs borne by other users. Before choosing, trace what each use depends on and who bears any added cost. A demand to preserve everything can conceal the opposite bias: treating familiar implementation detail as necessary even when no receiving use depends on it.

### B.1.5.RS:7 - Conformance Checklist

- Are the constituent, candidate, replacement direction and intended gain clear?
- Does the comparison cover the receiving uses claimed, by their individual conditions or by a rule that applies throughout the proposed scope?
- Does the comparison carry the changed contribution through each affected use?
- If the recipient is to continue unchanged, what will the present rule do in cases the replacement makes possible?
- When one realization must serve several uses, does the design cover their permitted combinations and shared constraints over the promised interval?
- Does the conclusion preserve its conditions and evidence reach?
- Are adaptation costs and a reconsideration condition included where they change adoption?

### B.1.5.RS:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Repair |
| --- | --- |
| One matching output stands in for preserved behavior. | Recover the timing, interaction or property used by the whole and test that contribution. |
| Compatibility in one whole is exported to every user. | Separate receiving uses and restrict the conclusion accordingly. |
| Every implementation detail must remain unchanged. | Check what each use relies on, including choices the caller retains (§4.1). Where those remain possible, check which changes the Method and the agreement allow before adopting one (§4.5). |
| An adapter is omitted from the candidate's cost or failure analysis. | Include the adapter in the candidate arrangement and follow the combined behavior. |
| A successful trial becomes an unconditional guarantee. | State its supported scope and establish stronger claims only when required. |

### B.1.5.RS:9 - Consequences

Useful replacements can be adopted where they work without silently breaking other wholes. An incompatibility can also expose a better architecture: different variants, an explicit interface or a changed combination.

Cost depends on which uses differ. One argument can cover many uses if its bounds establish each required result.

### B.1.5.RS:10 - Architectural Rationale

Substitution is a relation to a receiving use. A constituent's attractive property does not establish that relation. Recovering the whole's dependence avoids both unrestricted replacement and unnecessary preservation of detail.

When the uses are understood, start directly from what each user has to receive, do or justify. Adapting a whole to accommodate the replacement changes the candidate.

### B.1.5.RS:11 - SoTA-Echoing

[Mazo, Compton, Cohen and Ames](https://arxiv.org/html/2409.14902v1) formulate compositional contracts for layered control systems. Their contribution supports checking what adjacent functions assume and supply, including their different signal and timing models. This pattern uses that conditional-composition idea beyond the paper's system class; its formal guarantees are not generalized.

Keep the change fixed and vary the receiving use. Which differences in the result could alter what the recipient can do? One allowed reversal can defeat an ordering guarantee and leave a count intact (§5.1). The same error bound can settle one comparison and leave another open (§5.2). These constructed contrasts require neither a formal contract for every constituent nor a numerical error bound for every comparison.

[D’Amour and colleagues](https://jmlr.org/papers/v23/20-1335.html) show how predictors with comparable test performance can behave differently in deployment. [El-Yaniv and Wiener, §2.3](https://jmlr.org/papers/volume13/el-yaniv12a/el-yaniv12a.pdf#page=5) describe disagreement among classifiers consistent with the observations. Section 4.3 uses that idea to choose a trial when several rules fit the record. For replacement the question is whether the actions that could follow each prediction still work for the recipient. Disagreement alone need cause no loss. The print example assumes a fixed controller with the stated inputs.

A local benchmark can reveal speed, cost and errors on tested inputs. For the scheduling and threshold uses an allowed reversal or an error bound can settle the question directly. For asynchronous search, [Harada, §3.2](https://arxiv.org/pdf/2107.12053#page=3) adjusts selection using search frequency. Section 4.3 instead asks which parents can or must be selected under a given arrival order constraint. It requires no distribution of evaluation times and predicts no frequency.

Use formal contracts where the constituent, interfaces and whole fit their assumptions. Elsewhere state the required inputs, interactions, results and permitted losses. Reopen the comparison if an overlooked interaction, shared realization, changed receiver or unsupported adaptation defeats it. Separate variants may serve where no common replacement works.

### B.1.5.RS:12 - Relations

- B.1.5 and A.3.1 define Method composition, identity and replacement-claim distinctions.
- B.1.5.EW recovers constituent and encompassing work when those connections are not yet understood.
- B.5.RA and B.5.RR reconstruct and revise the argument on which preservation depends.
- Use C.29 when a separate question about mathematical representation, result transfer or unsupported reliance remains in the comparison.
- C.30.LCA supplies control-specific conditions; C.30.ILC addresses resulting cross-scope architecture conflicts.
- C.11 and C.11.DUA govern the local decision and whether further investigation is useful.

### B.1.5.RS:End
