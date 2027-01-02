## C.39.RO - Turn a Construction into a Reusable Operation

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### C.39.RO:1 - Problem frame

Use this when a construction that worked once must serve a changed use or supply a step in another operation. You may be [correcting the result](116-c-39-ro---turn-a-construction-into-a-reusable-operation.md#c39ro43---construct-the-reusable-operation) on every run, regrouping activities when conflicts change, or trying to repeat a physical action that worked once. What could you build into the way you make it?

**First move.** Try the old construction on new material, in changed circumstances or for a different purpose. If you have no new case yet, vary an input the next user could supply. Follow the result into use. At the first shortfall, trace it back to a step that could supply what is missing. Work back from what the next step needs to the inputs or actions that could supply it. Which can the user still change? Group the uses that must share a choice, including those the user cannot tell apart in time. For each use cross out the choices that would fail there or come too late. Try one that remains for all the uses it must serve (§4.3). If it fails, try another. To rule them all out, show what defeats every available choice (§§4.3–4.5).

Develop just the missing operation. Give the next practitioner its inputs, how to obtain the result and when to rely on it. Give a formula, procedure or diagram the practitioner can use. Demonstrate a difficult step where that helps. Use an adequate operation as it stands.

Recover missing steps or reasons with B.5.RC and B.5.RA. For a method inferred from observed performances see A.3.1.MR. For formal U.Method and MethodDescription claims see A.3.1 and A.3.2 once the operation is clear.

### C.39.RO:2 - Problem

Repeating a past choice can fail on a new input. Varying everything can lose the relation that justified the choice. How do I recover the part that can vary, a way to choose it again and grounds for saying when no such choice can work?

### C.39.RO:3 - Forces

| Force | Tension |
| --- | --- |
| Reuse | Expose what can vary. Keep what makes the operation work. |
| Cost | One missing step may justify development before a whole library would. |
| Explanation | Short expressions travel easily. What must the recipient know to use one? |
| Grounds | A deduction and an empirical expectation warrant different uses. |
| Composition | The next practitioner needs the right input, with the meaning the operation depends on and in time to use it. |
| Revision | A failure can change the operation or the question and leave other uses intact. |

### C.39.RO:4 - Solution

*How did I get it? → What will vary? → How will I make that choice again? → Why will it work? → Where could it fail? → What can I keep, restrict or improve?*

#### C.39.RO:4.1 - Recover the useful construction

Try continuing with the old answer. Where could the next practitioner use it as it stands? They may need the same transformation on new material, an intermediate result or a way to adjust the construction. If the old answer suffices, stop. Otherwise trace the materials, operations and dependencies that produced what you need. Why did it serve? Recover hidden contributions with B.5.RC or the subject Method.

#### C.39.RO:4.2 - Separate case values from application conditions

What can the next user actually vary? Recover what each input denotes and how the practitioner obtains it. Take each value the old construction used. Who supplied it? If it followed from another value, keep the dependence and work out when to recalculate. If it was assumed, find the first step that would fail without it. Can the user establish it again, measure it or compensate for the change? Keep the conditions still needed, including common units and references, physical relations and permissions. Distinguish inputs outside the operation's scope from requests you can show to be infeasible.

#### C.39.RO:4.3 - Construct the reusable operation

* **Parameterise.** Recover the old rule where you can. Show the next practitioner which inputs it uses and how to obtain them (§4.2). If the value came from trial and error or you cannot establish how it was chosen, derive constraints on a replacement from what must be true after the step. Where several values work, recover what makes one preferable or leave the choice open.
* **Compose.** Prepare the inputs, perform the operation and interpret its result. Check meanings at the joins. Keep the order where it affects the result.
* **Replace.** When a step fails under variation, find another that gives its successor what it needs. Keep the steps whose conditions hold. Develop a missing step with C.39 or put theory to work with B.5.TU. What can you already get?

**I keep making the same correction. Where should I change the method?** Start with a correction you made or want to try. Trace the original result to the operation that produced it as far as you can (§4.2). Follow the original and corrected results into use. Try making the next decision, explaining it and revising it where the job calls for that. Look for the first difference that would affect the work, its timing, the grounds for a conclusion or the freedom to choose. Use those effects to identify what to improve and what each use still needs. Check which choices remain open under the applicable rules and commitments. Preserve the results and grounds that other uses still rely on.

1. Work back one operation. Try changing the inputs, the operation or both. For an input you cannot set directly, repeat at its source. Where could you or a supplier still change it in time? If you rely on a supplier, check what they could supply and when. Before counting on it, establish what secures delivery. Check any promises separately. If the input must stay fixed, try changing the operation that uses it. Can you still obtain the inputs together? Keep whole combinations where choices depend on each other. A different input and a different rule can give the same improvement. [What can you work out without trial?](../../library/reference/08-library-reference-7---how-the-language-makes-connected-work.md#libraryreference7333---which-way-of-thinking-should-i-learn) Where would you still want the old rule?
2. Follow each proposed change forward into **other uses of the same choice**. Try the revised result in each. Work back from any loss to find what would let that user continue. Where the change helps one user and hurts another, try a way to provide for both. When you combine proposals, check what each still obtains. A later revision may have overwritten an earlier one. Try the construction from the start, including the decisions about which steps to perform. Changing an input or a rule can make a previously unused step decisive.
3. Where uses can occur together, try them together. Include what each takes from or supplies to the others. Treat that combination as one case. For each case keep the choices you have established will work. Where the same choice must serve several cases, keep only choices that work in every one. If that intersection is empty, check for untried options, choices still in doubt and limits you may have set too tightly. Once you have ruled out every common choice, find a group of cases that cannot share one. For a finite list, try removing one case at a time. Leave it out of the argument if the rest still cannot share a choice. Can you tell the conflicting cases apart when you choose? Where you may choose separately, use the difference as a new input ([C.39.INV §4.3.1](106-c-39-inv---invent-a-method.md#c39inv431---how-could-i-make-the-difference-observable)). Regroup all the cases by what the new input lets you distinguish and try again. If you cannot use the difference, consider delaying the choice, separating the operations or keeping a local correction. If **no** permitted combination of inputs can produce what you need, [work out what a replacement must supply](106-c-39-inv---invent-a-method.md#c39inv441---what-would-a-new-operation-have-to-do).

**Which decisions can I reconstruct?** Compare the time and space needed to keep the inputs and intermediate results with the cost of obtaining them again. For a question about the original performance, establish that the same inputs, choices and conditions can be recovered. When you cannot repeat a choice or observation, preserve what the next correction will need before it disappears.

**What if I can get several proposals for the correction?** Before trying one, [can I combine the proposals](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394346---every-attempt-fails-somewhere-can-i-make-one-method-that-works)? Where several later steps need the same answer, can I keep it, use it twice and still rely on it? Count each production once if so. Otherwise work back from the final use and charge each call for the calls it makes. A short instruction can require much repeated work.

**Can partial corrections give one procedure?** Suppose you can correct every pair on a finite list of at least two uses. Suppose also that you have an operation that combines any three of the proposed or intermediate corrections so the result suits any use that at least two of them suit. What justifies that operation? If each use has a unique correct answer and each correction returns an answer, can you tell in time when two returns give the same answer for that use? If so, compare the three in pairs and return an answer that occurs at least twice whenever there is one. With three different answers, return any of them. No two were correct together on that use. If different answers can both work, justify the combination on those terms before relying on it. In a procedure that evaluates all branches, each call must yield an input to its successor even on uses it need not solve. Check this for intermediate combinations as well. A missing answer can stop execution before the two good ones help.

[Combine overlapping intervals](109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md#c39sms434---which-choices-can-we-put-together) to share intermediate results. Put the uses in any order. For each interval of three or more uses combine the corrections for all but its first use, all but its last, and the pair of ends. Each use has two supporting answers. If each call repeats the work, the first two calls reduce the length by only one. Instead divide the uses as evenly as possible into three groups. Omit a different group in each call. Again every use has two supporting answers, and each call takes at most two thirds of the uses rounded up. Stop at pairs. Omit a third call only if the first two already settle what to return and nothing else needs that call. If trying one proposal uses up material needed by the others, what can you settle before trying it? Check that the material and time allow the chosen execution.

**Could I just fix it at the end?** Try one way for the finisher to obtain information. Check what they can obtain together in time to act. Hold that information fixed, including any request they receive. Would one available repair serve all the beginnings still possible? If so, compare its repeated cost with changing the source. If no repair works throughout, try another way to obtain information, preserve what would distinguish the beginnings or intervene earlier. In either place the practitioner must be able to find a suitable repair and carry it out in time. [Can the next repair still be made separately?](102-c-37-mm---coordinate-related-models-for-use-and-handover.md#c37mm44---reopen-only-the-dependent-conclusions)

#### C.39.RO:4.4 - Explain what the operation supports

For a deduction leave the inputs variable. Follow the branches, premises, exceptions and conditions for finishing. A bound may settle both the result and its optimality for a given criterion (§5.1).

**Derive the choice and its limit together.** Suppose one setting c must approximate each of a finite nonempty set of values on the same scale. Let m and M be the extremes. For absolute error at most T ≥ 0, each value v requires v − T ≤ c ≤ v + T. The common interval runs from M − T to m + T. It exists exactly when T ≥ (M − m)/2. Thus the midpoint attains the least possible worst error if it is available. With restricted settings choose an available point nearest that midpoint if one exists. Moving either way adds the distance moved to the worse extreme error. With a nonempty set of available settings but no nearest one, every available choice can be improved. For a fixed tolerance, test for an available setting in the interval even then. For an additive effect subject to variation, [derive the permitted range of the contribution you control](106-c-39-inv---invent-a-method.md#c39inv431---how-could-i-make-the-difference-observable).

For an empirical expectation give the observations and conditions for repetition. A physical change can invalidate the application of a sound calculation. Supply the grounds the use requires and carry out any prescribed checks. For an optional proof, model or observation, weigh the expected gain for the conclusion or its use against the cost (C.11.DUA §4.2).

#### C.39.RO:4.5 - Examine a changed use

Use the grounds for the requested range. If a consequential doubt remains, ask what would distinguish the alternatives. Try an input on which their results differ, or check the premise on which the conclusion depends. If the evidence falls short, state what it still supports and where the uncertainty matters. Demonstrate where readers need it and conduct commissioned trials. Calculation under a physical model gives a setting, bound or prediction. For actual delivery obtain evidence of what was delivered in the run.

**Can I tell when to act here?** For a prescribed answer, look for two possible situations that require different answers or different grounds for the same answer. If several actions could serve, apply §4.3 to all the situations you cannot yet distinguish. Every pair may share an action while all together share none. How does the new source of information represent the difference? Check the rule that reads the evidence against what can actually occur, including the possible reasons for an absent observation. Then find an action available here and establish what it changes. Check the reading and the ability to act on it separately ([§5.3](116-c-39-ro---turn-a-construction-into-a-reusable-operation.md#c39ro53---retain-a-physical-condition-when-reusing-a-dispensing-operation)).

Would the result serve? Repair the dependent step or restrict its use when a premise fails (§5.3). One failure may leave other attempts open. To exclude a family find what defeats **every** member. A worked case can reveal a defect. A general conclusion needs its argument or empirical grounds.

Can you keep the operation but change where you use it? The best setting for a whole run may disappoint. Try the same rule on parts. How will you divide the run and handle the joins? If the limiting assumption is compulsory, reconsider the action or the question. B.5.RR revises the affected reasoning and B.5.QD develops a new question.

##### C.39.RO:4.5.1 - How often must we change a setting?

For each position in a known finite sequence find the settings that work there and that you can actually use. Suppose the initial choice is free. At specified gaps you can switch freely. Neither the choice nor the switch affects which settings will work later or when and how you can switch again.

**Where must the setting stay fixed?** Join positions across every forbidden gap. For each resulting block, keep the settings that work throughout it. An empty intersection rules out the plan. Any choice from the intersection works at every position in the block. Thus replacing blocks by single positions preserves both feasibility and the number of switches. For settings given by intervals keep the tightest lower and upper limits, respect excluded endpoints and check for an available setting between them.

If a setting still works at the next position, what could prevent keeping it? The next permitted switch may be too late. Before forgoing a switch check whether the setting works through the entire next block (§5.1).

**Back to the sequence.** Keep extending a group by whole blocks while some setting works throughout. When the next block would leave none, choose a common setting for the group and start again at that block. Finish the last group the same way.

**Why the fewest changes?** From the first block of a group through the first block that would not fit, at least one switch is necessary. These stretches share no gap at which you can switch. No single switch can count for two of them. Our construction uses one per stretch. Other placements may work.

When does a separate check on every pair suffice? Take a finite group of positions. Each admits a nonempty interval on the same ordered set of available settings. Each interval excludes settings below it and settings above it. The exclusions from below are nested, as are those from above. Choose a position excluding the most from below and one excluding the most from above, comparing by inclusion. A setting that works at both works everywhere. If one position supplies both limits, any setting that works there suffices. For arbitrary sets check the whole intersection. See [§5.1](116-c-39-ro---turn-a-construction-into-a-reusable-operation.md#c39ro51---generalize-a-timing-correction-and-obtain-an-impossibility-result) for both kinds of choice and [C.40 §4.8.3](122-c-40---develop-branching-search-from-reusable-material.md#c40483---which-change-of-preference-would-make-the-search-try-something-else) for search weights.

**How few switching opportunities can we arrange in advance?** Suppose we can leave an opportunity unused. Choose one schedule of gaps for all the runs. Count the opportunities provided, even on runs that use fewer. Take a finite list of possible runs with the same positions and available gaps. The settings and switches we choose do not affect which settings will work later, which adjustments will be available or what reports we will receive. At each choice, the agent deciding can use [all the information available for earlier choices](146-c-43---control-a-process-coordinate-planning-and-correction.md#c4346---use-subsequent-evidence-to-revise-the-relevant-dependency) as well as the new reports received in time. If the role passes to another agent, establish what reaches that agent before relying on this assumption.

At the start of a group, put together the runs we cannot yet tell apart. For each such set, keep the settings that work on **every run in it throughout the group**. We must pick one of these settings and can do so independently for each set. As we extend the group, keep using the information available at its start. To act on a later report, we need a new opportunity.

Extend by whole blocks until some set has no setting left. End the group just before that block and start again there with the information then available. If all the remaining blocks fit, keep them together. If a single block fails even with what we know at its start, the plan is impossible. Why does the earlier proof still work? Any uninterrupted setting chosen earlier could also have been chosen at this start. We remember at least as much and can still make the same choice. Each group together with its first failing block therefore needs an opportunity within that stretch. As above, no gap can serve two such stretches. Check any separate limit on changes in an actual run. If earlier choices affect later offers or observations, [derive those continuations first](122-c-40---develop-branching-search-from-reusable-material.md#c40483---which-change-of-preference-would-make-the-search-try-something-else).

#### C.39.RO:4.6 - Make the operation usable at the receiving point

To **apply**, give the meaning of the inputs, how to check that the operation applies to those inputs here, how to obtain the output and what it settles. Include grounds for a sufficient bound or impossibility result. To **adapt**, show why it works, what the change affects and what can stay.

To credit **invention**, recover choices the practitioner made independently. What did a tool, colleague or example supply? Using a supplied operation shows application. Someone else can prove it works. If the author must justify the choices, obtain the author’s reasoning.

**Would even proof of the old result suffice?** Keep everything the next developer receives, including the grounds for any refusal. Vary the inputs.

* With each situation known, could the developer construct the result in time? Impossibility can settle feasibility. To deliver the result there, change the work.
* If each situation allows a construction, can the developer choose and execute one that works across the whole group? Then the missing details may be dispensable. Otherwise seek a timely observation. Reconsider the **whole** group left by each report (C.43:4.2). C.39:4.3.4.2 treats observations available in advance without changing the work. Where is the choice easier? Who has the means and authority?

**Should I ask for finished variants or learn how to make them?** Start with a choice the successful construction made for you. Change it. Trace where the old choice was used. Work out which other parts must change with it for the result to serve its purpose and comply with the applicable rules (B.5:4.2). Can you prove that every variant you produce this way works and that you can supply one for each revision you promised? If a supplier must finish the variants in advance, ask which revisions the *same* variant can serve.

**When is a stock of finished variants enough?** Take the cases to be covered, including any promised ones. Treat uses that one variant must serve together as one case. For each case mark all variants that pass the test in question. For a construction, test the result against the stated constraints. For a request, compare what the variant supplies with everything that was asked for. To judge usefulness, try continuing the recipient’s work with the result. Check compliance with rules and commitments separately. Keep the marks distinct when the answers differ. For actual use, keep only variants that serve the purpose and satisfy all binding terms. You need at least one marked variant for each case and a way to choose one in time. For each report the chooser could receive, take *all* the cases still possible on what the chooser knows. Find one variant marked in every one of them. A case can occur in several groups. Check that you can supply the chosen variants together.

**How can I design variants when a request calls for different conventions on two parts?** Take a construction with finitely many parts, each with the same two possible conventions. [Which parts must switch together](122-c-40---develop-branching-search-from-reusable-material.md#c404111---which-parts-must-i-change-together-to-obtain-a-compatible-child)? If any request would separate two of them, no variant can meet it. Otherwise count them as one. Check for remaining restrictions in just one direction. First solve the case of free choice of the remaining switches, with every combination working and all variants eligible for approval together. Initially all parts use the same convention. We know the eligible pairs of distinct parts. With no pair to separate, keep the original. Each request requires different conventions on the two parts of just one such pair, in either order. Suppose the recipient learns which pair in time to select a variant. If the recipient can edit and qualify in time, switch one member. If only approved procedures can be selected, how many extra ones must we supply?

**Build the variants together.** Give each part a row in a table. Add one column per extra variant, writing 1 where that variant switches the part and 0 elsewhere. To serve a pair, find a column where its rows differ. Thus rows must differ on every pair that could be named. To design the variants, design the rows first.

* If any two of `k ≥ 2` parts might be named, write the numbers 0 through `k − 1` in binary, padding on the left with zeros to the width of the longest row. Read each column as a procedure. Exactly `⌈log₂ k⌉` extra procedures suffice and fewer cannot work. With `b` columns there are only `2ᵇ` distinct rows. The original separates no pair.
* For a restricted list of pairs, join two parts by an edge if they might be named together. Assign a colour to each part so neighbours have different colours (C.29.1:4.4). For a first design take the parts in turn, reuse a colour absent from the neighbours already assigned and add a colour only when you cannot reuse one. Encode the colours instead. The fewest colours `χ` give the exact minimum `⌈log₂ χ⌉` because the distinct rows of any successful table also serve as colours. A colouring you can find cheaply already gives a construction. To claim the minimum, rule out all shorter codes.

**What if the recipient cannot tell which pair?** Keep the freedom to set the parts independently and approve any collection of variants. For each possible report, join every pair the recipient still has to allow for, given everything else they know in time. One variant must separate all edges of this graph because the recipient has to choose before learning anything more. Assign opposite conventions at the ends of each edge, propagating the choices through each connected component. An odd cycle makes this impossible. Otherwise the assignment is consistent, since two paths forcing opposite conventions at one part would give a closed walk of odd length and hence an odd cycle. Either assignment on each component works if all switches are free. Reuse one variant for several reports exactly when the union of their edges admits such an assignment. With a finite list of reports, try grouping them. The fewest groups that pass give the fewest variants. Each group can use its assignment, and any successful selection groups reports by the variant chosen (§5.2).

**Could a switch force another without being forced in return?** Draw an arrow from each switch to each one it requires. Apply the same direction to the rows. A 1 in the first row requires a 1 in the second in that column. When these are all the restrictions, every column obeying the arrows works. To separate two rows, try setting the first to 1, setting every switch its arrows reach, directly or by further arrows, to 1 and leaving the rest at 0. If this reaches the second, try the opposite direction. If both directions fail, the two must switch together.

For a chain of `k ≥ 2` switches with every pair eligible and separately identified, a column can only stay constant or change once from 0 to 1 along the chain. It can separate at most one adjacent pair. Thus we need `k − 1` variants. If the chain is the only restriction, putting the change at each gap in turn supplies them all. They separate every pair since every pair spans a gap (§5.2). For other restrictions or several possible pairs behind one report, keep only columns meeting the restrictions and check whole requests below.

**What if approvals restrict the variants?** The colouring bound still applies to the pairs that must be separated. The chain bound of `k − 1` applies when the implications along that chain remain in force and every adjacent pair still needs separating. Mark the pairs separated by each permitted column. If each column can switch just one part and every pair may be requested, at most one part may never switch. Switching all but one in separate variants suffices, so k − 1 are needed when those variants can be approved together.

For a fixed catalogue let a column represent any permitted variant. Mark all requests that it can meet. Starting with a column covering the most remaining requests can quickly yield an upper bound if you finish covering the requests. A poor first choice may block a solution when approvals interact. To settle a contested minimum, take any uncovered request and branch over the still permitted columns that can meet it. Every solution must use one of them. Keep approvals compatible. Stop a branch that cannot cover some request or already needs as many variants as a known solution. With a finite catalogue and freely omissible variants, exhaustion of the shorter choices proves the minimum. If approval can require a companion variant, test whether the selected set can be extended to an approved one. Count every addition. For the minimum compare all eligible extensions within the remaining allowance. Rejecting the first unapproved set can lose the only solution.

**Must several distinctions hold in the same variant?** Treat each whole demand as one request. The same test applies to the demands left open by a single report. Mark a column only if that variant meets every part of the demand together (§5.2). Compare the cost of preparing and approving variants with that of qualifying the recipient to make the change.

### C.39.RO:5 - Archetypal Grounding

#### C.39.RO:5.1 - Generalize a timing correction and obtain an impossibility result

A recording has picture-to-sound offsets of 40, 42 and 45 milliseconds at three matching markers. The available correction subtracts one constant from the sound times. Centering the extreme offsets gives 42.5 milliseconds and residuals -2.5, -0.5 and +2.5 milliseconds.

Apply §4.4 with the measured offsets as the values. Here m = 40 and M = 45 ms. The editor subtracts the chosen setting from each offset, so the largest residual magnitude is the worst absolute error.

The midpoint correction c = (m + M)/2 gives a largest residual magnitude r = (M − m)/2.

The two extreme residuals are 5 ms apart at every constant setting. Centering them attains the minimum of 2.5 ms.

With the same units and time reference we can repeat the calculation whenever we have marker offsets.

At T = 2.5 ms the common interval in §4.4 contains just 42.5 ms. With whole milliseconds the nearest available shifts of 42 and 43 leave 3 ms. One marker gives r = 0 if its shift is available. An empty set supplies no extremes.

Now add a marker with offset 48 milliseconds. Keeping 42.5 leaves a residual of 5.5 there. Repeating the operation on the new extremes gives c = 44 and r = 4. For a tolerance of 3 milliseconds, every constant correction fails. The two extreme offsets differ by 8 milliseconds, while two residuals each within 3 could differ by at most 6.

That pair rules out every constant shift. What if the editing system can change the correction between markers? Keep the marker tolerance. Try using the midpoint rule separately on consecutive groups of markers. The new question is where to divide the sequence.

**Derive the fewest changes at the markers.** For offset x the allowable interval runs from x − T to x + T. Use §4.5.1 with the gaps where the editor can switch. Track the extreme offsets as you add blocks. With any real shift available, the group works exactly while their difference stays within 2T. Use the midpoint of the two extreme offsets. With restricted settings, keep a shift you can apply inside the intersection.

For 40, 42, 45 and 48 ms in order with T = 3 ms and free switching at every gap, the first three admit 42.5 ms. Adding 48 makes the range too wide even though every adjacent pair fits. Use 48 ms for the last marker. One switch suffices.

**Which changes are still possible (§4.5.1)?** Suppose the editor can select among presets. At three consecutive markers the acceptable presets are {a}, {a, b}, {b}. Only the first gap permits a change. Keeping a as long as possible would leave no way to reach b. Joining the last two positions first gives a, b, b.

Now allow presets A, B and C with different effects at different markers. Suppose the acceptable sets are `{A,B}, {B,C}, {A,C}`. Every pair has a common preset. With the second gap available, use B, B, A. With only the first, use A, C, C. With neither, no preset works throughout. Could these be the acceptable sets for constant shifts under a single absolute-error tolerance? No ordering of A, B and C makes all three sets intervals. The pair containing both extremes would have to include the middle shift too.

**What can the next developer recover from a refusal?** Now allow any shift and at most one switch in total, at a gap of your choice. The developer must specify the gap and both corrections in advance. Consider three possible recordings at T = 2 ms. All three have the same sorted offsets. In each, the first and last markers alone prove that no single shift works.

| Offsets in time order (ms) | What the developer can establish |
| --- | --- |
| 40, 40, 45, 42, 45 | Markers 2 and 3 force a change after marker 2. Use 40 ms and then 43.5 ms. |
| 40, 42, 40, 45, 45 | Markers 3 and 4 force a change after marker 3. Use 41 ms and then 45 ms. |
| 40, 45, 42, 40, 45 | Changes are needed between markers 1 and 2, somewhere between 2 and 4, and between 4 and 5. Changing after markers 1, 3 and 4 suffices. |

The first two plans each use one change but require different gaps. To provide just one gap, distinguish the recordings before fixing it. Now arrange two opportunities in advance, letting the editor decide as the edit proceeds which one to use. Still allow at most one actual change. For either of the first two jobs start at 40 ms. Suppose the editor knows the job is one of these two and can read the original offset at marker 2 in time to switch just after it. A reading of 40 ms identifies the first recording and 42 ms the second. Switch to 43.5 ms after marker 2 in the first case and after marker 3 in the second. We need to distinguish them by the first of those opportunities because the allowed shifts at marker 3 are disjoint. Even with all four gaps available, the one-change limit leaves the developer two changes short on the third job. Ask for more adjustments or another operation. In all three the earlier refusal of a constant shift remains sound.

This settles the marker question. For the whole recording establish the bounds between markers, where the edit can take effect and how each join affects timing (C.39:5.3). A join that changes later feasibility or a goal of minimizing unequal switching costs requires a fresh argument.

#### C.39.RO:5.2 - Turn a partition construction into an allocation operation

A workshop has two sessions. The only constraint is that conflicting activities must go in different sessions. Make each activity a vertex and each conflict an edge. Use B.5:5.1. The two colours assign sessions. An odd cycle cannot alternate between two sessions, so it explains a refusal. This works for any finite set of activities under those conditions. If capacity or precedence matters too, find one assignment meeting those conditions and the conflicts together.

For example, conflicts AB, BC and CD admit {A,C} and {B,D}. Add AC and the triangle A–B–C–A rules out two sessions. The organizer could change a conflict, rearrange activities or obtain another session.

Now suppose the original conflicts were just AB and CD. The same allocation works initially. AC can now be met by exchanging the sessions for C and D together. In general each connected component can switch independently. A new conflict between components needs a switch on exactly one of them if the activities originally shared a session. If they were already apart, use the original. Within a component the original path settles the question.

Suppose we expect one new conflict. The recipient will learn which one before selecting a finished allocation, after the time for preparing new ones. First rule out any possible conflict within a component that would close an odd cycle. If one can arise, no stock of two-session allocations covers it. For conflicts between components use §4.6 with one row per component. Join two rows if a possible conflict could force the components to switch differently. For each column, exchange sessions throughout every component marked 1.

**Can the same catalogue meet two demands at once (§4.6)?** Start with one comparison at a time. In a test procedure a writer and its matching reader can both use absolute values or both use offsets from a known limit. A test calls for different conventions on two specified pairs. We learn which two before selecting the procedure. Give four such pairs the rows `00, 01, 10, 11`. Each column specifies one procedure. All pairs start with absolute values. A 1 switches both members of that pair to offsets. Switching just the writer would leave its reader treating an offset as an absolute value. Each two rows differ in some column. If approval instead allows switching just one writer and its reader per procedure, two procedures would leave two rows untouched. Three switches in three separate procedures, one for each of the first three rows, suffice.

**What if a change can spread in only one direction (§4.6)?** Suppose instead that switching a pair to offsets requires every later pair to use offsets too. Earlier pairs can still use absolute values. The original columns `0011` and `0101` would distinguish all four pairs, but the second violates the rule. Assume all procedures obeying this rule work and can be approved together. The three columns `0111`, `0011` and `0001` are permitted and sufficient. The first alone separates neighbours one and two, the second alone separates two and three, and the third alone separates three and four. No two permitted columns can cover all three comparisons.

Return to the original two columns and allow free switching again. Now require the first row to differ from both the second and the third in the same procedure. Each column meets just one of those demands. A further procedure switching just the first writer and reader meets both.

**Does the recipient have to know the pair?** Suppose the report says only “first with second or first with third”. Switching just the first pair of devices works whichever comparison was requested. The two columns we started with both fail as instructions for this report. Now let the same report also allow a comparison of the second with the third. Each request still involves just two rows. The three possible comparisons make a triangle. No assignment of two conventions separates all three. More ready-made procedures cannot help until the recipient learns more or the order changes (§4.6).

**What if a conflict can disappear?** With AB, BC and CD, dropping BC frees us to separate A and C. Had AD also been required, A and C would still have to sit opposite D. Both originals admit the same allocation with one connected component. Keep the underlying conflicts or a way to recover the new components if such revisions matter.

**Which grouping operation carries over?** Return to the third recording in §5.1, still at T = 2 ms. With free grouping, the two 40s could share a correction and the two 45s could share another. The 42 could go with either pair. Two groups suffice. In time order, the same incompatibilities require four consecutive groups. Before reusing a partition, recover which members may be brought together and what it takes to move from one group to the next.

#### C.39.RO:5.3 - Retain a physical condition when reusing a dispensing operation

A dispenser delivered 50 millilitres in 2.5 seconds. Should we change all its opening times? That observation alone says what happened once. Suppose instead we have grounds for steady flow of 20 millilitres per second, allowing for opening and closing. For a request of 80 millilitres, open for 4 seconds.

At a new steady rate of 10 that would deliver 40. Doubling the time for the next attempt repairs the setting and spoils the old one if applied there too. Work back from the volume to the choice of duration (§4.3). Use the rate of the setup as an input. At steady positive rate q deliver V by opening for V/q seconds, here 8. Obtain the rate in time to set the duration.

Suppose the new display shows “10”. Is this the measured flow or the rate requested from the pump? On this model it is the request. The display can read 10 while the actual steady flow is 20. Eight seconds would then dispense 160 millilitres. Check the flow independently before choosing a duration. For example, if a trial is permitted, measure the delivered volume over a known time under the intended operating conditions. Divide the volume by that time to obtain the average rate. Check whether this average applies for the proposed duration, allowing for opening and closing. If the flow is a steady 10 millilitres per second but the valve can stay open for only 6 seconds, one opening can deliver at most 60 millilitres. To obtain 80 with two openings, check that the valve can reopen and the flow resumes as expected. Allow for both openings and the pause in the delivery time. Check whether the recipient can use what arrives, in one portion or two. Check separately whether any applicable rules or terms of the order restrict the number of openings or how the volume must be delivered (§4.5).

These predictions need physical grounds for reuse. When flow varies during discharge, retain the steady rule where it applies and develop the missing relation elsewhere (C.16.MR for measurement, A.3.3.TR for changing state).

### C.39.RO:6 - Bias-Annotation

Under E.3’s Gov, Arch, Epist, Prag and Did lenses, this Method favours recoverable steps and conditions. A mathematical or programming illustration can help a reader follow one step. Skilled bodily or collective work may need observation, demonstration or another account. Divide recovery, derivation, implementation trials and provision of physical grounds among people and computational agents by what each can do.

### C.39.RO:7 - Conformance Checklist

- **CC-RO-1 - Receiving variation.** The intended changed use identifies which part of the earlier construction needs reuse.
- **CC-RO-2 - Meaningful inputs.** Variable inputs and retained application conditions are distinguished.
- **CC-RO-3 - Obtaining operation.** The proposed steps explain how the inputs produce the result, including any composed or replaced contribution.
- **CC-RO-4 - Supported scope.** The argument or empirical basis supports the scope claimed for the operation.
- **CC-RO-5 - Changed use.** The grounds cover the variation claimed. State any uncertainty that still limits reuse. For each commissioned trial, give the result or report what prevented completion, what, if anything, was established and what remains due.
- **CC-RO-6 - Affordable completion.** The recipient can use the operation or its supported limit. The expected gain for the conclusion or its use justifies the cost of any optional further inquiry.
- **CC-RO-7 - Local repair.** A changed condition reopens its dependent operations and conclusions.

### C.39.RO:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Consequence | Repair |
| --- | --- | --- |
| Copy the successful constants | A later input receives the earlier case's answer. | Recover how the constants were chosen. Apply the rule where it still holds. If you cannot recover a suitable rule, start with the property the result must have or what the next operation needs. Work back to the values that would suffice and check which you can use (§§4.2–4.3). |
| Turn every fixed fact into a parameter | A premise needed by the operation disappears. | State the proposed variation and retain or replace the conditions that support it. |
| Hide a missing operation behind a name | The next practitioner can request a result but cannot obtain it. | If the step worked elsewhere, trace how it produced the result there (§4.1). If a step is missing, compare what you can supply with what the next operation needs. Try adapting a step that supplies part of it (§§4.2–4.3, C.39.INV §4.1). |
| Compose matching labels | The next operation needs a different input. For example, the display shows the setting and the operator needs the actual flow. | Trace what the first step actually supplies and what the next needs. If these can differ, establish the missing relation or obtain the needed input independently (§§4.2, 4.5). |
| Extend a physical action from one successful run | The result may depend on the original apparatus or operating conditions. | Trace the prediction to its physical premises. Check which still hold and how to obtain the missing evidence, or limit the claim (§§4.4–4.5). |
| Discard a failure witness | The practitioner repeats a search that the result already rules out. | Use the obstruction to change the attainable result, permitted operation or next question. |

### C.39.RO:9 - Consequences

Apply and combine the operation under the retained conditions. A proof that no allowed input works rules out the request on those terms. Reopen just the dependencies affected by a change of meaning, condition, operation or required result.

Recovering a construction, choosing the variation and establishing its scope cost work. Another use can warrant that work without needing automation, a publication or a whole library.

### C.39.RO:10 - Architectural Rationale

The reason for the old choice tells the next user which changes it can withstand. Expose what can vary, preserve the dependencies and locate the first limit a revised input would violate. The same local alternatives can support different whole results. Where a setting cannot change between consecutive positions, regrouping has to keep them together. A deadline for approval can require preparing several variants before the recipient knows which one to use.

Whatever the expression, recover what it means and who can perform it. For formal classifications see §1.

### C.39.RO:11 - SoTA-Echoing

[Mayer, Kunčak and Chugh, *Bidirectional Evaluation with Direct Manipulation*, §§1–2 and §3.1.5](https://lara.epfl.ch/~kuncak/papers/MayerETAL18BidirectionalEvaluation.pdf#page=2) find candidate program repairs from output edits. Recalculation saves storing a trace at the cost of time. Their Theorem 3.6 concerns conservative updates. The optimistic merge can return a proposal even when two revisions conflict. We adapt the backward search in §4.3 and require a forward check of the proposed change on every affected use. If the original conditions cannot be reproduced, keep the evidence needed to revisit that performance.

For a reusable correction we derive the choice and its limit from the same conditions (§4.4). If all you need in §5.1 is a timing correction within tolerance, you can reuse the old setting when it is still available and keeps the error within tolerance at every marker. Finding the extremes does extra work that can settle optimality or show that no constant setting will do (§5.1).

For a limit on the number of changes, §§4.5.1 and 5.1 adapt the one-dimensional interval algorithm described by [Agarwal et al., *Fast Approximation Algorithms for Piercing Boxes by Points*, before Lemma 3.5](https://arxiv.org/pdf/2311.02050#page=17). After joining positions that must stay together, each incompatible stretch of blocks requires a switch in the interval of gaps it spans. Choose the last allowed gap of the first interval to end. With unrestricted shifts the two extreme offsets detect a conflict without listing all pairs. The proof uses the order of gaps and equal cost per change. In §4.5.1 we extend the argument to opportunities shared by several runs. The earlier choice must remain available and the information used to choose it must still be known. Free grouping in §5.2 has no such order.

Section 4.6 applies the bipartite cover theorem of Harary, Hsu and Miller, [*The biparticity of a graph*](https://doi.org/10.1002/jgt.3190010208) (1977). Each extra procedure separates the pairs across one cut. The colours distinguish what must be kept apart as in C.29.1:4.4. Here reading a bit position down the table prescribes a construction. The theorem gives the minimum for separately identified pairs when we can implement and approve the cuts freely. We use the implications of C.40 §4.11.1 to derive the different minimum for a chain. Even with each pair identified, a cut that reverses an implication is unavailable (§5.2). With a restricted catalogue, check whether the permitted columns can attain the bound (§4.6). We add the test for several possible pairs behind one report. An odd cycle can make the order impossible for any catalogue of binary variants.

[Grand et al., LILO (2024), §§3–4 and Figure 5](https://arxiv.org/html/2310.19791v2) show how documentation can aid program reuse and how generated names or accounts of behaviour can mislead. We take the errors as a reason to check what the operation actually does (§§4.2–4.3). [Ahmed et al., TheoryCoder-2 (2026 preprint), §§2.2–3 and discussion](https://arxiv.org/html/2602.00929v1) connect operators to observations and executable actions in games. Changing the state description affected which conditions their system could recognise correctly. We adapt this distinction in §§4.5–4.6. Check recognition on the new inputs, then the means to obtain the promised effect (§5.3). Results in those settings give no assurance about the next application. Revisit reuse if another method costs less, the account hinders use or the new variation lacks support.

### C.39.RO:12 - Relations

- **C.39** finds and develops a way to obtain a needed result; this member develops a construction for reuse.
- **B.5.RC, B.5.RA and B.5.TU** recover constructions, arguments and operational theory use needed by the development.
- **B.5.RR and B.5.QD** revise affected reasoning and develop a next question from the result.
- **A.3.1.MR** recovers candidate Methods from Work sources. **A.3.1 and A.3.2** govern Method and MethodDescription claims.
- **A.6.3.RT and A.6.3.RT.OE** change how content is represented and construct expressions usable for the selected operation.
- **C.29.2 and C.29.3** construct computational formulations and their physical realizations.
- **C.40** examines variations and useful continuations. **C.38** compares ways to obtain the same result, including the work each would leave to the recipient.
- **C.11.DUA** selects worthwhile information work for the receiving use.

### C.39.RO:End
