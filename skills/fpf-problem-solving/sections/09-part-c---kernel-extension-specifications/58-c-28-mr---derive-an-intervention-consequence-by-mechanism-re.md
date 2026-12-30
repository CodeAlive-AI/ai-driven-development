## C.28.MR - Derive an Intervention Consequence by Mechanism Replacement

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative

### C.28.MR:1 - Problem frame

Use this pattern with a causal model to derive what would follow from replacing a mechanism. For example, a controller changes rules, a quantity is held fixed or an action occurs at a specified event. Recover what the variables mean, change the model and derive the requested value, distribution, contrast or bound under its assumptions. Use computational help if needed. A hand calculation may suffice.

**First useful move.** Locate where the instruction, replacement or direct intervention would act. Which rules for producing an output would it change there? Replace those rules. Keep the others and recompute their outputs where the inputs have changed. Would changing the recorded value alone have the same effect (§5.2)?

Reuse an adequate derivation. Observation alone needs no replacement. To infer the effect from an observed distribution recover causal assumptions or an identification result through C.28.

### C.28.MR:2 - Problem

Observing a value tells us about the mechanisms in operation. Imposing that value can change them. A software assignment to an indicator, replacement of a controller and forcing a physical quantity can share a variable name yet affect different mechanisms. Even a precise replacement can change solvability and later dynamics.

### C.28.MR:3 - Forces

| Force | Tension |
| --- | --- |
| Local change and propagated effects | One equation changes directly; other variables may change through their retained mechanisms. |
| Mathematical construction and physical interpretation | A replacement can be well-defined mathematically while the proposed action affects additional mechanisms. |
| Compact models and time | An equilibrium or one-step account can answer one query while omitting the transient or feedback needed by another. |
| Shared conditions and random variation | A comparison needs its intended population and input dependence, including common causes. |
| Definite answers and affordable work | A requested comparison may be determined before every state or parameter is resolved. |

### C.28.MR:4 - Solution

**Choose the intervention and question → recover the mechanisms and the input conditions the answer needs → replace the selected mechanisms → solve the affected relations → obtain the requested consequence → return its interpretation and useful limit.**

*Which rule would the action change, and for how long? What would still act in the same way? What would it act on now? Which differences must we carry through to the answer?* A few equations can carry the complete result.

#### C.28.MR:4.1 - Specify what is changed and what is asked

Identify the target and desired result. `do(X=x)` replaces X's equation by x. For a rule give its allowed inputs and establish which of them would be available at the time of action (C.28:4.10). Specify the horizon. At which events would the replacement operate? If it ends before the horizon, carry its consequences through the mechanisms that resume afterwards (§5.1).

Does the question need one value, a comparison with another intervention or a comparison with ordinary behavior? For the **same historical case** first infer its underlying inputs from factual observations using the original mechanisms and observation procedure. Carry the compatible inputs or their distribution, with dependencies intact, into the alternative calculation. C.28 governs support for that counterfactual. A population mean alone may leave it open.

#### C.28.MR:4.2 - Recover the model that gives the replacement meaning

Write or recover each relevant mechanism in a form such as `X_i = f_i(parents, U)`. The function tells how the modeled quantity is determined by other modeled quantities and by U, the inputs left outside these mechanisms. Recover their domains and what the question requires about U. Use given inputs, a joint law or constraints on the possible inputs or laws. A bound may hold for all of them (§4.5).

**Which equation would the action replace?** Trace what receives the instruction and how it produces its output. Which influence would the action remove, which would it introduce, and what would still respond to the new output? Solving a relation for a different variable preserves the relation wherever the transformation is reversible. It cannot establish which mechanism determines that variable. Recover how the subject of the model works (§5.2).

Preserve common inputs and their dependence. If two disturbances arise from one shared event, retain that event or their joint law when calculating both effects. A simulation must generate one compatible joint input for a case; independent resampling of its components would change the model.

Recover only the mechanisms needed to determine the queried consequence and their relevant conditions. A missing actuator relation may prevent a physical consequence while allowing a useful comparison inside an assumed model. State that assumption where the result uses it.

#### C.28.MR:4.3 - Construct the modified model

Replace each targeted mechanism by the specified constant or function. Keep the other functions and joint input law. For randomization give the law and any dependence on existing inputs. Include changes of environment or population explicitly. State which updates or events trigger replacement (A.3.3.TR).

**If the new rule acts on the proposal, keep the computation that makes it in the model.** Suppose ordinary work uses X = f(H, U) at history H with inputs U. Compute N = f(H, U), then set X = g(Z, N) with the information Z available before action (C.28:4.10). Use that X downstream. Drawing a fresh proposal from its marginal distribution can sever its relation to the job. Can an authorized participant obtain [the distinctions the rule uses](56-c-28---causaluse-cal-causal-use-questions-identification-and.md#c284102---which-changes-to-a-choice-rule-can-the-totals-settle) in time to act? If asking changes the mechanism, derive the proposal under the request and follow its other effects too. What would change if the rule used that reply rather than the ordinary proposal ([C.28.CM:4.6.2](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm462---what-if-asking-changes-the-answer))?

**Which earlier decisions can we reuse?** Find the first point where the two courses could diverge, including what people expect while planning ([C.43 §4.1.1](146-c-43---control-a-process-coordinate-planning-and-correction.md#c43411---recover-control-relations-before-judging-their-quality)). From there, derive each proposal from the history the new rule would produce. Include the effects of announcing a proposal even if it is later withdrawn. A retained function gives the old answer when its inputs are unchanged or the change leaves its output invariant. Otherwise recompute it. If we lack the response to a new history, carry the possible responses into §4.4.

A record of proposals and the evidence for admission may let us [reconsider the same proposals](122-c-40---develop-branching-search-from-reusable-material.md#c404121---which-parents-can-replace-one-another). If a different winner supplies the starting material for the next proposal, recover [the permitted edit and what it could produce](122-c-40---develop-branching-search-from-reusable-material.md#c40481---try-a-continuation-rule-against-a-bounded-recorded-history). If the successor must [change the way proposals are made](42-c-22-1---task-family-adaptation-signature.md#c22171---can-one-preparation-cover-all-the-changes), locate the first choice they would have to make themselves. Can they change it while they still have the means to carry it out?

For a physical intervention follow the action from the point of application through all affected mechanisms. What would enforce the replacement? Would it alter a constraint, introduce another connection or change a condition the model holds fixed? Include those effects or state the narrower interpretation the calculation supports (§5.2).

#### C.28.MR:4.4 - Solve what the intervention query requires

For an acyclic model, evaluate the retained and replaced functions in dependency order. For a time-stepped model, propagate from its initial conditions through the selected horizon. For simultaneous equations or continuous dynamics, use the solution method and conditions appropriate to those relations.

Check the transformed relations when a replacement can change existence or select among several solutions. A solver's first returned branch may leave other admitted answers. When solutions exist, agreement among all admitted solutions can settle the queried quantity even if they differ elsewhere (§5.3). If their answers differ, retain the possible answers, derive a useful bound, or expose the condition needed to choose among them. For a guarantee over all admitted inputs, if even one has no relevant solution, return that obstruction and repair the model or question.

For a probability claim, establish a measurable answer almost surely under the input law. Failure on a null set can leave that law determined while defeating a guarantee for every input. For a statistic alone, when solutions disagree with positive probability, check whether the requested statistic is still invariant or what rule selects a solution. A single numerical trace settles only what follows from that trace.

For a dynamically triggered jump, recover the event-order or flow/jump choice if it changes the result. A model's steady-state solution alone does not determine what happens during a transient. The hybrid-system approach discussed in :11 supplies one treatment with explicit conditions; the subject model determines which treatment is appropriate.

#### C.28.MR:4.5 - Calculate the consequence under the retained conditions

Let `Y_g(u)` be the queried output obtained with replacement g and input u. For a finite input population with probabilities `p(u)`, its mean is

`E[Y_g] = sum_u p(u) Y_g(u).`

For continuous inputs use the corresponding integral when it exists. Compare g and h under the same law. Paired simulation can reuse each joint input u. Keep its components dependent as specified. Before summing over cases look for cancellation, as in C.28:4.10.1, or a sufficient bound. Match precision to the requested result and any choice it informs. Separate computation or sampling error from uncertainty about model and parameters.

**Could the difference be better determined than either outcome?** When several accounts still fit, derive the two consequences **within each account**. Keep every shared mechanism, input condition and parameter fixed across the comparison unless the intervention changes it. If either calculation leaves several solutions, establish which pairings the question and model permit. Form the contrast for each permitted pairing before bounding it across accounts.

For a difference, subtracting an independent upper bound on the second outcome from a lower bound on the first gives a lower bound. To claim it as a minimum, establish that one admissible comparison attains both limits together. Try instead to show directly which outcome must be at least as large, or to bound the terms left after cancelling a shared contribution (§5.2). If the required inequality holds throughout, it can settle that part of the choice. To show the choice really can go either way, find admissible comparisons on the two sides of its boundary. Check equality according to the decision rule.

#### C.28.MR:4.6 - Return the result and reopen only what changes it

Return the consequence with its replacement, assumptions, comparison and horizon as needed. Equations may suffice for a question about the model. For a question about the work, explain what the replacement means there, what follows for the result in question and under what conditions. To act on it, establish who can make the change and how. Use C.28 for a referenced conclusion.

For a device or organization, match action to replacement and check omitted interactions that could change the answer. B.5.MPC connects physical account, mathematics, computation and observations. Seek evidence where it could change the use.

Revisit the affected derivation when parameters, scope or mechanisms change. Has the same claim retained its grounds? A new event time may change the continuation, a different disturbance the joint input law. Return the supported consequence to [the advice that depends on it](24-c-11-dua---make-advice-and-evidence-demands-worth-their-burd.md#c11dua422---what-should-i-find-out-before-i-give-advice). If investigation and action must both succeed, [design their order together](59-c-28-ie---intervene-and-keep-the-evidence-needed-later.md#c28ie42---when-would-we-lose-a-way-to-act-or-to-find-out). A common recommendation can leave a question about the mechanism open ([C.28.CM §4.5](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm45---derive-a-consequence-that-can-distinguish-the-accounts)).

### C.28.MR:5 - Archetypal Grounding

#### C.28.MR:5.1 - Observing an alarm and forcing its output

Let H mean binary high load and S mean a binary alarm. Take independent uniform inputs `U_H,U_S` on [0,1] and the supplied mechanisms

`H = 1[U_H < 0.5]`

`S = 1[U_S < 0.1 + 0.8 H].`

Here `1[condition]` is one when the condition holds and zero otherwise. In high-load cases, the alarm sounds with probability 0.9. In low-load cases, it sounds with probability 0.1.

The observational probability of no alarm is `0.5*0.1 + 0.5*0.9 = 0.5`. High load with no alarm has probability `0.5*0.1 = 0.05`. Thus `P(H=1 | S=0)=0.05/0.5=0.1`: the observation changes what we infer about the load.

For `do(S=0)`, replace the second mechanism by `S=0`. The equation for H and the input law are retained. Therefore `P(H=1 | do(S=0))=0.5`. Forcing this indicator removes its information about H without changing H in the supplied model.

For a particular past episode the answer uses what was observed *in that episode*. Suppose the alarm sounded and load was unobserved. The factual mechanisms give `P(H=1 | S=1)=0.45/(0.45+0.05)=0.9`. In the alternative where the alarm was silenced at that instant, its replacement leaves H unchanged for each compatible underlying input. The probability of high load in that alternative given the original alarm is therefore 0.9. Drawing a fresh episode from the population would give 0.5. Treating the imposed silence as an observation of a naturally silent alarm would give 0.1. Each number answers a different question.

All three calculations concern current load under the stated absence of an S-to-H influence at that instant. If alarm output controls subsequent cooling, a later-load query needs that later mechanism and the duration of the override. Setting S to zero once lets the ordinary rule act on the next reading. Holding it at zero for an hour replaces that rule at every update in the hour. Propagate the cooling and resulting load under the chosen schedule before calculating the later alarm (§4.1).

#### C.28.MR:5.2 - Change a display or a supply command

An operator asks what would happen to load power if the voltage shown at the console were changed from 12 to 6. Two operations fit that wording. Locate the mechanism actually replaced and follow its consequences through the mechanisms left in force. An edit to a readout changes what the operator sees. A command to the supply can change what the load receives. The distinction tells the investigator to inspect what the interface controls before calculating either result. In the following model, rewriting `I=V/R` as `V=IR` preserves the equality. The supply regulates V and the resistor relates V to I. The algebra alone leaves that assignment open (§4.2).

Consider an ideal regulated supply and a resistive load. C is the command in volts, V the delivered voltage, D the displayed voltage, R a fixed resistance, I the load current and W its power. In the operating region being modeled,

`C=12 V; V=C; D=V; R=6 ohm; I=V/R; W=V I.`

The natural result is `I=2 A` and `W=24 W`.

Replacing the display equation by `D=6 V` leaves `V=12 V`; current and power remain 2 A and 24 W. Replacing the command equation by `C=6 V` instead gives `V=6 V`, `I=1 A` and `W=6 W`. The two changes share a numeral but replace different mechanisms.

Suppose the supply's current limit is now relevant. Use the revised positive-command model `V=min(C, I_max R)` with `I_max=1.5 A`. Keep the 12 V command. Load and display now give 9 V, hence 13.5 W at the load. An actual display of 12 V would call for rechecking the model or what the console reports. The 6 V command still gives 6 W. Relative to natural behavior, the calculated power reduction is now 7.5 W, instead of 18 W in the earlier operating-region model.

**Could reducing the command from 12 to 10 V raise load power?** Suppose instead we know only that the current limit stays the same in the two calculations and lies between 1.5 and 2 A. Write `L = I_max R` in volts. In this model L lies between 9 and 12. The reduction in watts is `(min(12,L)² − min(10,L)²)/6`. Up to 10 V it is zero because the limit binds at both commands. Above 10 V it grows with L, reaching `44/6` W at 12 V. Both ends are possible if both limits are admitted. The reduction can vanish but cannot be negative. Subtracting the largest power at the lower command from the smallest at the higher one would combine incompatible limits and leave an increase looking possible (§4.5).

To use this comparison for a physical supply, establish its regulation, load and limiting behavior. Editing a displayed number can be a real change to the display. The calculated effect on load current applies to a change of supply command. Establish which mechanism the interface changes and whether a controller later acts on its reading. An external device forcing the terminal voltage could change the current paths and which limits apply. Recover those connections before treating its effect as a change of command (§4.3).

#### C.28.MR:5.3 - A definite intervention answer with an indefinite baseline

Take real-valued variables with mechanisms `X=Y` and `Y=X`. Every equal pair satisfies the baseline equations. Without another condition, the model does not determine the baseline value of Y.

Replace the first mechanism by `X=1`. The retained equation now gives `Y=1`. That intervention consequence is determined. A difference from the baseline remains undetermined because the baseline's value or distribution has not been supplied.

If the requested result is only Y under the intervention, return one. If the requested result is its change from natural behavior, return the missing baseline condition. Resolving the first question does not require inventing that condition. Here §4.4 requires agreement on the quantity actually asked for.

### C.28.MR:6 - Bias-Annotation

Small equation examples favor deterministic reasoning and can hide shared disturbances, partial observation and delayed effects. Carry the relevant input conditions, including any dependence, and the intervention horizon into stochastic or dynamic applications. The directness of a software assignment can also bias the modeler toward treating any variable as independently controllable. Recover the physical or organizational mechanism that would implement the proposed change.

The examples illustrate derivation under supplied assumptions. They do not estimate how often those assumptions hold in another practice. A user can retain a useful conditional result while investigating a particular assumption that matters to its application.

### C.28.MR:7 - Conformance Checklist

- The intervention and queried consequence refer to the intended model and population, with their times or horizon explicit where they affect the answer.
- The replaced equation or rule is recoverable, including any inputs used by a policy or randomizer.
- Other mechanisms remain in force; their values are recomputed where the replacement affects them.
- The joint input law and common causes needed by the query survive the computation.
- The transformed model determines the reported answer, or the result retains the relevant alternatives, bound or obstruction.
- A comparison uses the required baseline and conditions; an intervention outcome alone is not reported as an estimated change.
- The result's physical use connects the action to the modeled replacement and any consequential additional effect.
- The amount of calculation, recording and new evidence serves the receiving question.

### C.28.MR:8 - Common Anti-Patterns and How to Avoid Them

| Recurring difficulty | What fails | Useful repair |
| --- | --- | --- |
| Substitute a conditional probability for an intervention | Selection on an observation changes the input information while leaving the natural mechanisms in place. | Replace the targeted mechanism and derive under the intended input law, as in :5.1. |
| Force a displayed number and infer a changed load | The changed expression belongs to a measurement or interface that does not determine the physical quantity. | Locate the actuator or subject mechanism and compare the replacements, as in :5.2. |
| Freeze all other variable values | Downstream effects of the replacement disappear from the calculation. | Preserve the other functions and recompute their outputs. |
| Resample shared disturbances independently | The computation describes another dependence structure. | Generate the retained joint inputs and reuse their common causes. |
| Keep the first numerical branch | A chosen solution hides other admitted answers to the query. | Test whether alternatives change that answer; retain a bound or a stated selection condition when they do. |
| Use a static answer for a later controlled state | The intervention's duration, event order or feedback has been omitted. | Add the relevant continuation rule and horizon before deriving the later result. |

### C.28.MR:9 - Consequences

The derivation locates the change that produced a difference between control rules, proposed experiments or organizational mechanisms. A fixed outcome may be known even with the baseline open. A bound may decide the choice. Recovering the relevant mechanisms takes work. Extra equations can increase solving cost while missing the decisive interaction. Prefer a sufficient small model.

### C.28.MR:10 - Architectural Rationale

Conditioning uses information generated under the existing mechanisms (:5.1). Replacing one mechanism and recomputing values through the others propagates the modeled change. Keeping the joint inputs preserves the comparison population and common causes.

Acyclic substitution is the simplest case. With coupled constraints and dynamic events check solutions of the changed system. They may agree on the quantity asked for despite other ambiguities.

A supplied model permits a conditional derivation. To enact the change or identify an effect empirically, establish the relevant links between action, model and observations.

### C.28.MR:11 - SoTA-Echoing

The [corrected Pearl, Glymour and Jewell primer, p.55](https://bayes.cs.ucla.edu/PRIMER/mueller-edits-questions-pearl-etal-2016-primer-errata-pages-august2019.pdf) provides the classical mechanism-replacement account and explains why an intervention with additional direct effects needs a richer model. It supports the ordinary constant-intervention construction here.

[Bongers, Forré, Peters and Mooij (2021), *Foundations of Structural Causal Models with Cycles and Latent Variables*](https://arxiv.org/html/1611.06221v6), particularly :2.4 and :3.4, shows that solvability can change under intervention. The model transformation and its induced distribution therefore need separate consideration. Its perfect-intervention results do not automatically establish the properties of every replacement policy.

[Zane et al. (2025), *A Counterfactual Semantics for Hybrid Dynamical Systems*](https://proceedings.neurips.cc/paper_files/paper/2025/file/21e7127fed68ca30862a008d6b50718d-Paper-Conference.pdf), :3-4, treats instantaneous, state-triggered interventions as transformations of flow and jump constraints. Under stated assumptions it preserves existence, uniqueness and measurability over the modeled horizon. This informs the event and solvability boundary; it does not impose one hybrid-system formalism on every causal query.

The synthesis retains ordinary substitution as the small executable case, adds the solution question where it matters, and connects the result to the subject interpretation. Domain-specific causal discovery, identification and estimator choices remain governed by their methods and evidence through C.28.

### C.28.MR:12 - Relations

- **C.28** recovers the causal-use question, distinguishes intervention and counterfactual reliance, and combines the support results needed by a receiving use. This member supplies the derivation inside a given model.
- **C.28:4.10** distinguishes action-policy regimes when the replacement's available information changes the causal question.
- **A.3.3.TR** constructs continuation rules from interactions, operations and subject laws when time or events matter to the replacement.
- **B.5.MPC** connects the physical account, mathematical construction, computation and observation used to interpret the consequence.
- **B.5.RR** revises the affected reasoning when a premise or mechanism changes.
- **C.29.1** checks transfer of a mathematical result into another representation or use; this member constructs the intervention result that can later be transferred.

### C.28.MR:End
