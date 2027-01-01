## C.29 - Mathematical Lens Use

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

**Plain-name.** Mathematical lens use.

**Primary EntityOfConcern.** The use of a mathematical representation to answer a stated working question, with an explicit correspondence to the phenomenon and limits on the resulting inference.

Here a lens is a way of representing a subject mathematically for a particular inference or operation. What you can read from a representation may still leave open how to act on the subject. A table can show the total allocated to each team. If a user changes a total, the table alone gives no rule for reallocating that change among individual assignments. In bidirectional programming a *lens* can specify both how to read a view and how to update the source through it (C.37.MM.IE §§4.1–4.2, §11).

**Use this when.** Use C.29 when choosing or transferring a mathematical representation could expose a needed relation, invariant, obstruction, approximation or resource limit, or when an existing representation is being relied on beyond what its correspondence supports. The related Methods in C.29.1, C.29.2 and C.29.3 respectively construct a result transfer, a computation and its realization. Use C.29.BB to construct a balance across a boundary and C.29.PO to check what follows from an order. Enter the Method whose contribution is missing; B.5.MPC connects these contributions to a physical question.

**What goes wrong if missed.** The reader either misses a useful mathematical construction or carries a result into a situation where a needed assumption or distinction has been lost.

**What this buys.** A mathematical construction that makes the needed inference or operation possible, with grounds for using its result in the work that called for it.

**Not this pattern when.** An adequate local equation, algorithm or domain model already answers the question and no separate representation or transfer issue remains. Complete that work without a C.29 note. A one-off metaphor used only for orientation also needs no card.

### C.29:0 - First mathematical move

Start with what the recipient needs to understand or do. Try the work in the usual way. Stop where you need a comparison, prediction, explanation or construction that you cannot yet make (§4.1). If you already have an answer, try the next step. [What did you have to look up again?](60-c-29---mathematical-lens-use.md#c2942b---discover-a-candidate-from-the-working-cue) For a comparison, take the alternatives back to the quantities or relations that would let you tell them apart. For a design, trace the intended effect back to something you could change (§4.2b). Represent those parts of the work, derive a consequence and explain what it tells the recipient. A familiar law may supply the whole argument.

For waiting work, a queue candidate turns “slow flow” into questions about arrivals, service and waiting. For a proposed dense state array, counting its entries can already rule out an implementation. For a familiar local calculation such as `V = IR` under its accepted conditions, use the equation directly: the calculation does not require a lens-use record.

If no concrete object can yet be chosen, retain the working cue and the next observation or construction as a candidate. **B.5.FM** helps when the participants or interactions needed to formulate that mathematical question are still unclear. A family label remains a discovery cue until a concrete object and correspondence are supplied. Recording options in :4.4 serve later inspection or reuse of the result; the mathematical operation comes first.

### C.29:1 - Problem frame

A mathematical representation can make a working question answerable by exposing the relations needed for an inference. It may combine source cases into a summary, change coordinates without losing distinctions, or embed the source in a larger mathematical domain. Each construction supports different uses. A queue may expose flow restrictions while omitting rework; an extension of the rational numbers to the reals makes limits available while retaining rational arithmetic.

C.29 addresses this representation choice and its use across a stated correspondence. It begins either with a working problem that needs a useful construction or with a proposed representation whose consequence needs to be derived, limited or rejected. Domain theory supplies the mathematical laws and application conditions.

> **A useful mathematical lens makes a needed inference possible through an explained correspondence.**

Start from either end. If you have an account of the work, follow one step that matters and try expressing it mathematically. If you have only a diagram, calculation or learned model, trace one of its results back to the way it was produced. Establish what it can tell you about the work before relying on it (§4.1).

#### C.29:1.1 - First-minute working situation

Trace the result you want to change to the step that could affect it. Keep what determines how that step works and what would still limit the result after the change. For instance, a production manager sees waiting work. Which change might help? Check arrivals, service, batching and storage. Speeding a station changes a service time (§7.6). Adding one can also change routing and which jobs can proceed together. Choose a model that represents the change under consideration (§4.2b).

#### C.29:1.2 - Minimum scenario and anti-case set

**Positive scenario.** For the two-station queue in §7.6, the departure recurrence distinguishes a five-minute latency reduction from a change in sustained output. For sustained output investigate the slower station. Recalculate when service time changes or limited storage blocks a station. Check the model against the line before relying on the result for actual capacity.

**Anti-case.** “The organization is a quantum system” supplies no mathematical object, correspondence or derived consequence. Keep a local metaphor when it helps orientation, or construct the needed model and its use boundary through C.29; apply C.26 when a residual contextual-model obstruction warrants that branch.

**A diagnosis without the model it needs.** “The work stream has dynamics” or “this portfolio is a network” might help someone get oriented. To explain a delay, for example, follow the item that waited. If there was a schedule, compare the time the job became ready with its next slot. Check whether it was waiting for earlier work, a release or an available resource. Use a dependence you can justify to try a calculation (§4.2b) and check it against the work (§4.1).

**False-positive scenario.** A Markov kernel appears inside accepted local reliability modeling. When no separate representation or transfer question is open, complete the A.3.3 result without a C.29 output. If such a question arises, use the reliance rule in :4.4.

#### C.29:1.3 - Intended FPF use-value

The useful result is an answer, bound, obstruction, diagnostic split or next observation that the working reader could not recover from the prior account. Keep the correspondence and limitations inspectable when someone will reuse that result. A more elaborate record is useful only for the information its receiving use needs.

### C.29:2 - Problem

A broad name such as “graph”, “field”, “dynamics” or “quantum-like” does not yet identify the mathematical object or yield a consequence. Conversely, a valid derivation can mislead us about the work. For instance, the order of entries in a register may be the order in which reports arrived. We still have to establish the order of the events they describe.

Choose a mathematical operation for the question at hand. Establish how the work gives you its inputs, carry it out and justify the use of its result. When all you have is the representation, [recover its meaning in the work](60-c-29---mathematical-lens-use.md#c29414---from-a-representation-back-to-the-work-then-to-another-use).

### C.29:3 - Forces

| Force | Tension |
|---|---|
| **Useful representation vs justified return** | A summary, coordinate change or larger mathematical domain can simplify an inference. Returning its result requires the correspondence and conditions that support the source question. |
| **Plural mathematical foundations vs FPF simplicity** | Different foundations and constructions open different operations; choose them for the question and explain the needed correspondence. |
| **First-use effort vs later scrutiny** | A first calculation may need only a stated correspondence and assumptions; consequential reuse needs a recoverable argument, losses and validation. |
| **Transfer reach vs domain fit** | Cross-domain transfer can expose useful structure. Establish the correspondence and material losses for the receiving question before relying on the transferred lens. |

### C.29:4 - Solution - selected answer

#### C.29:4.1 - Construct and test the correspondence

1. **Recover the work the mathematics must support.** Start from the question, a request or a difficulty in the work. State what you are trying to establish or construct. For a calculation under stated assumptions you can start there. For a proposed use, trace the work to the step that needs the result. Find out who will use it and which choices remain open. Try two possible outcomes of that step to see what the answer must distinguish. Establish which cases to cover, over what period if time matters, and with what precision. Where readings of the task differ, state what follows on each set of premises or establish which reading applies. An explanation needs a derivation connecting the premises to the outcome. To construct a way of working, establish who or what can perform the operations and how the results fit together. A controller can calculate a command using a scale that a technician has checked on the instrument. The calculation can guide the action when the scale applies to that controller and instrument. For a particular execution, use or obtain the result of that execution. To keep a service working as conditions change, determine which property must continue to hold and what those responsible can observe and do in time. Try continuing with the ordinary account. The first comparison, prediction or construction you cannot yet make suggests a use for mathematics. For an unfamiliar representation, [start from the way it was made](60-c-29---mathematical-lens-use.md#c29414---from-a-representation-back-to-the-work-then-to-another-use).
2. **Construct a representation for that use.** Try expressing a dependence you found in the work. A known law may already relate the quantities. To find a candidate, use [§4.2b](60-c-29---mathematical-lens-use.md#c2942b---discover-a-candidate-from-the-working-cue). When the answer depends on composition, hold a part fixed and vary how the whole uses it. Then hold the reported whole fixed and vary how its parts produced it. Which variation could change the required result or the grounds for explaining it? Follow each relevant kind through its own constituents. The stages specified by a method, the operations performed on one job and the records of those operations can have different compositions. Connect them by the relations the work requires. Ask whether the question concerns what holds for each constituent, how one affects another or what they produce together. At each relevant scale, keep distinctions on which that use depends. Try treating the remaining cases alike and work the proposed inference. Restore a distinction if cases so grouped require incompatible results or different grounds the recipient needs. Across different models for the same inquiry, identify the alternatives each admits and which conclusion transfers in which direction. Stop when the correspondence supports the work. C.39.SA develops this choice when the range is open. Several representations can suffice. If a mathematical object is still missing, retain the candidate and the next useful construction or observation.
3. **Establish the correspondence.** Name a relation in the work before giving it a mathematical name. For a proposed dependency, trace what one operation supplies and how another uses it. Find how that dependence would appear in the representation. Conversely, start with a term or link in a representation and [find out what in the work could justify it](../08-part-b---trans-disciplinary-reasoning-cluster/32-b-5-fm---construct-a-model-for-the-question.md#b5fm43---build-relations-that-can-produce-a-consequence). Show how a practitioner obtains the inputs and interprets the result. Justify the direction of inference. Identify anything added for the calculation alone. Distinguish analogy, a fitted representation, simulation and an exact map for the relations or operations specified. State the assumptions, scale and context.
4. **Test the mathematical step you intend to use.** For instance, to count different jobs by adding the lengths of two lists, check how the entries were selected. If the lists together include just the jobs of interest, each exactly once, every job contributes one to the sum. A missing job and a duplicate could also give the right total by accident. In general, compare doing the work and representing its outcome with performing the proposed operation on the representation. Establish the agreement you need throughout the claimed range. For an estimate, justify the accuracy. Try changing a detail the representation omits. If the work then calls for a different answer, recover that detail or narrow the claim. If the calculation allows extra options, check which way the argument runs. Suppose every way of doing the work appears in the calculation at its actual cost. A lower bound on cost over that wider choice then holds for the work. To offer a plan, try carrying it out on paper. Who could know what to do at each choice, and how could they act together in time? Establish that the plan can be realised. C.29.1 §4.5 develops the comparison.
5. **Do the mathematical work.** Calculate, derive, construct or demonstrate the obstruction. For a missing computational formulation or procedure, use C.29.2; for an unsettled connection to an executing system, use C.29.3. Return the result through the correspondence to the working question. A statement that a queue “exposes bottlenecks” is not yet the bottleneck calculation.
6. **Return the result to the work.** For an explanation, show which relation and premises make the claimed outcome follow. For a construction, return the object or operations and establish the properties required of them. For an execution, apply those operations and return the result actually obtained. For continued use, check first whether the recipient still needs the same result. Trace how changes in the work or its surroundings affect preparation, execution or interpretation. Show how to maintain or restore the result now needed. For a conclusion about an actual system, establish how the observations were made and why the rule and assumptions apply there. To use the same mathematics for a different job, [build that correspondence afresh](60-c-29---mathematical-lens-use.md#c29414---from-a-representation-back-to-the-work-then-to-another-use). If a choice is required with several states still possible, an action that works in all of them can suffice. A later observation can support different actions when it reaches the chooser in time. A bound or an existing result can complete the commission. Use :4.4 when someone needs to recover the reasoning.

##### C.29:4.1.1 - Transfer the result through the operations

A source operation or result is available, and you need to use it through another representation. Use **C.29.1 - Mathematical Result Transfer** to recover the operation and its permissions, compare performing then mapping with mapping then performing, and test whether choosing another represented source case changes the answer.

Its Solution constructs a transferable consequence, a justified bound or a specific repair of the correspondence. It also separates a receiving operation that gives a useful relaxation from one whose result can be realized as a source action. The reservation and route-cost entries in :7.1–:7.2 lead to its worked constructions.

##### C.29:4.1.2 - Construct a computation for the question

The needed answer is identified, but the available representation and operations do not yet explain how to obtain it. Use **C.29.2 - Computational Formulation** to select the distinctions retained in computational state, construct a procedure or solver formulation, establish the claimed result and estimate the cost that matters to its use.

**Can we always answer from the encoded value?** Work back from what the recipient must be able to establish or do. In each possible situation, keep the answers that warrant that finding or let the recipient achieve that effect with the means available (§4.1.3). An encoding may give the same value to several situations. With no further information, a rule using that value alone must return one answer acceptable in *all* of them. Intersect their sets of acceptable answers ([C.29.1 §4.4](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer)). If a situation has no acceptable answer even when fully known, trace what rules each one out (§4.1.3). Check whether the effects the recipient needs can be achieved together. If every situation admits an answer but the intersection is empty, the encoding loses a distinction the recipient needs. This can happen even when every pair has an answer in common. Look for which situations rule out each answer. Try distinguishing those situations in the encoding or by an observation available in time. Repeat the comparison for each resulting group. A common answer per value suffices for independent choices. If choices must fit together, check that one rule meets those conditions too. Where participants decide separately, find local rules that work together. Under a deterministic rule, the same information available to a participant at a choice must lead to the same action ([C.32.LCA §4.4](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)). We still need an affordable way to compute it.

##### C.29:4.1.3 - Realize the computation and read its result

A computation is available, but how a concrete system performs it is unsettled. Use **C.29.3 - Computational Realization** to connect input preparation, system actions and result interpretation, then compare the required result with the interpreted execution. For a design calculation, the comparison uses the supplied system model; a claim about an actual run uses its observations.

For each available instruction, follow preparation, execution and readout in each situation it could face. To guarantee the effect, keep the instruction in a situation only if it can be executed there and every admitted execution gives an acceptable result. Use these sets of instructions in §4.1.2. If a situation has none, a finer description of that situation alone cannot help. Can the device produce the effect even with the correct command? If a physical limit rules it out, change the arrangement or the plan. If the representation loses an attainable choice, return to [C.29.2](62-c-29-2---computational-formulation.md). If every situation offers a choice but the choices have no common member, look for information the executor could obtain in time ([B.5.MPC §4.3](../08-part-b---trans-disciplinary-reasoning-cluster/26-b-5-mpc---connect-physical-mathematical-and-computational-re.md#b5mpc43---construct-an-interpretable-mathematical-question-and-expression)). A new way to act can also restore a common choice. A narrow command field may allow rescaling at both ends within tolerance or splitting a command where the actions compose (C.29.3 §5.1).

##### C.29:4.1.4 - From a representation back to the work, then to another use

**Start with what you have.** If the work is to study the representation itself, its construction rules can be enough. If you have only a diagram, calculation or trained model and no argument yet, start with a mark you can read or an output you can obtain. If you have neither, inspect the legend, a worked run or the controls. If even its use is unknown, [look for a question you could investigate with it](../08-part-b---trans-disciplinary-reasoning-cluster/32-b-5-fm---construct-a-model-for-the-question.md#b5fm43---build-relations-that-can-produce-a-consequence). For an existing argument take a mark, value or operation it uses. Follow it back to the rule, observation or transformation that produced it. Follow it forward to what someone takes it to mean. A witness to the work, the instructions in force and the actual records may answer different questions. For a proposed model, state the interpretation you intend and work out how someone could test it.

**Try a competing reading.** Trace the steps by which an entry could have been made. Look for two points at which someone could have recorded the same kind of value. Look for a case in which the proposed origins predict distinguishable entries after allowing for uncertainty. Match independent observations to that same case on comparable scales. Check other plausible origins before accepting the match. If needed and authorised, try varying one source while holding the other fixed. To apply a present test to an earlier record, establish which recording rule operated then (§7.6). If several readings still fit, give what follows on all of them and keep the rest conditional.

**Use the method in another setting.** Carry over the operation and the reason it worked. Start again from what a practitioner there needs to do. Find how they can supply the inputs. Then work back from the proposed use of the mathematical result. To identify what it applies to or to act on it, they may need a source the calculation never used. Try leaving out a contribution that made the corresponding step possible in the first practice. If the step still works, look for what replaces that contribution or why the step needs less here. Test the proposed omissions together, including the replacements you would have to use at the same time. Check what else could prevent it even with all those contributions. Locate or arrange the events and observations on which you plan to rely.

For a finite nonempty set of prerequisites that stay available, the last to become ready determines the first possible start if they suffice together. If a prerequisite can lapse, find the start times that would keep it available for as long as needed. Do this for each prerequisite under one feasible arrangement and take the times common to all. When you can choose among arrangements, repeat for each and collect the resulting starts. Combining the times for each prerequisite first could make a start look possible by relying on incompatible arrangements. If no start survives, the proposed start conditions cannot be met together. Otherwise check whether there is a first possible start and whether work would actually start then (E.7 §4.1).

**What can we promise now?** First suppose the booking leaves the possible situations and the information due to reach the scheduler unchanged. For each situation keep the combinations of arrangement and start time that work there. If only the time is due now and the scheduler can freely pick an arrangement after learning the situation, keep the times available in every situation. If both choices are due now, keep only combinations available throughout. With partial information at the later choice, fix a proposed time. Group situations by everything the scheduler could tell at the later choice. Include the possibility of no timely report. Within each group cross out every arrangement ruled out by even one situation in that group at the proposed time. Any remaining arrangement will serve throughout the group. If none remains, each prescription would fail in at least one situation still possible then. Where the scheduler can choose independently for different groups, this gives a way to keep the promise exactly when every group leaves a choice. Where a standing agreement links the choices, keep only combinations permitted by that agreement. Try other times where this fails. Reverse the choices when the assignment comes first. If an early choice affects what can happen or what the scheduler will learn, derive both afresh for each early choice. If someone else makes the later choice, group the possibilities afresh by what that participant can tell then, including what the booking reveals. Check that those responsible [can make and carry out the choices in time](55-c-27-rta---relate-the-timing-of-work-across-a-system-and-its.md#c27rta44---work-back-from-the-effect-then-forward-with-the-evidence) (§4.1.2). See §7.6 for a transfer between practices.

To teach the transfer between practices, show how you found the relation in the first practice and how to look for it or bring it about in another. [C.47](155-c-47---explain-a-mathematical-method-in-natural-language.md) shows how to explain that reasoning in ordinary language. If an explanation in words requires the reader to reconstruct a formula, supply its interpretation and show how to use it, or teach the reasoning directly in the practice ([A.6.3.RT.OE.LR §4.4.1](../06-cluster-a-iv-a---signature-stack-boundary-discipline/21-a-6-3-rt-oe-lr---express-and-reconstruct-a-line-of-reasoning.md#a63rtoelr441---how-do-i-formalize-an-argument-and-get-a-usable-method-back)). The same marks can have different uses. Different constructions can serve the same purpose.

#### C.29:4.2 - Mathematical Lens Use Principle

Use a mathematical representation when you can justify a useful step through it. For instance, an order in a list lets you infer which job finished first if the jobs were listed in order of completion and the list resolves the difference in time. Identify the differences that the representation leaves out and the conclusions they affect. A proof under mathematical assumptions establishes that consequence inside the model. Reliance on the phenomenon additionally requires the correspondence and application conditions to hold; prediction and other model-bearing uses require their validation under :4.5a.

**Two comparisons.** To use a model of an existing process, trace what in the work determines the outcome. Check whether each condition the model uses is required in the work and whether those conditions suffice together. Where they differ, derive what comparison or bound still holds. To compare proposed changes, derive the consequences under each set of assumptions (§7.6). To predict the effect in practice, establish which other operating conditions each change could affect. State the property at issue and how far the comparison takes you. Include a warning about a mistaken use when a reader could plausibly make it (F.19 §4.4).

#### C.29:4.2a - When mathematicalization pays

Introduce a representation when it changes what can be derived, compared, observed, constructed or ruled out for the working question. An adequate ordinary calculation may already supply the answer. If no useful consequence or next inquiry follows, keep ordinary prose or the domain result; no C.29 output is required.

#### C.29:4.2b - Discover a candidate from the working cue

**What will someone do with the answer?** Look at what they checked before accepting it or why they went back to the source. If the use is still open, take one difference you can detect. [Look for work that stalls or takes extra effort](../08-part-b---trans-disciplinary-reasoning-cluster/32-b-5-fm---construct-a-model-for-the-question.md#b5fm43---build-relations-that-can-produce-a-consequence) because someone has to tell those cases apart. Compare what they could do with and without that information. Check which uses the work calls for.

If you start with an observation, trace how it reached you. Use an account of the work, its instructions or a demonstration to look for a step that could affect what happened, what was recorded or both. Propose how the observation might have arisen. In each account, try changing the work while keeping the reporting procedure fixed, then changing the reporting alone. If a check changes the work, [trace that effect too](49-c-26-1---probe-coupled-boundary-interaction.md#c26144---boundary-interaction-under-concern-and-operational-sequence). What could a witness, independent record or instrument show in each case? Compare those predictions with the evidence already available. Where the explanations still fit, derive what follows across them. They may already support the same action. If a difference still matters, [work out what a further observation could settle](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm46---challenge-the-consequence-with-available-evidence) before arranging it. To devise a change, follow the intended effect back to a step you can influence.

**What should I represent?** Keep one use fixed. Vary something you had to look up or expect someone to check, along with anything that must change with it. Could the recipient still have the same information yet need different conclusions, actions or grounds? Trace the difference back to where someone could detect it.

Now keep one case fixed and vary the use. Take a request the recipient may change later or a choice they can make afresh. You can represent the way the answer depends on it. For a comparison, vary the things compared as the work permits. The combinations that pass form a relation. To find a match, hold one participant fixed and test each candidate on a short list. For one exact answer per request, [try recovering a property of the case from the answers](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer).

To find a mathematical operation, try the move in the practice first. Express its effect on what you kept. If this takes another fact, find how to obtain it and, for repeated use, [keep it current](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer). For instance, follow one handover and draw an arrow for a permitted transfer. Following arrows in succession can suggest a route. If the recipient needs two deliveries together, trace what would happen with just one. Before planning a route, show which operation needs both deliveries and by when. Trace where each comes from and whether both can be available then. Represent the dependence on the pair so that a route supplying just one cannot count as sufficient. Try the rows below by the operation you need, or use a closer construction from your field. The menu is informative. Identify the elements and conditions of the construction you choose. Alternatives in a row can require different structures. The shared test is :4.1.

| Working cue | Candidate structure and first mathematical work | Conditions that can change the use |
| --- | --- | --- |
| Waiting, backlog, throughput | Queue or flow network: identify stations, routing, arrivals, service and waiting; derive a capacity bound or waiting relation. | Check discipline, batching, rework, finite buffers and station availability before applying the result. |
| State change, trajectory, stabilization or control | State space, Markov model, ODE or control model: name state, transition law and constraints; add an observation map when the receiving use needs it. | If you keep only the current group, can you still predict the probabilities of the next groups ([C.29.1 §4.4](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer))? A.3.3 supplies dynamics semantics; C.27.TA and C.27 apply to the temporal aspect and temporal-use claim being made. |
| Conditional independence or computational-boundary cue | Probabilistic graph, Markov blanket or active-inference model: state variables, conditional-independence assumptions, observation/action partition and model boundary. | Recover a separately claimed physical interface, component or agency condition through its direct pattern. |
| Dependency, interface, composition or change of algebra | Try composing two steps. Check that the first can supply what the second needs. For a step needing several inputs together, a directed hyperedge can indicate all of them as its sources. Consider a graph, hypergraph, category, operad, optic or semiring according to the operation you need. Recover its own operands and laws: for example, vertices and incidence for a graph; objects, morphisms, identities and composition for a category; or the two operations and their laws for a semiring. Test the composition or transform used. | Match what passes between steps to what the second can use. Check which inputs, relations and results still correspond after the operations are composed or transformed. Classical, tropical, Fourier–Laplace or Legendre transforms can change the retained law; F.9 applies when cross-context semantic correspondence is needed. |
| Local-to-global flow or balance | For additive accounts start with C.29.BB. For a field consider a boundary operator, exterior derivative, divergence or Stokes-like construction: name domain, boundary, field/form/flow, local operator, boundary conditions and source or conservation balance. | The chosen domain law and regularity assumptions must support the global inference. |
| Local rule with no global extension | Cohomology, closed/exact distinction or another obstruction: identify the cycle/cocycle, equivalence class, local closure and failed global witness. | Use the obstruction to delimit this transfer; the failure does not select the rival model or identify a cause. |
| Sameness under transformations | Group action, symmetry, invariant or equivariant representation: take a change that could leave the question intact. Apply it to the data and work out how the answer would have to change. Check the proposed rule for the transformations claimed, including the case where the answer stays the same; derive a conservation link only under its theorem's assumptions. | State coordinate details and distinctions lost; a physical conservation claim needs its domain basis. |
| Extremum, trade-off, potential or dual view | Variational, Lagrangian/Hamiltonian, action, energy, free-energy, loss, value or entropy functional; constrained optimization or Legendre/convex duality. Name variation space, constraints, boundary conditions and stationarity/extremum or dual transform. | Whether a system follows that extremum is a separate dynamics or causal question. |
| Similarity, distribution shift, population or shape movement | Metric, topology, order, embedding, coupling or optimal transport: define neighborhood/distance or transport plan, conserved mass and cost; calculate the comparison. | State what is transported and lost. C.16 supplies a used measurement/comparability construction; a policy effect or fairness claim needs its own argument. |
| Scale transition, coarse behavior, universality or knee | For an order, establish the relation (C.29.PO §4.1). For a claim across levels, check what must carry over (C.29.PO §4.4). For an RG or fixed-point argument: name scale variable/window, coarse-graining rule, fixed point or attractor, basin/regularity assumptions and invariant or exponent. | Return to the microdescription when an omitted distinction matters. C.18.1, C.19.1 and C.31.ASAP supply the separately claimed scale-law, method preference and architecture preference results. |
| Self-reference or a universal evaluator | Diagonal, self-application or fixed-point construction: specify encoding, evaluator/self-map, tested universal claim and exact obstruction. | A recursive-looking loop alone does not establish a no-go result. |
| Uncertainty, missing observation or next sample | Probability/information measure, Bayesian workflow, BED/OED, active learning or Bayesian optimization: state variables, priors/likelihood, utility or information criterion, design/acquisition variable and estimation method. | Check prior-data conflict, predictive mismatch, estimation cost, uncertainty and robustness to model/noise error; use the result within its validation boundary. |
| Recoverable structure under a resource bound | MDL, epiplexity or another code/measure: name source episteme/trace, observer, admissible model/coding scheme and execution bound; distinguish selected structure from residual description. | Apply the correspondence and observation/postulate boundary in :4.2c; return to source when the discarded structure matters. |
| Learning update, curvature or optimization trajectory | Information geometry or a learning-dynamics model: specify update variables, metric/noise relation and the property being calculated. | If you combine states to save memory, [check what you can still predict](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer). For the test with transition probabilities, first establish a fixed Markov law on a finite set of states. What else does the next update depend on? Establish the mapping to the particular learning process before using the result beyond the formal model. |
| Nonlinear dynamics needing a tractable observable | Koopman/operator, DMD or system-identification construction: select observables, operator and approximation; derive the forecast or diagnostic consequence. | Finite closure and predictive/control validity need checking; A.3.3 and C.27 supply the dynamics and temporal-use conditions. |
| Learned scientific representation or surrogate solver | Neural operator, latent representation, embedding or world model: specify function/state/field mapping, observation map, training or simulation regime and resolution policy. | Apply :4.5a's learned-lens and validation conditions, including generalization scope and approximation loss. |
| Intervention, policy effect or counterfactual | SCM, causal graph or micro-to-macro causal abstraction: specify assignment/intervention, outcome and preserved or approximated intervention/counterfactual structure. | C.28 supplies identification and causal-use justification; an associative graph or latent manifold may not answer this question. |
| Probe, order or context effect with incompatible frames | Quantum-like or contextual-probability model: identify the contextual obstruction that still changes inference or action after the ordinary subject patterns. | Apply C.26's adequacy conditions. A physical quantum claim additionally needs the relevant physics and observations. |
| Storage, computational or realizability limit | Count represented objects and operations; apply a resource bound or constructive/impossibility argument. | Recompute for the alternative representation. A valid rejection of one implementation does not yet supply a feasible replacement. |

For a constrained extremum or stationary construction, construct or reuse a family of allowed candidates and calculate the resulting change in the target quantity. Distinguish an improving candidate, a necessary stationary condition and a justified optimum; carry the resulting conclusion and its assumptions into the working question.

For a symmetry argument, follow the transformation through the problem's data, conditions and required answer. Derive the transferred solution, restriction or obstruction to selection, and say which problem that consequence answers.

When a balance must be constructed or its boundary changes, C.29.BB identifies the additive quantity, included stores and crossing transfers. It combines compatible accounts and returns the total, a bound or the missing contribution.

For a first candidate, compare with ordinary prose, direct observation or the accepted domain model before a broader survey. When the question is a tradition-scale source synthesis, use G.2; C.29 needs only the candidate or rival relevant to this working question.

When expected information gain determines which observation to obtain, choose a feasible way to estimate it. If density approximations are used, allocate samples between fitting them and computing the expected gain. In high dimensions, consider reducing the parameter or observation space and account for the information lost by that reduction. Compare estimation cost and error with the distinction needed for the choice. [Li, Baptista and Marzouk (2026)](https://arxiv.org/abs/2411.08390v3) develop these sample-allocation and dimension-reduction choices.

When a relation is meant to support “higher”, “at least” or “throughout these levels”, C.29.PO constructs the order and tests that inference. C.39.SA:4.1 follows a dependence between scales. C.29.PO:4.4 distinguishes that reasoning, repeated application, a flow of effective models and physical invariance.

#### C.29:4.2c - Bounded-observer structural-information lens

Use this subcase when a mathematical lens estimates, compresses, codes, compares, or otherwise exposes how much selected structure a bounded observer can recover from a description, relation trace, generated graph, model, or reusable-structure accounting result. Typical examples include MDL-like two-part codes, epiplexity-style extracted-structure estimates, compression-complexity comparisons, and information-functionals over relation graphs.

`C.2.8` defines extractable structural information for the episteme, the particular expression conveying it and the observer under stated conditions. When this lens output is used to estimate that characteristic, state how its mathematical objects, admissible models, selected structure and resource bound correspond to that expressed account, observer and comparison conditions. A comparison that uses an adequate domain method directly needs no mathematical lens.

For an epiplexity estimate, distinguish the selected model's description length from the residual data description, the model-execution bound from estimation effort, and conditional model information from all familiar structure a reader can recover. To claim that an observer can recover a particular dependency, show how they could recover it within the budget. The estimated number of bits alone does not identify that dependency. State which distinctions needed in use the estimate leaves open. Use the existing fields for the source, correspondence and limits. The formal model and its application conditions are explained in `C.2.8:4.6`; a numerical measurement claim also uses `C.16`.

Content to recover for this use, in the sufficient form selected under :4.4:

```text
MathLensUse.StructuralInformationLensUse@Context:
  TargetPhenomenon:
  SourceEpistemeOrTraceRef:
  BoundedObserverRef or observerBoundary:
  CandidateMathObject:
  LensMappingMode:
  PreservedStructure:  // For any dependency you claim the observer can recover, give the operation and resources needed.
  LostStructure:       // Give a difference lost for this use, show how to recover all you need, or state what the estimate leaves unresolved.
  VisiblePayoff:
  ObservationBoundary?:
  PostulateBoundary?:
  SourceReturnCondition?:
  LensUseBoundaryValue:
  declaredLensUse:
  StopCondition:
  blockedLensOverread?:
```

When the target is a physical, organizational, or project-world situation, the account must say whether the structural-information claim is observational, postulated, simulated, or only a description-local compression. When the lens is used in architecturing, `C.30` governs architecture as EntityOfConcern, `C.30.ASV` governs structural-view adequacy, `C.30.AD` governs architecture descriptions, and `C.31` or `C.31.RSA` governs modularity or reusable-structure accounting. `C.29` records only the declared lens use: which dependencies or operations the observer can recover, how to do so and what remains outside that use.

#### C.29:4.2d - Architecture-local lens descriptions

Architecture work may use C.29-local descriptions for graph, flow, control, structural-information, RG or coarse-graining, and multilevel-learning or frustration lenses.

| Local C.29 description | Candidate mathematical object | Visible payoff | Stop condition |
| --- | --- | --- | --- |
| `MLU.Description@ArchitectureGraphDSM` | typed graph, hypergraph, DSM, DMM, or MDM matrix | which items are directly connected or grouped under the stated rule. To predict how a change will spread, check how each recipient would respond. To locate a bottleneck, compare demand with available capacity | for semantic interface correctness, compositional quality, or an architecture decision, apply the pattern for that separate claim |
| `MLU.Description@TransformationFlowStructure` | graph, morphism-family, wiring, matrix, or network expression over a selected `TransformationFlowStructure` | flow topology, crossings, carried relations, and path slices without hidden scalarization | for a Work occurrence, gate decision, or evidence claim, apply its subject pattern |
| `MLU.Description@ArchitectureLCA` | a graph that groups functions by control responsibility and represents their connections, or a multi-rate model with an update rule for each controller | Where the design assigns a target to a regulator, show which function sets it and how it reaches the regulator. Different update periods alone identify no such assignment. A timing claim also depends on when measurements arrive and outputs can change. | Stability needs the dynamics and the conditions of operation. A causal-use question also needs its C.28 grounds. |
| `MLU.Description@EpiplexityStructuralInformation` | bounded-observer structural information or two-part code | Compare the selected model description with the residual. To claim a dependency is recoverable, show how this observer could obtain it within the budget (§4.2c). | establish any utility, assurance, out-of-distribution guarantee, or causal-proof claim through its subject pattern |
| `MLU.Description@RGArchitecture` | scale map over architecture descriptions, fixed-point or basin metaphor, or declared coarse-graining map | Check which relations still support the inference after grouping and where a finer distinction changes it. A metaphor can suggest this test. | a literal physical-RG claim requires its domain theory |
| `MLU.Description@MultilevelLearningFrustration` | multilevel learning over structurally renormalizable descriptions, frustrated optimization landscape, or variational residual model | residual-reducing architecture moves across declared scopes or composition scales | a project-wide optimization claim requires a separately justified global function |

`MLU.Description@RGArchitecture` applies only when the use names a declared aggregation scope, scale variable or scale window, coarse-graining rule, which relations or operations still justify the inference across scales, which distinctions are lost and when to consult the finer account, declared use, and stop condition. Include a blocked overread only when it passes F.19's plausible-reader test. If the claim becomes a scale-preference claim, `C.31.ASAP` governs the architecture preference side; C.29 keeps the declared mathematical-lens use.

Content of an RG architecture description, using an adequate existing account where available:

```text
MLU.Description@RGArchitecture:
  TargetPhenomenon:
  CandidateMathObject:
  LensMappingMode:
  ScaleWindow?:  // Always state the aggregation scope and the scale variable or range, here or in the mapping.
  CoarseGrainingRule:
  PreservedStructure:  // Name the property or dependence you use. Show how to follow it after grouping.
  LostStructure:       // Try different arrangements or values that give the same grouped description. State which effects it cannot show.
  VisiblePayoff:
  SourceReturnCondition?:
  declaredLensUse:
  NextLensUseAction:
  StopCondition:
  blockedLensOverread?:
```

For architecture work, a common RG-shaped candidate object is:

```text
A_l = (Holons_l, FunctionalRelations_l, FlowRelations_l, ControlRelations_l,
       ModuleRelations_l, InterfaceSpecificationRefs_l, DependencyEdges_l,
       WorkMethodRefs_l, EvidencePackageRefs_l, QualifierRefs_l)

R_l : A_l -> A_{l+1}
```

`InterfaceSpecificationRefs_l` contains only `U.EpistemeRef` values that resolve independently identified `InterfaceSpecification` epistemes under the identifying rule located at A.6.M. The references, their resolution, and the specification content remain separate; changing a lens token or retargeting a reference does not edit the specification.

The index `_l` selects the aggregation scope declared for this representation. State which parts form the whole at that scope and which distinctions the coarse-graining rule leaves open for the requested inference. The index can group system components while the referenced work or specification concerns a different whole. Use the relation to that work or specification when its result supplies a premise. Return to the finer account when a distinction it retains changes the conclusion.

`MLU.Description@MultilevelLearningFrustration` applies only when the use names declared composition scales or declared scopes, a mapping between them, conflicting constraints or residuals, the relations and operations still usable after mapping and the distinctions lost, and the nearest neighboring FPF pattern for any measurement, causal, evidence, assurance, work, selected-set, or decision claim.

Content of a multilevel-learning and frustration description, using an adequate existing account where available:

```text
MLU.Description@MultilevelLearningFrustration:
  TargetPhenomenon:
  CandidateMathObject:
  LensMappingMode:
  PreservedStructure:  // Trace a restriction on what the parts can do together into the model of the whole, or give the relation used here.
  LostStructure:       // Keep the mapped result fixed. Try varying a demand on one part, adjusting others if necessary. Identify any conflict the result would hide.
  VisiblePayoff:
  declaredLensUse:
  NextLensUseAction:
  SourceReturnCondition?:
  StopCondition:
  blockedLensOverread?:
```

Declared lens use: triage, explanation, candidate generation, rival-lens comparison, scale-window reasoning, source-return triggers, and architecture-decision rationale only when the neighboring pattern defines or constrains any non-C.29 claim.

Return to the source or stop when the mapping, the range of scales, the relation you relied on or the evidence for it no longer supports the use. A causal-proof, assurance-score, or necessary-complexity-growth claim needs its own argument and source basis. Apply `C.11`, `C.28`, `B.3`, `C.16`, `G.5`, or the applicable stakeholder or ethics pattern when its respective non-C.29 claim is current. Include a project-wide-optimizer or other blocked overread only when it passes F.19's plausible-reader test.

#### C.29:4.3 - Use boundary

Use C.29 for a consequential choice or transfer of mathematical representation. Ordinary equations, data structures and accepted domain models remain usable directly when no such issue is open. A separate causal, measurement, dynamics, semantic-bridge or other claim uses its subject pattern under :4.4.6.

In discovery prose, name the correspondence established. Use **structure-preserving representation** when you can show which relations or operations correspond, in which direction and why (§4.1); name equivalence or identity only when that stronger relation has been established.

#### C.29:4.4 - Record the result for its receiving use

First complete or delimit the mathematical move in :4.1. Record the question, the mathematical object, how it represents the work, which relations you can use and which differences it hides, the consequence and the next action when another reader or later reliance needs them. Choose the smallest sufficient form below; a form does not replace a missing construction, derivation or observation.

**One reliance rule.** A conditional derivation, diagnostic comparison or reusable explanation may remain a MiniCard when it retains the same object, assumptions, correspondence, loss and narrow use, and its consequence is used to understand the model or choose the next inquiry. A FullCard is required when the result is relied on as an adequate model of the phenomenon for prediction, an operational or consequential decision, model adoption, benchmark or assurance input, Bridge-dependent reliance, or transfer as a reusable model to further cases. It then needs the applicability, rival and validation information relevant to that reliance. Publication or repetition of the same conditional explanation alone does not change its class.

Keep adequate existing domain/model documentation and refer to it; FullCard means a recoverable full account, not recopying that information into a blank form. Reassess the same rule whenever the intended use or reliance changes.

Application output classes:

| Output class | Output | Use condition | Required content |
|---|---|---|---|
| `NoMathLensUseNeeded` | No C.29 output; keep the ordinary local result or Plain orientation | Accepted local mathematics or didactic language makes no separate lens-use claim requiring resolution. | Finish with the local result. A short `NoMathLensUseNeededNote` is useful only when a proposed or disputed lens use needs an explanation; it is not a certificate required for ordinary local mathematics. |
| `LensCandidateNote` | `MathLensUse.LensCandidateNote` | A problem whose next lens-use action can depend on a mathematical lens is stable enough for a first candidate lens, but no adequate mathematical object has been named yet. | `TargetPhenomenon`, `ProblemStructureCue`, `CandidateLensFamily`, optional `CandidateMathObject?`, `WhyThisLensCouldHelp`, `ExpectedVisiblePayoff`, `ObservableOrControllableCue?`, `NextLensUseAction`, `OrdinaryRivalOrFallback?`, `StopCondition`, `NextMathLensUseOutput`. |
| `OneLine` | `MathLensUse.OneLine` | A concrete object and correspondence can support a bounded first inspection or repaired phrase; adequacy for further reliance remains open. | `TargetPhenomenon`, `CandidateMathObject`, `LensMappingMode`, `PreservedStructure`, `LostStructure`, `VisiblePayoff`, `NextLensUseAction`, optional `ObservationOrReadoutNeeded?`, `OrdinaryRivalOrFallback?`, `StopCondition`. |
| `MiniCard` | `MathLensUse.MiniCard` | Conditional derivation, diagnostic comparison, choice of a next inquiry, or reusable explanation within the same declared assumptions and losses. | `OneLine` content plus the mathematical result (`MathematicalResult`, §4.6), `LensUseBoundaryValue`, `declaredLensUse`, optional `blockedLensOverread?`, a principal rival when comparison affects the current use, and `RivalLensRelation?` when that relation is needed. |
| `FullCard` | `MathLensUse.FullCard` | Reliance on the result as an adequate phenomenon model under the rule above. | Full `MathLensUse.Card@Context`, using existing references where adequate, plus the applicable overlays and receiving subject-pattern result. |
| `NeighborGoverningPatternNote` | `NeighborGoverningPatternNote` | The next action concerns a separately governed question. | Name that question and follow its receiving action in :4.4.6. |

See §7.6 for the choice of a candidate, the evidence for a correspondence and a conditional comparison. For a sustained rate or a deadline, derive the relevant consequence under §4.4.2.

```text
MathLensUse.OneLine := {
  TargetPhenomenon,
  CandidateMathObject,
  LensMappingMode,
  PreservedStructure,  // Name the dependency in the work and show how to read it here (§4.6).
  LostStructure,       // Say which distinctions or operations are lost, or show how to recover all those needed for this use.
  VisiblePayoff,
  NextLensUseAction,
  ObservationOrReadoutNeeded?,
  OrdinaryRivalOrFallback?,
  StopCondition
}
```

For `MathLensUse.OneLine`:

- `VisiblePayoff` says what the lens makes visible, such as a bottleneck, invariant, obstruction, incompatibility, loss boundary, or diagnostic split.
- `NextLensUseAction` states the reader's next action within the result's limits, such as computing a local quantity, comparing only inside a declared structure, running a validation slice, applying a neighboring pattern, keeping the phrase as local metaphor, or removing the phrase from claim-affecting use. If the result already answers the question, say where to stop.
- `ObservationOrReadoutNeeded?` names the missing observable, readout, assignment, outcome, validation slice, or scale point needed before the repaired line makes the stated action usable.
- `OrdinaryRivalOrFallback?` records a relevant available alternative when its comparison changes selection or use: ordinary prose, accepted local domain theory, direct measurement, a causal model, a queueing model instead of a quantum-like metaphor, an `A.19` space declaration instead of `C.29`, or an `F.9` bridge instead of category-like wording.

If two mathematical lenses already change the next action at this cheap-output class, add one ordinary-language note about the disagreement and use `MathLensUse.MiniCard` or `MathLensUse.FullCard` before claiming a reusable rival-lens relation.

No extra rival is required for an already justified conditional result; if a consequential choice lacks a known adequate fallback, retain that limitation rather than invent one.

```text
MathLensUse.LensCandidateNote := {
  TargetPhenomenon,
  ProblemStructureCue,
  CandidateLensFamily,
  CandidateMathObject?,
  WhyThisLensCouldHelp,
  ExpectedVisiblePayoff,
  ObservableOrControllableCue?,
  NextLensUseAction,
  OrdinaryRivalOrFallback?,
  StopCondition,
  NextMathLensUseOutput
}
```

`MathLensUse.LensCandidateNote` records a first candidate. The next result may be ordinary work with no further C.29 output, `MathLensUse.OneLine`, or the result of the neighboring subject pattern. Retain a no-lens or neighboring-pattern note only when its explanation is useful.

Do not use `MathLensUse.OneLine` with an empty `CandidateMathObject`. If the candidate object has not yet been named, use `MathLensUse.LensCandidateNote` first, keep ordinary prose, or write a `NeighborGoverningPatternNote` when a non-lens claim is being made.

Cheap stop: if the mathematical phrase does not affect any claim beyond orientation, do not use the full card. If the first output is `NoMathLensUseNeededNote`, that is a successful `C.29` result, not an underfilled card.

##### C.29:4.4.1 - Output set and declared-use boundary

Use the single output/reliance rule in :4.4. The form states the mathematical account; a used empirical, causal, semantic-bridge, assurance or decision result additionally needs its subject-pattern basis in :4.4.6.


`LensMappingMode`, `LensUseBoundaryValue`, and declared lens use are separate fields.

| Lens-use aspect | Question it answers | Where it is recorded |
|---|---|---|
| Mapping construction | Follow one operation in the work. Locate what represents its participants, how to obtain its result and what that representation cannot tell you. Give the construction used (§4.1). | `LensMappingMode`, `PreservedStructure`, `LostStructure`, and any `ScaleWindow?` or `CoarseGrainingRule?`. |
| Lens-use boundary value | What limited lens-use value is declared for this use? | `LensUseBoundaryValue`, validation overlay when validation use is being claimed, and neighboring evidence or assurance patterns when their claims are being made. |
| Declared lens use | What can the working reader now do, and when must the use stop or return? | `declaredLensUse`, `NextLensUseAction`, `StopCondition`, optional `blockedLensOverread?`, and named governing FPF patterns. |

`LensMappingMode` names construction, not permission. Typical local values include `representation`, `abstraction`, `quotient`, `coarse-graining`, `embedding`, `homomorphism`, `isomorphism`, `functor-like transfer`, `simulation`, and `learned or fitted representation`. A broad family name such as graph, field, category, geometry, quantum-like, variational, or Bayesian is only a prompt. Show how the particular construction expresses the relation used in the argument and what it leaves out.

`LensUseBoundaryValue` declares only a limited lens-use boundary:

| `LensUseBoundaryValue` value | Declared use | Stop or neighboring-pattern condition |
|---|---|---|
| analogy-only prompt | orientation, hypothesis generation, recognition cue | decision, assurance, causal claim, or publication as established model |
| diagnosticOnly | finding a candidate obstruction, bottleneck, mismatch, missing state variable, or rival-lens split | prediction, decision, causal use, bridge substitution, assurance, or ontology without the neighboring-pattern result named by value |
| formal derivation inside accepted theory | local explanation or theorem-backed transfer when assumptions hold | empirical claim without observation or evidence |
| simulation | candidate model and scenario exploration | real-world causal or predictive reliance without validation |
| empirical fit | local prediction inside validation regime | out-of-regime generalization and causal use |
| accepted domain theory | local domain model use | cross-context ontology import |
| SoTA-echo candidate | structured exploration and lens-use testing | accepted FPF law, assurance, release, or foundation claim |
| mechanized proof | formal property under assumptions | real-world adequacy unless assumptions and evidence hold and any needed semantic Bridge is established |

State the declared lens use in `declaredLensUse` and its stopping or return boundary in `StopCondition`. Elegance, familiarity, source prestige, and mapping type supply no substitute for that declaration. Include `blockedLensOverread?` only when it passes F.19's plausible-reader test.

##### C.29:4.4.2 - From lens to local action

**What must a model of proposed work retain?** Start with the quantity that would settle the choice. A sustained rate depends on how much work each completion requires from each shared resource. For each resource, obtain a lower bound on its average use per completion at the required mix. Over a long run with bounded initial work in progress, multiply the proposed rate by that bound. Compare the product with an upper bound on the supply per unit time. If demand still exceeds supply, the rate is impossible. Meeting each bound leaves open whether the resources can be used together. For a deadline, derive the completion times from what must be ready together at each start, including the availability of the resources left by preceding work. Count the completions by the deadline. One feasible schedule shows that the work can finish. For a guarantee, identify who controls each start. Can they choose in time so the deadline holds for every continuation still allowed? A change that brings a completion forward can leave the sustained rate unchanged (§7.6). For an actual count, a complete record of completions may suffice. See §4.4.6 for the additional grounds each use needs.

**Which contributions can I recover, construct or commit?** For an additive result, fix a contribution and ask whether the rest can supply the difference. Given the total, [recover the possible contributions](61-c-29-1---mathematical-result-transfer.md#c2914412---which-contributions-could-have-made-up-the-reported-total). To produce it, [construct a selection that attains it](62-c-29-2---computational-formulation.md#c292431---when-does-capacity-tell-me-every-attainable-amount). To start before the required total arrives, [keep first actions that leave every required difference attainable](63-c-29-3---computational-realization.md#c293431---which-command-can-i-issue-before-i-know-the-target). If the first action changes what can follow, derive the remaining choices from that action. At each later choice, can one continuation still work for all totals the chooser cannot yet distinguish (§4.1.2)?

**When storage rules out a representation.** Count the entries that must coexist, allow for their sizes and compare with the available space. If they do not fit, work back from the requested output to the distinctions that must survive each operation (C.29.2 §§4.2, 4.6). For example, at 16 bytes each, `2^50` complex amplitudes for 50 qubits require `2^54` bytes, or 16,777,216 GiB. This rules out that dense array in 64 GiB. Ordinary storage arithmetic needs no lens card. What observable is required? [C.29.2:5.3](62-c-29-2---computational-formulation.md#c29253---count-a-dense-state-before-allocating-it) derives a smaller representation under restricted operations. For another domain or approximation, obtain the algorithm, cost and accuracy. Check conversion and losses through [A.6.3.RT:4.1][fpf-a6-3-rt-4-1-ref].

##### C.29:4.4.3 - No-lens entry: choosing a first candidate lens

Use this when a mathematical construction could help but no adequate object has been named. Recover the working cue and the consequence needed, choose a plausible construction from :4.2b or a domain Method, and obtain its first object or relation through :4.1. A `LensCandidateNote` can retain that proposal and the next useful action. Compare an available ordinary fallback when it can settle the choice; broaden the search only for a remaining consequential question.

If the difficulty is not yet articulated, use `C.2.LS`, `A.16`, `A.16.1`, `B.4.1` or `B.5.2.0` for the missing contribution. A concrete observation, variation or model sketch can help articulate the question; do not require a completed mathematical object to begin that inquiry. Construct a measurement or experiment only when the receiving question needs that result.

##### C.29:4.4.4 - First C.29 entry cases

For E.11-style first-entry recognition, distinguish the working entry case before choosing an output:

| First entry case | What the working reader met | First `C.29` answer |
|---|---|---|
| Pre-articulation cue | Something feels structurally wrong, but the needed claim or question is not yet clear. | Use the appropriate language-state or inquiry operation in :4.4.3. A concrete model sketch or observation can contribute; a formal lens-use conclusion waits for its object, correspondence and consequence. |
| A question that could benefit from a model | A problem situation is stable enough for mathematical help, but no `CandidateMathObject` has been named. | Try a construction (§4.4.3). If needed, keep a `MathLensUse.LensCandidateNote`: `ProblemStructureCue` -> `CandidateLensFamily` -> `NextLensUseAction`. |
| Under-specified lens | A phrase such as field-like, graph-like or quantum-like leaves it unclear what mathematical object to use, how it would represent the work or which distinctions it would show or hide. | Trace a step in the work to the relation the term might express. Try representing that relation and deriving the needed consequence (§§4.1, 4.2b). Keep a `LensCandidateNote` while the object is missing. Use `OneLine` only after the object and correspondence can be supplied; otherwise keep ordinary prose. |
| Useful lens with overread | A useful conditional result is presented for a use its assumptions or correspondence do not support. | Narrow the claim and use the corresponding class in :4.4, or establish the fuller reliance through its required basis and receiving subject pattern. |
| Ordinary local math | A Markov kernel, ODE, graph data structure, or accepted domain theory appears inside its local domain use. | Stay with the local pattern and finish its result without a C.29 note or card. A separate proposed or disputed transfer retains the explanation, lost-condition examination, and validation required by that use. |
| Wrong first pattern | A mathematical construction is offered for a question about measurement, meaning or cause, or the subject method still lacks the needed representation. | Identify the missing result (§4.4.6). Use the subject method directly if it suffices. Use §4.1 for a missing construction or transfer and take its result back to that question. |

##### C.29:4.4.5 - False-positive bank and entry stops

An ordinary ODE in physics, a Markov kernel in local stochastic dynamics, a graph data structure, an A.19 distance/topology/order/embedding, a category-theoretic proof internal to its domain, or a one-off teaching metaphor needs no C.29 output merely because mathematics appears. The same applies to Markov-blanket wording used only to recognize a physical interface or boundary already recovered through its subject pattern.

Enter C.29 when a separate representation or transfer issue affects the result: unexplained waiting may need a queue construction; an important comparison may need a distance with explicit losses; transferring the same graph between contexts may need both mathematical correspondence and F.9 semantics. A learned representation used for scientific explanation needs :4.5a's observation and validation conditions. For an inference across levels see C.29.PO §4.4. For a scaling law or scale preference use the corresponding argument in :4.4.6.

If no stable structural question can yet be stated, continue only the useful articulation or inquiry identified in :4.4.3. An inconclusive candidate, a rejected lens, an ordinary local answer and a receiving subject-pattern result are all useful stopping points.

##### C.29:4.4.6 - Subject-pattern boundary table

Use this table when the mathematical result contributes to a separately governed question. Name that question and the first receiving action; cite the existing result when it already supplies the needed basis.

`CandidateMathObject` names the mathematical object used in the representation. State its correspondence and preserved and lost structure in the accompanying account.

For a relation claim with clear participants and meaning, apply the current direct relation pattern's rule and use its result. If a case fact is unavailable, try to construct a case consistent with what you know. Resolve conflicting evidence before drawing conclusions that depend on it. Apply the rule across the possibilities still open and give any conclusion justified throughout that nonempty range. Where the answers differ, trace the difference back to the missing fact and leave the dependent claim open. Use `A.6.P` when the relation or participant meaning remains unclear; use `A.6.RCD` only after recovery when no current direct predicate can state the needed claim. Explicitly identify an obtaining relation occurrence under its direct identity rule only when a receiving claim or operation must distinguish that occurrence.

Use `A.6.0`'s FormalSubstrate profile when a separate declaration of vocabulary, laws, imports and applicability is needed. Apply `A.6.1` for mechanism import or realization of that declaration, and `E.18.1` when accepted problem-side material needs the declaration carried into later work. The same mathematical object may be designated in several epistemes or uses; select the subject pattern for the object and claim.

| Object or claim being made | Governing FPF pattern | C.29 contribution |
|---|---|---|
| mathematical-lens use | `C.29` | Names the C.29 discipline: candidate mathematical object, lens mapping mode, what the representation lets us establish about the subject, distinctions it omits, the mathematical result, `LensUseBoundaryValue`, declared lens use, any justified blocked overread, and stop or return condition. |
| durable reusable names beyond pattern-local fields | `F.18` | Cite when `MathLensUse` names become durable beyond C.29-local use. |
| broad wording and epistemic precision restoration | `F.19`, `E.10`, `C.2.P` | Use F.19 for ordinary precise-plain-language repair, E.10 for cues and unresolved wording, and C.2.P for unresolved epistemic meaning. |
| relation precision, arity, polarity, needed-claim derivation, and slot structure | The direct relation pattern; `A.6.P` for unresolved relation or participant meaning; `A.6.RCD` for a needed claim with no suitable current predicate; `A.6.5` for reusable typed participant declarations | C.29 applies only if a mathematical object represents the settled claim or derivation and changes the stated lens use. |
| object, description, and carrier distinction | `A.7` | Identify the subject, mathematical object and representation or carrier; establish the correspondence used, including identity or equivalence when that stronger relation holds. |
| dynamics state space and transition law; temporal aspect | `A.3.3`; `C.27.TA` for the temporal aspect | Supply the imported or contested representation and its losses to the stated dynamics/temporal question. |
| `CharacteristicSpace`, slots, topology, order, and metric-space distance overlays | `A.19` | C.29 applies when a separate correspondence or transfer issue in the overlay affects the intended use. Publication alone does not create that issue. |
| local choice among available options | `C.11` | Supply the bounded mathematical result or rival-lens note to the option comparison; use `C.11` for the `ChoiceResult` or local choice record. |
| selected method, method-family selection, `U.WorkPlan`, performed `U.Work`, work-result record, or work-relevant appearance-based reliance repair | `A.15`, `A.15.1`, `A.15.2`, `A.15.4` and `G.5` for method-family dispatch | Can contribute method-relevant lens use; method, plan, performed Work, and any result record stay with their direct patterns, while A.15.4 only repairs reliance on a misleading appearance. |
| evidence relation, source currentness, provenance, evidence carrier, or model card or datasheet used as evidence | `A.10` | States `LensUseBoundaryValue` only; evidence relations and provenance remain A.10 matters. |
| assurance, readiness, reliability, release confidence, safety, trust, or engineering justification | `A.15.5` for work-entry readiness; `A.10` for evidence reliance; `B.3` only for a named assurance claim; the direct domain pattern for other readiness, reliability, release, safety, trust, or engineering-justification claims, plus relevant G patterns when their claims are made | Treats declared lens use as possible input only; mathematical elegance does not raise assurance. |
| measurement conditions, comparability or evidence | `C.16` for measurement and direct comparability, `A.17` and `A.18` for the Scale and any preference, `A.10` and `G.6` for provenance | State the resulting limit on mathematical use in `LensUseBoundaryValue`. Follow any evidence locator to the grounds the use requires. |
| explanation-facing rendering or generated explanation use | `E.17.EFP` | States mathematical-lens use for the mathematical explanation used inside the rendering; explanation-use discipline stays with `E.17.EFP`. |
| bounded comparative review unit | `E.17.ID.CR` | States declared lens use for a mathematical comparison construction or rival lens when that construction affects the comparative review use. |
| same-EntityOfConcern representation transition | `A.6.3.RT` | C.29 applies only if the representation shift imports a contested or use-affecting mathematical lens. |
| coarsened rendering with narrower declared lens use and source-bearing reopen | `A.6.3.CSC` | C.29 applies only if the coarsening depends on mathematical abstraction, quotienting, or coarse-graining. |
| cross-context meaning, bridge kind, direction, CL, loss, and substitution | `F.9` | Reference the Bridge and its separate bounded-use claim; keep Bridge semantics in `F.9`. |
| causal-use question or verdict | `C.28` | Block causal overread or cite a `C.28` application or `CausalUseSupportResultRef`. |
| forecast, rate, trajectory, rhythm, recovery, convergence, stabilization, temporal window, or rate-change used as sufficient for a use | `C.27` | Can state a prediction-relevant or distinction-relevant mathematical-lens use; temporal-claim adequacy stays with `C.27`. |
| scale-law and Bitter-Lesson preference claims | `C.18.1`, `C.19.1`, `C.31.ASAP` | Cite scale-window, scale-law, BLP, or architecture scale-preference evidence when scale behavior, general method scale preference, or architecture scale preference is being claimed. |
| quantum-like modeling | `C.26` | Treat `C.26` as C.29-compatible specialization, not as full-card inheritance for every QL-lite note. |
| selected-set result declaration, parity or benchmark result use, source harvesting and synthesis, Part-G shipping, or publication | `G.5`, `G.9`, `G.2`, `G.10`, `E.17`, and `E.24.PUB` | Use `G.5` for selected-set result declaration, `G.9` for parity or benchmark result use, `G.2` for source harvesting and synthesis, `G.10` for shipping Part-G outputs, `E.17` for a source-backed publication face and return to source, and `E.24.PUB` for an actual publication occurrence and availability. Supply the bounded mathematical result or rival-lens note with its declared use as input. |

#### C.29:4.5 - `MathLensUse.Card@Context` shape

The full card collects the account needed for a declared reliance under :4.4. `MathLensUseOutputRef` may reference any applicable C.29 output; its use does not require a FullCard. Local naming conditions are in :6.1a.

Read `MathLensUse.Card@Context` through three aspects:

| Aspect | Fields or refs | Boundary |
|---|---|---|
| Selected mathematical representation and lens mapping | `CandidateMathObject`, `LensMappingMode`, `PreservedStructure`, `LostStructure`, `MathematicalResult` | Names the selected mathematical object and the representation or correspondence used for the C.29 account. |
| Use boundary and validation | `LensUseBoundaryValue`, `ValidationUseOverlayRef?`, `LearnedLensOverlayRef?`, failure case, uncertainty or approximation note | States the lens-use boundary value for this lens use. |
| FPF use and boundaries | `declaredLensUse`, `StopCondition`, `blockedLensOverread?`, `BridgeRefSet?`, `CausalUseDisposition?`, `AssuranceUseDisposition?`, `ExportPolicyRef?` | States what the reader may do, when to stop or return, and which governing FPF patterns define or constrain neighboring claims. |

```text
MathLensUse.FullCard base fields:
MathLensUse.Card@Context := {
  TargetPhenomenon,
  entityOfConcernRef?,
  BoundedContext,
  CandidateMathObject,
  LensMappingMode,
  PreservedStructure,  // Name a relation or operation in the work. Explain how it is represented and justify the direction of inference.
  LostStructure,       // Identify distinctions or operations unavailable here, their effect on this use, or the grounds for recovering all you need.
  MathematicalResult,
  LensBoundedPredictionOrDistinction?,
  LensUseBoundaryValue,
  declaredLensUse,
  StopCondition,
  blockedLensOverread?
}
```

Conditional fields apply only when the corresponding neighboring claim, claim-bearing use, or publication use is being made:

```text
MathLensUse.FullCard conditional fields := {
  DynamicsRef?,
  TransitionLawRef?,
  ObservationMapRef?,
  ScaleWindow?,
  CoarseGrainingRule?,
  SourceReturnCondition?,
  PublicationUseClassification?,
  PrincipalRivalLens?,
  RivalLensSet?,
  RivalLensRelation?,
  ValidationUseOverlayRef?,
  LearnedLensOverlayRef?,
  BridgeRefSet?,
  CausalUseDisposition?,
  AssuranceUseDisposition?,
  ExportPolicyRef?
}
```

**Plain card gloss.** Read the account as an argument for why this representation supports this consequence for the intended use, and which changed condition would defeat that use.

#### C.29:4.5a - Conditional overlays

Apply overlays for the reliance selected in :4.4. A conditional calculation states and checks its mathematical assumptions. A claim that a model is adequate for the phenomenon additionally requires the relevant validation. For a fitted or learned representation, recover its data, mapping and approximation conditions; generalization and validation claims require the corresponding grounds when they are made.

```text
MathLensUse.ValidationUseOverlay@Context :=
⟨
  ClaimUse,
  ValidationRegime,
  EvaluationSlice,
  ApproximationOrUncertaintyNote,
  KnownFailureCaseOrCounterexample?,
  SensitivityOrRobustnessNote?,
  DomainOfApplicability,
  OutputChangeCondition?
⟩
```

Use the validation overlay for the FullCard reliance in :4.4: prediction about the phenomenon, an operational or consequential decision, adoption of a model, benchmark/assurance input, Bridge-dependent model reliance, or transfer as a reusable phenomenon model. This includes a scientific claim of model adequacy. A published explanation of a conditional derivation needs its derivation and assumptions; it does not require a claim of empirical adequacy. `LensUseBoundaryValue` alone is insufficient for the stronger reliance.

Use the evidence appropriate to the claim. Verification checks whether the equations, algorithm or implementation deliver the specified mathematical behavior. A proof can cover an input class. A comparison with a known solution can expose an implementation error or establish an error estimate for the conditions tested. Validation examines whether the model represents the phenomenon well enough for the proposed use. Calibration estimates parameters or aligns a readout using observations. Agreement on the observations used for calibration can establish that fit. For a prediction under changed conditions, examine evidence for predictive accuracy there. An explanation shows how the representation makes a distinction intelligible. [NASA-STD-7009B, §§4.2.3–4.2.6](https://standards.nasa.gov/sites/default/files/standards/NASA/B/1/NASA-STD-7009B-Final-3-5-2024.pdf).

Recover known failures and counterexamples relevant to the proposed use, and perform the failure or robustness examination that use requires. Where no counterexample is known, do not manufacture one or treat its absence as validation.

**What outcome was the forecast about?** Identify the plan and the response to the forecast assumed in the prediction. Compare forecasts for the same target against observations that represent that target. Choose a proper scoring rule to reward honest probability assessments in expectation under a fixed outcome law. State which direction is better. [Gneiting and Raftery (2007)](https://sites.stat.washington.edu/raftery/Research/PDF/Gneiting2007jasa.pdf) cover logarithmic scores for predictive densities and quadratic scores for probabilities.

For a binary event with probability `q`, the expected Brier loss for a report `p` is `q(1 − p)² + (1 − q)p² = (p − q)² + q(1 − q)`. A smaller loss is better. At fixed `q`, reporting `q` minimizes it. When the report can change what happens, identify who or what responds to it. Use the probability `q(p)` of the event under that response in place of `q`. Now even the second term can change with the report. At an interior point where `p = q(p)` and the response is differentiable, the slope of expected loss is `(1 − 2p)q′(p)`. If it is nonzero and nearby reports on both sides are allowed, one of them has lower expected loss. See [Oesterheld et al. (2023), §§2–3](https://proceedings.mlr.press/v216/oesterheld23a/oesterheld23a.pdf#page=2) for the distinction between a self-consistent forecast and a score-maximizing one.

A warning about the original plan may lead to its revision ([C.43 §4.1.1](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality)). To check that forecast, look for comparable work carried out under the original conditions. If only certain plans survive a warning, account for that selection or bound the missing outcomes (C.28 §4.4). The revised plan supplies observations under different conditions. To evaluate the warning as a way of managing work, compare the consequences of the two ways of planning, including proposals dropped before execution ([C.28 §4.3](56-c-28---causaluse-cal-causal-use-questions-identification-and.md#c2843---common-causal-validity-screen)).

```text
MathLensUse.LearnedLensOverlay@Context :=
⟨
  DataOrTrainingRegime,
  ObservationMapRef,
  GeneralizationClaim?,
  DiscretizationOrResolutionPolicy?,
  ValidationRegime?,
  ApproximationOrUncertaintyNote,
  StopCondition
⟩
```

Use the learned-lens overlay when the mathematical object is fitted, learned, latent, simulation-trained or otherwise derived from data. Identify what the representation is being used to obtain. A description of the fitted data can remain at that scope with grounds for its claimed fit; an assertion about new cases needs its stated generalization claim and supporting validation. Making these fields conditional does not reduce the validation required for the phenomenon-model reliance in :4.4.

For `DataOrTrainingRegime`, identify the data's origin, what the collection includes and omits, how observations were collected and transformed, and the relevant use limitations. Use those facts to qualify the result and any proposed generalization. [Datasheets for Datasets](https://arxiv.org/abs/1803.09010v8) supplies questions for recovering these conditions; select those relevant to the present use.

Use the following learned-lens stop variants when the declared use reaches the corresponding boundary. Include a separate guard only when it passes F.19's plausible-reader test:

| Tempting overread | Stop condition form |
|---|---|
| out-of-distribution generalization | no generalization outside the declared validation regime |
| causal mechanism | no causal mechanism claim without `C.28` and evidence relation |
| latent dimension ontology | latent coordinate or factor is not an entity kind without separate ontology and evidence |
| unobserved-variable recovery | no recovery of hidden variables beyond the declared observation map and validation slice |
| benchmark superiority | no benchmark or selector superiority outside the declared evaluation slice and relevant `G.*` record |
| assurance or release use | require the corresponding assurance, release, or reliability result under its direct subject pattern; use `A.10` for evidence reliance, `B.3` only for a named assurance claim, and relevant G patterns for their claims |

```text
MathLensUse.CausalAbstractionCheck@Context :=
⟨
  LensMappingMode,
  InterventionStructureStatus ∈ {preserved, approximated, notPreserved, unresolved, notClaimed},
  CounterfactualUseStatus ∈ {preserved, approximated, notPreserved, unresolved, notClaimed},
  C28ApplicationRef?
⟩
```

This is not a first-class causal abstraction card. It is a lightweight check: when `LensMappingMode` is abstraction, quotient, coarse-graining, macro-model, or simulation, and `declaredLensUse` would include intervention, policy, counterfactual, or causal explanation, apply `C.28` for causal-use question and verdict.

For causal explanation through a learned representation, state which variables and interventions correspond between the models, then compare their results under those interventions. For approximate agreement, specify the similarity measure, the distribution of evaluated interventions and the way similarities are aggregated. Decoding a variable from an activation shows that the decoder can recover it; a claim that the variable affects the model's behavior needs the intervention comparison. [Geiger et al. (2025), §§2.4, 3.2 and 3.6.3](https://jmlr.org/papers/v26/23-0058.html) develop these distinctions.

#### C.29:4.5b - Repair decision table

| Failed or missing item | Required repair |
|---|---|
| no `CandidateMathObject` | If the work needs a lens, try expressing a dependence that would let you take the missing step (§4.2b) and name the `ProblemStructureCue`, a promising family and a next step that could discriminate (`MathLensUse.LensCandidateNote`). Where none would help, use the domain account directly. |
| no `LensMappingMode` | Recover how the representation was made (§4.1.4). If all you have is a resemblance, use it to suggest a construction. Justify that construction before relying on it. |
| no `PreservedStructure` | Go back to the step the inference relies on. Name the relation in the work and what represents it. Try the operation in both accounts and check the direction of inference (§4.1, C.29.1 §4.3). If the argument fails, narrow or withdraw the claim that depends on it. |
| no `LostStructure` account | Follow one entry or operation back to how it was produced. Try producing the same representation from different inputs or by different steps. Compare what the user can conclude, justify and still do. If every required distinction and operation remains available, show how to recover them throughout this use. C.29.1 supplies the comparison. |
| no invariant, obstruction, distinction, or payoff | Try the step the reader needs to take (§4.1). If the phrase helps identify a relation to investigate, retain it for that purpose. Otherwise omit it. |
| no `LensBoundedPredictionOrDistinction` where decision, prediction, or model selection is being claimed | Suspend the dependent prediction, choice, adoption or assurance use; downgrade to analogy-only if no declared lens-use consequence is named. |
| evidence is analogy-only | Block decision, publication-as-established-model, assurance, release, and causal use until the evidence, validation and any other grounds required for that use have been established (§§4.4.6, 4.5a). |
| no `LensUseBoundaryValue` | State the supported use and its boundary in ordinary wording or the field. Suspend only reliance whose boundary remains unresolved. |
| causal, intervention, policy, or counterfactual overread | Apply `C.28` or block causal use. |
| cross-context meaning, export, or substitution overread | Apply `F.9` when the export or substitution needs semantic correspondence between local senses; otherwise use the direct subject pattern. Block unsupported export or substitution. |
| scale, universality, knee, exponent, or scale-advantage claim | Apply `C.18.1` for scale-law adequacy, `C.19.1` for general method scale preference, or `C.31.ASAP` for architecture scale preference when that claim is made; otherwise keep the lens local and bounded by stop condition. |
| assurance or release use | Apply the direct release pattern, `A.10` for evidence reliance, `B.3` only for a named assurance claim, or relevant G patterns for their claims; block unsupported assurance or release use. |
| `StopCondition` is generic | Name the condition for narrowing or stopping, a no-lens exit, or source-return trigger. Include a blocked overread only when it passes F.19's plausible-reader test. |

#### C.29:4.5c - Reopen a used result

**What changed since the last use?** Follow each affected inference to its next use. Retain independent results.

| Change | What to reopen |
|---|---|
| Validation fails, weakens or leaves the intended regime | Update `LensUseBoundaryValue` and the failure case. Keep predictions within the revised limit. Narrow or stop use where the grounds no longer suffice. |
| A rival changes the next action | Add `PrincipalRivalLens?` and `RivalLensRelation?` or replace the lens for that use. |
| New purpose or reliance | Reapply :4.4. Keep unchanged conditional explanations small. For a phenomenon model or consequential reliance use FullCard with the relevant validation or receiving result. |
| A source changes the choice of lens, limitation, validation or use | Under :4.5d mark superseded or contradicted uses. Update `SourceUseRelation`, `LensUseBoundaryValue` and `OutputChangeCondition?`. Replace, narrow, demote or retire claims that lost their basis. |
| Compression loses a needed distinction or you can no longer recover what survived from the variables, cases, observations, mechanism or episteme | Block the unsupported use. Where possible recover the missing basis (`SourceReturnCondition?`) and restate `PreservedStructure` and `LostStructure`, or narrow the use or lower the output class. |
| A new or changed claim or basis in measurement, time, causation, bridging, scale law, evidence, assurance, selection, benchmarking, decision, release or work | Name the governing subject pattern (:4.4.6) before giving any C.29 result. Apply it for that claim. Otherwise return just the mathematical prediction under its conditions, distinction, obstruction, diagnostic limit or stop. |

Given only a term such as *field-like*, *quantum-like*, *category-like*, *manifold*, *entropy*, *RG*, *graph* or *embedding*, an AI assistant should first recover the intended use. When the object remains open, try expressing a dependence in that work and derive a consequence the user can check (§4.2b). For an actual inference give the object, correspondence, preservation, any relevant loss, consequence and limit (§4.4). Use an adequate subject calculation directly.

C.29 edge-case boundary results:

| Edge case | Required result |
|---|---|
| mechanized proof of a model property | State assumptions and proven property; empirical evidence or assurance use stays with `A.10`, `B.3`, or relevant G patterns. |
| simulation-calibrated lens | Scenario exploration is allowed; prediction, decision, or counterfactual reliance needs validation and the neighboring-pattern result named by value. |
| latent-space visualization | Use learned-lens overlay and stop latent ontology, causal mechanism, or unobserved-variable recovery unless separately governed by the neighboring pattern governing that claim. |
| isomorphism or equivalence claim named by value | Justify the claimed relation under its actual definition or narrow the claim and revise `LensMappingMode`. For an isomorphism give a map and its inverse. For each relation that matters, show that related elements still stand in that relation after applying either map. For each required operation, compare mapping its result with performing the corresponding operation on the mapped inputs. Verify all the requirements in the definition being used. A weaker relation may still justify some conclusions. |
| several representations contribute to one result | Identify what each supplies and how its result can be used with the others. Where they describe the same case, match its configuration, time or other shared condition. Where one supplies an input to another, establish that the receiving operation accepts its meaning and range. Derive the conclusion using those connections. A proof about one representation can suffice when its correspondence already settles the question. C.37.MM:4.1.1 and MMP.18:4 develop these connections. |
| lens becomes accepted domain theory | Keep local domain theory with the domain pattern; durable FPF naming or kind change needs `F.18`, `C.3`, `F.8`, and `E.9`. |
| mathematical notation shift only | Use `A.6.3.RT` unless mathematical-lens use changes the declared use. |
| coarsened explanation | Use `A.6.3.CSC` for source-bearing return, narrowed use, and coarsened rendering; cite C.29 only for abstraction adequacy. |


#### C.29:4.5d - When a source changes the used result

`C.29` separates source-use relations from source-use disposition. `Adopt`, `Adapt`, `Reject`, and candidate-stress-test disposition say what FPF does with the source; `SourceUseRelation` says what work the source may perform inside a C.29 application.

Local `SourceUseRelation` slot discipline:

- source material reference or locator;
- declared C.29 output, lens-use boundary, or `LensUseBoundaryValue` affected by that source;
- source-use disposition for the substantive use: adopt, adapt, reject, candidate stress test or recognition cue;
- currentness, supersession, contradiction, narrowing, or demotion condition;
- output-change condition for the C.29 result;
- stop or return condition, and any blocked overread that passes F.19's plausible-reader test.

| `SourceUseRelation` | Declared `C.29` use | Use boundary or return |
|---|---|---|
| `recognitionCue` | Help the reader notice an invariant, obstruction, symmetry, duality, state variable, scale cue, or comparison cue. | For evidence, truth, ontology, a causal-use verdict, assurance, or release confidence, establish that separate claim and its basis through its subject pattern. |
| `candidateLensPrompt` | Suggest a first candidate lens family or mathematical object to test against the problem cue being repaired. | Test a candidate cheaply when it could change the next lens-use action; require use of that lens only after its contribution is established. |
| `adequacyControlSource` | Justify using a relation through the representation, identify what it leaves out, set limits, design a validation or decide when to use another pattern. | Satisfy C.29's field requirements and the applicable subject pattern for the resulting claim. |
| `validationBoundarySource` | Constrain the declared validation regime, evaluation slice, uncertainty, failure case, or domain of applicability. | An evidence relation, assurance claim, benchmark result, or release confidence requires its own basis and subject-pattern result. |
| `acceptedDomainTheory` | Permit local use inside a domain where the theory is already the governing local formalism. | For cross-context ontology import or broader transfer, establish the needed evidence relation and a stop condition; apply `F.9` when semantic correspondence between local senses is needed. |
| `proofUnderAssumptions` | Justify a formal property under stated assumptions. | A formal proof can support a real-world-adequacy claim only when its assumptions, observations, and evidence relation are also established, together with any needed semantic Bridge. |
| `negativeExample` | Expose failure, obstruction, non-transfer, counterexample, or stop condition. | Scope the result to the demonstrated failure and its return condition. |
| `rivalLensSource` | Name a principal rival lens or relation that changes the bounded lens-use action being made. | Keep the principal-rival choice bounded to the current lens-use action. Undertake a literature review, or establish a selector or benchmark result, only for that separately current question. |


#### C.29:4.6 - Field meanings

| Field | Meaning selected for `C.29` | Boundary guard |
|---|---|---|
| `TargetPhenomenon` | Plain entry prompt naming the phenomenon or situation to be understood. | |
| `entityOfConcernRef?` | Reference identifying the subject of the lens use when the receiving claim or operation needs that identity. | An ordinary account may name the subject directly; supply the reference when the receiving episteme or operation requires it. |
| `BoundedContext` | Context in which the lens is claimed to work. | Cite `F.9` when the use needs semantic correspondence between local senses. |
| `CandidateMathObject` | Concrete mathematical object, structure, formal position, learned representation, or local formalism. | Broad family labels are prompts until narrowed. |
| `LensMappingMode` | How the representation was constructed (§4.4.1), including the link between what it contains and the subject. | Cross-context transfer uses `F.9` when bridge semantics are being claimed. |
| `PreservedStructure` | Name the relation in the work and show how to read or use it in the representation. For a start that depends on several prerequisites see §4.1.4 and its application in §7.6. | Establish why that calculation or other operation works in the required direction (§4.1). An additional prerequisite can turn a predicted start into a lower bound. |
| `LostStructure` | Trace the account back to the work. Try changing what happened while keeping the account the same. Name differences the reader cannot detect or operations they can no longer perform. State what remains uncertain. | If the user can still make every required distinction and perform every required operation, show how. A mathematical domain may contain additional objects. Use C.29.1 to establish what you can take back to the work. |
| `MathematicalResult` | The bound, obstruction, fixed point, symmetry, conservation law, distinction or other result derived and the assumptions it needs. For an invariant, say what changes are allowed, which quantity or property you compare and why it stays the same. | In accounts using the field `InvariantsExposed`, read that field as `MathematicalResult`. Check the actual claim before treating anything as invariant. With no result yet, use the idea as a cue. |
| `ObservableOrControllableCue?` | Cheap cue naming what can be observed, read out, assigned, varied, or validated before a candidate lens can change action. Examples include arrivals, work in progress, service time, wait time, edge meaning, intervention assignment, outcome readout, observation map, validation slice, scale variable, or scale point. | When making a measurement, evidence, causal or dynamics claim, apply its corresponding pattern in :4.4.6. |
| `ObservationOrReadoutNeeded?` | Optional one-line note naming the observable, readout, assignment, outcome, validation slice, or scale point still needed before the stated bounded lens-use action is justified. | If the account of this missing item makes a measurement, evidence, causal, dynamics, or validation claim, apply the neighboring pattern that governs that claim. |
| `LensBoundedPredictionOrDistinction?` | The derived consequence used for a conditional comparison, prediction, choice or model claim. | Required when the prediction, distinction or result drives the use. State whether the consequence holds inside stipulated premises or is relied on for the phenomenon; apply :4.4 and :4.5a accordingly. |
| `DynamicsRef?`, `TransitionLawRef?` | References to dynamics defined by `A.3.3` when dynamics semantics are being claimed. | `C.29` does not define dynamics. |
| `ObservationMapRef?` | Probe, readout, or observation map when observation makes the declared lens use bounded enough for the stated claim. | Required when learned or measurement-dependent lens use is being made. |
| `ScaleWindow?`, `CoarseGrainingRule?` | Scale range and coarse-graining or compression rule when scale behavior, macro description or effective description, universality, coarse behavior, latent compression, or renormalized description is being claimed. | `C.18.1` and `C.19.1` govern scale-law and BLP evidence; the C.29 output states only how the lens remains adequate inside the declared window. |
| `SourceReturnCondition?` | Condition under which the reader must return from the compressed or coarse description to the source-domain variables, observations, cases, or mechanisms. | Required only when abstraction, coarse-graining, compression, latent representation, or macro-modeling drops source-domain distinctions that could matter to the stated use. |
| `PublicationUseClassification?` | Optional note for publication-facing use: `orientationOnly`, `explanationFacing`, `comparisonInput`, `decisionInputCandidate`, `benchmarkInput`, `assuranceInputCandidate`, or `reusableModelPublication`. | Apply :4.4 and :4.4.6 for the stated use. |
| `OutputChangeCondition?` | Condition under which this C.29 output must be narrowed, demoted, replaced, retired from claim-bearing use, or handed to a neighboring FPF pattern. |  |
| `OrdinaryRivalOrFallback?` | Available ordinary prose, local theory, measurement or simpler construction that can answer the working question. | Compare it when the choice or claimed advantage depends on that alternative; an adequate conditional result need not invent a rival. |
| `PrincipalRivalLens?` | The relevant alternative lens for the current comparison. | Start with the consequential alternative; widen the search only if the remaining question warrants it. |
| `RivalLensSet?` | Broader comparison set when a selection or superiority question requires more than the principal rival. | Publication alone does not create a selector or benchmark question; use its receiving pattern when that result is needed. |
| `RivalLensRelation?` | Declared relation between the lens in this use and the principal rival or rival set being compared. Allowed local relation values include `ordinaryFallback`, `complementary`, `sameUseLowerCost`, `morePreservedStructureHigherCost`, `lowerErrorOnDeclaredEvaluationCriterion`, `clearerExplanationForDeclaredReader`, `bridgeNeedsF9`, `causalUseNeedsC28`, `differentScaleWindow`, `differentLossProfile`, `incomparableForCurrentUse`, `blockedByStopCondition`, and `unresolved`. Examples: a queueing lens and a causal lens can be complementary for different lens-use actions; a latent manifold and a causal graph can conflict when latent axes are read causally; an RG-like lens and a micro-dynamics lens can have different scale windows. | Any superiority claim names the evaluation criterion, reader, cost, scale window, or subject pattern that makes the comparison bounded for use. For clarity, fix the inference and the preparation assumed. Trace how to derive it from each account and where either leaves a step to supply. If the claim concerns actual understanding, look for evidence in readers’ work. |
| `LensUseBoundaryValue` | Local finite lens-use boundary field. |  |
| `BridgeRefSet?` | Reference to `F.9` Bridge material when semantic correspondence between local senses is needed. | Bridge semantics stay with `F.9`. |
| `CausalUseDisposition?` | One of `noCausalUseClaim`, `causalUseBlocked`, `C28ApplicationRef`, or `CausalUseSupportResultRef`. | No causal-reference shortcut; no causal verdict from `C.29`. |
| `AssuranceUseDisposition?` | One of `noAssuranceUseClaim`, `assuranceUseBlocked`, `evidenceInputOnly`, `A10Ref`, or `B3ApplicationRef`. | No assurance verdict from mathematical elegance. |
| `declaredLensUse` | Declared lens use in this C.29 application. | Matches evidence and validation regime. |
| `blockedLensOverread?` | Optional tempting neighboring use that is blocked or governed by another subject pattern; include it only when it passes F.19's plausible-reader test. | Names the neighboring pattern when that neighboring claim is being made. `groundedLensOverread?` is an alias for this same optional value. |
| `StopCondition` | Condition for narrowing, stopping, returning to source material, or applying the direct pattern for a neighboring claim. | States the concrete boundary of the declared lens use. |
| `ExportPolicyRef?` | Reference to an applicable policy governing the intended reuse or export. | Supply it when that use is subject to the policy; publication or repetition alone creates no policy requirement. |

### C.29:6 - Naming, ontology, and epistemic precision-restoration account

#### C.29:6.1 - Name

Name: `C.29 — Mathematical Lens Use`.

Local namespace: `MathLensUse` = **Mathematical Lens Use**. The pattern-local card and reference namespace uses `MathLensUse`; checklist IDs use `CC-C29-*`.

The stable name is `Mathematical Lens Use` because `C.29` governs a declared use and its use boundary. A mathematical lens may summarize, re-express or extend an account. For a recorded use, `CandidateMathObject`, `LensMappingMode`, `PreservedStructure`, `LostStructure`, `LensUseBoundaryValue`, and `StopCondition` describe the correspondence and its limits.

#### C.29:6.1a - C.29-local naming guard

`MathLensUse.*` instruments are `C.29`-local unless separately admitted.


When one `C.29` application needs a mathematical-lens name to become reusable outside that application, use `F.18` local-first naming; when it quantifies over a class of described entities, use `C.3` Kind-CAL; when it creates or reuses a durable concept or record family, use `F.8` minting or reuse and `E.9` design-rationale discipline.

#### C.29:6.3 - Subject and representation

> Distinguish the subject from its description and carrier. A mathematical object may itself be the subject, or it may represent another subject through a correspondence. State what that correspondence establishes: representation alone proves neither identity nor source-domain ontology; an established identity, equivalence or embedding remains usable at its actual strength.

### C.29:7 - Archetypal Grounding

| Archetype | Candidate lens | Preservation | Loss | Output and stop condition |
|---|---|---|---|---|
| Production line as queueing network | Queueing network | flow, service and waiting under stated premises | station failures, rework and blocking if omitted | MiniCard for the conditional comparison in §7.6 under the rule in §4.4; FullCard with validation when the same result is used for actual capacity or latency reliance. Withdraw the affected result when its premises fail. |
| Team backlog as queue | Queueing lens | work arrival, work in progress, service time, waiting time | obligation, motivation, priority legitimacy, skill learning | `MathLensUse.OneLine` or mini-card; admits bottleneck reasoning; moral or managerial authority, when claimed, needs its own basis. |
| A manager asks whether another station would increase throughput | A queue or flow model if unfinished work waits for service | how arrivals, waiting, service and batching constrain departures | work legitimacy, skill learning and other conditions outside the model | First find where jobs wait and whether the proposed station supplies the missing service. Keep `MathLensUse.LensCandidateNote` while its usefulness is uncertain. Use `MathLensUse.OneLine` or a mini-card when the correspondence supports the next inference. |
| Measurement comparison as declared distance or scoring choice | Metric-space distance, embedding, or scoring-function lens | comparability, distance, proximity, clustering, threshold structure | evidence relation, causal mechanism, value judgment | `MathLensUse.OneLine` or mini-card; admits comparison design and sensitivity checks, not truth or priority by itself. |
| Stabilizing system as state-space dynamics | State-space or transition lens | state variables, transition relation, attractor, control handle when the neighboring relation is named by value | unobserved motivation, obligation, causal mechanism beyond the model | `MathLensUse.OneLine` or mini-card; admits state inspection or transition inspection, not full dynamics ontology. |
| Research field as citation graph or category-like network | Graph or categorical structure | which text cites which. Establish the direction of the arrows from the rule for drawing them or check a link for which just one of the two articles cites the other. Check that the same convention applies to the other links you use. To compose transformations, show how the first supplies what the next requires. Missing evidence can block the second step | semantic truth, evidence relation, social meaning | For diagnosis compare relations (`MiniCard`). Use F.9 when the comparison needs semantic correspondence across contexts. Apply §4.4 (`FullCard`) for model reliance that depends on that Bridge. Graph proximity alone settles neither truth nor evidence. |
| Quantum-like dashboard | Quantum-like probe and order lens | the contextual relations established by the chosen mathematical construction | distinctions discarded by that representation; physical quantum ontology is not implied by the lens | Apply C.26's ordinary-pattern comparison and residual-obstruction test before claiming QL use. An admitted C.26 use retains the C.29-compatible stop condition `QL-NQ`; QL-lite alone does not require a FullCard. |
| RG-like scale-law claim | Coarse-graining or fixed-point lens | scale variable, coarse-graining rule, invariants across scales | micro-mechanism identity and universal applicability | `C.29` plus `C.18.1` or `C.19.1`; stops outside scale window. |
| Learned operator as scientific lens | Learned operator, latent space, surrogate solver | trained input-output structure, resolution behavior when validated | causal mechanism, out-of-domain generalization, unobserved variables | Recover the learned-lens information; claimed prediction or generalization requires its validation regime and use limits. |

Worked micro-cases by failure mode:

| Failure mode | Reader sees | C.29 repair |
|---|---|---|
| No-lens repair | "Throughput is slow, but we have no model." | Recover the question. A count of completed jobs in the agreed interval can settle whether the output target was met. To find out whether extra service capacity would help, look for unfinished jobs, when work becomes available and what allows it to proceed. Waiting for service makes a queue a candidate; a batch-release rule can postpone work even with an idle station. Retain a `MathLensUse.LensCandidateNote` if the choice is still open. |
| Under-specified-lens repair | "The market is a field." | For a price comparison, first specify the good, location and time. If several prices apply at one point, represent that variation before treating price as a single value there. Write `MathLensUse.OneLine` only if you can show how the chosen mathematical object represents the prices, which comparisons it permits, which it leaves open, what you gain and where to stop. Otherwise remove the phrase or keep it as a metaphor. |
| Overread repair | "The latent manifold explains reality." | Use the learned-lens overlay, name observation map and validation slice, and stop causal or ontology overread unless an exact causal or ontological predicate is defined and current facts satisfy it. |
| Wrong-neighbor repair | "The same graph appears in two contexts, so the meanings are the same." | Apply `F.9` for Bridge semantics; keep `C.29` only for mathematical-lens use. |
| Local-math non-use | Accepted Markov kernel inside local dynamics. | Stay in `A.3.3`; return `NoMathLensUseNeededNote` if useful; do not use C.29 merely because local mathematics appears. |
| Speculative SoTA stress | A proposed metric/noise coupling is carried from a learning model to a physical or biological system. | Use :13.2's candidate conditions; identify variables and assumptions and test the correspondence before using the transferred result. |

A speculative learning-dynamics model can be tried as a candidate with a concrete mathematical object and a testable correspondence. The bounded source use is in :13.2.

#### C.29:7.1 - Preserve a reservation operation

A display that retains on-hand quantity n but omits reserved quantity r merges (n,r)=(1,0) and (1,1), although only the first permits another reservation. **C.29.1:5.1** constructs the available quantity `F(n,r)=n-r`, compares reservation before and after mapping, and establishes the shared permission condition. It returns a quantity that supports the reservation question while retaining separate totals when another question needs them.

#### C.29:7.2 - A route summary changes the cost question

Routes costing 1 and 4 can have the same endpoints without having the same cost. **C.29.1:5.2** shows why the cost of a chosen route cannot be assigned to their common endpoint summary, then constructs a different answer: the minimum over admissible routes. A shared continuation preserves that minimum; a continuation available only after the more expensive prefix defeats minimizing the first stage alone. The repair retains the continuation condition or compares compatible complete routes.

#### C.29:7.3 - Make calculation rules available as data

The same executor can perform different integer calculations when their instructions are supplied as data. **C.29.2:5.1** constructs its state and instruction rules, obtains 8 and 7 from two orders applied to input 3, and gives separate arguments for the result, termination and cost. Adding jumps, interaction or larger stored integers returns to the corresponding behavior or resource question.

#### C.29:7.4 - A correct distance calculation meets a finite command range

A calculated count of 63,662 motor increments cannot be sent as a positive signed 16-bit command. **C.29.3:5.1** derives the count from a stated motion model, shows the wrapped command's contrary motion, and tests splitting the count under relative and absolute command meanings. It returns a command procedure with its supported range and motion conditions; B.5.MPC:5.1 shows the joint physical, mathematical and computational reasoning.

#### C.29:7.5 - Realize a capacity bound with a shared stock of cards

Three unique admission cards can support a three-visitor bound when their possession and transfer rules control entry. **C.29.3:5.3** follows free, reserved, inside and awaiting-return states. The free-card count gives a sufficient occupancy bound during handover; an occupancy equality additionally needs the intermediate states. A second entrance must share or partition the same stock. The worked construction shows how copying the stock defeats the bound and how controlled transfers restore it.

#### C.29:7.6 - From a candidate to a justified comparison

Micro-template examples:

Architecture and P2W first-use slice:

```text
MathLensUse.LensCandidateNote@ArchitectureP2W := {
  TargetPhenomenon: cooling-fixture deformation problem accepted as a problem-side distinction,
  ProblemStructureCue: heat-flow balance, boundary condition, interface reference plane, and deformation residual change the next architecture or method-choice question,
  CandidateLensFamily: boundary and variational heat-flow lens,
  CandidateMathObject?: temperature field with boundary-condition relation and optional energy functional,
  WhyThisLensCouldHelp: compare the change in stored energy with the net energy entering the fixture. A mismatch calls for checking the accounting, including the assumed boundary conditions. Even when the totals agree, different temperature distributions, loads or constraints can lead to different deformations,
  ExpectedVisiblePayoff: net energy inflow determines storage change but a total alone leaves spatial gradients open,
  ObservableOrControllableCue?: boundary temperatures, heat-flow observations, reference-plane assignment, deformation readout,
  NextLensUseAction: define the control volume and account for heat, work, energy carried by matter and other transfers. Apply the fixture’s thermomechanical model to the temperature field, loads and constraints,
  OrdinaryRivalOrFallback: ordinary deformation narrative plus local measurement note,
  StopCondition: keep this as a candidate until the energy balance and thermomechanical correspondence are specified; return to the deformation question when omitted gradients or constraints can change its answer,
  NextMathLensUseOutput: MathLensUse.OneLine or NeighborGoverningPatternNote
}
```

The energy balance is the proposed first mathematical operation. A formal vocabulary/law declaration uses A.6.0 only when that separate declaration is needed; carrying accepted problem-side distinctions into later work uses E.18.1. The receiving conditions are stated in :4.4.6.


**From a candidate to a correspondence.** Slow Product-X work may be waiting for service (`LensCandidateNote`). Observe when work becomes available, when service begins and ends, how much remains in progress and whether a batch release or a storage limit holds up a start. Which restriction warrants investigation?

For a single queue (`MathLensUse.OneLine`), match release, service and wait to the recorded events. Check whether the available work and server occupancy account for starts. An idle server with work apparently ready suggests checking batch and priority rules. A queue omitting learning, motivation, contractual priorities and quality cannot on its own settle their effects. Where they matter, recover the work process before deciding. For a proposed change compare the resulting flows under the applicable assumptions.

**Which event was recorded?** For example, a timestamp may record the release of a job or the start of service. Use independent observations to find a job for which those events were farther apart than the timing uncertainty. Check the clocks and match each observation to that job. If only one event fits, rule out other recording rules such as logging the time of data entry before relying on that reading. If necessary, arrange an authorised trial with a delay. A trial today can show how the recording works today. For an earlier event, establish how the record was made then. If several readings still fit, use only what follows on all of them.

**Worked conditional queue comparison.** A production manager asks whether speeding station A would raise the line's output. The manager may need the sustained production rate or the number of finished jobs by a specified deadline. Keep both questions open until the intended use selects one. To choose the model, hold the two station times fixed and ask what could change the answer. If each station independently completes a different product, there is no handover between them. If every item must pass through both in order, release from A makes that item available to B, and B may still be occupied by the previous item. For the latter arrangement, keep each item's arrival and each station's availability. They determine when the next completion can occur. For a count of yesterday's departures, a complete and reliable dispatch record could already supply the answer. Here the manager asks about a proposed change, so the model must also represent what the change would leave in force. Use a stipulated case: identical jobs arrive at `a_n = 10n` minutes, starting with `n = 0`, and pass through A then B. Both stations have one server, first-come-first-served non-preemptive service, no failures or rework, and an unbounded intermediate queue in the model. For a finite run the same calculation applies while its actual buffer does not fill. Transfer time is zero. A takes 10 minutes per job; B takes 15. The line starts empty.

The mathematical object is a deterministic two-station tandem queue. A job represents one part; an arrival is its release to A; service is uninterrupted processing at the named station; a departure from A is the arrival at B. Job numbers give the order at A. Every part follows the same route, and no part can overtake another. The times let us calculate how long each station is occupied and how long the part waits between stations. Variable product mix, stoppages, rework and finite-buffer blocking are omitted. The network correspondence and the importance of blocking are introduced in [Wu's queueing-network lecture, slides 9 and 23–24](https://web.mit.edu/1.041/spring2023/lectures/L10-queuing-network-models-2023sp.pdf); the following deterministic numbers and derivation are constructed here.

Both stations start each job as soon as it arrives and the server is free. With previous departures initialized to zero, its departure times therefore obey:

```text
d_A(n) = max(a_n, d_A(n−1)) + 10
d_B(n) = max(d_A(n), d_B(n−1)) + 15
d_A(−1) = d_B(−1) = 0
```

| Job n | Arrival a_n, min | Departure A, min | Departure B, min | Total latency, min |
| --- | --- | --- | --- | --- |
| 0 | 0 | 10 | 25 | 25 |
| 1 | 10 | 20 | 40 | 30 |
| 2 | 20 | 30 | 55 | 35 |
| 3 | 30 | 40 | 70 | 40 |

The recurrence gives `d_A(n) = 10n + 10` and `d_B(n) = 15n + 25`: after its first arrival B remains occupied. The output spacing is 15 minutes, hence the long-run rate is 4 jobs/hour. The station-capacity bound is `min(6, 4) = 4` jobs/hour, attained in this stipulated run. Latency is `d_B(n) − a_n = 25 + 5n` minutes. It keeps growing; the calculation supplies no finite steady-state mean delay.

Now halve A's service time to 5 minutes while leaving the arrivals and B unchanged. The same recurrence gives `d_A(n) = 10n + 5` and `d_B(n) = 15n + 20`. The rate is still 4 jobs/hour; each job's latency falls by 5 minutes but still grows with n. The useful distinction is between a shorter initial traversal and a higher sustained output rate. For a requirement of two finished jobs by minute 35 after an empty start, count the departures up to and including that minute. The original line has one, at minute 25. With faster A it has two, at minutes 20 and 35. For sustained output, investigate B’s service, interruptions and queue growth. For the deadline, also establish that the actual line starts and operates as modeled. An observed-output dashboard is the ordinary fallback and a complementary check; output counts alone do not derive the two station-change scenarios.

**Use and return.** This is a MiniCard-level conditional derivation and comparison, reusable with the same premises. It directs observation, not a capacity commitment about an unvalidated line. Actual prediction, equipment selection or operational reliance uses :4.4's full applicable account and :4.5a's validation. Keeping A's original 10-minute service, if an omitted inspection adds 5 minutes to every B service, B's service becomes 20 minutes: `d_B(n) = 20n + 30`, the rate is 3 jobs/hour and latency is `30 + 10n`. Withdraw the 4-job/hour and `25 + 5n` results. If finite storage instead blocks A, reconstruct the blocked-service recurrence before reusing the schedule.

**What carries over to a laboratory?** In the calculation above each station serves the jobs in order. Each job starts when it has arrived and its predecessor has finished, whichever happens later. For the first job use the time the station opens in place of its predecessor’s finish. In a laboratory a sample may already be waiting at an idle instrument. Check who releases it for testing and when. If permission also has to arrive, and these three prerequisites suffice for immediate service and stay in force, take the latest of the three times. If permission can expire, find an interval when the prerequisites hold together for as long as each is needed. With several possible appointments, compare the intervals offered for a single feasible booking. A laboratory that records starts alone may first have to arrange to record waiting samples and releases separately to explain delays.

### C.29:8 - Bias-Annotation

| Bias risk | C.29 correction |
|---|---|
| **Mathematical prestige bias** | Try to obtain the promised result without the impressive name. For the mathematical contribution give the construction, the particular operation it supports and the limits of that use. Report them through `CandidateMathObject`, `LensMappingMode`, `PreservedStructure`, `LostStructure`, `LensUseBoundaryValue`, and `StopCondition`. |
| **Unsupported physical ontology transfer** | Physical source-domain ontology does not transfer without separate proof or evidence and subject pattern. |
| **Defaulting to category theory** | Use category-theoretic material only when composition, interfaces, views, transformations, or transport structure matters to the stated use; otherwise choose the local lens family that exposes the working cue. |
| **Presenting a candidate as established** | State what follows if the proposed correspondence holds. Identify what would establish it for the intended use (§4.5a). The metric/noise coupling in :13.2 is one such proposal. |
| **Over-formalization** | Apply :4.4's consequence/reliance rule; reusing or publishing a conditional explanation alone does not require a full empirical-model account. |
| **Scale blindness** | State the relevant scale window when the claim depends on it; use C.18.1, C.19.1 or C.31.ASAP for the respective scale-law or preference claim. |
| **Unsupported causal inference** | If the lens licenses causal claims, apply `C.28`; MathLensUse cannot supply causal use by itself. |
| **Unsupported assurance inference** | Mathematical elegance does not raise `R`; evidence and assurance use apply `A.10`, `B.3`, and relevant G patterns. |

### C.29:9 - Conformance Checklist

Use this checklist after constructing or delimiting the result in :4.1. Its conditions concern the correspondence, consequence and receiving use; a completed form alone does not satisfy them.

| ID | Requirement | Purpose |
|---|---|---|
| `CC-C29-0 Use condition` | Use C.29 when choosing or transferring a mathematical representation affects the working question, when reliance exceeds the established correspondence, or when a stable problem needs a first useful candidate. Use an adequate local equation, algorithm or domain model directly when no separate representation issue remains. | Preserves the entry condition and sufficient ordinary result. |
| `CC-C29-1 Mathematical move before record` | Identify the work the recipient must do, derive the needed distinctions and relations, and derive or delimit the mathematical contribution to that work. When several representations supply premises, justify using them together. Record the account under :4.4 when needed. | Keeps recording subordinate to the mathematical work. |
| `CC-C29-1a Computational construction` | When the mathematical result needs a computational construction, use C.29.2 to obtain the procedure, its interpretation, the argument supporting its claimed result and the relevant cost estimate. | Lets the reader construct or locate the missing computation. |
| `CC-C29-1b Realization correspondence` | When the result depends on an unsettled execution correspondence, use C.29.3 to connect preparation, system operations and readout and establish the required result relation. | Lets the reader use or repair the proposed execution. |
| `CC-C29-2 Named mathematical object` | A mathematical phrase affecting explanation, decision, prediction, publication, comparison, assurance input, bridge, or reusable transfer names a concrete `CandidateMathObject`, not a family label alone. | Prevents a family label from replacing the mathematical object. |
| `CC-C29-2a Intervention preservation` | If `LensMappingMode` is abstraction, quotient, coarse-graining, macro-model, or simulation and causal use is being claimed, state whether intervention and counterfactual structure is preserved, approximated, lost, unresolved, or outside the claim, then apply `C.28` for causal-use question and verdict. | Keeps intervention and counterfactual claims tied to their causal support. |
| `CC-C29-3 Lens mapping mode` | State the `C.29`-local lens mapping mode and the concrete correspondence. If bridge semantics are claimed, apply `F.9`. | Makes the correspondence and any needed semantic Bridge explicit. |
| `CC-C29-4 Relation used in the work` | Show how the representation expresses a particular dependency or operation in the subject. For a transferred operation compare its effect in both accounts through C.29.1. To obtain an exact answer, establish that there is at least one compatible original. Show how to get the answer and why every such original gives it. If any one acceptable answer will do, test for one that works across the cases (§4.1.2). If the user must retain a choice, check that the same preparation leaves every promised option available until the user chooses and allows the chosen one to be carried out. | Shows why the operation answers the question about the subject. |
| `CC-C29-5 Lost structure` | State which source distinctions or operations do not transfer. For a claim that all those needed in this use are available, show how the reader recovers them under C.29.1. Distinguish any extra objects used in the calculation from objects in the work. Identify any loss you could neither establish nor rule out. | Supports lossless embeddings as well as lossy representations. |
| `CC-C29-6 Mathematical result` | State the mathematical result and what it lets the practitioner do. If a quantity or relation is invariant, name the changes under which you established that claim (§4.6). | Distinguishes finding something useful from showing that something stays the same. |
| `CC-C29-6a First-principles family recovery` | When a first-principles lens-family row from `C.29:4.2b` is used for claim-bearing lens use, recover the concrete `CandidateMathObject` for the candidate family, how the construction expresses the relation used in the argument, which distinctions it leaves out, visible payoff, lens-use boundary value, and stop condition or neighboring-pattern application for that family. | Prevents family names such as boundary, cohomology, symmetry, variational, RG, diagonal, composition, probability, information, or structural-information compression from replacing MathLensUse recovery. |
| `CC-C29-6b Bounded-observer structural-information lens` | When MDL, epiplexity, compression, graph information, or description-recoverability changes the next lens-use action, recover `TargetPhenomenon`, source episteme or trace, bounded observer, candidate measure or code, mapping mode, which relations the observer can recover and which the representation conceals, visible payoff, observation or postulate boundary, applicable source-return condition, lens-use boundary value, and stop condition. | Makes the selected structure, observer and use limit recoverable. |
| `CC-C29-6c Architecture-local lens descriptions` | When `MLU.Description@RGArchitecture`, `MLU.Description@MultilevelLearningFrustration`, or another architecture-local lens description is used for claim-bearing lens use, recover declared scope or scale window, candidate mathematical object, mapping mode, the dependency still represented at that scale, any loss of distinctions and when to return to finer detail, next lens-use action, and stop condition; apply the neighboring patterns that define or constrain architecture, scale-preference, measurement, evidence, assurance, selected-set, and decision claims. | Makes scope, lost structure and source return explicit. |
| `CC-C29-7 Lens-bounded prediction or distinction` | State the consequence or obstruction, its premises and the use selected under :4.4. For phenomenon prediction or consequential reliance, supply the required applicability and validation account. | Makes the result and its reliance boundary inspectable. |
| `CC-C29-8 State, observation, and evidence separation` | If state, observation, probe, readout, or evidence is being claimed, apply `A.3.3`, `A.19`, `C.16`, or `A.10` as needed. | Prevents passive-read and dashboard mistakes. |
| `CC-C29-8a Receiving use` | When the lens result contributes to a separately governed question, identify that question and follow :4.4.6's receiving action. | Connects the lens result to its receiving use. |
| `CC-C29-9 Scale and scope` | Where a result depends on composition, identify the relevant constituents and show what carries to the whole or back to a part. For a model that leaves more distinctions open, establish which conclusion still follows. When a scaling law or scale preference is claimed, specify the scale variable and range and use `C.18.1`, `C.19.1` or `C.31.ASAP` for the corresponding claim. | Keeps the conditions for using a result at another scale or through another model recoverable. |
| `CC-C29-9a Temporal use boundary` | Preserve the timing and extent needed by a forecast, rate, trajectory, rhythm, recovery or stabilization claim. Use `C.27` when an unresolved adequacy question changes the receiving use; reuse an adequate existing temporal argument directly. | Keeps the temporal claim's grounds without requiring a separate account for every temporal expression. |
| `CC-C29-10 Rival lens discipline` | For a choice or superiority claim, compare the relevant available rival or ordinary fallback; broaden only for an unresolved consequential question. Recover the criterion, cost, reader, scale window or other condition that makes that comparison meaningful. | Keeps comparison proportionate while allowing a sufficient result without an invented rival. |
| `CC-C29-10a Validation regime` | Apply :4.4's reliance rule and :4.5a. Phenomenon-model reliance needs its validation regime, evaluation conditions, uncertainty/approximation, applicability and relevant known failures or required failure examination. A conditional derivation states its assumptions and loss without claiming empirical adequacy. | Matches validation to the claimed use; no known failure is neither a required fabricated example nor proof of adequacy. |
| `CC-C29-10b Source-use relation` | If a source changes C.29 declared lens use, name its `SourceUseRelation` with source material reference, declared C.29 output or lens-use boundary, source-use disposition, source-currentness or supersession condition, and output-change condition. Include a blocked source-prestige overread only when it passes F.19's plausible-reader test. | Separates the source-use relation from source-use disposition and makes its governing slots recoverable. |
| `CC-C29-10c Source-currentness and return condition` | If source material, source-use family, source-use decision, or a neighboring subject pattern changes the declared lens-use boundary for this output, state `SourceReturnCondition?` or `OutputChangeCondition?` and narrow, demote, replace, retire, or block the claim-bearing use. | Keeps SoTA currentness and neighboring-pattern currentness tied to the declared C.29 output rather than to source prestige or process evidence. |
| `CC-C29-11 LensUseBoundaryValue` | Label `LensUseBoundaryValue` as analogy-only prompt, diagnosticOnly, formal derivation, simulation, empirical fit, accepted domain theory, SoTA-echo candidate, or mechanized proof, with a matching declared-use boundary. | Keeps the stated use within its support boundary. |
| `CC-C29-12 No ontology smuggling` | Do not import source-domain ontology without separate proof or evidence and subject pattern. | |
| `CC-C29-13 Stop condition` | State the condition for narrowing, stopping, returning to source material, or applying a neighboring pattern. | Makes closure locally visible. |
| `CC-C29-14 Bridge discipline` | Cross-context mathematical transfer cites `F.9` when semantic correspondence between local senses is needed; Bridge and C.29 fields agree without duplicate writing. | Keeps semantics bounded. |
| `CC-C29-15 Causal-use discipline` | Causal-use claims apply `C.28`; C.29 cannot carry a causal-use verdict by itself. | Keeps the causal verdict with its governing pattern. |
| `CC-C29-16 Assurance discipline` | Assurance, release, reliability, and engineering-justification claims apply their direct subject patterns: `A.10` for evidence reliance, `B.3` only for a named assurance claim, the direct domain pattern for the release, reliability, or engineering-justification result, and relevant G patterns for their claims. | Prevents elegance from raising assurance directly. |
| `CC-C29-17 Meaning recovery` | If wording obscures the object, claim or participants needed for the current lens use, trace the expression to its definition or use in the work and rewrite it to show what enters the next operation. If two readings still fit, derive the next step under each. Where that changes the result or the grounds for using it, supply the missing distinction or keep the alternatives explicit. Use `C.2.P` only when an unresolved epistemic distinction still prevents selecting or using the relevant pattern. If the meaning cannot be recovered, state the unresolved point and stop the dependent use. Keep ordinary wording when it already supplies the needed meaning. | Makes the statement and its next use recoverable. |
| `CC-C29-18 Plain and Tech balance` | A Plain sentence can remain when it aids recognition; if it makes ontology, evidence, causal, assurance, bridge, gate, work, decision, or use-boundary commitment, that commitment is recovered through the Tech fields or neighboring pattern. | Preserves didactic usefulness while exposing substantive commitments. |
| `CC-C29-20 Repair failed conditions` | For each failed required condition, apply :4.5b and state the resulting repair, narrowed use, return or stop. | Makes the next corrective action or stop explicit. |

### C.29:10 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | What it looks like | Repair |
|---|---|---|
| **Map-territory collapse** | “The organization is a quantum system.” | Explain ordinary order or probe effects through their subject account. Use a QL model only for C.26's remaining contextual-model obstruction; its success alone establishes no physical quantum claim. |
| **Naming a formalism without its structure** | “Use category theory” without naming objects, morphisms, functors, preservation, or loss. | Name the categorical structure, preserved composition or interface, and any limit on transfer. |
| **Family-name as object** | `field`, `graph`, `category`, `RG`, or `quantum` appears as if the family name were enough. | Start with an operation you need. Identify its inputs and the relation it uses. Construct the particular mathematical object that represents them (§4.2b), or keep the name only if it helps recognition. |
| **C.29-everywhere** | Every measurement template, score, graph, kernel, ODE, equation, or local formal object is treated as requiring `C.29`. | Apply :4.3: enter for a separate representation or transfer issue that affects the result. An adequate domain account remains sufficient for its stated use. |
| **Card-before-problem** | Fields are filled before the question or mathematical operation is known. | State the question, construct the correspondence and derive or delimit its consequence before choosing a record. |
| **Local-theory over-escalation** | Accepted local dynamics or domain equations are treated as needing C.29 by default. | Keep the adequate local result. Enter C.29 when its correspondence or transfer conditions need work; repeating or publishing the same supported explanation does not create that need. |
| **False exactness** | Equivalence, isomorphism, or representation is declared by value when only analogy, fit, or simulation exists. | Downgrade `LensMappingMode` or justify the declared relation named by value through the subject pattern. |
| **RG without a scale construction** | “Everything is coarse-graining” with no scale window, coarse-graining rule, or fixed point. | Declare scale variable, coarse-graining rule, what changes or stays invariant, and any rival micro-model that affects use. |
| **Elegant-math override** | A specialized or elegant mathematical lens is selected over a more general or scale-amenable alternative because of elegance or prestige while a general method scale-preference claim or architecture scale-preference claim is being made. | Use BLP scale-audit when a general method scale-preference claim is being made; use C.31.ASAP when an architecture scale-preference claim is being made; otherwise mark the lens as local and bounded by `C.29` stop condition. |
| **Familiar math misses needed structure** | A graph, linear trend, average, two-characteristic chart, or score omits structure needed by the working question. | Vary what the representation omits. If the same representation can leave no answer acceptable across all those cases, or hide a needed reason, restore the relevant distinctions (§§4.1, 4.1.2). Suspend the consequence dependent on the missing structure; retain results the existing mathematics still supports. |
| **Vanchurin over-adoption** | “FPF now says physics is learning.” | Mark as candidate lens; retain open questions and evidence limits. |
| **A metaphor used as a result** | “The market is a field” used to predict prices without specifying the quantity, its arguments, how it was measured or a law for the prediction. | Keep the metaphor if it helps orientation. For a comparison, establish what determines a price and which differences a single value would hide (§§4.1, 7). A `MathLensUse.OneLine` or a `MiniCard` can record that work. To rely on a price forecast, justify the prediction rule and validate it for that market and period under §§4.4–4.5a. |
| **Loss-free bridge** | Mathematical structure is exported across semantic contexts as a Bridge without `F.9`, loss notes, counter-example, or declared lens use. | Use `F.9` Bridge plus MathLensUse `LostStructure` and `StopCondition`. |
| **Duplicate bridge writing** | C.29 repeats sense cells, optional CL, or the grounds for using the correspondence in the receiving task. | Use `F.9` to establish the correspondence between contexts. Cite the Bridge and, when relying on it, the separate finding for this use (§4.4.6). |
| **LensMappingMode as BridgeKind** | A local `LensMappingMode` value is used to skip `F.9`. | Do not define a bridge-valued `LensMappingMode`; use a local transfer class only for declared lens use and use `F.9` to establish the correspondence. Check its suitability for the intended use separately, including any substitution and tolerance. Check authority to act under the applicable rule. |
| **Unsupported causal inference** | Lens fit is treated as proof of intervention effect. | Apply `C.28` and evidence design, or block causal use. |
| **Unsupported assurance inference** | Elegant formalism is treated as release confidence. | Use the direct release pattern, `A.10` for evidence reliance, and `B.3` only for a named assurance claim; C.29 can be evidence input only when `LensUseBoundaryValue` and validation regime are declared. |
| **LensUseBoundaryValue as authority** | `SoTA-echo candidate` sounds like authority. | Restrict to exploration or lens-use tests unless validation and neighboring evidence patterns define or constrain prediction, decision, causal use, bridge substitution, assurance, or ontology. |
| **RivalLensSet as literature review** | A broad survey is produced before a material rival question has been named. | When a comparison matters, start with the principal alternative for the same task. If you need one, try the usual calculation or direct observation (§4.2b). Hold the proposed model’s answer fixed. Could a change in the work alter what the alternative would show (§4.1)? Would that difference or the cost of obtaining the answer affect which method you use or what you can rely on it for? Broaden the comparison only when the selection or superiority question requires it. |
| **StopCondition boilerplate** | The card says only “does not prove everything.” | State the concrete stop, no-lens exit, or source-return condition; include a blocked overread only when it passes F.19's plausible-reader test. |
| **Plain metaphor carrying law** | “What survives transfer” carries a claim whose operation or preservation condition is unclear. | Work back from the claim to the operation used. Name what it does in the subject and in the model, and show why the two agree as far as the claim requires. Use C.2.P only when unresolved epistemic meaning prevents that recovery; keep adequate ordinary wording. |
| **C.29 local-kind inflation** | `MathLensUse.Card` is treated as a universal `U.*` object or durable FPF record. | Keep it pattern-local; durable cross-pattern records require explicit minting or reuse, naming, kind, and design-rationale decision through `F.8`, `F.18`, `C.3`, and `E.9`. |

### C.29:11 - Consequences

| Benefit | Cost or handling |
|---|---|
| Practitioners can choose a representation by the step it enables and test whether its result answers their question. | They must establish how the work supplies the inputs and which conclusions carry back. The checklist in §9 can help an author explain that choice. |
| A relation suggested by the way quantities vary together can suggest a model to try. The metric/noise proposal in §13.2 illustrates how to compare one with the usual account. | Its correspondence and application conditions still need testing before reliance. |
| A colleague can test a transfer by retracing the operation in each field and finding where its justification ends. | More upfront statement effort; reduces downstream epistemic precision repair. |

### C.29:12 - Rationale

The useful representation is question-relative. When one representation combines different situations, check whether they require different answers or grounds (§4.1). The two-station recurrence distinguishes output rate from latency while omitting details of the work. An embedding can instead retain the source distinctions and introduce mathematical objects useful for an inference. C.29.1:5.4 uses a real-number construction to obtain a rational approximation, then examines a request that requires a rational solution. These uses depend on different return conditions. A reader with an adequate construction, correspondence and limitations can use them directly; C.29 helps recover whichever contribution is missing.

The cost is explicit construction and a check of material losses. A queue calculation, geometric transformation or learned model still needs its own mathematical Method. C.29's discovery cues help locate a candidate; its reliance rule determines which missing application information must be supplied for the result's use.

### C.29:13 - SoTA-Echoing

**Question and selected line.** How should a practitioner choose and bound a mathematical representation before relying on its result? Adopt problem-first domain modeling as the first-use Method: recover the question and required precision, choose an adequate construction from known structure and available data, compute its consequence, and check the application conditions. Adapt C.29 as assistance with missing correspondence, loss and transfer conditions, not a preliminary hierarchy of forms.

**Same-case comparison.** Compare both approaches under the arrivals, routing, service assumptions and two service-time changes in §7.6. Assume the reader can take the later of two times and convert minutes to an hourly rate. In each account derive the first four departures from readiness and station availability. To justify a sustained rate, use the rule for the remaining jobs. Here jobs reach B ten minutes apart. B takes at least fifteen minutes per job, so once it starts it always has the next job by the time it finishes one. Its service time sets the spacing. Starting B earlier at the same spacing shortens each job’s time on the line without changing the sustained rate. A form still needs this argument. The direct queue method suffices when it already gives the calculation and its limits.

For a new line, “4 jobs/hour” alone leaves open what each service interval covers. Restoring the omitted inspection changes the rate to 3. Use §4.1 to recover any missing correspondence and §4.5a when the decision relies on actual capacity.

**Source comparison and limits.** [Meng et al., §2.1.2](https://link.springer.com/article/10.1007/s44379-025-00016-0) compares conventional PDE solvers with physics-informed learning through confidence in equations, precision, cost and incomplete knowledge. Adapt that choice discipline, not a claim that the PDE Methods solve this queue. Known equations and a small exact computation favor the direct construction here; missing dynamics or a costly many-query problem can instead make a learned or hybrid candidate worth testing.

[Dietrich and Schilders, §§2 and 5](https://link.springer.com/article/10.1007/s00591-025-00399-4) explain problem-specific combinations of structure and data and the limits of generalization, robustness and physical consistency. This supports :4.1's application conditions, :4.2b's plural discovery and :4.5a's learned-model checks; it does not establish a universal best representation.

[Mitchell et al., §4](https://arxiv.org/html/1810.03993v2) supplies tailored reporting for trained models, their context and stakeholders. Adapt intended use, evaluation conditions and limitations for actual model reliance. Reject a universal FullCard requirement inferred from model reporting: :4.4 allows the conditional explanation to remain small and strengthens the account when reliance changes.

**Trade-off and reopening.** The selected line spends effort on the mathematical operation and only the application information needed by the receiving use. It gives up the uniform appearance of a full form for every example. Reopen the choice when a competing construction gives the needed result with lower effort or loss, when observations defeat a relied-on premise, or when the intended reliance changes.

#### C.29:13.1 - Structural-sameness recognition examples

Sandberg's examples, available in the [Math section of *Links for 2026-05-12*](https://axisofordinary.substack.com/p/links-for-2026-05-12), suggest several discovery cues used in :4.2b: Stokes and boundary/exterior-derivative relations; de Rham and cohomological obstruction; a CLT fixed-point view; Lawvere-style diagonal constructions; Noether's symmetry/conservation relation; and Legendre, potential-duality and tropical-limit viewpoints. Use the example to find a candidate, then return to the chosen mathematical result and its assumptions before relying on it.

For the classical central limit construction take independent identically distributed summands with finite positive variance. Centre the sum and divide by its standard deviation. Repeating this combination preserves the standard Gaussian law and takes the standardized sums towards it in distribution. Other normalizations and domains of attraction can yield other stable laws.


#### C.29:13.2 - Metric/noise coupling as a candidate lens

[Vanchurin, *Geometric Learning Dynamics*, v3, §§2–6](https://arxiv.org/html/2504.14728v3) studies learning dynamics with a trainable-space metric and noise covariance. Its `g ∝ κ^α` regimes and proposed interpolation provide a candidate for a question about how that coupling changes an update process. The stationary-entropy-production construction has its stated loss constraint; the Schrödinger-like case additionally depends on a discrete shift symmetry.

For that question, specify the trainable variables, update/loss model, covariance and metric, then test the chosen relation and time-scale assumptions. Compare with the ordinary update model under the same data and intended use. Retain only a conditional candidate until the correspondence and validation support further reliance. The paper's proposed physical and biological interpretations do not by themselves establish that correspondence for a particular system. Its §6 explicitly leaves rigorous phase-transition analysis open.

#### C.29:13.3 - Plural mathematical structures

[Rodin's plural-foundations discussion](https://arxiv.org/abs/2301.08131) supports considering several interpretable structural families rather than selecting by a foundational label. Its role here is a discovery prompt. The construction still has to preserve the law needed by the working question under :4.1.

When a mathematical equivalence, interpretation or homomorphism supports later formal work, name the exact objects, correspondence and preserved law. Use A.6.0 when a separate formal vocabulary/law declaration is needed, and E.18.1 when accepted problem-side material must be carried into later work. The object and receiving conditions are stated in :4.4.6.

#### C.29:13.4 - Applied category theory

Adopt the operation-preservation discipline explained by [Fong and Spivak, §3.3.2](https://arxiv.org/pdf/1803.05316): a functor maps objects and arrows while preserving identities and composition. C.29.1 makes the corresponding comparison available before a result is reused, including operation permissions, representative independence and weaker bounds. The authors' §2.5.3 also shows how composition and choice compute route costs; C.29.1:5.2 uses a constructed case to expose when an omitted continuation condition defeats that reduction.

Applied category theory remains one organizer for composition, interfaces and transfer. The book's databases, electric circuits and dynamical systems provide source applications; adjoint functors, enriched categories and toposes provide further constructions to study when the question needs them. The trade-off is the work of defining the objects and operations and establishing their laws. When an ordinary domain calculation already provides the correspondence and consequence, use it directly. A failed comparison can instead identify the next required distinction or construction.

#### C.29:13.5 - Obstructions to compositionality

**Where does composition fail?** Keep the two summaries fixed. Could the same pair of summaries come from parts that can be joined in one case but cannot in another? If the recipient must decide whether the join is allowed, no rule using only that pair can work in both cases. For a join already known to be possible, compare the results of all permitted joins with that pair. If their required summaries agree, that common value defines the answer. How to obtain it with the available operations remains a separate question ([C.29.1 §4.4](61-c-29-1---mathematical-result-transfer.md#c29144---determine-whether-a-merged-representation-defines-the-answer)). What distinction, if any, did the summaries lose (`LostStructure`)? When would that loss prevent the next use (`StopCondition`)?

#### C.29:13.6 - Computation and its physical realization

[Turing 1936, §6](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf) constructs a machine that interprets encoded machine descriptions. C.29.2 adopts the rules-as-data construction. Its finite interpreter obtains results from the listed instructions; Turing's broader universality result uses his machine-simulation construction.

[Horsman, Stepney, Wagner and Kendon 2014, §§VI–VIII](https://arxiv.org/abs/1309.7979) connect abstract computation with physical preparation, evolution and interpretation. C.29.3 adopts this comparison for digital, analog and stochastic realizations. Its source discussion distinguishes the resulting computational claim, the system model and performed execution.

**What the two traditions give together.** Take a proposed computation through encoding, execution and interpretation (§§4.1.2–4.1.3). What must a change to an instruction change in the answer? Trace whether the interpreter distinguishes the instructions, the device can prepare and execute them and the recipient can distinguish the required results. A failed comparison locates a place to repair. Compare again after the repair, including the cost and accuracy of realization.

### C.29:13a - References

The comparison above selects the first-use Method. The references below provide further source returns for the particular discovery cues and model conditions in :4.2b/:4.5a; they do not rank those families for a working problem.

| Source | Locator |
| --- | --- |
| `SAND-THREAD-MATH-LINKS-2026-05-12` | [Links for 2026-05-12, Math section](https://axisofordinary.substack.com/p/links-for-2026-05-12) |
| `VAN-GEOM-LEARNING-2025/2026` | [Geometric Learning Dynamics, v3, 14 March 2026](https://arxiv.org/html/2504.14728v3) |
| `RODIN-2023` | `https://arxiv.org/abs/2301.08131` |
| `FONG-SPIVAK-2018/2019` | `https://arxiv.org/abs/1803.05316`; Cambridge page: `https://www.cambridge.org/core/books/an-invitation-to-applied-category-theory/D4C5E5C2B019B2F9B8CE9A4E9E84D6BC` |
| `GDL-BRONSTEIN-2021` | `https://arxiv.org/abs/2104.13478` |
| `PEYRE-CUTURI-2019` | `https://arxiv.org/abs/1803.00567` |
| `PUCA-ETAL-2023` | `https://arxiv.org/abs/2307.14461` |
| `MODEL-CARDS-2018/2019` | `https://arxiv.org/abs/1810.03993` |
| `DATASHEETS-2018/2021` | `https://arxiv.org/abs/1803.09010`; CACM page: `https://cacm.acm.org/research/datasheets-for-datasets/` |
| `CAUSAL-CONSISTENCY-2017` | `https://arxiv.org/abs/1707.00819` |
| `CAUSAL-ABSTRACTION-2019` | `https://arxiv.org/abs/1812.03789`; AAAI page: `https://ojs.aaai.org/index.php/AAAI/article/view/4117` |
| `APPROX-CAUSAL-ABSTRACTION-2019/2020` | `https://arxiv.org/abs/1906.11583`; PMLR page: `https://proceedings.mlr.press/v115/beckers20a.html` |
| `CAUSAL-ABSTRACTION-JMLR-2025` | `https://jmlr.org/beta/papers/v26/23-0058.html` |
| `SCHOLKOPF-ETAL-2021` | `https://arxiv.org/abs/2102.11107`; DOI `10.1109/JPROC.2021.3058954` |
| `PINN-2019` | DOI `10.1016/j.jcp.2018.10.045` |
| `PIML-2021` | DOI `10.1038/s42254-021-00314-5` |
| `DEEPONET-2021` | DOI `10.1038/s42256-021-00302-5` |
| `FNO-2020/2021` | `https://arxiv.org/abs/2010.08895` |
| `SCIML-DIETRICH-SCHILDERS-2025` | DOI `10.1007/s00591-025-00399-4`; `https://link.springer.com/article/10.1007/s00591-025-00399-4` |
| `PIML-SURVEY-2025` | DOI `10.1007/s44379-025-00016-0`; `https://link.springer.com/article/10.1007/s44379-025-00016-0` |
| `NEURAL-OPERATORS-NRP-2024` | DOI `10.1038/s42254-024-00712-5`; `https://www.nature.com/articles/s42254-024-00712-5` |
| `PHYSICS-FOUNDATION-MODEL-2025` | `https://arxiv.org/abs/2509.13805` |
| `KOOPMAN-SINDY-DMD-2016` | SINDy DOI `10.1073/pnas.1517384113`; DMD DOI `10.1137/1.9781611974508` |
| `BAYES-WORKFLOW-PPL-2018/2020` | Probabilistic programming arXiv `https://arxiv.org/abs/1809.10756`; Bayesian Workflow arXiv `https://arxiv.org/abs/2011.01808` |
| `MODERN-BED-2023/2024` | `https://arxiv.org/abs/2302.14545`; DOI `10.48550/arXiv.2302.14545` |
| `MODERN-OED-2024/2026` | `https://arxiv.org/abs/2407.16212`; Cambridge Core DOI `10.1017/S0962492924000023` |
| `BO-AL-ADAPTIVE-SAMPLING-2024` | DOI `10.1007/s11831-024-10064-z`; `https://link.springer.com/article/10.1007/s11831-024-10064-z` |
| `EIG-DENSITY-APPROX-2024/2026` | `https://arxiv.org/abs/2411.08390`; DOI `10.48550/arXiv.2411.08390` |
| `ROBUST-GBOED-2025` | `https://arxiv.org/abs/2511.07671`; DOI `10.48550/arXiv.2511.07671` |
| `OBERKAMPF-ROY-2010` | Cambridge page: `https://www.cambridge.org/core/books/verification-and-validation-in-scientific-computing/contents/9399D588DE8B3D49E392CF0436D5A67D` |
| `NRC-VVUQ-2012` | DOI `10.17226/13395`; `https://nap.nationalacademies.org/catalog/13395/assessing-the-reliability-of-complex-models-mathematical-and-statistical-foundations` |
| `GNEITING-RAFTERY-2007` | DOI `10.1198/016214506000001437` |


### C.29:15 - Relations
- **Construction and argument recovery:** B.5 recovers the inputs, operations and dependencies needed to obtain or understand a result. C.29 tests which consequence can be carried through the proposed mathematical correspondence.

- **Related Methods:** C.29.1 constructs mathematical result transfer; C.29.2 constructs a computation; C.29.3 connects computation to concrete execution. C.29.PO checks inferences from an order, including those across levels. Each has its own working entry. They can be composed when one result supplies another's input; a computational question can also begin with an already adequate mathematical representation.

- **Boundary balance:** C.29.BB constructs and revises an additive change account, preserving shared transfers and the information needed for the requested total.
- **Joint reasoning:** B.5.MPC connects the physical account, mathematical question, computation and realization, starting from whichever contribution is available and returning to the contribution whose conditions fail. A.3.3 supplies state and continuation semantics; A.6.1 supplies the realization relation; C.39 helps find or develop a missing operation.

- **Extractable structural information:** `C.2.8` defines the characteristic and observer conditions consumed by a structural-information estimate. C.29 supplies the particular mathematical-lens correspondence and its limits.
- **Architecture lens boundary:** `C.32.P2S`, `C.32.PAD`, and `C.32.ADA` may cite C.29 lens outputs to show which dependencies can still be used, which distinctions disappear, or how to handle structural information, epiplexity, scale mapping, residual mapping or a return to the source.
- **Structural-information adequacy boundary:** `C.33`, `C.34`, and `C.35` may cite C.29 outputs to show what an account records, which relations justify an inference, which distinctions have been lost or how the representation supports discovery.

- **Builds on:** `A.1.1`, `A.6.P`, `A.6.RCD`, `A.3.3`, `A.19`, `A.10`, `A.15`, `B.3`, `C.16.P`, `C.16`, `E.17.EFP`, `E.17.ID.CR`, `A.6.3.RT`, `A.6.3.CSC`, `F.9`.
- **Constrained by:** `E.8`, `E.10`, `F.19`, `C.2.P`, `E.19`.



- **Coordinates with:** `A.6.0`, `A.6.1`, `E.18.1`, `C.11`, `A.15.1`, `A.15.2`, `A.15.4`, `C.18.1`, `C.19.1`, `C.26`, `C.27.TA`, `C.27`, `C.28`, `C.31.ASAP`, `G.5`, `G.9`, `G.2`, `G.10`.
- **Specialization relation:** `C.26` is selected as a C.29-compatible specialization for quantum-like modeling, with affordability qualifications.
The conditional receiving questions and first contributions are collected in :4.4.6.

[fpf-a6-3-rt-4-1-ref]: ../06-cluster-a-iv-a---signature-stack-boundary-discipline/19-a-6-3-rt---representation-transition-change-representation-o.md#a63rt41---ordinary-representation-move

### C.29:End
