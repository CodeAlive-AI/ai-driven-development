## C.39.RO - Turn a Construction into a Reusable Operation

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### C.39.RO:1 - Problem frame

Use this pattern when a worked way of obtaining a result should become available for changed inputs, another case or combination with other operations, and its reusable part is unclear. A correction works for three timing markers but its numbers have been copied into the next recording. A partition has been found for one set of conflicts, while the next project has different participants. A physical action succeeds once, while the conditions for repeating it remain implicit.

The subject is the obtaining operation being developed: what it takes, what it does, what it returns and the conditions under which that result follows. Start from a construction whose useful steps can be recovered. B.5.RC and B.5.RA help when those steps or their reasons are missing.

**First useful move.** Choose one foreseeable change of input. Identify which values belonged to the earlier case and which relations made its construction work. For a timing correction, the offsets can change while the operation remains “center the smallest and largest offsets.”

The result is an operation that another use can instantiate, together with its meaningful inputs, result and application conditions. A formula, procedure, diagram or demonstrated action can express the needed contribution. Select the expression that the receiving practitioner can use.

Use an existing adequate operation. Develop only the part whose reuse is missing. When the question is what happened in several observed performances, A.3.1.MR supplies Method recovery. When a formal U.Method or MethodDescription claim is needed, A.3.1 and A.3.2 govern that claim after the obtaining operation has been made clear.

### C.39.RO:2 - Problem

A successful case mixes reusable relations with its values, available resources and incidental choices. Copying the whole case can fail when any of those particulars changes. Replacing all its nouns with variables can fail as well: the result may have depended on a fixed geometry, an allowed operation or a physical condition that the generalized description has erased.

The practitioner needs to expose what another use may vary while retaining how the result is obtained. This work can also reveal a useful limit: the generalized operation may return an obstruction or an unattainable tolerance for some inputs.

### C.39.RO:3 - Forces

| Force | Tension |
| --- | --- |
| Reuse | A useful operation should accommodate the intended variations while retaining the conditions that made the construction work. |
| Construction cost | Exposing one needed reusable step can be worthwhile when building a whole library would add little to the receiving use. |
| Explanation | A short expression is easy to carry, but the next practitioner needs the meaning of its inputs and result. |
| Justification | A derived conditional result and an empirical expectation support different uses and further inquiries. |
| Composition | An output can feed another operation only when its meaning and conditions meet that operation's input needs. |
| Development | A changed case can improve the operation or expose a new question, while unaffected uses remain available. |

### C.39.RO:4 - Solution

Recover the working construction, choose the intended variation, expose an operation under retained conditions, and establish what it returns over the intended range of use.

**Recover the case → choose what may vary → construct the operation → justify its result → resolve any consequential change of use → retain, narrow or develop it.**

#### C.39.RO:4.1 - Recover the useful construction

Follow how the existing case obtained its result. Identify the material or values used, the operations performed, their dependencies and the reason the result answered the question.

Select a receiving use that needs more than the original answer. It may need the same transformation on another input, an intermediate result for another operation, or a way to adjust the construction. If the original result suffices, use it and stop.

A trace can reveal that the apparent reusable step depended on an unreported contribution. Recover that contribution through B.5.RC or the relevant subject Method before building on it.

#### C.39.RO:4.2 - Separate case values from application conditions

Choose which parts should vary in the receiving use. Give each variable part a meaning, such as a finite set of offsets in milliseconds, a collection of activities or a requested volume. Retain the relations among them.

Identify the conditions that stay in force: a common time reference, symmetric pairwise conflicts, an allowed constant correction, or a physical rate over the relevant interval. A case value becomes a parameter only when the proposed operation explains how it uses different admissible values.

Examine a boundary of the proposed input. A procedure that takes a minimum and maximum needs a nonempty set. A partition procedure needs the conflict relation that it handles. State a useful failure result when an input can be understood but the requested outcome is impossible.

#### C.39.RO:4.3 - Construct the reusable operation

Replace case-specific choices with operations on the selected inputs. Preserve their order and dependencies wherever changing them would change the result.

Three common constructions can help:

- **Parameterize a choice.** Replace “subtract 42.5 milliseconds” with “subtract the midpoint of the smallest and largest observed offsets.”
- **Compose available operations.** Convert the receiving data into a form an existing operation accepts, perform that operation, and interpret its result for the receiving use. Check the intermediate meaning at each connection.
- **Replace a constituent operation.** When the intended variation invalidates one step, find a substitute that supplies the result its successor needs. Retain the other steps whose conditions hold.

Use the subject practice to construct a missing constituent. C.39 helps find such a way; B.5.TU helps make an available theory operative. If the desired result is unsupported, name the unresolved step and the smaller result already obtainable.

#### C.39.RO:4.4 - Explain what the operation supports

Recover the reason for the output over the proposed input range.

For a deductive construction, follow the argument with the case values left variable. State the premises used and inspect the branches, exceptional inputs and termination conditions that matter. A short bound can establish both an operation's result and its optimality for a stated criterion, as in :5.1.

For an operation proposed from observations, identify the observed support and the conditions under which repeatability is expected. Use an available subject model when it supplies that connection. A changed physical setting may leave the mathematical operation intact while invalidating its application to the setup.

Keep the conclusion at that supported scope. Choose further proof, model development or observation when the receiving use needs it and the obtainable contribution warrants its cost.

#### C.39.RO:4.5 - Examine a changed use

Use the argument for the commissioned range. Where its assumptions leave a consequential alternative open, choose a changed input that distinguishes it and interpret what the operation returns. Work through an additional use when the recipient needs the demonstration or has commissioned a trial. With stipulated physical conditions, a calculation can give a required setting, a bound or a prediction. To report what an apparatus actually delivered, use evidence from that run, such as a calibrated measurement of the delivery.

Compare the result with what the recipient needs. If a premise no longer holds, repair the operation that depends on it or limit where you use it (§5.3). A single failed attempt can leave the rest of the family open.

If the operation rules out a whole family of answers, which assumption did every member share? Could you keep the part of the construction that works and change where you use it? For instance, a rule that gives one answer for a whole run may still give the best answer within each part. You now need an operation for deciding where to divide the run. Check what happens at the joins. If the assumption is compulsory, use the impossibility result to reconsider the proposed action or the question.

A worked changed case can expose a defect in the proposed operation. The scope of a general conclusion comes from its argument or empirical basis. B.5.RR supplies local revision of that reasoning; B.5.QD develops a new question when the result calls for one.

##### C.39.RO:4.5.1 - How often must we change a setting?

For each position in a known finite sequence find the settings that work there and that you can actually use. Suppose the initial choice is free. At specified gaps you can switch freely, with no effect on later requirements or means of switching.

**Where must the setting stay fixed?** Join positions across every forbidden gap. For each resulting block, keep the settings that work throughout it. An empty intersection rules out the plan. Any choice from the intersection works at every position in the block. Thus replacing blocks by single positions preserves both feasibility and the number of switches.

For example, the allowed settings are {a}, {a, b}, {b}. Only the first gap permits a change. Keeping a as long as possible would leave no way to reach b. Joining the last two positions first gives a, b, b.

**Back to the sequence.** Keep extending a group by whole blocks while some setting works throughout. When the next block would leave none, choose a common setting for the group and start again at that block. Finish the last group the same way.

**Why the fewest changes?** From the first block of a group through the first block that would not fit, at least one switch is necessary. Successive stretches share no available gap. Each switch therefore meets a separate requirement. Other placements may work.

For example, any two of `{A,B}, {B,C}, {A,C}` share a setting. With the second gap available, use B, B, A. With only the first, use A, C, C. With neither, no setting works throughout. For timing offsets (§5.1) or search weights (C.40 §4.8.3), keep the tightest bounds and check for an available value between them, respecting any excluded endpoint.

#### C.39.RO:4.6 - Make the operation usable at the receiving point

What will the next practitioner do with the operation? To apply it, the practitioner needs to know what the inputs mean, which conditions to check, how to obtain the output and what decision the output supports. Sometimes a justified bound or an impossibility result already settles that decision. Give the practitioner the grounds and the conditions under which they hold.

To adapt the operation, the practitioner also needs to know why it works, which assumptions the new use affects and which parts can still be used. To establish who constructed it, identify which choices the practitioner made and which an example, tool or colleague supplied. Seeing a practitioner apply a supplied operation establishes that performance. Evidence of the practitioner independently making the construction choices can establish authorship. Another practitioner's proof can establish that the operation works over the required range. If the commission also asks the author to justify those choices, obtain the author's reasoning.

**Would even a proof of the old result be enough?** Fix the next developer’s task. Vary the inputs while preserving everything the developer will receive, including the reason for the earlier refusal. What could the developer still guarantee?

* Take each possible case as if fully known. Could the developer construct the required result with the available means in time? A proof of impossibility can settle a feasibility question. To obtain the result itself in that case, something in the work must change.
* If each case allows a construction, can the developer choose and carry out one that works across the whole group? If so, the missing detail may be dispensable. Otherwise, look for observations that separate the cases in time to choose. Repeat the test on the entire group left open by each possible report (C.43:4.2). C.39:4.3.4.2 shows how to choose observations when each can be made in advance without changing the work. Where would it be easier to make the choice, and who there has the means and authority to act?

**Should I ask for finished variants or learn how to make them?** Start with a choice the successful construction made for you. Change it and follow everything the retained requirements force you to change with it (B.5:4.2). Can you prove that the resulting operation keeps those requirements and that it can reach a suitable variant for every promised revision? If a supplier must finish the variants in advance, ask which revisions the *same* variant can serve.

For example, a test developer can switch each of several independent parts of a procedure between recording absolute test inputs and recording their offsets from a known limit. A writer and its matching reader count as one part if they must switch together (C.40:4.11.1). Suppose every combination works. The original records absolute inputs throughout. A later comparison will require two named parts to exercise different conventions, in either order. Only one pair will be requested. We know which pairs may be named. If the developer can still edit and qualify the procedure in time, switch one member of the named pair. Suppose instead the recipient can only select complete procedures approved in advance. We can have any combination approved now. How many extra procedures must we supply?

**Build the variants together.** Give each part a row in a table. Add one column per extra procedure, writing 1 where that procedure switches the part and 0 elsewhere. To serve a pair, find a column where its rows differ. Thus rows must differ on every pair that could be named. To invent the procedures, design the rows first.

* If any two of `k ≥ 2` parts might be named, write the numbers 0 through `k − 1` in binary, padding on the left with zeros to the width of the longest row. Read each column as a procedure. Exactly `⌈log₂ k⌉` extra procedures suffice and fewer cannot work. With `b` columns there are only `2ᵇ` distinct rows. The original separates no pair.
* For a restricted list, join two parts by an edge if they might be named together. Assign a colour to each part so neighbours have different colours (C.29.1:4.4). Encode the colours instead. The fewest colours `χ` give the exact minimum `⌈log₂ χ⌉` because the distinct rows of any successful table also serve as colours. A colouring you can find cheaply already gives a construction. To claim the minimum, rule out all shorter codes.

**What if only certain columns can be approved?** The lower bound still holds. Mark which requested pairs each permitted column separates. Can you cover every pair with that many columns? For four parts the two columns in §4.6 suffice if both can be approved together. If each procedure can switch only one part and any pair may be requested, you need three. Two parts left untouched could never be separated. Switching each of three in its own procedure suffices.

For an explicit catalogue, start with pairs still unseparated. Use a permitted column separating as many of these as possible and remove those pairs. Repeat while the approval conditions allow those columns together. If independent approvals let you use the whole catalogue, a remaining pair with no column is impossible to separate. Otherwise a failed choice may call for a different earlier column. A completed selection gives a usable upper bound. Stop if that settles the request.

**What changes if requests come together?** For four parts take rows `00, 01, 10, 11`. Only the second column separates the first part from the second. Only the first column separates it from the third. Neither procedure meets both requests. Switching the first part alone meets both. Return to which changes one procedure must make together before relying on the count. How much would it cost to prepare and approve those procedures? Would it pay to qualify the recipient to make the change instead?

### C.39.RO:5 - Archetypal Grounding

#### C.39.RO:5.1 - Generalize a timing correction and obtain an impossibility result

A recording has picture-to-sound offsets of 40, 42 and 45 milliseconds at three matching markers. The available correction subtracts one constant from the sound times. Centering the extreme offsets gives 42.5 milliseconds and residuals -2.5, -0.5 and +2.5 milliseconds.

The receiving use needs that construction for any nonempty finite set of marker offsets, expressed in one common unit and reference. Let m be the smallest offset and M the largest. Construct:

- correction c = (m + M)/2;
- largest residual magnitude r = (M - m)/2.

Every marker offset lies between m and M, so subtracting c leaves each residual between -r and +r. Any constant correction leaves the two extreme residuals separated by M - m. At least one therefore has magnitude at least (M - m)/2. The proposed correction attains that lower bound: it minimizes the largest residual magnitude at these markers.

The reusable operation takes the marker offsets and returns c and r.

For tolerance T ≥ 0 all constant corrections from M − T through m + T work, and only those. If r exceeds T, none do. Otherwise check that the editor can actually apply a value in this interval. At T = 2.5 ms the three markers require exactly 42.5 ms. With whole milliseconds the best available shifts of 42 and 43 leave 3 ms. One marker gives r = 0, attainable if its shift is available. An empty set supplies no extremes.

Now add a marker with offset 48 milliseconds. The operation gives c = 44 and r = 4. For a tolerance of 3 milliseconds, every constant correction fails. The two extreme offsets differ by 8 milliseconds, while two residuals each within 3 could differ by at most 6.

That pair rules out every constant shift. What if the editing system can change the correction between markers? Keep the marker tolerance. Try using the midpoint rule separately on consecutive groups of markers. The new question is where to divide the sequence.

**Derive the fewest changes at the markers.** For offset x the allowable interval runs from x − T to x + T. Use §4.5.1 with the gaps where the editor can switch. Track the extreme offsets as you add blocks. With any real shift available, the group works exactly while their difference stays within 2T. Use its midpoint. With restricted settings, keep a shift you can apply inside the intersection.

For 40, 42, 45 and 48 ms in order with T = 3 ms and free switching at every gap, the first three admit 42.5 ms. Adding 48 makes the range too wide even though every adjacent pair fits. Use 48 ms for the last marker. One switch suffices.

**What can the next developer recover from a refusal?** Now allow any shift and at most one switch in total, at a gap of your choice. The developer must specify the gap and both corrections in advance. Consider three possible recordings at T = 2 ms. All three have the same sorted offsets. In each, the first and last markers alone prove that no single shift works.

| Offsets in time order (ms) | What the developer can establish |
| --- | --- |
| 40, 40, 45, 42, 45 | Markers 2 and 3 force a change after marker 2. Use 40 ms and then 43.5 ms. |
| 40, 42, 40, 45, 45 | Markers 3 and 4 force a change after marker 3. Use 41 ms and then 45 ms. |
| 40, 45, 42, 40, 45 | Changes are needed between markers 1 and 2, somewhere between 2 and 4, and between 4 and 5. Changing after markers 1, 3 and 4 suffices. |

The editing system can execute either of the first two plans. No single gap works for both recordings. Recovering the order before the deadline enables the choice. In the third job even perfect information leaves the developer two changes short. It lets the developer justify a request for a different operation. In all three jobs the earlier refusal remains sound.

This settles the marker question. For the whole recording establish the bounds between markers, where the edit can take effect and how each join affects timing (C.39:5.3). A join that changes later feasibility or a goal of minimizing unequal switching costs requires a fresh argument.

#### C.39.RO:5.2 - Turn a partition construction into an allocation operation

For a workshop with only pairwise conflicts and two sessions, make each activity a vertex and each conflict an edge. Use B.5:5.1. The two colours assign sessions. An odd cycle cannot alternate between two sessions, so it explains a refusal. This works for any finite set of activities under those conditions. Check capacity or precedence separately if required.

For example, conflicts AB, BC and CD admit {A,C} and {B,D}. Add AC and the triangle A–B–C–A rules out two sessions. The organizer could change a conflict, rearrange activities or obtain another session.

Now suppose the original conflicts were just AB and CD. The same allocation works initially. AC can now be met by exchanging the sessions for C and D together. In general each connected component can switch independently. A new conflict between components needs a switch on exactly one of them if the activities originally shared a session. If they were already apart, use the original. Within a component the original path settles the question.

Suppose we expect one new conflict. We have yet to learn which, and the recipient may only select finished allocations. First rule out any possible conflict within a component that would close an odd cycle. If one can arise, no stock of two-session allocations covers it. For conflicts between components use §4.6 with one row per component. Join two rows if a possible conflict could force the components to switch differently. For each column, exchange sessions throughout every component marked 1.

**What if a conflict can disappear?** With AB, BC and CD, dropping BC frees us to separate A and C. Had AD also been required, A and C would still have to sit opposite D. Both originals admit the same allocation with one connected component. Keep the underlying conflicts or a way to recover the new components if such revisions matter.

**Which grouping operation carries over?** Return to the third recording in §5.1, still at T = 2 ms. With free grouping, the two 40s could share a correction and the two 45s could share another. The 42 could go with either pair. Two groups suffice. In time order, the same incompatibilities require four consecutive groups. Before reusing a partition, recover which members may be brought together and what it takes to move from one group to the next.

#### C.39.RO:5.3 - Retain a physical condition when reusing a dispensing operation

A dispenser supplied 50 millilitres during a 2.5-second open interval. A proposed reusable operation would dispense a requested volume V by opening for V/20 seconds.

A subject model can justify that operation under a constant flow of 20 millilitres per second over the chosen interval, with the opening and closing effects already accounted for. Under that model, a request for 80 millilitres gives 4 seconds.

Suppose the receiving setup instead has a stated constant flow of 10 millilitres per second. Keeping the old four-second action would supply 40 millilitres. Exposing flow q as an input repairs the construction to duration V/q, for positive q under the stated constant-flow conditions; 80 millilitres then takes 8 seconds.

When flow changes during discharge, V/q with an unqualified constant no longer supplies the volume-duration relation. C.16.MR can construct the measurement relation, and A.3.3.TR can supply the changing-state account. The useful outcome here may be the identified missing relation and continued use of the earlier operation where its original conditions hold.

The numerical cases instantiate supplied models. The single 50-millilitre observation supports that observed outcome; a repeatability claim for the real apparatus needs its corresponding physical basis.

### C.39.RO:6 - Bias-Annotation

Under E.3's five Principle-Taxonomy lenses (Gov, Arch, Epist, Prag and Did), this Method favors constructions whose steps and conditions can be recovered. Its mathematical and programming examples show how to recover those steps and conditions. Skilled bodily or collective practice may need demonstrations, observation or other descriptions to expose the same operational dependencies.

People and computational agents can contribute different parts of this work: recovering a case, deriving a relation, testing an implementation or supplying a physical condition. Their division of work follows the operations and available capability.

### C.39.RO:7 - Conformance Checklist

- **CC-RO-1 - Receiving variation.** The intended changed use identifies which part of the earlier construction needs reuse.
- **CC-RO-2 - Meaningful inputs.** Variable inputs and retained application conditions are distinguished.
- **CC-RO-3 - Obtaining operation.** The proposed steps explain how the inputs produce the result, including any composed or replaced contribution.
- **CC-RO-4 - Supported scope.** The argument or empirical basis supports the scope claimed for the operation.
- **CC-RO-5 - Changed use.** The grounds cover the variation claimed. Where a changed use remains uncertain or a trial was commissioned, its result or useful failure is available.
- **CC-RO-6 - Affordable completion.** The receiving use can continue from the operation or its supported limit; further inquiry is selected for what it can change.
- **CC-RO-7 - Local repair.** A changed condition reopens its dependent operations and conclusions.

### C.39.RO:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Consequence | Repair |
| --- | --- | --- |
| Copy the successful constants | A later input receives the earlier case's answer. | Recover the relation that selected those constants and apply it to the changed input. |
| Turn every fixed fact into a parameter | A premise needed by the operation disappears. | State the proposed variation and retain or replace the conditions that support it. |
| Hide a missing operation behind a name | The next practitioner can request a result but cannot obtain it. | Recover or construct the step that supplies that result. |
| Compose matching labels | An output reaches a step that needs a different quantity or condition. | Compare the intermediate meanings and application conditions. |
| Extend a physical action from one successful run | A change of apparatus or operating condition defeats the claimed repeatability. | Carry the physical basis and develop the missing relation for the changed use. |
| Discard a failure witness | The practitioner repeats a search that the result already rules out. | Use the obstruction to change the attainable result, permitted operation or next question. |

### C.39.RO:9 - Consequences

The practitioner can now apply the operation to other inputs and combine it with other operations under the retained conditions. When a condition changes, revisit the dependent step. A proof that no allowed input can meet a request lets the practitioner rule it out.

The added effort is recovering the construction, choosing the intended variation and establishing its scope. It is justified when another use needs the operation. A broader library, a new publication or a fully automated implementation may remain unnecessary for that use.

Reopen the construction when an input meaning, application condition, constituent operation or receiving result changes in a way its account cannot handle.

### C.39.RO:10 - Architectural Rationale

Case recovery and reusable-operation construction have different results. Recovery makes an existing construction available; this Method changes how it can be instantiated or combined. Stating the receiving variation prevents expansion into a general library-design task.

Meaningful inputs and conditions hold the proposed scope together. Parameterization exposes variation, composition connects available contributions, and replacement repairs a constituent that no longer serves the use. Their subject arguments explain why the resulting operation works.

From the extreme offsets a developer can derive a bound for any recording’s markers. The workshop organiser can group compatible activities freely. The recording editor needs consecutive groups of markers. The dispenser operator needs grounds for assuming a steady flow. Each transfer depends on what the mathematical construction preserves for the receiving operation.

An operation can be described in different forms. Its use depends on recoverable meaning and available performance, while formal Method and description classifications are governed by their own patterns.

### C.39.RO:11 - SoTA-Echoing

For the question “How does a useful construction become an operation another use can vary?”, the selected line combines constructive generalization with application conditions and examination of a changed use. It exposes the obtaining step and its scope before investing in a larger reusable library.

For the timing case, compare carrying the earlier 42.5-millisecond correction with carrying the midpoint operation. Both use the same available marker data. Copying the constant is sufficient for the unchanged case; after the 48-millisecond marker is added it leaves a largest residual of 5.5 milliseconds.

Computing the new extremes costs a scan of the markers and yields the best constant correction, with a 4-millisecond residual bound and a proof that the 3-millisecond target is unattainable. Adopt the operation when changed data or a feasibility question makes that additional work useful.

For a limit on the number of changes, §§4.5.1 and 5.1 adapt the one-dimensional interval algorithm described by [Agarwal et al., *Fast Approximation Algorithms for Piercing Boxes by Points*, before Lemma 3.5](https://arxiv.org/pdf/2311.02050#page=17). After joining positions that must stay together, each incompatible stretch of blocks requires a switch in the interval of gaps it spans. Choose the last allowed gap of the first interval to end. With unrestricted shifts the two extreme offsets detect a conflict without listing all pairs. The proof uses the order of gaps and equal cost per change. The unconstrained grouping in §5.2 has no such order.

Section 4.6 applies the bipartite cover theorem of Harary, Hsu and Miller, [*The biparticity of a graph*](https://doi.org/10.1002/jgt.3190010208) (1977). Each extra procedure separates the pairs across one cut. The colours distinguish what must be kept apart as in C.29.1:4.4. Here reading a bit position down the table prescribes a construction. With a restricted catalogue, check whether the permitted columns can attain the bound (§4.6).

[Grand et al., LILO (2024), §3 and §4.1–4.2](https://arxiv.org/html/2310.19791v2) connect reusable program components with further synthesis. Their comparison also shows that components can be hard to use when their names obscure their operations; generated explanations can introduce semantic errors. Adapt this contribution in :4.3/:4.6: expose the operation and describe its meaning. Their experiments concern three programming benchmarks and earlier language models.

[Ahmed et al., TheoryCoder-2 (2026 preprint), §2.2–3](https://arxiv.org/html/2602.00929v1) connect abstract operators with predicates, a lower-level world model and executable actions, then reuse the operators across related game environments. Adapt the connection between proposed effect and obtaining operations in :4.3/:4.4. The reported transfer uses those representational assumptions and game settings.

The source synthesis supports constructive reuse without requiring the whole automated learning system for an individual operation. Reopen the selected approach when another available Method already supplies the intended reusable result more affordably, when the operation's explanation obstructs its use, or when the receiving variation exposes an unsupported condition.

### C.39.RO:12 - Relations

- **C.39** finds and develops a way to obtain a needed result; this member develops a construction for reuse.
- **B.5.RC, B.5.RA and B.5.TU** recover constructions, arguments and operational theory use needed by the development.
- **B.5.RR and B.5.QD** revise affected reasoning and develop a next question from the result.
- **A.3.1.MR** recovers candidate Methods from Work sources. **A.3.1 and A.3.2** govern Method and MethodDescription claims.
- **A.6.3.RT and A.6.3.RT.OE** change how content is represented and construct expressions usable for the selected operation.
- **C.29.2 and C.29.3** construct computational formulations and their physical realizations.
- **C.40** examines variations and useful continuations. **C.38** compares obtaining ways when that choice is needed.
- **C.11.DUA** selects worthwhile information work for the receiving use.

### C.39.RO:End
