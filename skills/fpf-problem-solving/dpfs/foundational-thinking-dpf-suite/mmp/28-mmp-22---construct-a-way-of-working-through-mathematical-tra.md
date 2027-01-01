## MMP.22 - Construct a Way of Working through Mathematical Transformation

> **Status:** Stable

> **Type:** Method pattern
>
> **Normativity:** Normative within the stated use

### MMP.22:1 - Problem frame

Use this pattern to find a different way of doing recurring work by transforming its mathematical description, or to try a transformation you already have in mind. Factoring a repeated operation may let several contributions share preparation. Changing a decision rule may avoid unnecessary work. Replacing an operation by a different construction may make a previously unavailable result obtainable.

Begin with the working difficulty, the contribution you need and what makes it hard to obtain. Where could you split the calculation, share an operation or use another one (§4.2)? Recover what the mathematical objects describe in the work. Derive the changed construction, then turn its operations and conditions into a candidate way of working.

The result is a candidate with a stated practical change, its mathematical grounds and the conditions still needed in the work. A useful result can also be a changed description of the existing method, or a reason that the proposed transformation cannot supply the desired improvement. Such a conclusion can finish the present question.

This method designs through a mathematical model. C.39.RQ supplies criteria for this use, C.32.MWA.PP and MMP.21 compare arrangements, and B.1.5.CM distinguishes a proposed way of working from a Method whose relations obtain. The mathematics is supplied by MATH or the relevant mathematical practice. The additional work here is to construct a practicable change from that mathematical result.

The reader needs an account of the work and enough mathematics to interpret the chosen transformation, or a collaborator who can explain its assumptions and consequence. Use mathematics that expresses the needed dependency; a small equation can be sufficient.

Use an already suitable method without deriving another. When the candidates are already constructed, compare them through C.32.MWA.PP. When only one execution's dates or assignments change under an unchanged rule, the result belongs to planning that Work; it does not yet establish a changed reusable method.

### MMP.22:2 - Problem

A transformed mathematical description can look like an improved method while omitting the action that would realize it. Conversely, a useful transformation may remain an equation because nobody reconstructs the resulting work.

A mathematical argument about preservation has a chosen scope. Two constructions may produce the same final value while requiring different information, changing intermediate results or using the same resource at incompatible times. A mathematical improvement can also depend on a preparation, capability or permission the performers do not have.

The method engineer must recover the proposed working change and determine which conclusions follow from the mathematics, which depend on its correspondence to the work, and which remain unresolved.

### MMP.22:3 - Forces

| Force | Tension |
| --- | --- |
| Mathematical freedom and working constraints | A mathematically valid transformation of an expression may require an unavailable operation or a prohibited change of order. |
| Preserved result and changed means | Output agreement can coexist with different effort, intermediate access or failure behavior. |
| Reuse and independence | Sharing a contribution saves work but can introduce a common failure or stale information. |
| General rule and particular execution | A new reusable procedure differs from moving one task in a schedule. |
| Formal derivation and situated judgement | Mathematics exposes a consequence under assumptions; actual feasibility needs its own grounds. |
| Further assurance and useful completion | A conditional design can answer the current question without an obligatory trial. |

### MMP.22:4 - Solution

*What would we like to change? → What choice or result must survive? → Which operations can we transform together? → What would each performer then do, retain or send? → What changes for the recipient, and at whose expense?*

MATH.17 and MATH.18 supply the transformation of an operation and its preservation or recovery relation. MMP.10 supplies a constraint formulation where one is needed, and MMP.18 helps represent shared contributions and their dependence. The construction here returns from those mathematical results to a reusable working rule. Recover what performers now do, which intermediate contributions remain necessary, and which new inputs, capabilities or support make the change obtainable. Use a supplied correct transformation directly. An equal expression alone is not the changed work.

Relate the existing way of working to its mathematical account. Transform that account, then reconstruct the proposed working operations and their conditions. Establish the claimed mathematical consequence and the correspondence needed to use it. Return the candidate at the strength those grounds support.

#### MMP.22:4.1 - Choose the working change and what must survive it

State the gain sought. If the step to change is still open, trace the desired result back to an operation whose output or cost limits what can be achieved (§4.2). Try changing what that step supplies and trace the consequences for later operations. Compare what they rely on with any promises made. Identify which outcomes must stay the same, which limits apply and where you may offer a different result. A change in one can affect how you test the others.

Identify which performances must constitute the commissioned work, which results can come from elsewhere and what must be available before the end. Which judgements must be independent? Two assessors may each judge the same supplied record if they must form their own conclusions but may share the evidence. For independent observations, establish what has to be independent and why. Trace how each reading is produced. Could shared preparation, equipment or judgement introduce the same error into both? If the calculation relies on statistically independent errors, check the grounds for that assumption too. Repeating a reading can reduce random variation in an average while leaving a shared bias intact. Recover the source of each observation before treating a repeated result as a separate observation (§5.1).

Recover the allowed variation. The method may permit a different order or performer while requiring an independent second observation. A proposed change of that requirement is a separate decision under C.39.RQ; omitting it from the model does not amend it.

#### MMP.22:4.2 - Recover the mathematical operations and their working meaning

If you know which operation you cannot perform or want to avoid, start there. For a new capability, work back from the result or choice you want to offer. Try to obtain it with the available inputs and means to find the first missing operation. For a proposed transformation, locate the operations it changes. Follow each use of each affected result. What must that use be able to distinguish? Recover each operation's input, result and relevant state, including information available when it is performed. If an operation alters its input or the surroundings, include that effect in the account used for the transformation.

**What could replace the operation?** Split it where the result of one step can serve several uses. Try computing a common part once and completing the calculation separately for each use. If the part is itself hard to obtain, compose it with the steps that use it. Can you derive their results directly? For a proposed substitute, try two inputs that give the same substitute value. If a use needs different answers and has no other way to distinguish them, restore the missing distinction. For an exact answer, establish that it is determined by the values available at each use. If several actions would do, [which one still works given only those values](../../../sections/11-part-e---the-fpf-constitution-and-authoring-guides/57-e-18-1---p2w-problem-to-work-carry-through.md#e18142---positive-carry-through-one-executable-first-use)? Derive the rule and check that all the uses can be served together (§4.4).

Try other combinations of steps whose inputs and outputs fit (MATH.17). Before dropping a variant as equivalent, check what the comparison preserves (MATH.18, MMP.21). Copying a value can differ from obtaining a second observation. Commuting two pure functions can differ from interchanging actions on a shared object. Parallel branches in a mathematical representation do not provide two available performers.

Choose a richer account only when the omitted distinction can change the candidate or its use. A deterministic function can be sufficient for transforming a fixed-data calculation. Stochastic observations need their dependence; shared-state actions need their effects.

#### MMP.22:4.3 - Perform the transformation and derive its scope

Apply the mathematical construction with its conditions. A transformation may preserve an answer, establish a one-way refinement, give a bounded approximation or construct a new family of operations. State which of these conclusions is obtained.

For a preservation claim, compare the original and transformed constructions over the admitted inputs. If R extracts the required result from a construction's outcome, the condition may be:

~~~
R(new(x)) = R(old(x)) for every admitted x.
~~~

The equality covers that result. Include intermediate responses, errors and resource interactions where they matter. Where the new rule has to guide actual work, construct a way to act using what each performer can know in time. Check that the rule can be followed on every input in scope. For a guarantee of success on every occasion, check every behaviour it allows. For a limit on risk, evaluate the rule under the law or bounds that the claim covers (MMP.21 §4.1). Check separately any instruction to perform a particular step. To claim that it narrows the choice, check something further. On the same inputs the old rule must have allowed every behaviour the new rule allows. For strict narrowing find a possibility that was lost. For an extension reverse the inclusion and identify what was gained. Compare whole courses of action when earlier choices constrain later ones. For approximation derive the error bound over the required range.

**When is the choice of a rule fixed?** Suppose each setting determines a function of the input. To claim that the new family allows only functions already available, take any new setting. For each input find the old settings that give the same required result. One old setting must work across **all** those inputs. It exists exactly when these sets intersect. Any matching function supplies such a setting, and any setting in the intersection gives the required function. Test every new setting this way. Once inclusion holds, an old function with no new match proves strict narrowing (§5.1).

If the setting can depend on advance information, repeat the intersection within each group of inputs the performer must treat alike. If one implementation must translate settings, check that it can actually select and install each match in time. Reuse of the same setting across several operations requires their conditions together. Separate matches at successive steps can be incompatible.

**When can a change of order save work?** At each point keep all outcomes consistent with the evidence so far. If none remain, resolve the conflict in the evidence or assumptions before using the model to decide the case. Otherwise stop when the required answer follows for all remaining outcomes and every separately required action and report has been secured. If a later answer cannot change the final decision but could still change a timely warning, include that warning in the required result (C.43 §4.1.1).

For a finite procedure with additive effort, take each step with a positive chance of being reached and multiply its expected cost conditional on reaching it by that probability. Sum over the steps. This works because an unperformed step contributes zero. Count a shared preparation once and include each repeated use at its actual cost. Recompute the probabilities and costs for the proposed order. A change in effort can leave elapsed time unchanged or increase it. For each possible course also determine what must be stored at once and what must pass between performers (§4.4). A smaller expected effort can still leave a method unusable at a peak.

For two checks that can run in either order at fixed costs `c_i` and `c_j`, compare the orders among cases reaching the pair. How often will the second check actually run? Let `q(j after i)` be that fraction when i goes first, and `q(i after j)` the corresponding fraction in the reverse order. Compare `c_i + q(j after i)*c_j` with `c_j + q(i after j)*c_i`. A known dependency can make a second result predictable. A separate requirement to perform the check can still make it necessary (§5.2).

Suppose both checks must pass, their outcomes do not depend on order and **in either order the second check runs exactly when the first passes**. Then those fractions are the pass probabilities `p_i` and `p_j` for the same incoming cases. Starting with i costs `c_i + p_i*c_j` on average. Comparing with the reverse gives `c_i*(1-p_j) <= c_j*(1-p_i)` for i first to cost no more. On the left is the cost of i saved when j goes first and rejects, weighted by the chance of that rejection. On the right is the corresponding saving from starting with i. This comparison requires no independence between the outcomes. A different prefix can change the relevant pass probabilities. Under this continuation rule, with positive costs put the greater conditional chance of rejection per unit of cost first. To extend that ordering to a whole list, check that swapping an adjacent inverted pair leaves the rest of the work unchanged and that one common ordering satisfies the pairwise comparisons after every permissible prefix. With free reordering, successive swaps then produce an order no more costly than any starting order. If the comparisons change, when must you choose? For an order fixed in advance, compare the total expected effort of the permitted orders on the same incoming cases. If you can choose later, compare the remaining work using the information you will then have (§5.2). Use one choice across cases you still cannot tell apart. You can minimize separately in each group when the choices are independent and their costs add. With a shared setting or preparation, compare the complete rules you can implement together, counting the cost of obtaining and retaining the information.

A familiar algebraic rule is usable when its assumptions fit. If a proposed rewrite fails, return the failed condition; do not present the transformed expression as a viable candidate. Consider another construction when a promising alternative remains.

#### MMP.22:4.4 - Construct the changed way of working

Start at a changed step in the calculation. Trace each input to its source. Who could make it available, with what means and authority? Follow the output to its next use. Try assigning the step to a performer with access to the inputs and time to deliver the result. If the same value serves two uses, check whether they may share one preparation. Where practical, compare preparing it at one user’s site or at a shared service with preparing it separately (§5.1). Repeat for the affected steps. Name the change to the reusable rule: what is obtained once or repeatedly, what information is retained, when a branch is selected, or how a contribution is allocated.

Recover the resulting dependencies. Shared preparation needs a usable result, access for its consumers and a rule for when that result ceases to apply. If you move a decision earlier, try making it with what the performer can tell by then. What can you settle across all cases that still look alike? What could you leave until the next reading? For instance, can you choose the form of command now and leave the setting open ([B.5.MPC.IC §4.2](../../../sections/08-part-b---trans-disciplinary-reasoning-cluster/28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic42---decide-when-the-form-of-command-may-change))? A removed operation may have supplied a useful intermediate result even if the final calculation no longer uses it. Before withdrawing a measurement, work back from the effect to the commands or settings actually available (B.5.MPC §4.3). For each condition still possible without that reading, which commands meet the limits in every allowed execution? What can the operator set or send in time to obtain one of those commands? Group the conditions by what the operator can tell at the time of choice. Within each group keep the choices that work throughout it. One setting may do this even when it means different commands in those conditions. If the form can be chosen later, check that the same preparation leaves every promised form available to whoever is entitled to choose. Check the other uses of the reading too, including intermediate checks and later changes the team must handle (§4.1 and B.5.MPC §4.8).

**What must be kept or sent?** For each use find when the result could arrive and still leave time to obtain access and check it. Can it arrive exactly at the limit? A schedule can work even if there is no latest permitted arrival. If the time of use is still open, try the plan across the possibilities the sender cannot yet distinguish. Locate every copy and when its holder can release it. Across overlapping intervals add the sizes held in each store. Include temporary copies during a handover. [Find the peak](../../../sections/09-part-c---kernel-extension-specifications/64-c-29-bb---construct-a-balance-across-a-boundary.md#c29bb43---combine-the-local-balances) and compare it with available space. Count how much must cross each connection, to whom and in how many transmissions, including repeats. Check when they can all pass. Compare keeping a result, sending it again and repeating the operation where needed. Repetition must still give the required result on the permitted inputs.

Compare the work saved with the extra work of storing, sending and checking under each rule. Identify who gains and whose load increases. Keep effort, peak storage, transferred amounts and completion time separate unless the use supplies a common comparison (§5.1).

Keep the Method question separate from surrounding changes. The candidate may require a tool, capability, permission or assignment; those are conditions for using it. Changing only such a condition can enable the same Method rather than create a new one. A.3.1 determines Method identity; B.1.5.CM constructs and qualifies a claimed Method whole.

Write the proposed rule in the language of the work, with the mathematical account available for deriving or revising it. Read the rule with the operations and conventions available to the engineer. From it derive what the performer would do differently, when and on what grounds. Compare that procedure with the transformation in §4.3. In particular, would the words let someone change a setting that has to stay fixed, or take away a choice the performer must retain? Restore how to make the choice wherever the procedure still depends on an unexplained formula.

#### MMP.22:4.5 - Compare the candidate and return what is supported

For a commissioned transformation, establish that the candidate supplies the required work and justify any claimed gain against its stated basis. For a recommendation among alternatives, compare the incumbent and the serious alternatives with the candidate under the same working requirements. If the change calls for a purchase, [what could we achieve by changing the method with the means already available](../../../sections/09-part-c---kernel-extension-specifications/22-c-11-crc---configuration-relative-contribution-comparison.md#c11crc42---mathematical-and-model-routing-distinction)? Reuse a sufficient comparison of working arrangements from C.32.MWA.PP. Use MMP.21 where a mathematical comparison could change the choice or is itself required.

Separate the derived consequence from its working assumptions. A formula can establish the expected number of operations under a supplied distribution. It cannot by itself establish the distribution, actual preparation time or a performer's capability.

If earlier checks screened out cases, [work out which outcomes could be recorded](16-mmp-7---construct-a-probability-model-of-the-recorded-data.md#mmp743---obtain-the-law-for-what-was-actually-recorded). Which cases would reach the check in its new position? Some may have skipped it before, leaving their outcomes on that check unknown. If order leaves the outcomes unchanged, compare both orders under the same joint law using each order’s own continuation rule (§4.3). If doing one check changes what another would find, model that effect for each order on the same incoming population before comparing. [Bound the difference in expected effort](16-mmp-7---construct-a-probability-model-of-the-recorded-data.md#mmp744---connect-the-law-to-inference-and-prediction) over all laws consistent with the recording procedure and available evidence. Allow for sampling uncertainty when the records are a sample. For each law, cancel any finite contribution to expected effort that is the same in both orders. A check may cost the same each time it runs yet contribute more in the order that calls for it more often (§4.3). If the bound settles which order costs no more throughout, the comparison can stop there. Calculate the two totals when the work also requires them. If the answer depends on the missing outcomes, identify which information could settle the choice.

Choose further work through C.11.DUA. An existing result may support retaining the incumbent, adopting a bounded change where authorized, or keeping a conditional candidate for later use. When a trial can change the decision enough to warrant its cost, A.3.1.WT and A.3.1.FT supply the appropriate trial and fit judgement. A.3.1.MI handles a selected introduction.

A.3.1.MV preserves the candidate and its consequential changes when later comparison needs that lineage.

Reopen the affected transformation when an input, dependency, required result or realization condition changes. Retain the parts of the argument and the work that the change leaves valid.

### MMP.22:5 - Archetypal Grounding

These constructed cases demonstrate changes to reusable procedures. Their numerical assumptions are supplied for the calculation; using the candidates in a project requires the corresponding working facts.

#### MMP.22:5.1 - Share preparation while preserving the receiving results

Two engineering analyses use the same fixed set of measurements. Each first converts the source into a common unit and coordinate convention, then derives its own result. Let f be the deterministic conversion, g the first analysis and h the second. The required pair is:

~~~
old(x) = (g(f(x)), h(f(x))).
~~~

The transformation obtains y=f(x) once and distributes that unchanged value:

~~~
new(x) = let y=f(x) in (g(y), h(y)).
~~~

The required results agree for every admitted x when the same conversion and input apply and neither consumer changes y. The proposed working rule is to prepare one shared converted dataset for this pair of analyses, identify the input and conversion used, and let both consumers read that result.

Suppose the conversion offers two settings and we must choose one for the whole batch (§4.3). Can a replacement reproduce every old conversion? Suppose a later request requires the converted field itself. Keep just one binary field. The old settings copy the bit or reverse it. The new settings give a constant zero or a constant one. On either input both families can return either value. But for constant zero the old setting must copy at zero and reverse at one. No single old setting does both. Neither new setting can copy both inputs either. The families are incomparable for a setting fixed in advance. If a performer sees the bit and can reset freely for every item, the two families offer the same outputs item by item.

Suppose conversion takes 12 minutes, the two analyses take 3 and 5 minutes, and preparing access to the shared result takes 1 minute. Summed effort changes from 12+3+12+5=32 minutes to 12+1+3+5=21 minutes under those assumptions. The total effort alone does not determine the completion time when the operations can overlap.

Now put the analyses at different sites. Both already hold the raw data. A third site also holds the same raw data and can do the conversion. Count the storage and transfer of the converted results. In the old plan each can convert locally, store its own 8 MB result and discard it on finishing. Under the new rule the third site stores one 8 MB preparation and sends it separately to each analyst. Suppose it retains that copy until both analysts finish. Each analyst keeps the full copy until finishing. Both receive it before either finishes. At one point the three sites must hold 24 MB altogether, 8 MB at each. If the first analyst can extract what is needed and release the full copy before the second receives it, the three full copies need never coexist. Two messages carry 16 MB in total, excluding overhead. Can the third site hold its copy and deliver both messages in time? If each delivery adds six minutes of staff effort beyond the one for access, the new effort is 33 minutes, one more than before. We save effort exactly when the deliveries together cost less than eleven extra staff minutes (§4.4). Could one analyst prepare for both? If either site can send the result to the other in time on the same terms, a single 8 MB delivery costs six minutes. If the first analyst still needs the copy when the second receives it, the two hold 16 MB between them. The work takes 27 staff minutes.

Now suppose the second analysis receives corrected measurements. Identify what the correction can change in h(f(x)). If both versions yield the same prepared value, it can be shared. Even when the prepared values differ, h may provably use only an unchanged field. Reuse the result whose equivalence is established for this commission, or repeat the affected work. A request for a fresh execution requires that execution.

Suppose instead the work calls for two independent measurements of the same quantity. Copying the first reading does not take the second measurement. Which uncertainty matters? With independent errors of equal variance `s² > 0`, the error of the average has variance `(s² + s²)/4 = s²/2`. Averaging two copies leaves the original error, with variance `s²`. Yet if each error can be −1 or +1 and both can have the same sign, the worst absolute error of the average is 1 either way. The bound alone cannot tell us whether the change is permissible. Recover the dependence with MMP.18 and check the required work under §4.1.


#### MMP.22:5.2 - Change the order of checks without changing the required decision

An administrative procedure accepts a case if and only if checks A and B both pass. The checks do not change the case or each other's outcomes. Either may be performed first, and the procedure stops after the first failure. At first, passing either check leaves the other result open. A takes 6 minutes and passes 90% of cases; B takes 2 minutes and passes 50%. These are supplied proportions for the same incoming population, unaffected by check order. Times are fixed.

With A first, expected effort is 6+0.9\*2=7.8 minutes. With B first it is 2+0.5\*6=5 minutes. Both return the same acceptance decision for every case. The candidate rule is to do B first and run A only after B passes.

The comparison in §4.3 gives the same order directly. Doing B first avoids six minutes of A work on half the cases. Doing A first avoids two minutes of B work on only a tenth. Suppose earlier work also tells us which of two equally frequent classes the case belongs to. In one class A passes 98% and B 2%. In the other, A passes 82% and B 98%. All four combinations occur in each class. The overall pass rates are still 90% and 50%. In the first class B first costs 2.12 minutes on average, against 7.96 for A first. In the second class A first costs 7.64, against 7.88 for B first. If we can choose separately and switching costs nothing, we average 4.88 minutes. A single order chosen before we learn the class still costs at least 5. If finding out the class would add more than 0.12 minutes per incoming case on average, this saving alone would not pay for it.

Now require a report of every failed condition. Without a dependency that determines the other outcome, run both checks, taking 8 minutes. Set the two classes aside. Take a different population with the same overall pass rates. This time passing B guarantees passing A. Per hundred cases, 50 pass both checks, 40 pass only A and 10 pass neither. For the acceptance decision alone, B now suffices in two minutes. If B passes, both conditions hold. If it fails, reject. For the complete report, compare the orders. With A first, failure also implies failure of B. After a pass we still need B, giving `6 + 0.9*2 = 7.8` minutes. Now put B first. If B passes, neither condition failed. If B fails, run A to finish the list. With the given costs and proportions the complete report costs 2+0.5\*6=5 minutes on average. The original decision also took five minutes on average with B first, but A ran on the opposite branch. If the applicant also ordered both actual tests, their performance still takes 8 minutes. Keep the requested report and any separately required performances in the comparison.

If the requirement instead remains the first-failure decision but A supplies information needed to perform B, the proposed order is unavailable. Add the preparation that would make B independently executable and recompute its cost, or retain A first. A lower algebraic value is not a usable method while its required input is unavailable.

The changed reusable screening rule belongs to method design. Scheduling a particular person's A check on Tuesday under the unchanged rule would be a Work-planning result.

### MMP.22:6 - Bias-Annotation

Algebra makes repeated calculation easy to see, which can hide the distinct contributions of people, instruments and organizations. Recover whether repetition provides independence, learning, accountability or access before treating it as duplicate computation.

The small cases use fixed costs and simple outputs. In continuing work, feedback, queues and changing inputs can alter the comparison. Use the corresponding modeling and computational methods when those interactions change the selected transformation.

### MMP.22:7 - Conformance Checklist

The proposed transformation supports its stated use when:

- the working difficulty and desired change are recognizable;
- the mathematical operations have recoverable meanings in the work;
- the transformation's assumptions and retained or changed result are stated;
- the claimed gain follows under a supplied comparison basis;
- the candidate identifies the reusable rule and what each performer can do under it. Where designing the change was commissioned, the proposal explains the choices made in constructing the rule. An application of a supplied rule establishes the contribution it actually produces;
- the revised rule still supplies what other uses of each removed or moved step require,
- under the stated assumptions, the performer can choose each necessary setting in time with the information then available. The settings and other commitments can be met together, and simultaneous demands on each resource fit its capacity,
- the proposal distinguishes established conditions for carrying it out from those still to be met or checked, including access to information, capacity for copies and the capabilities of the performers,
- a derived model consequence is distinguished from an observed working consequence;
- a changed requirement or dependency has a usable return to the affected argument.

These conditions recognize a constructed candidate. Acceptance for a particular use follows from the evidence and decision appropriate to that use.

### MMP.22:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Failure | Repair |
| --- | --- | --- |
| Treat an equal expression as an implemented change | No performer has a different reusable rule | Trace a transformed operation from its inputs to its users. Identify who could do what differently on future occasions and what that would take (§4.4). If the work stays the same, report what the new description gives you. |
| Preserve only the final value | An early result, explanation or independent contribution can disappear | Follow every use of the steps you would change. Check what must reach whom and by when, including grounds for an explanation and any work someone must perform independently (§§4.1–4.2). |
| Remove a repeated operation without recovering its role | Shared failure or stale input replaces an independent or updated contribution | Trace what each repetition contributes (§4.1). Check whether the users may share its result, need fresh evidence or must each reach their own judgement. Retain any required performance even if its outcome is known (§4.3). |
| Read a parallel expression as available capacity | The candidate assumes resources that cannot perform the work together | From the steps in each branch, find who could perform them, with what resources and for how long (§4.4). Try assignments and orders that fit the available times. If demands conflict, could you separate the step that needs the shared resource? Check combined loads, deadlines and costs (MMP.21 §§4.3–4.5). |
| Choose a smaller model cost with missing inputs | The preferred ordering cannot be performed | Recover the prerequisite and recompute the alternative |
| Demand a new trial for every conditional design | Further evidence can cost more than it changes the decision | Use C.11.DUA and return the supported candidate or incumbent |

### MMP.22:9 - Consequences

Mathematical reasoning can produce a new method candidate. When a transformation fails, the failed condition identifies what would have to change.

The method can reduce repeated work, change information timing or expose an unavailable operation. It may also require new support or transfer burden to another participant. A transformed rule becomes useful only at the scope where its correspondence and realization conditions hold.

A candidate can redistribute operations among performers. The mathematical construction exposes the required contribution; capability and authority still determine who can provide it.

### MMP.22:10 - Architectural Rationale

Methods are the subject of this design activity. Mathematical operations supply a studied way to represent, transform and reason about them. A working operation and its mathematical representation therefore remain connected without becoming the same object.

The construction has two returns that must remain distinguishable. A mathematical transformation can improve the description or computation of an existing method. It can also suggest changed working operations. Reconstructing those operations, dependencies and conditions is what turns the latter into a method candidate.

Use MMP.21 to derive consequences of proposed arrangements. Use this pattern to turn a mathematical transformation into a candidate working rule. MATH retains the mathematical constructions; C.39.RQ supplies criteria for this use, C.32.MWA.PP compares practical arrangements, and A.3.1.MV preserves a consequential variant and its evidence.

### MMP.22:11 - SoTA-Echoing

**Where can we reuse a known way of working?** We **adapt** [Ralytė and Rolland’s assembly method, §§3–4](https://cui.unige.ch/~ralyte/publications/CAISE01%28Ralyte-Rolland%29.pdf#page=5). The authors select method chunks for the project and check the coverage of the assembled method. Here select each contribution for what it would supply to the work. Try the combination with the inputs and help each performer would have. Check both what reaches the recipient and which steps the performers must carry out themselves (§§4.1, 4.4). If direct assembly suffices, stop there.

**Can we move a check forward?** We **adapt** Reijers and Limam Mansar’s [comparison of redesign practices, §§4.3.1–4.3.3](https://hreijers.win.tue.nl/H.A.%20Reijers%20Bestanden/BPRpractices.pdf). The rejection chance per unit of effort guides the pairwise choice. In §4.3 use the chances after the actual earlier work and derive when the rule orders a list. First establish when the second check must run in each order. Change the required report or the inputs and the cheaper order may no longer suffice (§5.2).

**Which family of rules remains?** **Adapt** [Khatri and colleagues, *On the Anatomy of Attention*, v2, Definition 3.1 and Appendix A.2](https://arxiv.org/pdf/2407.02423v2). In [§5](https://arxiv.org/pdf/2407.02423v2#page=8) the authors combine operations for preparing and applying attention, limit the diagrams considered and use two rewrites to remove redundant variants before training. Section 4.2 uses that way of generating alternatives. A rewrite that saves a step can also remove an observation we need (§5.1). Filling an open operation can restrict the functions expressible by the whole. For an actual family, §4.3 checks a single setting across the inputs to which it must apply. Pointwise agreement on available outputs misses that restriction (§5.1). Check any shared settings explicitly (Remark A.32). Neither formal specialisation nor equality proves equal training, learned parameters or performance on another task.

**Which savings reach the user?** We **adopt** the distinction between volume moved and message count from [Ballard and colleagues, *Minimizing Communication in Linear Algebra*](https://arxiv.org/abs/0905.2485). Their lower bounds depend on the computation model. In §4.4 trace the copies and their lifetimes under the proposed working rule. We **adapt** the resource and timing questions in [Dijkman, *Business Process Optimization* (2025)](https://research.tue.nl/en/publications/business-process-optimization/) to the choice between storing, sending and recomputing. Combining these checks with §4.3 can rule out a change that saves operations (§5.1).

The serious alternative is to adapt a familiar method directly or use a redesign heuristic without a mathematical model. Keep that cheaper route when it settles the consequence. Mathematical construction earns its effort when it exposes a consequential dependency, establishes a useful preserved result or produces a candidate otherwise difficult to obtain. A new source or technique reopens this choice when it changes those possibilities under the working conditions.

### MMP.22:12 - Relations

- **MMP.10** supplies a constraint formulation and its answer interpretation; **MMP.18** supplies a joint model when component exchange or shared dependence is unresolved. Reuse either result within its scope.
- **C.39.RQ** supplies criteria for this use and appraises a disputed criterion.
- **C.32.MWA.PP** compares arrangements; **MMP.21** constructs and interprets their mathematical comparison.
- **B.1.5.CM** distinguishes a candidate account from obtaining Method relations.
- **MATH.17** constructs operations and transformations of them; **MATH.18** compares accounts and preserved consequences.
- **C.29** supplies correspondence between a mathematical account and its subject. **C.29.1** transfers the consequence at the justified scope.
- **MMP.11** supplies a family for an unknown relation; **MMP.8** formulates information-dependent choices.
- **CMP.12** constructs transformations of computations, and **CMP.14** constructs interactions between them when those are the operations being changed.
- **A.3.1.WT and A.3.1.FT** supply a selected trial and fit judgement; **C.11.MV** evaluates worth, **A.3.1.MV** maintains consequential candidate lineage, and **A.3.1.MI** handles introduction.
- **C.11.DUA** chooses worthwhile further inquiry; the existing portfolio and improvement methods retain complementary candidates and their development.

### MMP.22:End
