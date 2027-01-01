## B.5.TC - Compare Theoretical Accounts for a Question

> **Type:** Method-description pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### B.5.TC:1 - Problem frame

**Use this when** two theoretical accounts appear to give different answers, explanations or instructions for the work you are doing, and you need to decide how to use them. They may employ different objects, preserve different information or obtain a result by different operations. Comparing their vocabulary or final numbers has left the practical difference unclear.

A theory supplies objects, relations and ways of reasoning. An application adds a question, an interpretation and premises. Compare the applications while keeping the accounts understandable on their own terms.

**First useful move.** Begin with the question the recipient needs answered. Compare rival answers under corresponding conditions. Connect complementary premises where both are needed. An account of where travel is possible and one of minimum travel cost can both be useful. Which information and operations does the question require?

You may select one sufficient account, combine complementary contributions, or retain an unresolved difference together with what remains usable. Reuse a comparison that fits. For one unclear application see B.5.TU. For a disputed numerical implementation of an understood model start with C.29.2.

### B.5.TC:2 - Problem

Two descriptions can use the same word for different quantities, or different words for a shared construction. One can answer a weaker question. They can agree on observations while disagreeing about an intervention. An approximate computation can also obscure agreement between the theories from which the computations were derived.

A comparison must recover enough of each application to distinguish these situations. It must also leave room for an account that opens a question the original comparison did not ask. The practical problem is to determine **what the difference permits, prevents or changes for the work**, without requiring a verdict on the theories in every possible use.

### B.5.TC:3 - Forces

| Force | Tension |
|---|---|
| A shared question vs different concepts | Comparison needs a shared use, while translating every term into one vocabulary can erase the difference being investigated. |
| Agreement vs scope | A worked case makes an account usable; an equivalence claim across cases needs the corresponding argument. |
| Explanatory reach vs effort | A richer account can answer further questions while a smaller account supplies the present answer more cheaply. |
| Discrimination vs useful closure | A difference may justify further work, or leave the needed result unchanged. |
| Common operations vs subject knowledge | The comparison method travels across practices; its proofs, laws and causal premises come from the accounts being compared. |

### B.5.TC:4 - Solution

**Fix the question → establish what each applicable account can contribute → align competing answers or connect complementary grounds → derive what follows for the original question.** An unavailable contribution may leave the answer open or make another account the sufficient choice.

The sequence is revisable. Reuse an established application or correspondence. Return to the question when the accounts reveal that it combines different needs. Stop when the available result suffices for the intended use.

#### B.5.TC:4.1 - State the answer the work needs

Say what you want to explain, predict, construct or decide, and what would count as an answer. Specify the conditions that can alter that answer: for example, the initial state and time of a prediction, the allowed routes and quantity to minimize, or which intervention is contemplated.

Compare applications, including what each can actually deliver. A rival theory may promise more than the calculation you have. Construct its application or identify the missing contribution.

For rival answers, identify the shared question. Accounts answering different questions may instead contribute together. What does the intended use require from each? Agreement about what was observed can still leave a proposed intervention in dispute. What new question does this open? What did we establish for the original one? B.5:4.4 connects this result to problem development.

#### B.5.TC:4.2 - Recover an application of each account

For each account, recover the objects and relations used, what is supplied or assumed, the operation that obtains the answer, and how that answer is interpreted. Follow the reasoning far enough to reproduce the step on which the comparison turns. B.5.TU, B.5.RC and B.5.RA supply application, construction and argument recovery when needed.

Identify what each source lets you tell apart and why the distinction matters there. If two accounts use *state* differently, recover what information each state retains and which continuations it allows. Try assigning a permitted situation to a state in each account. Where a feature is omitted, vary it within the allowed combinations and compare what can happen under the same action. For an observed case, trace the observations into each account. To infer the actual state, check that some history could have produced the record and give what follows across all such histories. If a symbol has no counterpart, say what the account does with it before proposing a correspondence. Translate the required objects and operations; a word-to-word substitution alone cannot settle their relation.

An account may need information the work lacks. Separate a supplied premise, a proposed premise and a derived result in the explanation. Continue conditionally when that is useful. If the contributions may depend on one another, distinguish a result that requires a particular combination from a bound that holds without it (§4.3).

If you use a collaborator’s proof or a tool’s calculation, recover the interpretation and conditions needed here. Learn or request the decisive operation if it remains unclear.

#### B.5.TC:4.3 - Relate the contributions to the same question

Give competing accounts corresponding inputs and interpret their results in the terms of the question. When both use the same inputs, compare the rules step by step. At a difference, derive what each rule gives and follow both results forward. If you can vary a common input that affects this step, try that too, respecting any constraints on combinations. To test for missing information, hold fixed everything one account uses and vary the inputs used only by the other, together where necessary, within the possible combinations. If the required answer changes, the first account alone cannot determine it. If an input is unavailable, identify what it prevents you from deriving and what the other account already supplies.

**Can we combine the contributions?** Follow one account to the first step for which it lacks a premise or a means of proceeding. Read the other forward from what it can use. Does one of its consequences, even an intermediate one, supply the missing contribution? To construct the connection, leave what the first step needs unknown. Express the conditions on it in both accounts for the same occasion, including any shared choices. Find what satisfies them together and check how the recipient can obtain or rely on it. If there is no such value, look for another connection before ruling out the use. Derive the answer for the whole before discarding distinctions within the parts. Which combinations and their premises are jointly possible? How does each combination give a result? Which choice among them does the question require? If we replace each part by its answer first, can we recover that result?

Suppose each of two successive parts has a finite nonempty choice of ways to proceed and costs add. The sum of the two separate minima bounds every combined cost from below. Each excess above a part’s minimum is nonnegative. Their sum vanishes exactly when a permitted combination attains all the minima together. If none does, retain the dependence between choices. Group earlier choices by which later options and costs they leave available. Skip groups with no continuation. If none remain, no complete route is possible. Within each remaining group combine the least earlier cost with the least later cost. These choices fit by construction. The least such total is the minimum since the groups cover every allowed combination. To give instructions as well, recover choices attaining them (§5.1).

For a transfer, justify the correspondence for arbitrary permitted inputs (C.29.1). A single admissible difference refutes universal agreement. For a physical application, align the phenomenon, conditions and quantity. Derive the predicted change before comparing approximations and actual execution.

Agreement of reported numbers is informative only after their meanings and conditions are aligned. Conversely, different intermediate objects can lead to the same answer through an explained correspondence. Record only the derivation or explanation the receiving use needs.

#### B.5.TC:4.4 - Locate what causes the difference

For rival answers, follow each back to the first step where the applications cease to agree. Use the following distinctions where they resolve that case.

| What differs | Next useful operation |
|---|---|
| The question or output meaning | Look for a supported correspondence. The answers may be complementary or unrelated. |
| A premise, boundary or retained distinction | Work the accounts under aligned premises, or show which case requires the additional premise or information. |
| A construction or inference | Recover the competing steps. Derive their relation or exhibit where one fails under its stated conditions. |
| An approximation or execution | Compare the mathematical result with the implemented procedure and its error under the relevant conditions. |
| The proposed physical or causal account | Derive a consequence on which the accounts disagree. Can we already observe it? For a proposed intervention, express how it changes the targeted mechanism in each account. Work forward through what depends on it, including any responses to the intervention itself. If the answers differ while both accounts fit all available observations, seek evidence about the disputed link or an observation under conditions that separate their predictions (C.28). |

Aligning one premise may expose another difference. A correspondence may be missing or impossible. Keep the uncertainty explicit. Return separate answers where no comparison is warranted. Establish how far the available evidence supports the conclusion. Supply any evidence you owe under the commission or an applicable rule. If you cannot, identify what remains due and report the gap. For an open question try an available derivation, counterexample, observation or established result first. Weigh further inquiry against what it could add to the answer or its grounds (C.11.DUA).

**What exactly did we rule out?** If both accounts require a property the proposed method loses, express that property as a condition on the missing step. What could the step do to satisfy it? For a quantity both accounts conserve, express its change across the proposed step in terms of the unknown outputs. Require zero change. Solve this relation together with what the step must accomplish. It may suggest how to make competing effects cancel. Check what else the application requires, including errors that can accumulate while that quantity stays fixed (§5.2).

If you have a solution of the subject relations, work back from its first unavailable operation. Otherwise compare what the available rules can produce with what the next step needs. Trace one feature of a required result that the starting objects lack. Test each permitted rule on inputs without that feature. If no rule can introduce it, no finite sequence of those steps can supply it (B.5.TU §4.3). Work back to the preparation or outside contribution that could introduce it. To rule out reaching the goal by those steps, check that every acceptable result requires the feature. If the comparison is inconclusive, try constructing the missing step directly (B.5.RC §4.3). If the construction relies on a prepared result, show how the recipient can use it and what must be supplied again when the input changes. For attribution, establish who chose the operation and who supplied its result. To arrange a change, find out who can make that choice. [C.39.INV §4.4.1](../09-part-c---kernel-extension-specifications/106-c-39-inv---invent-a-method.md#c39inv441---what-would-a-new-operation-have-to-do) develops the search for the missing operation.

#### B.5.TC:4.5 - Choose the use and preserve the reason

Return the decisive reasoning with the use it supports.

- **One sufficient account.** Use the account that answers the question under acceptable conditions and effort. State the limitation that would make another account necessary.
- **Agreement for a stated range.** Reuse either account for that result, choosing by effort, available tools or the further construction it makes easier. Preserve the relation that supports the agreement.
- **Complementary uses.** Give each account its question and contribution. When combining their results, establish the compatibility needed at the connection.
- **A consequential unresolved difference.** Keep the conditional answers and the premise or observation that would discriminate them. Continue with an unaffected result, a sufficient bound or the worthwhile inquiry selected for that difference. For prediction, compare a combination with the separate predictions on the same target under the intended conditions of use. An improvement there can leave the mechanism unsettled (§11).

Accuracy, reach, computational effort, learning effort and the ability to change the construction can matter differently across uses. Compare the values that can change this choice. If their trade-off is unresolved, C.11 supplies the decision method.

Reopen when the question, premises, interpretation, available operation or relevant evidence changes. B.5.RR helps revise the affected reasoning. Reuse the comparison where its dependencies remain intact.

#### B.5.TC:4.6 - Separate recognition from assurance

Recognize the need from an unresolved disagreement or a choice between accounts. One worked comparison can reveal an omitted premise or a useful complementary answer.

A mathematical equivalence needs a derivation over its domain, a physical prediction its model and observation basis, and an implemented approximation an adequate error account. Use the relevant subject Methods and B.3 for a named assurance claim. Stop at the scope the use needs.

For refinement, check that the proposed model admits a completion and every completion preserves the earlier commitments for the same inquiry. For strict refinement, identify an earlier answer it excludes (B.5.MR). Other grounds can still favor one of two incomparable models.

### B.5.TC:5 - Archetypal Grounding

#### B.5.TC:5.1 - Routes, reachability and minimum cost

A planner asks what can be learned about a complete journey from X through Y to Z from accounts of its two stages. One recipient needs to know whether travel is possible. Another needs the least possible cost. Recover what each account retains that could answer those questions. In the first account, individual routes are distinct objects. Routes p and q go from X to Y and cost 1 and 4. Route r goes from Y to Z and costs 2. Routes with matching endpoints can be concatenated and their costs add, giving complete routes costing 3 and 6.

A second account keeps only whether travel between endpoints is possible. Both X-to-Y routes become the answer “yes”. Joining that answer to Y-to-Z reachability gives “yes” for X-to-Z. This account answers whether travel is possible. Reachability alone cannot determine the minimum cost. Keep the routes and their endpoints, but change the cost of p from 1 to 5. With q still costing 4 and r costing 2, the least complete cost changes from 3 to 6 while every reachability answer stays the same. For a question about the route actually taken, even the original network permits two different costs.

A third account keeps minimum costs. For finite nonempty sets of allowed first and second segments, assume every first segment can be followed by every second segment and costs add. Then the least combined cost is the sum of the two least costs. Every combined cost is at least that sum, and combining the two minimizing segments attains it. For the original costs, the minimum is 1 + 2 = 3. The calculation can therefore answer the minimum-cost question without retaining every route. Giving directions for a minimum-cost route also requires the minimizing segments to be recoverable.

Now change the allowed combinations. Let the second segments be r with cost 2 and s with cost 10. Only p followed by s, and q followed by r, are allowed. The minimum is min(1 + 10, 4 + 2) = 6. Independently minimizing the two stages gives 3, which no allowed route attains. The failure is the omitted compatibility relation. Retain the incoming-route distinction or calculate over the allowed pairs.

The planner can now choose what to recover from a partial description. With additive costs, the sum of the separate minima is a lower bound on every permitted complete route. To report it as the minimum, show that some permitted complete route attains both minima. This can hold even when other pairings are forbidden. To answer only whether a journey is available within a budget of 7, the allowed route costing 6 already suffices. For directions, identify the actual segments that make up an affordable route. Treating costs as times or expenditures adds the conditions under which those quantities add.

#### B.5.TC:5.2 - The same oscillator, different formulation and computation

Consider an ideal one-dimensional mass on a linear spring, with mass m > 0, spring constant k > 0, displacement q and velocity v. Friction and external forcing are absent. The question is its motion from q(0) = a and v(0) = 0.

The force account gives m q'' = -k q. The variational account uses L(q,v) = m v²/2 - k q²/2. Its Euler-Lagrange equation is d/dt(∂L/∂v) - ∂L/∂q = 0; substitution gives m q'' + k q = 0. Both therefore give q(t) = a cos(√(k/m) t) under these premises. For this motion question, the two constructions agree. The variational formulation can become preferable when another coordinate choice simplifies constraints; the force formulation may be the quicker account for this simple case.

Suppose a computation appears to disagree. Take m = k = a = 1 and use the forward Euler updates q_next = q + h v and v_next = v - h q. From q = 1, v = 0 and h = 0.1, it returns q_next = 1, v_next = -0.1. The energy (q² + v²)/2 rises from 0.5 to 0.505. In fact these updates multiply energy by 1 + h² at each step, whereas the differential equation conserves it.

**Can we preserve the energy exactly and still advance the motion?** Work in exact arithmetic in these units. As h tends to zero, the step must at least reproduce the initial rates of change. Write Q,V for the next position and velocity. Twice the energy change is

`(Q − q)(Q + q) + (V − v)(V + v)`

To cancel the products, try making each difference proportional to the other sum, with opposite signs and the same factor. For a short step those sums approach `2v` and `2q`. A factor `h/2` then gives the required initial rates `v` and `−q`. This uses the average of the two velocities instead of just the initial velocity, and likewise for position. Set `Q − q = h(V + v)/2` and `V − v = −h(Q + q)/2`. With `s = h/2`, solving gives

`Q = ((1 − s²)q + 2sv)/(1 + s²)`

`V = ((1 − s²)v − 2sq)/(1 + s²)`

**What if my tool allows only a fixed sequence of additions, subtractions and multiplications?** From q = 1 and v = 0, with h the only variable input, these operations keep both outputs polynomial in h. Exact conservation on an interval of positive length would give `Q² + V² = 1` throughout it. If either polynomial varies, the leading coefficient of `Q² + V² − 1` is a sum of positive squares. Such a polynomial cannot vanish on an interval. But constant outputs cannot give the initial rate `dV/dh = −1` at zero required by the equation of motion.

If a supplier gives us the reciprocal of `1 + s²` for each chosen h, those same operations now suffice. To vary h independently we need a way to obtain the new factor. The theories agreed all along. The restriction concerned the construction.

The new step rotates clockwise by `2 arctan(s)`, as the double-angle identities show. For h > 0 this is less than h, since the derivative of arctan is less than one there. After n equal steps the accumulated phase lag is `n(h − 2 arctan(s))`. Check whether that error and the effects of rounding fit the required use (C.29.2). If the real oscillator loses energy, examine friction and other physical interactions. The equality of the two ideal derivations remains available within its premises.

#### B.5.TC:5.3 - Agreement in observation, disagreement under intervention

An indicator X and an output Y always follow a binary controller command U. Two causal hypotheses explain the observed pairs: A uses X := U and Y := X; B uses X := U and Y := U. In A, the indicator drives the output. In B, the controller drives both directly. Both yield X = Y = U in ordinary operation.

The question is what happens when X is forced to 1 while U remains 0. In both models replace the assignment to X. For the device, identify the signal represented by X and trace the input to Y back to its source. Does it pass through X or come directly from U? Check whether the proposed change would set X while leaving U and the other mechanisms alone. Editing a display may leave the working signal unchanged. A gives Y = 1; B gives Y = 0. The same observed pairs leave that difference unresolved.

The next contribution could be the circuit description, an available intervention result or a worthwhile discriminating test. If the work only predicts the observed indicator from U in unchanged operation, this causal difference need not be settled for that use. If it proposes controlling Y through X, retain the unresolved consequence until the needed causal premise is supplied. C.28 governs that intervention claim.

### B.5.TC:6 - Bias-Annotation

A shared question can favor the account that originally framed it. Retain a rival's newly expressible question when it opens useful inquiry; compare that contribution on its own terms. Conversely, unfamiliar notation can make an ordinary operation appear novel. Recover the operation before crediting or rejecting the account.

The cases use small formal constructions so their decisive steps can be inspected. They demonstrate the comparison method, with domain premises stated in each case. A difficult real application can need specialist knowledge, uncertain premises and more than one iteration.

### B.5.TC:7 - Conformance Checklist

- The comparison names a question and explains what its answer changes.
- The meanings, inputs, premises, decisive operations and interpreted result of each application used in the conclusion can be recovered. An unavailable contribution and its effect on the commissioned comparison remain visible.
- For a direct comparison the case corresponds across the accounts. For combined contributions the connections and their compatibility justify the joint result.
- Agreement or disagreement is traced to the relevant question, premise, operation, inference, implementation or physical account.
- The conclusion has the scope established by its derivation, cases and applicable evidence.
- A sufficient cheaper account, complementary use or useful conditional result remains selectable.
- Further inquiry has a consequence for the intended use that can justify its burden.
- The result states the next use and the change that would reopen the comparison.

### B.5.TC:8 - Common Anti-Patterns and How to Avoid Them

| Failure | Repair |
|---|---|
| Comparing unlike outputs as rivals: reachability and minimum cost are both called a route answer. | State which question each answers. Compare or combine them only where the use warrants it (§§4.3–4.4). |
| Identifying theoretical accounts because a fitted case gives the same number. | Compare the meanings and decisive operations; derive the range of agreement when a broader claim is needed. |
| Treating a numerical discrepancy as a physical-theory disagreement. | Recover the formulation and approximation, as in the oscillator case, before changing the physical account. |
| Selecting a more elaborate account for capabilities the question does not use. | Compare the adequate answers and their burdens; retain the further capability for the question that needs it. |
| Seeking more observations to resolve a difference that ordinary observations cannot distinguish. | Derive the discriminating consequence and use the relevant causal or other domain method; retain an unresolved difference when further inquiry is unavailable or unwarranted. |

### B.5.TC:9 - Consequences

Contributors can choose a sufficient account, combine results whose premises hold together or locate the step at which a disagreement matters. That step can direct work on a missing operation, a disputed premise or the accuracy of an approximation. Reuse the comparison while its grounds hold. A changed use can make a previously irrelevant distinction decisive.

### B.5.TC:10 - Architectural Rationale

The unit of comparison is an application because a theory's objects alone leave its useful inference undetermined. Reconstructing that inference makes differences in representation, premises and operations comparable without first imposing a common ontology on every source concept.

A shared case can expose a missing premise. Following the dependency back through the arguments shows where to intervene. A derivation shows where the result holds. An account sufficient for cheap prediction may fail for intervention. Another, more costly to use, can expose a construction worth developing.

### B.5.TC:11 - SoTA-Echoing

For comparing what different mathematical accounts let a practitioner compute, **adopt** the operation-based comparison illustrated by Fong and Spivak's *Seven Sketches in Compositionality* (2019), §2.5.2–§2.5.3. Reachability and cost use different operations for combining steps and choosing among alternatives. Against comparison by shared route terminology, this makes the lost answer and composition condition visible in :4.3 and :5.1. The finite compatibility example is a construction here. Reopen its application when the quantity or allowed composition changes. [Author manuscript](https://arxiv.org/pdf/1803.05316).

For physical formulations that may agree, **adopt** the constructive comparison in Sussman and Wisdom's *Structure and Interpretation of Classical Mechanics*, second edition (2015), §1.6: derive the equations under the stated force and potential assumptions. This answers more than a numerical fit and often costs less than a new simulation. Against selecting a formulation solely by familiarity, preserve the advantage of coordinates adapted to constraints. Sections :4.3–:4.4 and :5.2 separate that choice from numerical approximation. Reopen when interactions, constraints or the requested result change. [Publisher's text](https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/9579/sicm_edition_2.zip/chapter001.html).

For comparing causal uses, **adopt** intervention construction from Pearl's *Causal inference in statistics: An overview* (2009), §3.2.1, and **adapt** it here to expose the consequence on which two accounts disagree. Agreement in the observed distribution, a comparator for prediction, can leave that intervention consequence undecided. Sections :4.4 and :5.3 use this construction; C.28 supplies the broader causal method. Reopen when the causal premises or intended intervention change. [Author's paper](https://ftp.cs.ucla.edu/pub/stat_ser/r350.pdf).

For prediction, an alternative to choosing a single account is combining predictive distributions. Yao, Vehtari, Simpson and Gelman's stacking method (2018) chooses weights through predictive performance when the candidate set need not contain the data-generating model.

**Adapt** that question-relative choice into :4.5's permission to retain combinations. **Reject** using such predictive weights as a verdict about causal mechanism or mathematical equivalence; those are different comparison questions. The statistical method remains with its domain, including its scoring and validation conditions. Reopen when prediction under another distribution or a different use is required. [Authors' paper](https://sites.stat.columbia.edu/gelman/research/published/stacking.pdf).

**What could a comparison of final numbers miss?** Hold the reported result fixed. Vary what the calculation leaves open and trace the effect on the proposed use (§§4.3–4.5). Can the bound be attained? Could an approximation preserve one quantity while another drifts? Would agreement on observations survive the intended intervention?

### B.5.TC:12 - Relations

- **B.5** coordinates the reasoning cycle and return to a changed question. **B.5.TU**, **B.5.RC** and **B.5.RA** recover an application, construction or argument; **B.5.RR** revises the affected reasoning.
- **C.29** selects mathematical lens use; **C.29.1** constructs the correspondence needed to transfer a result. **C.29.2** and **C.29.3** separate computational formulation from physical execution.
- **B.5.MPC** connects mathematical, physical and computational contributions. **C.28** governs causal and intervention claims.
- **C.38** constructs comparable ways to obtain one result. This pattern supplies a theoretical comparison when such a way depends on an unsettled account. **C.11** and **C.11.DUA** govern a consequential choice and the worth of further inquiry.
- **F.0.2** uses a comparison of accounts when forming a semantic synthesis across sources. **A.6.3.RT** supports operative expression, and **A.15.9** obtains a missing specialist contribution.

### B.5.TC:End
