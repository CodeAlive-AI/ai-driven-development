## B.5.MPC - Connect Physical, Mathematical and Computational Reasoning

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### B.5.MPC:1 - Problem frame

**Use this when** a physical question needs mathematics and computation, but a correct calculation does not yet tell you what will happen or what you can do. You need to connect what the physical arrangement does, what the mathematical result establishes and what the procedure and its execution produce.

Begin with the difference the answer should help you understand or make possible. Take one available contribution and explain what it would have to mean, and what else would have to hold, for that contribution to answer the question. Work the first missing connection far enough to obtain a consequence or locate the next missing contribution.

The result is a connected solution, a useful conditional consequence or bound, or a missing connection that directs the next inquiry. This pattern specializes B.5's choice and connection of inquiry contributions for this joint physical, mathematical and computational difficulty. It governs the reasoning that connects those contributions. Physical laws, mathematical constructions, algorithm design and the engineering of an executing arrangement supply their respective subject content.

**What can we know and what can we make happen?** For a prediction connect the derivation to the physical conditions and the way the outcome can be observed. For action, work back from the intended physical effect to an operation the arrangement can perform. If the choice depends on an observation, work back from where each action succeeds to what you still need to distinguish in time (§4.3). If you can change both what the instrument reports and how you give the order, [choose them together](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic4---solution). A limitation in one discipline can change the work in another.

A practitioner needs enough preparation to recover the question, follow the meanings of the important quantities and operations, and recognize where specialist help is needed. The worked cases explain their elementary algebra, graph and counting constructions. A more demanding application can require additional physical theory, mathematics, computation or measurement expertise; obtain that contribution with its explanation when it is missing.

Use an adequate calculation, implementation or operating procedure when its connection to the intended physical use is settled. A proof or bound can answer a physical design question before implementation is worthwhile. For an actual performance claim, add the observations, measurement relation and evidence needed for that claim; a conditional construction alone answers only what follows under its assumptions.

### B.5.MPC:2 - Problem

Individually correct contributions can fail to support a joint result. A mathematical variable can lose a distinction the physical explanation depends on. A program can keep the distinction but use an operation with a different physical meaning. Agreement on a number and even on its unit need not resolve either difficulty.

An exact proof about every input to a procedure still leaves two questions. Which physical arrangements can give those inputs? Does every permitted execution of the procedure preserve the relation on which the physical conclusion depends?

A division into “physics first, mathematics second, implementation last” also fails when a later contribution exposes an earlier omission. The interface may require initial state that the first model discarded. A measurement may distinguish fewer cases than the calculation assumes. A mathematical obstruction may make further computation unnecessary. The practitioner needs a way to construct the dependencies, use an available contribution at its point of need, and return a failure to the contribution that can change it.

### B.5.MPC:3 - Forces

| Force | Tension |
| --- | --- |
| Shared answer and distinct expertise | Specialists can work independently on contributions, while their results must concern compatible participants, assumptions and operations. |
| Useful simplification and physical interpretation | Omitting detail can make a problem tractable; an omitted distinction can determine the requested action. |
| Constructive freedom and justified consequence | New models, expressions and procedures can open a useful route; their decisive properties require the relevant physical or mathematical grounds. |
| Abstract result and executing means | A computation can be correct for its stated inputs while the proposed apparatus cannot prepare, represent or execute those inputs. |
| Reuse and change | Existing results save work, but their use depends on the premises and interpretations that the new question consumes. |
| Explanation and available effort | The receiver needs enough understanding to use and question contributions without reconstructing every discipline. |

### B.5.MPC:4 - Solution

Start with the physical difference the answer must resolve. At each step ask what result the next operation needs and under what conditions it can use it. Work back to what the arrangement can produce. Then follow the proposed result forward through those operations. Where a connection is in doubt, look for a change the receiving operation would have to detect. Could it leave the supplied result unchanged?

The long mantra keeps the whole question available while attention moves between contributions:

**Which physical difference matters? → What could cause it, and how could we observe it? → Which mathematical relations express that account? → What must we still be able to tell apart? → What can we derive, and what must we compute? → How will the device or operator carry out the steps? → What physical effect or observation follows? → What can we now conclude or do, and what would we still need to find out?**

The arrows recall result dependencies. They do not prescribe the order in which contributors must discover, receive or develop every contribution. A theorem, algorithm, measurement or physical mechanism can be the first available input.

#### B.5.MPC:4.1 - Recover the physical difference the answer should resolve

Identify what the recipient needs to understand or change. Trace the effect into its intended use. Vary where or when it reaches the recipient, how long it lasts or the load under which the equipment works. Look for a change that could alter what the recipient can do or establish. If the effect is itself specified, recover the values and operating range the specification covers. For a limit, identify the instants or intervals it covers. Trace when the receiving operation uses the effect and check any timing set by rule or agreement.

Recover what is already available. Start with a physical account, a mathematical result or an executable procedure. Work forward to the decision it could support. At the first step that cannot use the result as it stands, compare what the result establishes with what the step needs. Look for a law, observation or operation that could supply the difference in this arrangement. Keep the conclusions that do not depend on it.

Use B.5:4.1 when the question needs formation or revision. B.5.4 helps recognize the participants and relations of an explained concept in a concrete situation. If the receiving use is unclear, work one small consequence of the available result and ask what it would let someone decide or do. Retain a theoretical question when its answer could enable a worthwhile construction, explanation or later inquiry.

#### B.5.MPC:4.2 - Propose the physical account and the observations it needs

Start where and when the effect is needed or observed. Trace what could produce, transmit or divert it. Use the arrangement to find which parts can interact under those conditions. For each quantity locate its bearer, time and reference. Trace any reading back to what the instrument responds to. Use the governing relation to infer or bound the quantity, marking assumptions. Hold the subject fixed and vary the reference, then allow for what observing could change.

Obtain the physical or operating rule for each interaction you rely on. What maintains its conditions? Distinguish a relation you have established from one you assume. Use A.3.3 to construct the configurations, retained state and allowed continuations. Obtain the governing laws and mechanisms from the subject practice.

**How much of the arrangement do we need?** Hold the proposed description fixed. Vary an omitted interaction or a condition outside the boundary. Could that change the answer? If so, include the difference, justify a restriction or derive a conclusion that survives the variation. For a guarantee consider every permitted continuation. For a claim about what happened, determine which continuations remain possible on the evidence. A bound can settle one question without determining the whole course of events.

When observations supply an input or test a consequence, construct the relation between the sought quantity and the indication. What does the instrument respond to directly? Work back through each intervening interaction. Use C.16.MR §4 for the measurement relation and C.16.IR §4 for what the indications can settle (C.16 §§5.3–5.4). Carry the compatible values into the decision (§4.3). Obtain a tighter bound or a further observation where the uncertainty matters. If a weaker question is useful, explain what answering it contributes and what remains open for the original use.

**Are we in a position to judge agreement?** Use the model of the process to predict the quantity and the model of the measurement to interpret the reading. Compare them at the same event, allowing for any interaction with the instrument. Alternatively, use both models to predict the indication. Apply the criterion for this inquiry, allowing for uncertainty in both the prediction and the measurement. In each possible account use one value for a shared input and work out its effect on each side. Include errors peculiar to either side. If acceptable and unacceptable discrepancies remain possible, trace the difference back to the uncertain inputs. Try an observation whose possible readings separate the two accounts and check it against the other possibilities (§4.3).

Return a proposed physical account and its consequences under stated conditions. An unknown interaction or calibration is a useful missing contribution when it determines which mathematical question can be constructed.

#### B.5.MPC:4.3 - Construct an interpretable mathematical question and expression

Choose mathematical objects for the participants, quantities and relations the physical account distinguishes. Specify what an admissible input represents, what each operation does to that interpretation and how to read the result. Could the same mathematical object represent several physical situations? What conclusion, if any, holds for all of them?

Derive the mathematical constraints from the physical rules. For each step identify what it assumes about preparation, permitted changes and observation. A necessary condition can rule out a proposal. To obtain an executable construction from a mathematical solution, show how to realise it under those same conditions. Use C.29:4.1 for correspondence and return. When an operation or a compressed representation must preserve a result, use C.29.1 to compare performing the source operation and then transferring its result with transferring the inputs and then performing the receiving operation.

**Will a sequence still work?** Match the inputs and outputs at each join. For an exact result, use the comparison above at each step. Can we perform the translated step on each transferred input where it is due? Does it give the transfer of the required output, including what the next step needs? Start with the transferred input. After each step this gives the transferred result so far, hence the result of the whole finite sequence. Can we read the required answer back from it? To preserve the rule for putting operations together, check also that the operation leaving every input unchanged translates to the identity and that translating any permitted pair of successive operations gives the same operation as composing their translations. Apply this to each prefix and its next operation. Establish the equalities on the inputs the claim covers. Translating every operation to the identity could preserve both laws of composition while losing a change that the calculation must represent. Check that any other decomposition of the same operation gives the same result. For an approximation, take the full range of error at a join through the next operation. Separate tolerances for individual steps need not secure the final tolerance (§4.4).

Try to defeat the interpretation. Find two permitted histories that yield the same representation but require different answers. If you find them, no calculation on that representation alone can distinguish the answers. If you can choose the measurement, [work out when and where the histories are still distinguishable](27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr43---locate-the-incompatibility-without-guessing-its-cause). A reading sufficient for the old purpose can [come too late for the new one](../09-part-c---kernel-extension-specifications/123-c-40-cd---develop-problems-and-ways-of-solving-them-together.md#c40cd53---a-physical-invariant-replaces-a-timed-operation). Retain the missing difference, restrict the cases or derive a weaker consequence. For a choice among several acceptable actions, test the whole group below.

**How much must the instrument distinguish?** Start at the point of choice. What can we send or set there? For a guarantee, derive for each command which physical situations permit its execution and ensure that every allowed execution produces the intended effect within the stated limits. For each reading recover the situations that could have produced it ([C.16.IR §4.3](../09-part-c---kernel-extension-specifications/29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir43---obtain-values-or-bounds-without-losing-alternatives)). Include what the target itself tells the operator, everything else the operator can use in time and any changes before the command takes effect. If no situation in the model fits an actual reading, check the report and the assumptions before choosing. For each nonempty group keep the commands that work throughout it. One suffices if we can prescribe the command. If the operator may choose its form, [preserve that choice](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic42---decide-when-the-form-of-command-may-change). When choices are divided, group the situations separately for each participant by what that participant can tell in time. Try one setting per group for each participant. Check the combined command in every possible situation. If one participant is free to choose among settings, include every choice left open and what the others will know when they choose. If it fails, reconsider those choices together (C.32.LCA §4.4). To rule out a common command for a single chooser, account for every setting available in time. Show for each that in some case in the group it is unavailable or forbidden, or that an allowed execution could miss the intended effect or violate a limit. If none works throughout, each choice on that information can fail in some compatible situation. Checking pairs alone can miss this obstruction when different pairs rely on different commands.

**Where did we lose the choice?** Establish the range of physical situations the conclusion must cover. Check that the model includes them and represents the available controls and initial states. For each situation consider what the apparatus could do from that start. If no command could secure the effect even with that situation fully known, try changing the means of acting or preventing the equipment from reaching that state. If you would have to change the target or a limit, establish what sets it and who could revise it. When each possible situation admits a command, group the situations successively by what the instrument reports, what the computation retains and what the operator can use by the deadline. Include any other information actually available at each choice. For any group with no common command at the point of choice, work back to what distinguished those situations. Did the instrument ever register that difference? If it did, trace where the distinction disappeared. Otherwise look for a measurement that could reveal it in time. A new display of the same insufficient reading cannot restore the missing fact. If the computation merged distinguishable inputs, change its state or update rule (CMP.16 §4.2). If it kept the distinction, follow the operator’s reading and access to it (NOT.1 §4.3, NOT.7 §4.2). If an early signal can guide another measurement but will disappear, [design the question and the later reading together](../06-cluster-a-iv-a---signature-stack-boundary-discipline/20-a-6-3-rt-oe---construct-an-operative-expression.md#a63rtoe45---perform-the-operation-and-repair-the-expression).

**Must we choose the form of command before the reading?** One form can work for some readings and another for the rest, yet neither may work throughout. [Work out what to report](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic43---which-indications-can-share-a-signal) from the decisions still open. If the sender must report before learning the target, each signal has to support a [rule for acting on the later information](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943413---what-can-i-prepare-without-knowing-the-answer). Which moves must it serve? Use the [interval construction and display test](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic45---where-must-a-calibration-display-change) when each command for a target works on one closed interval of a measured parameter. Check the targets, readings and other conditions there (§5.1).

**Can we turn the question round?** Keep the interpreted relations. Identify what the new question supplies and what it asks for. Release a former given only if it can now vary. Substitute what is now given, apply the limits of the new task and retain all simultaneous solutions within the physical and computational limits. Read off the possible values of the new unknown. Substituting them back checks a proposed solution. To exclude other values, show why every admissible solution must obey the restrictions you used.

If none works, check whether a target value or limit is open to revision. If it is, let it vary while holding the other commitments fixed. Find the values for which a complete solution exists. For one choice among finitely many settings, take each through the physical relation. Collect the revisions it would satisfy in every physical situation the chooser still has to allow for. Take the union across settings we are free to prescribe. For successive decisions use a whole rule that acts on the information available at each decision in place of a setting. If a revision changes that information, work out the rules afresh. To derive the set without listing it, eliminate the other unknowns from the constraints. Establish necessity from those constraints and sufficiency by constructing an admissible setting for each retained value. Keep gaps and open ends. A bound on the set can rule out a request. Before offering the bound itself, find a solution attaining it. If the bound cannot be attained, check which attainable values, if any, would still serve the recipient. Return those options to whoever can change the target or limit. If no value works, identify what still prevents the effect. With uncertainty, respect the order of decisions above. Can the participants secure the result together using only the information and authority each will have when choosing? See [§5.1 of B.5.MPC.R](27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr51---a-robot-receives-a-new-deadline-then-keeps-moving-during-a-pause).

An equality constrains quantities. A program assignment changes a stored value. Check the dimensions, scale, sign and range of each expression, then choose how to compute the required result (C.29.2).

**Let the notation reveal a missing operation.** Which distinctions must we see together? Which relation must we follow through the calculation? Try the operation on a compound expression. Read the result back in terms of the physical participants. If the notation hides a difference, can we give another value to a feature that already carries meaning? Check whether old expressions would acquire a second reading. If the feature is already in use for another distinction, try one the notation leaves free. After combining, transforming and transmitting the expressions, recover each participant and event needed for the calculation under the user’s conventions. Could two assignments give that same expression and require different operations or answers? See §5.1 for a change of notation that preserves an earlier convention.

Choose a different representation or develop one if the operation remains hard to express. To follow a chain of interactions back to its starting point, represent the participants and their connections (§5.2). To check that every change takes an item from one state to another, lay out the mutually exclusive possibilities side by side (§5.3).

When a quantity recurs, give its occurrences separate indices (A.6.3.RT §4.1). Which participant, event and reference does each concern? What would make the values equal? Derive the result before imposing equality. Which differences have to be measured, bounded or prevented, and which disappear from the answer?

For readings relative to an origin, express the positions `nᵢ` and the origins `bᵢ` along one fixed axis at the same scale, without wraparound. If `rᵢ = nᵢ − bᵢ`, subtraction gives

`n₁ − n₀ = r₁ − r₀ + (b₁ − b₀)`.

A common origin cancels. If it could change, find the shift, retain its possible values or establish why it does not matter for the intended decision. For a prescribed displacement solve the same relation for the target reading `r₁`. Who can relate the observation and the command to their respective origins before the command takes effect?

**Do we need to know the shift?** Suppose we ask for a displacement from `L` through `U` on one axis, with a constant scale and no wraparound. Express the original start as `x` counts from the zero used for execution. With `h > 0` units of travel per count, reaching the integer target `q` exactly gives `(q − x)h`. At the end of the command we need

`x + L/h ≤ q ≤ x + U/h`.

For each possible combination of starting count and scale, keep the integers in that interval that the device accepts. Respect any relation between the two quantities. A target common to all the sets does the job even if it produces a different displacement in each case. If each set has a target but none is common to all, what observation would restore a choice?

If the device can instead add a given number of counts, ask how far it will already have moved when it starts adding. A changed zero alone need not change this command. For either form [work out how much uncertainty the reading can leave](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic44---should-we-set-a-position-or-add-a-movement). If an earlier instruction can still move the device **after** the new command finishes, find when the displacement has to be within tolerance (§4.1). For each form of command, include all movement up to each such instant. For a whole interval, bound the excursion between observations too. With a new zero or a change of controller, [check the order of the effects](../09-part-c---kernel-extension-specifications/148-c-43-ct---keep-control-through-a-change-of-controller.md#c43ct44---fit-the-last-and-first-interventions-together) before asking for a more accurate reading ([B.5.MPC.R §5.4](27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr54---a-motion-command-changes-its-unit-and-starting-point)).

#### B.5.MPC:4.4 - Obtain a sufficient consequence or construct its computation

Choose the result the use needs: a value, distribution, statistic, bound or property of ongoing behavior. A witness can establish one feasible arrangement; a counterexample can refute a general claim; a proof can establish an obstruction; a bound can settle a threshold decision. Compute an exact numerical answer only when that answer contributes to the use.

When a procedure is needed, construct its inputs, retained state, elementary operations and output interpretation. Explain how it obtains the mathematical result and why it terminates, or which property it preserves during continued interaction. C.29.2 supplies this formulation work; the relevant algorithmic or mathematical Method supplies the construction and its argument. B.5:4.2 and B.5:4.3 help recover a construction or a decisive proof step that the available explanation leaves inaccessible.

Read the computation back through its interpretation. Which state records work still to do? Which distinctions must survive the next operation? Can the procedure return the evidence needed to interpret a failure as well as the result of a success? If a state transition could represent several physical events, establish which conclusions hold for all of them. Compare recovering a witness of failure (§5.2) with recovering the state of a physical process (§5.3).

**How accurately must we compute?** Carry the possible inputs, numerical errors and execution outcomes into the physical quantity the user cares about. Keep shared conditions together. For an inclusive upper limit, an upper bound within it settles compliance. An upper bound above the limit can be loose. To establish a breach of the guarantee, show that a violation is attainable. For a rounded command, compare the attainable values before rounding with the boundaries between commands. If they straddle a boundary, identify which commands could actually be issued, including the rule at a tie. Trace each through the physical conditions that could cause that choice. For nearest-step rounding on a uniform grid within range, the distance to a nearest point is at most half a step. Convert it to the quantity of interest using the physical relation. If every possible effect is within the allowed limits, deciding the exact rounding may add nothing. Otherwise follow the failing combination back to the assumption, calculation or execution that permits it. Section 5.1 follows the rounding error back to the physical quantity.

For a resource claim include obtaining the input, representing it and interpreting the output. Determine which costs recur as the arrangement changes and which results can still be used. A bound on the work after input preparation leaves the preparation cost open.

Use a supplied proof or computation when its premises, meaning and relevant resource conditions fit. If an operation is missing, suppose its result were available. Which effect of having it would let the next operation proceed? Look for that effect in what the arrangement can already do, including the part of a failed attempt that worked ([C.39.INV §4.2](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv42---turn-a-familiar-means-into-a-source-of-effects)). A conditional answer or a bound can settle the use while the larger construction remains open.

#### B.5.MPC:4.5 - Connect the computation to preparation, execution and observation

Begin with the abstract input and explain how the proposed arrangement represents it. Then identify the system actions that perform the operations and the observation or final state from which the result is read. Use C.29.3 for this realization comparison.

Compare two routes for the input:

~~~text
abstract input → stated computation → abstract result
abstract input → prepared system → system operation → interpreted result
~~~

Does the second route preserve the equality, bound, statistical agreement or behavioural property the receiving use needs? Establish preparation and interpretation separately. The relation that lets us read a quantity from a physical state need not give us a way to prepare that state.

Check the representable range, units, origin, initial state and permitted order. **What can the program prevent?** Try exchanging two quantities at an operation that uses them. If the exchange could change the physical instruction, follow each quantity from its source into that operation. If the inputs play different roles, try giving those roles distinct types in the interface. Specify the operations each admits. On the same axis with one origin and scale, subtract the current position from the target position to find the displacement. Add that displacement to the current position to get the target. Both kinds of quantity can be in metres. A check for two positions still accepts the subtraction in reverse. To catch that reversal, distinguish the target from the current reading at the point of use. When a message supplies the origin or the command mode at run time, check it against the device settings before interpreting the number. If the message and the other available information leave several interpretations open, use §4.3 to find what, if anything, we can still send. Derive how the executing system updates its state from the input. Does that operation replace a value, modify it or require a resource to be available exclusively? What further state must be supplied or held fixed for the correspondence to survive? Section 5.3 shows how exclusive possession can enforce a limit.

**Could the calculation still change the action?** At planning time, project each proposed command through to its physical consequences. When could the effect still serve its purpose and meet any deadline? Work back to when we can start, allowing for preparation, computation, transmission and the response of the system. If the effect must occur strictly before a limit, allow for that in the start time too. If an early bound already rules out the proposal, return it in time to revise the plan ([C.43 §4.5.1](../09-part-c---kernel-extension-specifications/146-c-43---control-a-process-coordinate-planning-and-correction.md#c43451---coordinate-recurring-work-and-separately-timed-actions)). If the state can change while we calculate, follow it forward from the time of observation with the actions actually in force. Establish what continues to act even if computation stops. Interpret an observed run with the timing it actually had.

Establish the event that completes the requested physical action. Distinguish termination of computation, acceptance of an instruction and completion of its effect. What evidence connects their times? Include any settling interval or other preparation the measurement relation requires.

For a design question return what the proposed realisation can achieve under the stated conditions. For a claim about what happened obtain and interpret the corresponding observations. Follow each observation only as far as the event it establishes.

Use an existing adequate implementation when this comparison is settled for the receiving use. A manual procedure, analog apparatus or controlled material transfer can supply an execution. Its adequacy follows from its permitted operations and interpretation, not from whether it contains digital software.

#### B.5.MPC:4.6 - Which contributions do we need together and which can replace one another?

Take each result where it is used. Trace the operation that supplies it back to the inputs it uses, what it consumes and what must hold while it runs. On paper, omit the operation and see what you could still establish or do. Keep any separately prescribed operation or test (§4.7). Look for another way to supply what is missing. If you find one, check which inputs and assumptions the two ways share. Keep the answer with the derivation, diagram or explanation. A short case may need only a sentence. For a shared design it can help to draw the dependencies.

An **AND dependency** means that the contributions are needed together for the stated inference. Establish that their premises hold for the **same** arrangement and use. With several available configurations, retain the ones meeting each condition and intersect the sets. An empty intersection rules out that route even when each condition is attainable on its own. Check that a surviving configuration also permits the operations together.

An **OR alternative** is a different sufficient way to obtain the result needed by the receiving use. A proved upper bound at or below the limit can establish that the limit cannot be exceeded. If the bound extends above the limit, a tighter bound or an attainable violation can settle what that bound leaves open. Computing the maximum when it exists is another route. Each route retains its own assumptions. Two different approximations do not become sufficient alternatives merely because both return a number.

For a conditional physical consequence, one useful small rendering is:

~~~text
applicable physical account
AND mathematical interpretation
AND (sufficient direct consequence OR sufficient interpreted computation)
→ consequence for the physical question
~~~

A computation needs a procedure, an execution needs an adequate realization, and a claim about observed behavior needs observations and a measurement relation. Stop where the question is answered. An adequate upper bound can save the cost of finding an exact optimizer.

Enter a result where it is used. Recover its inputs and conditions backward, then continue forward with its consequence. If an input is missing, try another sufficient route. Does that route still rely on the missing premise? Agreement between routes that share an assumption cannot establish the assumption.

A failed connection can send the inquiry back to its physical account, mathematical construction, notation, procedure, realization or question. Use B.5.MPC.R to locate the incompatibility, construct a sufficient repair and carry it through the affected contributions. If several causes remain compatible with the observations, obtain a discriminating contribution or use a sufficient conditional result.

For a discrepancy in §4.2, what if the physical system or the measuring device did not operate as specified? What if both did, but either model misrepresents the operation? Derive what each explanation predicts under a change we can make or a condition we can check. Changing either apparatus can restore agreement without explaining the earlier result. See [B.5.MPC.R §§4.3–4.4](27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr43---locate-the-incompatibility-without-guessing-its-cause) and its [meter that changes the circuit](27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr53---the-voltmeter-changes-the-circuit-being-inferred).

B.5.RA supplies argument recovery and B.5.RR supplies general reasoning revision; C.29.1, C.29.2 and C.29.3 supply the transfer, formulation and realization methods respectively. Retain unaffected contributions whose conditions and meanings hold.

#### B.5.MPC:4.7 - Return the consequence and choose what to do with it

Explain the result in the original physical terms. Which change is possible, which is ruled out and under what conditions? Identify the physical operations or observations that give a mathematical witness its force. Where the result is conditional, state which untested condition could change the decision.

For a remaining uncertainty, vary what is still open while keeping the observations fixed. Check whether a required answer or its grounds would change. For a command, group the situations the operator still cannot distinguish in time and check whether any one command works throughout each group (§4.3). If a distinction still matters, trace it to an observable effect and compare the predicted readings or other evidence (§4.2). If the physical alternatives are already distinguishable, at which step does the distinction disappear? Ask for a representation that preserves it or a way of acting that works without it. Locating the gap can prevent further work on the wrong question.

Distinguish the consequence of an obstruction. A mathematical contradiction blocks a construction under its stated premises. A physical restriction blocks an intervention under the applicable laws. An expensive computation can remain mathematically possible while unavailable within the resources of this use. Their repairs can require different questions, arrangements or Methods.

Stop the inquiry when the supported result answers the intended question. Carry out any demonstration, test or execution still required. When development is the purpose, work one consequential variation far enough to reveal a new construction, obstruction or missing operation. Explain which additional action or longer inquiry it could enable. Can the result [suggest another problem worth solving](../09-part-c---kernel-extension-specifications/123-c-40-cd---develop-problems-and-ways-of-solving-them-together.md#c40cd42---construct-a-question-that-the-available-result-makes-worth-asking)? Use B.5 §4.4, C.39 and C.40 to develop the question and the means of answering it. Weigh the gain against the cost of continuing.

#### B.5.MPC:4.8 - Divide work by the result each contributor must supply

Allocate work around the dependencies above. Ask for the formulation when the equation itself is missing. State the question, available inputs, needed contribution and intended use (A.15.9). One agent can supply the physical model, proof and computation. Several can share the work if each can get the explanations needed at the point of use.

Follow one result into action. Who proposed the rule, who chose it and on what grounds? Who checked that it applied, computed the consequence and interpreted it? Which choices did the result lead someone to reconsider? What did they change or decide to keep? Distinguish authority to act, execution and use of the answer (§§5.2–3).

**What could the developer still change without the supplier?** Try changing the effect the recipient needs, the operating conditions or what the recipient needs to establish about the effect. Trace which result would have to be obtained anew. Start from the relations and means that would remain. Can the developer recognise when to redo the operation, supply its inputs and obtain the new result in time? Where the supplier made a choice, recover what distinguished the alternatives. This can expose a need for an observation, a skill or the right to change a procedure while it is still possible to arrange it ([HCE.Reference §4.3](../../dpfs/human-capability-engineering-dpf-suite/suite-reference/05-hce-reference-4---what-changes-when-a-teacher-learner-instru.md#hcereference43---revise-the-professional-arrangement-when-the-learning-promise-changes)).

Derive the preparation needed by tracing the revised calculation back to its inputs and the operations the remaining help leaves to the agent. For the agent’s actual ability, use evidence from comparable work. If doubt still affects the assignment, try such a changed job with the assistance the agent will have. If recognizing the need to reformulate is part of the task, examine the first attempt before suggesting a new unknown or supplying an equation. Whose capability did we undertake to change? It can be a [third party’s](../09-part-c---kernel-extension-specifications/129-c-40-pc---construct-a-worthwhile-problem-and-proposed-contri.md#c40pc41---recover-the-receivers-situation), even when the supplier and recipient already know how to do the work. Trace an instruction from the helper back to [who chose its content](../09-part-c---kernel-extension-specifications/130-c-40-dc---construct-directions-with-support-configurations.md#c40dc42---turn-a-label-into-a-complete-contribution). The helper may be returning a choice the performer made earlier. Following that advice shows neither that the helper made the choice nor that the performer can make a new one (§5.1).

### B.5.MPC:5 - Archetypal Grounding

The following are constructed cases under stated assumptions. They show how the coordinating Method obtains a jointly interpretable consequence. Physical motion, an assembled gear mechanism and an operating admission system require their corresponding physical arrangements and evidence. Start from the available contribution in each case (§4.1). In §5.1 the engineer has the motion model but needs a command. In §5.2 the designer can use a theorem only after establishing which physical contacts its edges represent. In §5.3 an attendant can already control one entrance. What must stay true across two?

#### B.5.MPC:5.1 - Construct a robot command from a motion question

An engineer wants a robot to advance by 1 m along a straight guide. The guide keeps its direction fixed. For this calculation, the effective rolling radius of the driven wheel is 0.05 m; rolling occurs without slip; the transmission makes ten motor revolutions for one wheel revolution; and successful execution advances the motor by one thousand commanded increments per motor revolution. Positive motor motion is defined to produce forward travel. The initial question is a conditional command design under those assumptions. Suppose a rangefinder rigidly attached to the robot measures along the straight guide to a fixed mark ahead. The mark stays ahead throughout the move. Subtract the final range from the initial one to obtain forward displacement, allowing for measurement error. Neither range alone supplies the displacement.

**Can we tell the two ranges apart after substitution?** Write the subtraction as `r₀ − r₁`, using the subscripts for events. Suppose an existing program already uses them for the two rangefinders. Read that expression in the program and it compares two instruments. Instead write `r₀(start) − r₀(finish)` for observations with the first instrument. Now we can change the instrument without changing either event (§4.3).

First construct the relation from the participants. One wheel revolution rolls through its circumference, 2π × 0.05 m. The motor makes ten revolutions during that wheel revolution, so that travel corresponds to 10 × 1,000 = 10,000 motor increments. Let N be the signed number of motor increments completed after the command begins. The modeled displacement s is:

~~~text
wheel revolutions = N / (1,000 × 10)
s = [N / (1,000 × 10)] × 2π × 0.05 m
distance per motor increment ≈ 0.0000314159265359 m
~~~

The factors identify wheel and motor revolutions and the unit of the command. Compare remaining still with rolling through one full turn of the wheel. The final wheel orientations agree modulo one turn, but the travel differs by one circumference. The accumulated count N retains that distinction.

Invert this relation for the target displacement:

~~~text
N_ideal = 1 m / (2π × 0.05 m) × 10 × 1,000
        ≈ 31,830.9886183791 motor increments
N_command = nearest integer to N_ideal = 31,831
~~~

Compute the ideal count from the target and the three parameters, then round. If arithmetic uncertainty straddles a rounding boundary, refine the calculation or retain the uncertainty.

The interface accepts signed relative motor-increment commands from −32,768 to 32,767. It completes a command before reporting success. Thus 31,831 fits, with the intended unit and relative meaning. For the same advance of exactly 31,831 increments, an absolute target would also require the starting count from the zero used to execute it. If a range of advances would do, [how closely must we know that count](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic44---should-we-set-a-position-or-add-a-movement)? Check both range and mode on this drive. A data sheet giving the range only for absolute targets would not establish that the same number fits in relative mode.

Read the completed command back through the physical model:

~~~text
s_command = 31,831 / 10,000 × 2π × 0.05 m
          ≈ 1.00000035756417 m

maximum error from rounding to the nearest increment
          = 0.5 / 10,000 × 2π × 0.05 m
          ≈ 0.0000157079632679 m
~~~

No whole count gives exactly 1 m in this model. Compare the nearest command’s overshoot of about 0.358 μm with the allowed error. The half-increment bound covers rounding alone. Slip, radius error and incomplete execution can change actual travel. Motor counts alone cannot distinguish rolling from slip. Measuring travel needs a relation to position. The largest single positive command here represents about 1.0294056648 m. If even the smallest acceptable distance exceeds that, justify combining commands or change the realization.

Suppose an encoder measures motor rotation. Even agreement with a simulation based on the same no-slip assumption would leave wheel slip open. Could the wheels slip differently under load? Compare travel measured along the guide with the travel inferred from each wheel. If the counter can also change its zero, [account for the reset](27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr54---a-motion-command-changes-its-unit-and-starting-point). For an order that sets speed and duration rather than the number of increments, [change the unknown and test the deadline](27-b-5-mpc-r---repair-a-physical-mathematical-computational-con.md#b5mpcr51---a-robot-receives-a-new-deadline-then-keeps-moving-during-a-pause).

**Change the motion task.** After replacing the wheel we need one move of 1,000 ± 20 μm. Travel per increment `h` stays fixed but can be anywhere from 30 to 32 μm. Keep the other assumptions. Exact calibration leaves at most 16 μm rounding error. How coarse a report can we use?

We need `980 ≤ Nh ≤ 1,020`. For a report leaving `[a,b]` possible, take `N = ceil(980/a)`, rounding up. This works if the count fits the interface and `Nb ≤ 1,020`. A larger count cannot cure an overshoot. At 30, 31 and 32 the possible counts are {33, 34}, {32} and {31}. We need at least three replies if the reply alone determines the command.

**Build the report from the commands.** Each positive count N covers `[980/N, 1020/N]`. Start at 30. Among ranges containing that point take the one reaching furthest right. Repeat at its right end until reaching 32. This gives 33, 32 and 31. A calibration service can send the index of a range it can certify. In overlaps either will do.

**What if we learn the target after calibration?** Suppose we may be asked for either 1,000 ± 20 μm or 2,000 ± 20 μm at **any** allowed h, with only the report and the target to guide us. The reply for 33 could mean 30 or 30.8. The longer move needs at least 66 increments at 30 but at most 65 at 30.8. Redesign the report while the service can still measure h.

At each step choose the furthest reach for each target separately, using `[1980/M, 2020/M]` for the longer move. One reply must support either choice, so stop at the nearer end. Repeat from there. The successive pairs (N,M) are (33,66), (33,65), (32,65), (32,64), (32,63), (31,63). The service certifies the common range and sends the pair index. Once the target arrives, use its count.

**Why is this a minimum?** This is the [interval construction in B.5.MPC.IC §4.5](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic45---where-must-a-calibration-display-change). Both targets remain possible at every step size. A pair of counts is one [rule for answering later](../09-part-c---kernel-extension-specifications/105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c3943413---what-can-i-prepare-without-knowing-the-answer). Its common interval cannot extend past the earlier of the two ends. Each of the six pairs attains that limit from the point reached.

**Would it help to tell the service the target earlier?** With exact calibration the longer move alone needs four codes by the same rule (66, 65, 64, 63). If the service knows the target before coding and the operator knows it before acting, four codes suffice for either move. If only the operator learns the target early and cannot pass it on, the service still needs six codes. Cutting the range at every switch of either separate plan gives an upper bound of one plus the two and three switches. Here the joint construction needs all six.

**How accurate must the instrument be?** Return to the two moves. Let `y` be the only reading of h before rounding, in μm per increment. Allow every `30 ≤ h ≤ 32` and every error `|y − h| ≤ e`, with `e ≥ 0`. At each change of command pair above, the next pair works from `L` and the previous one up to `R`. Where can we put the switch?

At a switch `t` in the reading, the old pair may have to work up to `t + e` and the new one from `t − e`. Choose `L + e ≤ t ≤ R − e`. Either pair works at the switch. The five overlaps are disjoint, in order, with widths `62/429, 25/88, 29/208, 15/112, 65/248`. Their midpoints therefore suffice for `e ≤ 15/224` with the same six codes.

**Could more codes help?** At each overlap one count drops by one. For that target, just below L we need at least the old count and just above R at most the new one. For the longer move, 63 increments work from `1980/63` and 64 up to `2020/64`. If `e > 15/224`, even the unrounded reading midway between these limits fits steps on both sides of the entire overlap. No count works for both.

**Check an actual display.** Suppose it reports only the nearest multiple of `δ > 0` without saturation. A switch now needs a boundary `(k + ½)δ` between displayed readings. For each overlap try the first boundary at or above `L + e`. Does it fall at or below `R − e`? Five checks suffice. If an interval has no boundary, one display value can come from a step just below L or one just above R. The required counts conflict.

The bound `e + δ/2 ≤ 15/224` suffices for any grid alignment. Even outside it, a particular grid can work. For example, take `δ = 1/7` and `e = 1/224`. The five switches can be `427/14, 429/14, 435/14, 441/14, 443/14`. Shift the grid by half a division. Now one boundary at `220/7` falls exactly at L for the change from 64 to 63 and the next at `221/7` exceeds R. Neither allows for the error.

Use the calculation to specify the instrument before qualification (B.5.1:3). With saturation or restricted errors, test both targets on the actual steps consistent with each display value (§4.3).

**Who can set up the next instrument?** The engineer buys the display and asks the calibration service to teach the technician on the next shift to locate the switches after a change of wheel. Suppose a service message gives the exact switch points the technician worked out and saved last time. It restores access to the technician’s decision. Before sending the new points, let the technician try with the changed step range and the usual records. Look for how they determine which counts can still work on either side of a switch (§4.8).

#### B.5.MPC:5.2 - Use two-colouring to answer a gear question

A designer asks whether every gear in a connected arrangement can rotate while all specified meshes remain engaged. The supplied idealized account has parallel, fixed axes, external gear contacts and positive pitch radii. View every rotation from the same side. At each external mesh, the two gears have opposite signs of angular velocity. Contact geometry and tooth compatibility are additional physical conditions; this first question concerns the consistency of rotation directions.

Construct a finite undirected graph. A vertex represents one gear and an edge represents one of the stipulated external meshes. Assign colour 0 to one rotation direction and colour 1 to the other. An edge requires different colours at its endpoints. This expression makes the physical question a mathematical one: can the vertices be assigned two colours while satisfying every edge? The edge lets us follow a succession of contacts even when their order is hard to see in the assembly (§4.3).

The graph records contact, not geometric closeness on the page. A drawing with crossing lines does not add a mesh between the gears at that crossing. If some contacts are unknown, an odd cycle of established external meshes already rules out nonzero rotation of the gears in that cycle under the stated conditions. Additional meshes cannot remove that obstruction. A colouring of the known edges establishes compatible directions for those edges. To extend it to the entire arrangement, establish that all remaining meshes permit compatible directions, for example from a rule about how the two groups may mesh.

Obtain either a colouring or a witness of failure by the following procedure.

1. Choose an uncoloured vertex as a root. Give it colour 0, depth 0 and no parent; place it on a waiting list.
2. Remove the first vertex from the list and inspect its neighbours. Give each uncoloured neighbour the opposite colour, record the removed vertex as its parent, give the neighbour depth one greater and append it to the list.
3. For a coloured neighbour, compare colours. If they agree, use that edge and the two parent paths to construct the odd-cycle witness explained below, and return it.
4. Continue until the list is empty. Start another root if an uncoloured vertex remains. If every edge joins different colours, return the colouring.

Each vertex enters the queue once at most. Parent paths reach a root because depth decreases. The procedure terminates on a finite graph. With adjacency lists and constant-cost vertex records and queue operations, the work is at most linear in vertices plus edges, including recovery of a witness. A contradiction may stop it early. That count starts with a contact list. It does not pay for discovering the meshes. For a claim about the mechanism, check each edge of the returned cycle against the stated contact rule and the evidence of engagement. Ask the designer about a missing contact fact if needed.

Work a square contact cycle with gears A, B, C and D and contacts AB, BC, CD and DA. Starting at A gives A colour 0; B and D colour 1; and C colour 0. Every contact joins opposite colours. The groups {A,C} and {B,D} therefore give compatible direction choices. Reversing both groups gives the other choice.

Four equal pitch circles can be placed with centres at the corners of a square of side twice the pitch radius to obtain those contact incidences; tooth engagement and motion under load require the corresponding mechanical design.

Now work three gears with contacts AB, BC and CA. Starting at A gives B and C colour 1. Edge BC then joins equal colours. Its endpoints' parent paths B–A and C–A, together with BC, give the three-edge closed path B–A–C–B. Alternating directions around three external contacts asks B to have both directions at once.

The same reasoning constructs a failure witness in a larger graph. For a same-colour edge, follow its endpoints' parent paths until their nearest common vertex. Discard the shared path beyond that vertex. The retained paths have even total length because the endpoints have the same depth parity. The extra edge closes a simple odd cycle. Alternating two colours cannot satisfy every edge of an odd cycle. Conversely, if the procedure finishes without such an edge, its returned colours satisfy every listed constraint.

The physical interpretation can be made quantitative without hiding the direction question. Let rᵢ be a gear's pitch radius and ωᵢ its signed angular velocity. Ideal external meshing with fixed axes gives:

~~~text
rᵢωᵢ + rⱼωⱼ = 0 at each mesh
qᵢ = rᵢωᵢ, so qⱼ = −qᵢ
~~~

For a two-colouring, choose any nonzero value q for one colour and −q for the other, then set ωᵢ = qᵢ/rᵢ. This satisfies those kinematic equations.

For an odd cycle, following the equations around the cycle gives q = −q and hence q = 0. In a connected graph all gears then have zero angular velocity. Thus the odd cycle excludes the requested nonzero coupled rotation under the stipulated contact model; a stationary arrangement remains compatible with the equations.

Return the cycle as the set of physical contacts responsible for the obstruction. Removing one contact from the triangle leaves a chain and permits alternating directions. Deleting only its graph edge leaves the physical obstruction in place. An internal gear contact or a moving carrier changes the contact rule and requires a revised physical account before the colouring test is reused. Who chose the rule for these contacts? Who ran the colouring procedure? Which meshes did the designer reconsider on seeing the cycle? The designer might retain the gears and change the carrier. Check the scope of the calculation again (§§4.4, 4.8).

A compatible direction assignment answers this bounded question. It does not establish adequate torque, tooth phasing, freedom from interference or motion under the intended load. For those questions, retain the graph result and obtain the missing mechanical contribution. The common Method supplies the contact interpretation, the connection to the computational witness and the return to the design. The gear account and graph argument supply the substantive rules that make that return possible.

#### B.5.MPC:5.3 - Maintain an admission bound through material tokens

A demonstration room should contain at most three visitors. Initially the room is empty and three material cards are available. An attendant gives a free card to one visitor before entry. That visitor keeps it while inside and returns it after leaving. A new visitor waits for a card when none is free.

For this case, every entrance and exit follows the procedure, each card is assigned to one visitor at a time, and cards are neither lost nor duplicated. Taking a card removes it from the free stock. A photograph or printed copy of the card is not accepted for entry. Who set the admission rule? To find out how the limit held on a particular visit, trace what each attendant and visitor did with the cards (§4.8).

First consider a moment when every assigned card is held by a visitor inside and every other card is free. The one-card-per-visitor rule gives:

~~~text
occupancy = 3 − number of free cards
~~~

During admission and return, cards can also be held by visitors outside. A visitor may hold a card while waiting to enter; a departed visitor may be walking to its return point. To preserve the physical meaning during those intervals, give each card exactly one of four states (§4.3):

| State | Physical interpretation |
| --- | --- |
| Free | The card is available for a new admission. |
| Reserved | The card is held by a visitor who has not yet entered. |
| Inside | The card is held by its visitor inside the room. |
| Awaiting return | Its visitor has left, but the card is not yet free. |

Let F, R, I and E count cards in those four states. Every card occupies one state, so F + R + I + E = 3. Under the visitor-to-card rule, occupancy = I. Therefore:

~~~text
occupancy = I = 3 − F − R − E
occupancy ≤ 3 − F ≤ 3
~~~

The transition procedure has four ordinary operations: issue one free card to a waiting visitor; admit that card's visitor; let the visitor leave with the card; and return the departed visitor's card to the free stock. Their state changes are Free → Reserved → Inside → Awaiting return → Free. A cancelled admission can return a Reserved card to Free while its visitor remains outside.

Each operation moves one existing card between states. Issuing a card requires a free card; entering requires its exclusive reservation; returning it requires that its visitor is outside. Those conditions preserve the total stock and the association between visitors inside and Inside cards. The argument establishes the capacity bound for every sequence of those permitted operations, including overlapping visits.

Work two entries followed by one exit:

| Operation just completed | F | R | I | E | Occupancy |
| --- | ---: | ---: | ---: | ---: | ---: |
| Initial arrangement | 3 | 0 | 0 | 0 | 0 |
| Issue card A | 2 | 1 | 0 | 0 | 0 |
| Visitor A enters | 2 | 0 | 1 | 0 | 1 |
| Issue card B | 1 | 1 | 1 | 0 | 1 |
| Visitor B enters | 1 | 0 | 2 | 0 | 2 |
| Visitor A leaves | 1 | 0 | 1 | 1 | 1 |
| Return card A | 2 | 0 | 1 | 0 | 1 |

Subtracting the free count from three bounds occupancy from above during handover and return. It gives the exact occupancy when R = E = 0. That distinction changes what an observer may infer from the same stock. The admission rule can preserve the bound without an exact instantaneous occupancy readout.

Connect the abstract transition rule to the physical means. Exclusive possession realizes consumption of a free token. Carrying it through entry preserves the visitor association. Once the visitor enters, returning the card only after exit prevents its use for a fourth visitor while the first three remain inside. If a visitor passes their card to someone outside while staying inside, the allowed-transition premise fails: the reused card no longer represents one occupied or reserved place. The attendant needs to know that a free card is available and be able to give it to just one visitor. The person counting free cards need not have authority to admit anyone.

For two entrances keep the total stock of accepted cards at three. A copied stock of three additional accepted cards permits six simultaneous admissions, even if both attendants follow their local rule correctly. A shared pool of the original three cards preserves the common bound.

Partitioning those cards, for example two at one entrance and one at the other, also preserves it. The partition can make a visitor wait at one entrance while a card is free at the other; redistribution then needs a transfer of an existing free card.

The stock and transfer rules let attendants execute a finite-state admission procedure with material cards. Changing the stock or the return rule can break the occupancy guarantee even when the counting arithmetic stays correct. To recover occupancy at a particular instant yesterday we need evidence about that instant. A reliable record of I would do. So would simultaneous records of F, R and E, or a complete history of the transfers from a known starting state. We need no visitor names for the count. The bound alone cannot give it. Return to §4.2 to decide what the observation must establish.

### B.5.MPC:6 - Bias-Annotation

| Likely bias | Consequence for this work | Corrective action |
| --- | --- | --- |
| Familiar equations dominate the physical account | A calculable proxy hides a difference the user needs. | Hold the proxy fixed. Can the requested quantity change? For action, does any one command still produce the intended physical effect within limits across all remaining possibilities? |
| Successful computation dominates interpretation | A number or certificate is accepted without its meaning in the physical arrangement. | Take the result back to the physical arrangement. Which observations or actions correspond to the operations the calculation relies on? Establish the connection the proposed use needs (§§4.3–5). |
| Diagram familiarity hides physical assumptions | A graph edge is treated as a real contact, or its meaning changes across an example. | Construct the contact or interaction list from the subject account and label the relation that each edge represents. |
| Digital implementation is treated as the default | Material or manual realizations are overlooked even when they answer the question. | Compare their input preparation, permitted operations and result interpretation with the computational need. |
| A precise answer hides an uncertain premise | Small numerical error is reported while model or measurement uncertainty can dominate the result. | Carry the uncertain physical premise into the returned consequence or obtain the measurement that can settle it. |
| Contributor identity substitutes for usable grounds | An expert or AI report is trusted beyond what its stated assumptions and explanation support. | Recover the connection consumed by this use and obtain the missing explanation or evidence from a capable contributor. |

These biases can affect an individual reasoner or a team. Apply the correction at the missing subject operation, correspondence or observation.

### B.5.MPC:7 - Conformance Checklist

Use these checks on the claimed joint result and its explanation. They establish conformance to this Method's stated use; physical validity and any stronger assurance claim require their applicable subject evidence.

| Check | Content to inspect |
| --- | --- |
| CC-MPC.1 — Receiving question | The explanation identifies the physical difference to be resolved and what the supported answer enables. |
| CC-MPC.2 — Physical premises | Participants, interactions and operating conditions are sufficient to recover the mathematical question; consequential assumptions remain distinguishable from observations. |
| CC-MPC.3 — Interpretable construction | Important quantities, structures and operations have meanings that survive the construction, and a lost distinction either leaves the use intact or changes the returned result. |
| CC-MPC.4 — Obtained consequence | The proof, construction, bound or computation reaches the requested instance or range under its stated conditions. A result about part of the arrangement identifies what it establishes for the whole question and any operation still needed. |
| CC-MPC.5 — Executing arrangement | Any realization claim connects preparation, system operations and result reading. Range, units, initial state and ordering are recovered wherever they change the inference. |
| CC-MPC.6 — Joint and alternative dependencies | Jointly needed contributions remain together; alternative routes each satisfy the receiving need under their own conditions. A shared premise remains shared across alternatives. |
| CC-MPC.7 — Notation in use | The expression supports the needed operation under explained or familiar rules; new subject conclusions are justified by that operation rather than presented as mere re-expression of givens. |
| CC-MPC.8 — Supported return | The consequence is interpreted in the physical question with the bounds and uncertainties its use consumes. Conditional design and observed performance remain distinguishable. |
| CC-MPC.9 — Useful continuation | The explanation settles the use, identifies a missing contribution or justifies the next question. For adaptation, the developer can trace a change in the physical question, intended effect or operating conditions to the first operation to redo and determine who can perform it with the remaining means. |

A short sufficient calculation can satisfy these questions without separate records for each row. A shared or consequential result retains enough of the derivation, interpretation and evidence for its receiver to inspect the connections.

### B.5.MPC:8 - Common Anti-Patterns and How to Avoid Them

| Misuse | Failure visible in the worked cases | Repair |
| --- | --- | --- |
| Substitute the right number into the wrong command | A count of relative motor increments is treated as an absolute wheel-position target. | Recover the interface's counted participant, unit and initial-state use; construct the input it accepts. |
| Check only the middle calculation | The robot arithmetic is correct while rolling or successful completion remains unsupported for an actual-travel claim. | Add the physical and observation contributions consumed by that stronger claim, or return the conditional design. |
| Treat a sufficient abstraction as complete physical design | A gear colouring is taken to establish torque or mechanical compatibility. | State which property the construction establishes. Could the design fail with that property unchanged? For gears, what else would have to hold for compatible directions to give motion under load (§5.2)? Obtain the missing mechanical grounds. |
| Repair the drawing while leaving the arrangement unchanged | An odd-cycle edge is deleted from the contact graph but the gears remain meshed. | Trace the obstruction to the interactions the drawing represents. Check both the contacts shown and the rule applied to each. Correct a mistaken drawing or rule on physical grounds. If the obstruction holds and the requested motion is still needed, work out which interactions to change. Derive the result again from the supported relations (§5.2). |
| Count reservations as occupants | Three cards outside the free pool are reported as three visitors inside during handover. | Follow each transfer. When can the resource be unavailable without the place being occupied? Account for those states, here Reserved and Awaiting return, or give the bound that still holds (§5.3). |
| Preserve local rules while duplicating a shared resource | Each entrance has its own three-card stock and both are used for one room. | Trace what each entrance can issue to the same limited stock. Share or divide the stock so no unit can be issued twice at once. When transferring a free unit, withdraw it from one allocation before adding it to another (§5.3). |
| Traverse every contribution before using a sufficient result | A proof excludes a design, yet simulation and implementation continue as compulsory stages. | Return the proved physical obstruction under its assumptions. Revise the design question if the work calls for another option. |
| Ask a contributor for an unexplained answer | The receiver gets a count, proof or program whose needed meaning cannot be recovered. | Request the interpretation, decisive argument or operating condition required by the next use. |

### B.5.MPC:9 - Consequences

The practitioner can assemble a useful answer from contributions obtained at different times and from different people, AI systems or established sources. The resulting explanation identifies how the answer concerns the physical situation and which premise or operation would change it. That makes a partial result useful: a bound can settle a decision, an odd cycle can locate a design obstruction, and an unresolved command meaning can direct one precise request.

The method also changes what work is commissioned. Instead of asking for another undifferentiated simulation or report, a team can ask for the missing physical relation, retained state, constructive algorithm, measurement or realization. An adequate contribution remains available when an unrelated part changes.

This connection work has a cost. Recovering an unfamiliar source, learning notation or obtaining a physical premise can take more effort than calculating the displayed answer. Spend that effort where it changes the receiving use.

### B.5.MPC:10 - Architectural Rationale

#### B.5.MPC:10.1 - Why the connection is a Method

The receiving physical question joins several operations whose local success has different meanings. Derivation establishes what follows within a mathematical account. A physical explanation supports the choice of that account for a phenomenon. A procedure obtains a represented result; its realization connects that procedure to available system behavior. Coordinating these operations requires preserving their result dependencies while selecting a useful next contribution.

The epistemological and methodological contributions meet in the use of a result. Axiomatization can make the objects, premises and permitted constructions explicit. A physical postulate contributes to empirical knowledge through an interpreted model whose consequences can be compared with observations. Computational formulation and realization let agents work through consequences using specified operations on represented inputs.

The practitioner connects these contributions to obtain and apply knowledge, then uses an encountered limitation or a newly available operation to change the method or pose another question. Their detailed constructions give substance to the pragmatic question: which further work becomes possible?

A.3.3 can help recover state, C.29 can construct and transfer the mathematical consequence, and C.16 can interpret an observation. Their contributions enter the joint question through the dependencies explained in §4. Section 5.1 shows why the agreement of the physical and computational units matters even with correct arithmetic.

B.5 provides the general inquiry method: recover the question, perform the missing contribution, make its result understandable, and settle or revise the inquiry. This specialization adds the recurring connections among physical account, mathematical interpretation, computational formulation and executing arrangement. The relation is specialization of inquiry coordination and composition with the constituent Methods.

An alternative is to use a fixed forward sequence. That is convenient when every input is new and later stages expose no earlier gap. It becomes wasteful when a theorem supplies the answer, and inadequate when command semantics require an earlier state distinction. The dependency method retains a forward traversal but also supports backward recovery, direct entry and returns after changed conditions.

Another alternative is to let each specialist check only their own output. That can be sufficient when all receiving correspondences are established. Where they are unresolved, a correct local output can remain unusable by the next contributor. Give the connection a receiving question and a capable contributor.

#### B.5.MPC:10.2 - What the sources contribute to the synthesis

Rodin's *Axiomatic Architecture of Scientific Theories* develops a constructive account of axiomatization in which object-forming activity matters alongside propositions. That supports asking how the needed object is obtained and which operations its theory permits. In :4.3–4.4, this becomes recovery of a construction. Physical interpretation requires its subject account; the mathematical construction does not establish that a proposed physical interaction occurs. See [Rodin, 2020, §§4.2.2–4.2.3](https://philsci-archive.pitt.edu/17600/1/bde.pdf).

Fong and Spivak make preservation under composition explicit: a functor preserves identities and composition between categories. The use here is the comparison of corresponding operations, supplied by C.29.1. It explains why relabelling objects alone cannot establish a transfer. A physical approximation may instead need a bound or another qualified relation; the coordinating Method does not require every connection to be a functor. See [*Seven Sketches in Compositionality*, §3.3.2](https://arxiv.org/pdf/1803.05316).

Horsman, Stepney, Wagner and Kendon distinguish the representation of a physical system from the preparation and interpretation needed to use a physical process for computation. Their account supports :4.5's two routes and the distinction between refining an abstract description and realizing it. It also permits input preparation and result reading to differ. The present Method adapts that comparison to a receiving physical question and to useful bounds, rather than adopting their account as a universal definition of all computation. See [*When Does a Physical System Compute?*, 2014, §§VI–VIII](https://arxiv.org/abs/1309.7979).

Turing's 1936 construction of a universal computing machine provides a historical demonstration that an executor can interpret an encoded description of another machine's procedure. That helps distinguish the rule description, its interpreter and the realized operation. The finite interpreter in C.29.2:5.1 provides a small entry to that distinction. Use C.29.2 for the computation-specific cost account when a resource limit matters; :4.4 carries that cost and the computation's meaning into the joint use. See [Turing, *On Computable Numbers*, §6](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf).

These contributions answer different construction questions. The synthesis is to hold their input and result meanings together for a physical use, inspect their joint and alternative dependencies, and let a failed connection determine the next contribution. It preserves mathematical, empirical and realization grounds at the points where they are needed.

#### B.5.MPC:10.3 - Why notation and understanding remain part of the work

An expression can help a practitioner perform a construction. Macbeth's account of paper-and-pencil reasoning explains how a diagram or inscription can participate in the reasoning, including by allowing the same content to be analysed in more than one way. Dutilh Novaes examines formal languages as cognitive tools whose use depends on learned abilities to read and manipulate signs.

These accounts support the operative expression step in :4.3. They do not establish that a notation improves every task or that a human learning effect transfers unchanged to AI. See [Macbeth, 2011](https://doi.org/10.1093/philmat/nkr006) and [Dutilh Novaes, 2012, §§3.2, 5.2 and 6.1](https://doi.org/10.1017/CBO9781139108010).

An expression earns its place by what its user can infer, construct or check with it. Sections 5.1–5.3 show how naming an operation, representing its participants or distinguishing the states it changes affects those inferences.

A second alternative is to make one formal language carry the whole inquiry. This can help when a language expresses the required physical, mathematical and execution distinctions and its users can work with it. If it cannot express a necessary distinction, use another representation or develop the language. Retaining interpretable correspondences allows several forms to contribute without assuming that one form covers the whole problem.

Levenchuk's [2012 robotics account](https://ailev.livejournal.com/1034484.html) describes difficulty combining familiar speed calculations, several distance quantities, program expressions and physical timing. It motivates changing the question while retaining the interpreted relations in :4.3, and examining the timing of observation and execution in :4.5. To design the measurement, recover what the controller must distinguish before it chooses a command (§4.3).

AI can reduce the cost of obtaining a calculation, candidate proof or explanation while leaving the choice and interpretation of the receiving question open. Klowden and Tao’s distinction (§11) prompts the question in §4.8. Who can recover the decisive connection and adapt it when the premise changes? This is a capability to arrange, not an assertion that every participant must reproduce every proof. See [*Mathematical Methods and Human Thought in the Age of AI*, 2026, §4](https://arxiv.org/html/2603.26524v1).

#### B.5.MPC:10.4 - Why a sufficient answer can also open a better question

Deutsch's discussion of foundational theories treats their connections as sources of criticism across areas, rather than relying on a theory's foundational status to settle another question. This motivates examining how a claim about computation constrains a physical proposal and how physical knowledge constrains an executing arrangement. The correspondences require their arguments. See [Deutsch's interview on *The Beginning of Infinity*](https://beginningofinfinity.org/interview/).

The same connection work can generate a worthwhile next problem. In §§5.1–5.3 the assumptions that remain open, the physical source of an obstruction and the cost of enforcing a bound each direct a different continuation.

A sufficient answer remains a stopping point when the use is complete. When inquiry development is selected, retain the useful connection and work a consequential change to the question or apparatus. A general invitation to keep exploring supplies less direction than the obstruction or newly available operation.

### B.5.MPC:11 - SoTA-Echoing

The synthesis connects physical interpretation, mathematical operations, computation and realization. From the physical account and available observations, derive what you can predict or do. From a required effect, work back to the computation and observations it takes to achieve it (§§4.3–4.5). The sources below supply advances and alternatives. The three cases are constructed under their stated conditions.

**How should a discrepancy between a physical prediction and an indication be investigated?**

Dounas-Frazer and Lewandowski's 2018 account of experimental modeling distinguishes the model of the physical system from the model of the measuring system and distinguishes changing either model from changing either apparatus. **Adopt** these separate contributions in :4.2 and the return in :4.6. Compared with fitting one model to raw readings, this exposes whether the observation relation needs repair. [Source, §2](https://arxiv.org/pdf/1805.10334).

The source develops a framework for experimental-physics modeling; it supplies neither every physical law nor the whole joint Method. Reconsider the selected return when another diagnosis better distinguishes the live causes or when the current physical question needs no measurement.

**What makes a mathematical result usable after changing its representation or receiving operation?**

Fong and Spivak's definition of a functor (Definition 3.35, preservation of identities and composition) supplies a comparison where category-theoretic structure is applicable. **Adapt** it through C.29.1 and :4.3 to the equality, bound or behavioral relation needed. Compared with transferring a result because formulas look alike, this exposes a failed operation or a lost distinction. [Source, §3.3.2](https://arxiv.org/pdf/1803.05316).

Mathematical preservation does not establish the physical account. Use a less elaborate argument when it supplies the same comparison; reconsider the chosen relation when the receiving operation or tolerated loss changes.

**What connects a valid computation to an available physical execution?**

Horsman and colleagues compare abstract evolution with preparation, physical evolution and interpretation. **Adopt and adapt** this construction in :4.5. Abstract refinement and a successful software trace remain useful alternatives for their own questions, but leave input range, material exclusivity or physical result reading open when those are the unresolved connection. [Source, §§VI–VIII](https://arxiv.org/abs/1309.7979).

This is an account of physical computation, not a universal criterion established for every use. Reconsider the selected realization when its operations or observation rules change; reuse it when the receiving conditions remain supported.

**Which errors can the interface exclude?**

[Krisper, Iber, Rauter and Kreiner, §6](https://doi.org/10.1145/3147704.3147715) use explicit quantity types in signatures and explain where generic intermediate results can still occur. In §4.5 we also distinguish the operations the quantities enter. The compiler can reject an exchange of distinct types even on an unexecuted branch. The types alone leave open whether the device still uses the origin assumed when a value was encoded. Reconsider that check when the source or the command mode changes.

**When should notation be changed during the reasoning?**

The operative-notation accounts discussed in :10.3, together with Zhang and colleagues' *How Notations Evolve* (2026), support relating meaningful distinctions to the expressive and perceptible differences of a notation. **Adapt** that question in :4.3: extend an existing feature or use another, then check the intended operation and the reading of earlier expressions (§5.1). Compared with assessing the appeal of isolated symbols, this can expose an omitted count meaning or an unusable compound expression. [Contemporary study, §§3.1.5, 3.2.4–5](https://glassmanlab.seas.harvard.edu/papers/notationsCHI26.pdf).

The historical analysis supports notation-design questions; it does not demonstrate that these expressions improve human or AI performance. Reconsider the scheme when the intended operation cannot be performed or a meaningful difference cannot be recovered at acceptable effort.

**What understanding is needed when proof and calculation can be obtained from AI?**

Klowden and Tao's 2026 discussion separates proof production and formal verification from interpretation and the understanding used to extend an argument. **Adapt** that distinction in :4.8: obtain the needed contribution and retain capability to recover its receiving connection. Compared with accepting a polished answer or requiring every receiver to reproduce its full derivation, this targets the understanding the next work consumes. [Source, §4](https://arxiv.org/html/2603.26524v1).

The source combines observations, arguments and forecasts; it establishes no universal allocation of human and AI work. Reconsider the allocation when support, capabilities, required adaptation or consequences change.

The source-supported distinctions remain useful even when their historical origin is older than a current tool. Their selection here depends on the defects and constructive differences in these comparisons. Further disciplinary development can supply better constructions, representations or realization Methods without replacing the need to interpret their joint result.

### B.5.MPC:12 - Relations

| Relation | Contribution |
| --- | --- |
| **Specializes B.5 — Canonical Reasoning Cycle** | Retains question formation, selection of a missing contribution, result understanding and sufficient-result closure; adds the joint physical, mathematical and computational connections and their dependencies. |
| **Uses B.5.4 — Recognize a Concept in a Situation** | Supplies recognition of an explained concept's participants and relations when the physical situation has not yet been interpreted through it. |
| **Uses C.29 — Mathematical Lens Use** | Constructs the mathematical account and returns its consequence to the question. |
| **Uses C.29.1 — Mathematical Result Transfer** | Constructs the correspondence and tests the operations and distinctions needed to carry a result between mathematical accounts. |
| **Uses C.29.2 — Computational Formulation** | Constructs the computational state, operations and obtaining procedure, with the result argument and resource account that its use needs. |
| **Uses C.29.3 — Computational Realization** | Compares input preparation, system operation and readout with the required result, and returns a failed connection to its repair. |
| **Uses A.3.3 — U.Dynamics** | Supports the construction of configurations, retained state and allowed continuations when the receiving prediction or operation requires them. It uses the supplied subject laws and interaction rules. |
| **Uses [B.5.MPC.IC](28-b-5-mpc-ic---choose-indications-and-commands-for-a-required.md#b5mpcic4---solution)** | Works back from a physical effect to the instrument, form of command and time of commitment; returns a rule to check against the actual execution. |
| **Uses C.16 — Measurement and Metrics Characterization** | Constructs and interprets the measurement relation connecting the sought quantity, apparatus influences and indication. This contribution is needed when the joint consequence consumes an observation. |
| **Uses A.6.3.RT — Representation Transition** | Constructs an operative expression under the conventions of the chosen representation and compares its content and use with the source. The applicable subject Method supplies any new conclusion obtained with that expression. |
| **Uses A.6.1 for realization semantics** | Keeps a declared operation, its realization relation and the performance of a Method distinguishable when those claims matter to the executing arrangement. |
| **Uses A.15.9 for a needed contribution from another practice** | Helps obtain the result, explanation or formulation that the next operation needs, with its receiving use made explicit. |
| **Coordinates with C.39, C.39.INV and C.40** | Constructs a rule for a later choice, finds a missing operation from its required effect and develops the repertoire when a useful new construction becomes possible. |
| **Uses C.11.DUA for a decision about further effort** | Compares whether additional calculation, observation, explanation or checking could improve the answer, its grounds or the action enough to justify the full cost. Keep any required check. |
| **Uses B.3 and B.3.3 for stronger assurance questions** | Qualifies evidence and assurance for the claim and use when a conditional consequence or ordinary construction no longer suffices. |

### B.5.MPC:End
