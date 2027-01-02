## C.26 - Quantum-Like Modeling Lens

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.26:1 - Problem frame

**Can the observations support the inference you want to draw across settings?** Start with the ordinary account of how each result was obtained. When reversing two questions seems to change the answer, different cases may have reached the second question, an earlier answer may have changed a later one, or the report may have lost the link between them. For two checks with early stopping use C.26.1 §4.4.1. If the ordinary account already gives the explanation or choice of order you need, use it.

Use this pattern to examine a possible **contextual-model obstruction**. Which inference requires a shared value, state or probability law across the different conditions of observation? Does the proposed construction permit it? For example, matching all individual distributions may still leave no joint law (§5.1). A different representation may impose a testable restriction on the next observation (§4.6).

Retain a quantum-like (QL) use only when you can establish the specific obstruction under the stated assumptions and show what changes for the inference or action. This leaves open other ways to reach that result. Treating an output as a faithful passive read can cost you the distinction needed for the decision. A bounded finding can tell you which reading to keep, which comparison to drop or what to observe next.

**Identify the claim before the lens.** Name its subject and the interpretation, scope, probe/model frame and comparison conditions on which it depends. Recover an exact C.2.1 episteme or `U.ClaimScope` when the receiving use consumes that identity. For an empirical-grounding claim, test the exact covered claims and direct mappings under C.2.1:4.3; known absence and an unresolved grounding assertion remain different.

If a viewpoint matters, record one `U.ViewpointRef` that resolves to the `U.Viewpoint` episteme P.

When a particular dated evaluation Work is claimed, recover the actual performer System through A.13 and let A.15.1 independently admit the dated Work with its enacted Method.

Cite the same obtaining A.13 assignment occurrence, its declared species, and F.6 only when the receiving use consumes precise assignment-bound attribution. Name a non-performing participant by its evaluation relation and position. Keep these neighboring values separate from the QL-use fields.

In FPF, `quantum-like` names a detached mathematical and representational lens, not a physical claim about the target. It is comparable in use to probability, calculus, optimization, or state-space modeling. A QL-lite note can supply a small recognition or conditional comparison. Choose additional mathematical or empirical support from what the receiving use needs the claim to establish, following :12b.

An architect, method author, steward or manager can use this test to admit, narrow, replace or further support a particular use of QL mathematics. Use C.26.1 to establish which state an observation supports when the inquiry itself could affect the result. Use C.26.2 to establish what the participants’ actions and connections warrant about the collective. To protect a function under several constraints, C.26.3 can identify the observations and changes that keep the system viable. Each can answer its own question without QL.

**Read the terms in the proposed inference.**
- `quantum-like`: a detached mathematical or representational lens, not a claim about what the target is made of.
- `probe`: an operation that both produces an output and may change the represented state or admissible use of the output.
- `frame`: the exact probe frame, measurement frame, comparison frame, or model frame selected by its subject pattern; the effective reference scheme remains a separate part of the claim-use account.
- `state`: the represented condition relevant to the inference or action in question.
- `state update`: a typed update claim. When load-bearing, name the kind of update: system change, work change, epistemic reading update, carrier update, emitted-output update, formal model update, or update-law change.
- `context`: when locality may matter, recover the exact claim scope, reference scheme, local-sense endpoint, selected model-use structure, qualification window, viewpoint relation, or direct subject relation that the sentence needs.
- `export`: a carried representation whose use may lose timing, coordination, system-role or participation relations, use conditions, confidence, or relation structure.
- `coarsening`: an intentionally cheaper state representation with declared loss and reopen conditions.

A state reading is a claim about that condition. An *instrument* in a model can specify how the interaction yields an outcome and changes the state. In the work itself identify what carried out the operation, including any physical sensor, and what happened to the subject. A claim about a distributed state needs the observations and the organization they support. Any new entity needs its own grounds.

Separate what the observation records from any change the act of reporting it could produce. To attribute a change, trace how the interaction could have brought it about and examine rival explanations (C.26.1 §4.4, C.28 for causal claims). For example, suppose a snapshot recorded checks before publication. Afterwards the team gave priority to the displayed checks. Use the snapshot for the earlier results. Check the release rule in force at the relevant time for anything the snapshot omitted or that changed later. Look for evidence in the work of whether those criteria were met. Trace a change in behavior to the publication before attributing it to the display. Likewise, when market participants and a product team seem to respond to each other, describe the observed responses and test the proposed relation.

### C.26:2 - Problem

Teams make five recurring representational mistakes that this lens addresses:

- They treat a probe as a neutral read when the probe changes later answers or behavior.
- They combine two posterior-looking outputs as if both came from one shared sample space.
- They export a team state, dashboard value, or context-map result as if it were a faithful-enough export for the intended use.
- They compress a large state representation for speed and then reuse the shortcut outside its admissible-use scope.
- They let words such as `quantum`, `entanglement`, `collapse`, or `field` import ontology that the model never earned.

For example, the team may:

- approve a release from a dashboard whose publication and operational use changed the work it was supposed to report;
- average results produced in incompatible local algebras;
- reuse a local decision under a different effective reference scheme after the admitted bridge lost load-bearing meaning;
- claim a speed gain because the representation was low-bit, linear, symbolic, or compressed without naming the loss.

### C.26:3 - Forces

| Force | Tension |
| --- | --- |
| Ordinary FPF patterns first | `C.11`, `A.6`, `F.9`, `A.15`, `C.25`, `C.16`, `A.10`, `B.3`, `C.18`, `C.19`, and `A.19` already govern the corresponding ordinary questions. A retained QL use must explain the named contextual-model obstruction left by the applicable account. |
| Lightweight use vs claims requiring additional evidence | A recognition or conditional comparison can remain small. A prediction, model-adoption or comparative-performance claim may need support that the earlier use did not require; reuse adequate existing support. |
| Useful math vs misleading vocabulary | Quantum-like formalisms help with order, contextual probability, incompatible probes, instruments, and open information systems; popular quantum words easily overclaim. |
| Representation cost vs representation loss | A cheaper state representation may be the right engineering move, but only if the source, shortcut, loss, admissible use, and reopen condition stay visible. |
| Recognition vs assurance | Working readers need fast entry; the assurance section needs enough typed fields to prevent the lens from taking over neighboring pattern work, impossible-copy overread, and hidden ontology. |

### C.26:4 - Solution

Start with the ordinary subject question and the account already available. Identify the claim, its subject and the conditions that affect its meaning. Examine only the remaining contextual-model question that can change the receiving answer.

Keep local probe results in their own algebras unless a justified comparison or joint construction is available. A supported ordinary answer finishes without QL; a named obstruction can justify a bounded QL contribution under the conditions below.

Application sequence:

1. Name the ordinary FPF pattern that already carries the baseline question.
2. Recover the subject, reference scheme, scope and relevant probe/model and comparison frames. Use an exact episteme, scope object, grounding relation or viewpoint only where the claim depends on that distinction.
3. State the proposed inference. Which premise about the original state, simultaneous outcomes, transfer or reduction of detail would make it valid? Identify the unsupported or contested part.
4. Test the premise with available observations, procedures or formal objects. For a proposed law on a finite set of joint outcomes, look for a bound on the number of local events that can hold together. If at most `m` can hold on any one joint outcome, their probabilities sum to at most `m`. The sum is the expected count. For shared binary answers on a closed chain, changes of answer must come in even numbers to return to the starting value. On an odd chain at least one neighbouring pair must agree (§5.1). Before combining tables, trace each variable you propose to treat as shared to the operation, subject and time it refers to. Check which cases entered each table. If B follows A in one table but comes first in another, check what A can change. Treat the assumption that B would give the same answer either way as a premise to examine. In general assign a nonnegative weight to each admissible joint outcome. The weights must sum to one and, summed over extensions of each local outcome, reproduce its probability. A feasible assignment supplies one joint law. Inconsistency rules it out. Use this linear test directly when the joint representation is affordable. A failed search leaves existence open. For probe effects reconstruct the procedure and timing (C.26.1). For another obstruction use its definition.
5. Return the supported result: an adequate ordinary account, an unresolved premise, or a named obstruction and its consequence. A QL-lite note can carry the last result in ordinary prose; the vocabulary alone supplies no argument.
6. Identify what the result will be used to establish. Keep a short local explanation when it prevents a false reading. A mathematical consequence needs its definitions, assumptions and argument. A prediction, model adoption or comparative advantage needs the evidence appropriate to that use (§§4.3, 4.5 and 12b).

**Could the choice still depend on what the separate accounts leave open?** For exact local probabilities on finite outcome sets, take the feasible weights in step 4. For a required event, sum the weights of joint outcomes where it occurs. Minimize and maximize this sum over those same constraints. The feasible set, if nonempty, is closed and bounded, so both extremes are attainable. Equality determines the event probability even when the joint law remains open. For a decision at a threshold, it can suffice that both extremes give the same decision.

For two actions with a known payoff on each joint outcome, apply the calculation to their expected difference, using **the same weights for both**. Extremes for the two actions taken separately may require different laws. If opposite preferences are attainable, compare the two supporting assignments. Find joint outcomes to which the assignments give different weights. Which of these outcomes could an observation tell apart while leaving the alternatives, their payoffs and the process being compared unchanged? When the joint outcome determines the reading, sum the weights for each observable result under each assignment. Otherwise use the observation model to predict the readings. Do the predicted probabilities still differ? Different predicted frequencies can still allow the same single reading. After any new evidence, repeat the comparison over all laws still compatible with it. For evidence gathered after an intervention, trace the possible starts through that intervention to the reading (C.26.1 §4.4). Distinguish learning which law applies from learning about this particular case. For a new draw under the same setup, use each remaining law’s original probabilities if, under that law, the evidence so far gives no further information about the new outcome. Check what the reading covers. It may concern several draws together. For the observed case, or for another case the evidence bears on, use the joint model of that case and the reading. In a finite table, take each law that gives the reading positive probability. Under that law divide the joint probability of each history and the reading by the probability of the reading (C.28.MR §5.1). If no law qualifies, revisit the model and evidence. Compare actions for this case using the resulting conditional weights. To test whether the first action is at least as good throughout, try this shortcut when the reading and payoffs are specified on the joint outcomes. Check that the largest possible probability of the reading is positive. Set the payoff difference (first minus second) to zero outside that event and minimize its weighted sum over the original feasible laws. A negative sum gives a law allowing this reading under which the second action is better. Otherwise the first is at least as good whenever the reading is possible. Division by its positive probability preserves the sign. Could the actions tie? Restrict the calculation to laws giving a sum of zero. If none exist, a tie is impossible. Otherwise maximize the probability of the reading over those laws. A tie on that reading is possible exactly when this maximum is positive. Follow each history back to the earlier state for a claim about it, or forward to the state left by the intervention for a choice there. With estimated probabilities account for joint uncertainty before excluding a law or claiming a preference. When order changes the subject, recover the observation process first ([C.26.1 §4.4.1](49-c-26-1---probe-coupled-boundary-interaction.md#c261441---why-did-reversing-the-checks-change-the-results)). See §5.1 for a choice left open by complete agreement on every pair.

**When checking the explanation**, try to recover the result with the ordinary account. Where it suffices, use it directly. Where it fails, identify the specific construction that fails and what the alternative supplies. Neither unfamiliar language nor a feedback loop settles that question. A conditional result may need a proof and still need no empirical claim.

Cluster maxim: retain the support adequate for the receiving question. Add assurance work when a consequential unresolved premise requires it; reuse, publication or a formal notation alone does not change what has to be established.

Use a cited pattern for the contribution needed by the claim you are making. A citation to `C.26` opens the lens only for the residual contextual-model obstruction. `C.26.1`, `C.26.2` and `C.26.3` can instead supply their ordinary probe, evidence or envelope result without QL. The citing pattern's action guidance remains primary; neither citation requires every field or every child pattern.

**Model-use structure and crossing boundary.** Select a `BoundedModelUseStructure` only when the organization of one exact model episteme, admitted model-use holons, obtaining applicability/use/coherence relations, applied constraints, invariants, and one named receiving use changes the decision. Compare two such structures only after each is independently selected on that basis. Assert a subject crossing only when an exact direct governor makes one direction-sensitive crossing occurrence obtain among those exact structures. When the direct governor is absent, return the missing-governor blocker.

For the appropriate subject method see §4.2. A QL-lite note can keep the obstruction and its consequence together. For a quality ascription or a model claim, keep the identity and use boundary with it.

The following questions can organize a retained QL use in ordinary prose or a record. Include the identity, grounding and viewpoint distinctions only where the claim or receiving use consumes them.

| Field | Question |
| --- | --- |
| Claim-bearing subject and scheme | What exact quality bearer and ascription, or exact C.2.1 model-claim episteme and EntityOfConcern, is at issue under which effective reference scheme? |
| Claim-use boundary | Which exact probe or model frame, comparison frame, and `U.ClaimScope` govern this use? |
| Grounding and viewpoint, when used | For an empirical-grounding assertion, which covered claims and direct mappings establish an obtaining relation under C.2.1:4.3? Distinguish known nonobtaining from unresolved support; purely formal claims do not require that empirical relation. If viewpoint matters, identify the viewpoint used. If dated evaluation Work is claimed, retain its actual performer and independent Work-admission basis. |
| Ordinary FPF pattern | Which FPF pattern already carries the baseline question? |
| QL cue or formal cue | Which named contextual-model obstruction survives the ordinary account, under which assumptions, and how does it change the admissible reading? The cue families below help locate that question; a cue alone does not establish the obstruction. |
| Representational payoff | What mistake does the lens prevent, or what cheaper representation does it support? |
| Minimal admissible output | What may be concluded or done now? |
| Practical consequence | What conclusion or action changes because of the result? |
| Remaining limit or question, if any | Which live use exceeds that result, and what subject work could resolve the gap? |

**Which conclusion depends on the disputed premise?** Separate what was recorded, what the work established and what a decision requires. Locate the first step where applying the ordinary account would change the proposed reading. Follow both readings through the same decision rule. If the rule requires every condition to hold, one established breach suffices to refuse. Confirm fulfilment only when all the conditions hold together at the required times. Where both verdicts remain possible, identify the missing distinction while the evidence is still available (§5).

**When can I stop?** A corrected reading, an unresolved premise with its consequence or a mathematical result may finish the job. Use C.11 if a choice remains. Weigh an optional inquiry against what its attainable result could change (C.11.DUA §4.2). A separate obligation to measure or report still stands. Drop QL wording when the ordinary account suffices.

Retain the lens when **both** conditions hold. The argument identifies a remaining obstruction, such as incompatible probe algebras, no global section or an order-sensitive instrument result under the specified model. And the obstruction changes a permissible inference or action. A Bridge loss, feedback, locality, complexity, a graph or a short description alone establishes neither.

Keep local results in their own algebras pending a justified comparison or joint construction. Before ranking outputs, recover what each measures and establish a common basis for the ranking. A shared name or diagram supplies no automatic grounding, joint probability space or crossing between structures.

#### C.26:4.1 - Inherited QL boundary

Invariant `QL-NQ`: within FPF, `quantum-like` is a detached mathematical and representational modeling lens. It may use quantum-theory-derived structures such as contextual probability, Hilbert-like state spaces, non-Boolean logic, instruments, operator-like update, order effects, open-system descriptions, or incompatible probes.

`Quantum-like` does not assert physical quantum substrate, microscopic quantum process, qubits, quantum computation, physical entanglement, nonlocal causality, literal collapse, mystical observer effects, social substance, or collective mind. A physical-quantum claim is a different claim and needs separate physical or empirical support outside this pattern cluster.

Child patterns inherit `QL-NQ`. They should not restate the global boundary as local guidance unless they are repairing a specific confused phrase.

#### C.26:4.2 - Pattern selector
##### C.26:4.2.1 - Causal-use exit before QL retention

Before retaining `QL-lite`, `QL-NQ`, or a quantum-like framing for a claim being made, check whether the question is intervention, counterfactual comparison, causal effect, causal fairness, causal policy, off-policy causal evaluation, or realizability of counterfactual-rung data. If so, redirect the claim or question to `C.28` before any quantum-like retention.

```text
CC-C26-CAUSAL-EXIT:
If the question under repair is intervention, counterfactual comparison,
causal effect, causal fairness, causal policy, off-policy causal evaluation, or realizability of counterfactual-rung data,
redirect the claim or question to C.28 before retaining QL-lite or QL-NQ.
```

What changes in practice: apply the relevant causality-ladder rung declaration, causal identification, causal evidence support basis, and counterfactual sampling realizability requirements to the causal-use claim.

`C.26` keeps quantum-like modeling discipline; `C.28` governs causal-use support, including counterfactual material.

Use this as a diagnostic sequence before retaining QL wording. DDD, microservice domain analysis, and direct boundary, model-use, local-sense, and Bridge subject patterns stay first for service cuts, integration points, and exported meaning. Retain QL only when one named contextual-model obstruction survives those subject patterns and changes what can admissibly be inferred.

1. Use `A.15` for a Method or its use in Work, `C.16` for measurement, `A.10` for evidence use and `B.3` for a named assurance claim.
2. Bridge, translation, publication availability, rendering, or exported-loss question goes first to its applicable subject pattern: `F.9` for an exact SenseCell Bridge; `E.24.PUB` for publication occurrence, form, and carrier; `E.17` only for a current multi-view publication form or face; and `E.17.EFP` only for a current explanation-faithfulness claim.
3. A causal intervention, command, or routine question goes first to its pattern.

   For precise Work enactment, recover each actual performer System through A.13 and let A.15.1 independently admit the dated Work with its enacted Method. Cite the same obtaining A.13 assignment occurrence, its declared species, and F.6 only when the account or its receiving use expressly consumes precise assignment-bound attribution; F.6 identifies neither assignment nor performer, and missing or failed F.6 attribution alone leaves the Work intact while its independent A.13/A.15.1 grounds still hold. A non-performing relation participant stays with its relation and position.
4. Boundary or interface wording, service-interface typing, bridge endpoint, relation precision, or lexeme-collision question goes first to the subject pattern:
   - `A.1` for holon delimitation or boundary crossing;
   - `A.6.P` for relation precision or service/access recovery;
   - `A.6.0` or `A.6.5` for signature or slot claims;
   - `A.6.M` for module-interface claims;
   - `A.6.F` for functional ports or elements;
   - `A.6.C` only when recovered contract, SLA, protocol, or agreement-like wording bundles promise, utterance or publication, governance, Work or consequence, or evidence claims;
   - `A.6.B` only for L, A, D, or E statement classification inside a boundary package;
   - `A.7`, `E.10`, or `F.18` for wording-use repair.
5. Use `C.25` for a quality claim, `C.26.3` for viability under disturbance, `A.3.3` for state and change, and `C.16` for the measurements they need.
6. If an option seems to be missing, ask whether anyone could construct it, whether the search produced it and what excluded it. Use `B.5.2` for competing explanations and `C.40` to change available material and test a variant. Use `C.18` for evidence of which options were produced or retained and `C.19` for how to divide effort among live options. For a plateau or a change of basin, check the coordinates and state predicates under `A.19`. Which changes can the team make while keeping the present architecture? To look beyond them, identify a commitment common to the present options and try another way of supplying its contribution. A first design can perform worse now and still make a later design reachable. Follow the transitions from each start. Which intermediate forms meet the conditions for exploration, and which meet the conditions for service? Check what has to keep working during the move and what it costs to get there (`C.40.JF`). Compare reachable results on the terms the user needs. Reject a first design that violates a binding condition. Where a lower initial score is allowed, check what the design would make possible before discarding it.
7. Retain QL only when the remaining cue identifies a contextual-model obstruction under :4 and changes the admissible inference or action.

When the readings use different comparison frames or lack an agreed basis for a joint comparison, check whether the contextual obstruction in §4 remains. Use the applicable construction method for missing options and `C.11` to choose among eligible options and assess the decision.

The last column locates a possible remaining modeling question. Apply the :4 activation test to it; an ordinary probe effect, missing comparison or export loss alone is insufficient.

| If the question under repair is mainly... | First FPF pattern | Remaining question to examine |
| --- | --- | --- |
| Choice, comparison, or question order | `C.26.1` §4.4.1 to interpret observations in different orders, `C.11` to choose among available options | incompatible probes, order effects, non-shared comparison frames, or no declared admissible joint comparison route change the choice-state reading. |
| Boundary interaction or interface reading | Use the subject pattern selected by step 4 above. In particular, use `A.6.C` only when recovered contract, SLA, protocol, or agreement-like wording bundles several contract-side claims, and use `A.6.B` only for L/A/D/E boundary-package classification. | the probe or interaction changes the represented state, export validity, or viability decision. |
| Bridge between exact local senses or publication/export | `F.9`; `E.24.PUB`; `E.17` or `E.17.EFP` only for the separately current multi-view or explanation-faithfulness question | one named probe/export obstruction survives the exact Bridge, publication, representation, and loss account and changes the admitted receiving use. |
| Work enactment or coordinated behavior | `A.15` for Work and `C.26.2` for a claim about how an identified collective system acted, with `A.10` for evidence use and `B.3` for a named assurance claim | coordinated work evidences a low-recoverability distributed-state reading not faithfully exportable as one representation. |
| Measurement, metric, score, or dashboard | `C.16`, `A.10`, `B.3` | the measurement regime, publication act, or operational use functions as a probe interaction that updates the represented state. |
| Viability or quality bundle | `C.25` for quality, `C.26.3` for viability, `A.3.3`, `A.6` or `A.15` for the underlying dynamics, boundary or Work | envelope regulation depends on probe, boundary condition, actuator, export, or coarsened state representation. |
| Candidate generation or option-menu suspicion | `B.5.2` for explanations, `C.40` for varying candidates, `C.18` for what was generated or kept, `C.19` for search policy, `A.19` for the space of possibilities | the frame still affects which options can be distinguished or compared, and the contextual obstruction in §4 changes the inference or action. |
| Representation shortcut | CSC, RT, ordinary abstraction, representation learning, POMDP, search-space pruning | the shortcut depends on contextual probability, incompatible probes, instrument-like update, open-information-system update rule, probe-frame, or export-admissibility cue, or lossy state export. |

#### C.26:4.3 - Escalation by evidence or authority demand

| Claim-use class | Use | Required basis |
| --- | --- | --- |
| Ordinary FPF pattern | QL is not needed. | Use the ordinary FPF pattern plainly. |
| QL-lite note | Local diagnosis, model note, or worked recognition. | Supply the short note and, for a quality ascription or model claim, its one-line identity/use boundary. |
| Reusable pattern prose | A pattern, example, or neighboring note will repeat the move. | Preserve the assumptions, explanation and limits needed to recover it. Add typed fields, source support or anti-cases only for a further unresolved use question; reuse alone does not require them. |
| Decision or assurance use | A receiving decision relies on model adequacy or another conclusion not established by a conditional explanation. | Supply the comparison, evidence and applicable subject account needed by that conclusion under :12b; reuse adequate support and retain relevant loss limits. |
| Ontology or physical claim | A physical substrate, new ontology, or empirical superiority is asserted. | This pattern does not support the claim; use a separate physical or empirical support outside this pattern cluster. |

When a conclusion relies on QL model adequacy or advantage, compare the relevant rival explanations. Failure of a simple Bayesian or passive-read model does not establish QL necessity. The following families supply alternatives when they address the same question; a conditional mathematical consequence does not require empirical comparison with every family.

| Rival family | Use first | Keep QL active only when |
| --- | --- | --- |
| Classical Bayesian, nonparametric Bayesian, or ordinary probabilistic update | `C.11`, measurement and evidence patterns, and model-expansion patterns | incompatible sample spaces, contextual probability, order-sensitive query structure, or failure of ordinary total-probability composition remains active. |
| Causal intervention or ordinary world-state change model | `C.28` for causal use; `A.15`, boundary patterns and evidence patterns for their respective claims | A named contextual-model obstruction remains; an intervention also being used as a read is only a question to examine. |
| Performative prediction, strategic response or dashboard-induced behavior | The ordinary behavior and measurement account, with `C.26.1` for an unresolved probe reading | The supported effect leaves a specific obstruction in the needed joint, comparison or representation construction. |
| POMDP, active sensing, active inference or experimental design | The applicable state, observation, action and cost model | Its ordinary account leaves a named obstruction rather than merely partial observability or costly sensing. |
| State abstraction, representation learning, surrogate modeling, sketching or compression | The adequate abstraction or representation account | A specific contextual-model obstruction remains after its mapping, approximation and use conditions are stated. |
| Causal abstraction or approximate causal abstraction | `C.28` when preserving an intervention or causal consequence is the live question | The stated abstraction leaves a further contextual-model obstruction that affects the receiving inference. |

Math reveal sequence:

| Mathematical-formality class | Use | Form |
| --- | --- | --- |
| M0 - no math | Everyday FPF use. | State which inference is at issue, what it assumes about the observations and what the ordinary account settles. In a QL-lite note explain which construction fails under those assumptions and what follows for the intended use. Retain a QL-lite conclusion only on the grounds in §4. |
| M1 - structural sketch | A reader needs to see why ordinary comparison or export fails. | Diagram or table: probes, frames, carriers, export loss, unsupported comparison. |
| M2 - small formal construction | Work a conditional consequence or examine a disputed step on a small model. | A finite-state, matrix or instrument-like construction, with the conclusion and assumptions it establishes. |
| M3 - decision-bearing formal model | A decision relies on a model's adequacy beyond the small conditional construction. | The assumptions, alternatives and validation needed by that decision, with their failure conditions. |
| M4 - formal assurance or research claim | The requested assurance or research conclusion requires a fuller formal account. | The reconstruction, proof or data comparison needed for the named claim, including its assumptions and limitations. |

Use the least formal account that establishes the needed result; a mathematical consequence may require M2 even when it needs no empirical assurance.

Mathematical formality and evidence use are separate choices.

Select the evidence-use class from the question the result must answer. `QLP-0` and `QLP-1` cover recognition and working support. `QLP-2` and `QLP-3` supply the additional comparison or assurance needed by a receiving decision. The classes identify useful contributions; reuse an adequate available account.

Evidence-use class scales by use:

| Level | Use | Required content |
| --- | --- | --- |
| `QLP-0` recognition | Example, teaching case, or local recognition prompt. | Claim, applicable ordinary FPF pattern, suspected obstruction and where the inquiry stops. Illustrate a step the reader may have trouble recognising. To retain a QL conclusion, establish the obstruction and its consequence (§4). |
| `QLP-1` local working use | Local architecture discussion, triage or provisional design reasoning. | The construction and support needed for the bounded result; empirical observations retain their carriers, relevant time and uncertainty. |
| `QLP-2` decision-bearing use | A boundary, export, viability, work or representation decision relies on the result. | The applicable premises, support and use limits; compare serious rivals and recover loss or further subject grounds when that decision depends on them. |
| `QLP-3` assurance use | A named receiving question requires an assurance conclusion about the QL claim, its empirical adequacy or comparative advantage. | Retain the applicable `QLP-2` comparison and use the `A.10` and `B.3` support needed for that conclusion. Add a `C.16` measurement relation or a Bridge/loss account where the conclusion relies on it. Existing adequate support remains usable; state the limits that affect its use. |

#### C.26:4.4 - Recognition case matrix

| Situation to investigate | First applicable pattern | Possible effect to establish before testing for a residual QL obstruction | Where to stop |
| --- | --- | --- | --- |
| Negotiating a proposed boundary | Direct boundary/Work patterns, then `F.9` for exact cross-local-sense interpretation and `C.26.1` only for a surviving probe obstruction | Did the workshop change the recommendation, alignment or local sense it was meant to reveal? | Do not replace DDD or direct relation law with QL; keep exact claim scope, reference scheme, local-sense endpoint, and bridge/export loss visible. |
| Same label in different semantic localities | `F.9`, designation, and direct scope or model-use patterns | An admitted probe or export changes operational state, or the carried expression loses load-bearing local sense. | Same spelling is not same sense and does not establish a Bridge, grounding relation, joint algebra, or subject crossing. |
| Organization acts from a latent decision | `A.15`, `A.10`, `B.3`, `C.26.2` | Which assignments and traces connect the participants’ actions? Did their accounts lose that connection? | Do not infer a group mind or timeless culture. |
| Survey, dashboard, policy, or API read of culture | `C.16`, `A.10`, `F.9`, `C.26.1`, `C.26.2` | Trace the practice from before the first possible effect of the enquiry or display. Check which differences the report would reveal. For example, use incident records to compare who took charge before and after a survey. Could asking about responsibility have prompted action? | Identify the probe, its output and what carried the output. Which state does it support (C.26.1 §4.6)? |
| Service boundary under load | `C.25`, `A.6`, `A.15`, `C.26.3` | Viability depends on changing caching, throttling, routing, staffing, protocol, Bridge, or selected model-use boundary. | Do not reduce viability to one green metric. |
| Choosing an action to obtain an observation | active or embodied inference accounts, C.11.DUA §4.2 for the value of an inquiry and C.26 §4.5 for any loss from a coarser representation | Which observations would the action make possible? What resources would it consume and what could it change before the reading? | Do not call ordinary sensing or active inference quantum-like without a QL cue. |
| Glass memory / hysteresis | `C.26.1`, `C.26.3`, `U.Dynamics` | Prior state constrains current response; state history or retained trace changes admissible reading. | Include dynamics variables only when the claim depends on them. |
| Cell-like service or access analogy | `A.6.P:4.11a`, then only the exact boundary, interaction, Work, viability, repair, or other subject pattern needed by the claim | Cell-like criteria may suggest questions about boundary, controlled exchange, protected invariants, repair, state-continuity, or a resource analogue; they do not make those claims obtain together. | An analogy can suggest what to check. Use QL only if §4 establishes a further obstruction that changes the inference or action. |
| Suspect option menu | `B.5.2`, `C.40`, `C.18`, `C.19`, `A.19` | Current options may be products of the current measurement frame. | Recover what the measurement frame excludes. If needed, vary it and test which options become distinguishable. A QL use also requires the result in §4. |

#### C.26:4.5 - State-representation coarsening card

Use this section when a fuller state representation is too costly or detailed for the work and you need to establish what a coarser representation can still explain or support. Begin with the ordinary account of the reduction. Use the QL lens if the remaining obstruction meets the conditions in section 4.

Use A.6.3.CR for ordinary rewording. For an account of the same subject intended for a narrower use, with controlled loss and a way back to the source, use A.6.3.CSC. For a change of representation language or reasoning medium with the same selected entity, use A.6.3.RT. When comparing a more abstract model with a more concrete one, use B.5.MR §§4.2–4.3 to establish what the concrete model preserves and which alternatives it excludes. Use A.19 for the characteristic space and A.3.3 for dynamics. Add QL only when the obstruction tested in §4 changes an inference or action.

Recover the measured quantity under C.16, its evidence and time window under A.10 and any assurance under B.3. For a transfer between exact local senses use F.9, with F.9.1 only for an optional stance note. For other exports use the applicable subject method. For pruning and missing options use §4.2, step 6. Keep the preserved and lost state distinctions here.

To decide from a coarser reading, identify what detailed states or histories could produce it under the model. If none can, check the reading and the model before using them together. Trace each history through the production and use of the reading to the time of action. If every compatible history then permits the proposed action, the missing detail cannot rule out that action. For a guarantee with later choices, look for one move that keeps completion possible across the histories the performer cannot yet distinguish. At each later choice, bring together all histories the next performer still cannot tell apart and check that one response will work for the group (C.11.DUA §4.1, C.24 §4.1 for a call plan). A shared reading may still leave open which action is best. If one compatible history permits an action and another rules it out, recover what distinguishes them before relying on the reading for that choice. For a decision based on probability or expected value, use the applicable probability model and its evidence.

When the commission is to explain a result, follow the proposed explanation through the histories that the coarser representation treats alike. Different mechanisms can warrant the same immediate action. A common ground for the result may explain it across all those histories. If the recipient needs to know which mechanism operated on this occasion, recover the distinguishing relation or report the alternatives the evidence still supports.

Where the use requires a more detailed account, preserve the following distinctions.

| Question | What to establish |
| --- | --- |
| What did we replace and how? | Identify the fuller model, traces, measurement scheme or dynamics, the reduced representation and the map between them. A projection, rough-set approximation, finite aggregation and low-bit implementation may each discard different information. |
| What must the recipient still be able to do? | Derive the required distinctions, accuracy and grounds from the explanation, comparison or action. |
| What did we lose? | Compare actual losses of precision, uncertainty, traceability, compatibility, causal or cross-context relations against that need. Identify which uses still work and which claims, audits or actions lose support. |
| Why trust the shortcut? | Give the model, observation, experiment or proof. Check whether ordinary abstraction, aggregation, learning, compression or partial observation already accounts for it (§4.3). |
| When do we need more? | Locate the change in use, drift, threshold, dispute or assurance demand that requires the omitted detail. Recover it from the source or re-establish the claim. |

**Can we compute with just the shorter state?** Declaring a temperature to be real-valued still leaves a continuum of values. To try a finite description, choose distinctions the action needs and group states accordingly. For an exact deterministic update, hold the group, time and input fixed. Can the full states in that group lead to different next groups? If so, the proposed inputs cannot determine the next group. Split the group, recover more information or use a bound sufficient for the decision. If the input is available throughout the group and every update is defined and agrees on the next group, use that next group. If availability depends on which state applies, the group alone cannot tell you whether you may use that input. To guarantee the required effect, look for an input that is available and works throughout, or obtain the missing distinction in time. After any further check, repeat the comparison for the states it leaves possible. For a probabilistic update valid from every start, check availability in the same way and compare the distributions over next groups (A.3.3). Check that the operation can be carried out with the available means. Count the cost of obtaining the distinctions, including any change of observation needed to make them visible.

For a linearity claim, identify the operator or equation, its domain and the argument establishing linearity. A proof of the required property can finish that question; any performance advantage needs a separate comparison.

For a comparative speed, cost, compression, stability or tractability claim, identify the baseline and proposed representations or routes, the operation and quantity being compared, and the conditions under which the comparison holds.

Preserve the meaning of the compared quantity and any resource or cost basis it uses, such as execution time, memory use, measurement or coordination effort, energy use, risk, cognitive load or privacy loss.

Supply the mathematical or empirical grounds for the claimed difference. Explain and support a mechanism when it forms part of the claim.

Retain any actual loss or error that matters to the comparison or intended use, with the applicable budget and use limits. Compare other serious alternatives and state return conditions when they can change the conclusion or decision. Reuse an adequate existing account.

If the shortcut carries a transition-speed, stabilization or control claim, supply the dynamics distinctions on which that claim relies:

| Dynamics field | Question |
| --- | --- |
| Rate or acceleration | Which transition, inference, recovery, sensing, routing, or stabilization rate matters? |
| Inertia | What makes the represented state, work routine, boundary condition, or model slow to change? |
| Damping or resistance | What absorbs, slows, filters, or resists the transition? |
| Effort or actuator capacity | Which action, probe, resource, or authority relation can change the transition fast enough? |
| Evidence | Which trace, model, experiment, or operational observation supports the dynamic reading? |

#### C.26:4.6 - What can reversing two questions predict?

If the first question can change the answer to the second, a single table of fixed answers may fail (C.26.1 §4.4.1). An ordinary model can draw the first answer, remember the question and answer, then draw the next answer according to that history. With unrestricted conditional probabilities it can fit any two such ordered tables. **Which observation could show that a more specific account is wrong?**

**Change from counts on the same cases to probabilities.** Consider two consecutive binary questions A and B. Use the same initial state or mixture for either order. Keep the questions and their coding fixed, with no intervening information or evolution. In the [projective model of Wang and colleagues](https://jbusemey.pages.iu.edu/quantum/PNAS2014.pdf#page=5), each answer projects the state onto its answer subspace, with the usual squared-length probability and normalization. The **QQ equality** predicts the same probability of disagreement in both orders. Individual answer probabilities and the probability of two yeses may change.

To derive it, let P and Q be the orthogonal projectors for yes to A and B respectively. With a unit initial vector, the probability of yes then no is the squared length left after applying P then I−Q. Add the probability of no then yes. The operator whose expectation gives the sum is

    P(I−Q)P + (I−P)Q(I−P) = P + Q − PQ − QP.

Interchanging P and Q leaves it unchanged. Averaging over the same mixture preserves the equality. The calculation needs no physical quantum device. More general instruments can change the update and lose this prediction.

**What if questioning stopped at the first no?** Write a and b for the respective first-yes probabilities in AB and BA, and u and v for the probabilities of two yeses among all starts. If the second answer after a first yes is always known, disagreement in AB lies between a−u and 1−u. The missing contribution comes from the first no, of probability 1−a. Likewise BA gives [b−v, 1−v]. Use this argument for a proposed complete questioning procedure only if continuing after no would preserve the observations you used. Disjoint intervals rule out the equality. Their overlap gives the possible common values under this equality alone. Other requirements of the model can restrict them further.

For a proposed common disagreement probability `s`, the missing probability of no then yes in BA must be `s − (b − v)`. Among those answering no to B first, the predicted share answering yes to A is therefore `(s − b + v)/(1 − b)` if `b < 1`. Apply the formula at both ends of the overlap to retain the entire range. When B always receives yes first, BA already supplies its disagreement probability and there is no such group to question.

**Would a respondent give the same answer again?** Two accounts can agree on every pair and on the QQ equality. Keep the same initial preparation, questions and projective update for a third question. Consider ABA and BAB with **all** answers retained, even after a no. Derive the restrictions on both sequences before deciding whether to ask again. Let eₐ and eᵦ be the probabilities, over all starts in the respective orders, of changing the answer to the repeated question. For any particular pair of answers let x and y be their probabilities in AB and BA. Match answers **by question** when reversing the order. Under these assumptions,

    2(√x − √y)² ≤ eₐ = eᵦ ≤ 2s(1 − s) ≤ 1/2.

Here is how to obtain the test. For a unit starting vector ψ, a change from yes on A to no on A through yes on B has probability equal to the squared length of (I−P)QPψ. Through no on B the vector changes sign, giving the same probability. For the opposite change on A the corresponding vector is PQ(I−P)ψ. These two vectors are orthogonal. Their difference is (QP−PQ)ψ. Adding the four probabilities therefore gives twice its squared length. Exchanging the questions changes only its sign.

For two yeses, √x and √y are the lengths of QPψ and PQψ. Their difference in length cannot exceed the length of the difference. Complementing either projector to test another answer pair changes at most the sign of QP−PQ.

**Use disagreement to tighten the upper bound.** Put R = (P−Q)². This is exactly the operator above whose expectation is s. Put T = P+Q−I. Direct multiplication gives T² = I−R and T(P−Q) = QP−PQ. Thus the squared length of (QP−PQ)ψ is the expectation of (P−Q)(I−R)(P−Q) = R−R². The expectation of R² is at least s² because the squared length of (R−sI)ψ is nonnegative. Double the resulting bound s−s² to obtain the stated upper limit. For a mixture, stack the vectors for its components, each scaled by the square root of its weight. Squared lengths then give the mixture probabilities and the same argument applies.

If only an interval for s is available, use its point closest to 1/2 for the largest possible upper bound. The expression 2s(1 − s) equals 1/2 − 2(s − 1/2)². Compare that bound with every available lower bound **before** seeking another answer. A contradiction rules out this projective account. Overlap need not imply a fit.

**Choose the next observation.** A bound from a single pair can suffice, even when the other pairs were screened out. A pair whose probability changes on reversal requires some failures to repeat under this projective update. An ordinary rule can use the same tables for the first two answers and simply recall the first when asked again. Decide whether to recover an omitted second answer or to observe a third by comparing what these procedures would distinguish (§5.2). If the third question changes expectations from the outset, first establish which earlier probabilities still apply.

For an empirical comparison, first check existing records for comparable starts, order assigned independently of preparation and the answers the test needs. If a further observation can still change the conclusion, arrange comparable fresh starts, assign order independently of preparation and complete the chosen sequences when feasible. Check the effects of the announced procedure, nonresponse and sampling uncertainty before comparing the predicted rates with observations. If continuation would itself change the earlier answers, test the new procedure on its own terms. Agreement leaves other mechanisms possible, including classical instruments (§11.1). Use §12b for reliance on the model and C.28 for a claim about the effect of changing the procedure.

### C.26:5 - Archetypal Grounding

If publishing a measure can change the work it measures, what would justify using it in the next decision? For example, a reliability dashboard says "Ready" after a new readiness metric is published. Before publication, teams treated incidents as local triage. After publication, they change priorities to satisfy the metric, while unmeasured recovery work gets delayed.

The delivery system, teams, dashboard, incident-handling cycle, and release decision form one operational situation. The dashboard is not only a window; it is part of the work ecology because it changes attention, escalation, and behavior.

The ordinary account uses C.16 and A.15 for the metric and changed work, A.10 for evidence use, and B.3 only if the release-assurance question is current. Its useful result is to treat the dashboard as evidence affected by publication and behavior, not as a passive readiness read. No surviving contextual-model obstruction is supplied, so this case returns without QL wording.

A large state-space model is too expensive for triage, so the team uses four typed operational states. Use the direct modeling and state-abstraction method to establish the retained distinctions, loss, bounded use, and reopen trigger. Reduction to four states does not activate C.26; a named residual contextual-model obstruction would be a separate premise.

**What difference does the corrected reading make?**

| False reading | Repair | Consequence for the decision |
| --- | --- | --- |
| Dashboard passively shows release readiness. | The dashboard reports the recorded checks. Examine whether publication also changed how the work was performed or recorded. | Use checks that bear on the release decision. If reporting practices changed, establish which readings remain comparable. |
| Workshop discovered the boundary. | Establish whether the workshop record contains a proposal or a decision by participants authorized to settle the boundary for this use. | An agreement can govern the cases within its scope. To establish earlier use, or the workshop’s effect on practice, examine the relevant work. |
| Service is healthy because latency is green. | The latency reading meets its bound. The service commitment also covers the currency of information shown to customers. | Check that condition before confirming the joint commitment. A verified breach already settles a decision requiring both. |
| Summary preserves architecture state. | Trace a connection the next team needs through the original design and the summary. For a handover, derive who, if anyone, must retry a failed payment and under what conditions from the summary and the rules available to the team. Compare with the duty in the design for each failure covered (§4.5). | Use it where the retained distinctions support the receiving decision; consult or reconstruct omitted detail when that decision depends on it. |

Did the service meet all release checks at the end of week W? The recorded decision to reprioritize work after publication and the work log showing its enactment during W explain the change of priorities (C.16 and A.15). To decide about release, match the timestamped results to the required checks at the required times. One failure settles this joint rule. Confirm a pass when every required condition is supported. Where both verdicts remain possible, look for evidence of the condition that could change the answer.

#### C.26:5.1 - Matching local distributions can still block a joint model

In this constructed mathematical example, a modeler wants to export three specified pair-measurement distributions as one probability distribution over binary variables A, B and C. Only the pair measurements AB, BC and AC are available in the stipulated model. The proposed export requires each repeated variable to have one shared meaning and value across its two pair accounts; this is an explicit assumption of the comparison, not an inference from a repeated label.

The following probabilities are stipulated model inputs, not observed frequencies:

| Pair | 00 | 01 | 10 | 11 |
| --- | ---: | ---: | ---: | ---: |
| AB | 1/8 | 3/8 | 3/8 | 1/8 |
| BC | 1/8 | 3/8 | 3/8 | 1/8 |
| AC | 1/8 | 3/8 | 3/8 | 1/8 |

Each row sums to one. Each variable has probability 1/2 of either value in both accounts where it appears. Every local outcome is possible, so checking only allowed assignments leaves all eight binary triples available. These local checks do not establish a joint probability law.

Use C.29 for the declared mathematical correspondence and C.29.1 for the proposed transfer: projecting the joint distribution onto each pair must recover that row. The missing comparison is whether any such joint distribution exists. This is the probabilistic global-section question in [Abramsky and Brandenburger, §§2.4–3 and 4.3](https://arxiv.org/pdf/1102.0264). A measurement or cross-context meaning claim would separately need its C.16 or F.9 basis.

**Derive the obstruction.** For one binary triple, let D count unequal pairs. If all three values agree, D = 0; otherwise one differs from the other two and D = 2. Every probability distribution on triples therefore has E[D] ≤ 2. The supplied pair accounts instead require

    E[D] = P(A != B) + P(B != C) + P(A != C)
         = 3/4 + 3/4 + 3/4 = 9/4.

Thus no nonnegative joint probability distribution reproduces all three rows under the stated identification. This is a probabilistic no-global-section result; it does not say that no individual triple is locally possible.

**Use the result.** Keep the pair accounts separate and reject the proposed joint export. A statistic needing that joint law remains unsupported. Changing the pair laws, the shared-variable assumption or the requested statistic reopens the comparison; adding a joint table without that change cannot repair it. The construction establishes no observed probe effect, physical quantum realization or empirical adequacy.

**Compare an unobstructed case.** Give each of the six nonconstant triples probability 1/6 and give 000 and 111 probability zero. Every pair then has probabilities (1/6, 1/3, 1/3, 1/6). These revised local laws have the displayed joint model. Pairwise availability alone therefore does not activate C.26.

The first useful result here is the exact obstruction to the live joint-export proposal. Ordinary probability theory or C.29.1 can supply the same argument; use an already adequate argument directly without an extra QL note. The C.26 contribution is this named contextual-model comparison, not a claim that QL is the only or faster way to compute it.

**Agreement on pairs can still leave a choice open.** Now give each of the four answers on each pair probability 1/4. A uniform draw from 000, 011, 101, 110 reproduces every pair. So does a uniform draw from 111, 100, 010, 001. Each pair occurs once in each list. Suppose one action pays one unit for an even number of ones and nothing otherwise. The other pays half a unit for sure. The first list favours the first action, the second list the other. The extreme probabilities for an even count are zero and one. To decide, we could ask how often the count is even, if we can obtain that information without altering the procedure (§4). Recovering the entire law is unnecessary.

#### C.26:5.2 - When would a third question settle more than a second?

Suppose A always gets yes when first. B gets yes half the time when first. The probabilities of two yeses are 1/2 in AB and 1/4 in BA. A fixed pair of answers cannot give both. The projective model can. Start on the yes axis of A and put the yes axis of B at 45 degrees to it in a plane. Each switch then gives the other yes with probability 1/2 after either answer. In AB the disagreement probability is 1/2. In BA the observed yes then no accounts for 1/4. To reach 1/2, no then yes must account for another 1/4. **Among those who first said no to B, half should say yes to A.** A rule that always answers yes to A after that no fits the same screened results and predicts all of them will.

Asking the previously omitted question can distinguish those two predictions. Now let the ordinary rule also give yes to half of that group. It can remember the first answer and give it again on the third question. Even complete two-question tables would leave these accounts tied.

Apply §4.6 to **no on A and yes on B**. In AB this has probability zero because A always gets yes first. In BA its probability is 1/2 − 1/4 = 1/4. Both facts are already available under screening. The lower bound on a change of answer is 2(0 − 1/2)² = 1/2 and the upper bound is 1/2. Under projection, half of all starts in each three-question order must give a change. With faithful recall none will. To test the difference, keep the start comparable and continue to the third question after either answer. An observed sample proportion still needs an uncertainty assessment. A well-supported rate of change below one half would challenge this update rule without choosing between other possible instruments.

**Can we rule out the model before asking again?** In another proposed pair of screened tables let a = 0.92, u = 0.90, b = 0.45 and v = 0.37. AB allows disagreement from 0.02 to 0.10 and BA from 0.08 to 0.63. The QQ equality alone still allows 0.08 to 0.10. But a repeat would have to change with probability at most 2 × 0.10 × 0.90 = 0.18. The two observed probabilities of two yeses require at least 2(√0.90 − √0.37)², about 0.232. No repeat rate can meet both requirements. If these are the exact probabilities for the stated procedure, another question is unnecessary for this rejection (§4.6).

### C.26:6 - Bias-Annotation

This pattern biases authors toward ordinary FPF patterns before QL vocabulary. That bias prevents prestige use of the word `quantum-like` and keeps the mathematical lens focused on its declared representational payoff.

It also biases authors toward minimal admissible outputs. Give the supported conclusion, or identify the premise still in doubt and what it prevents the reader from concluding. A failed attempt to combine local results can leave each local use intact. A coarser account can still suffice for a choice while leaving its explanation open (§4.5).

The pattern may under-admit some mathematically valid QL models when the author cannot explain the practical payoff. That is acceptable for FPF pattern prose: a model that cannot say what it buys the working reader does not yet support this pattern's practical use.

### C.26:7 - Conformance Checklist

| ID | Check |
| --- | --- |
| CC-C26.1 | The text names the ordinary FPF pattern before admitting QL wording. |
| CC-C26.2 | The text names the contextual-model obstruction, its assumptions and its consequence under the :4 activation test; a general probe, frame, export or coarsening effect alone is insufficient. |
| CC-C26.3 | The text states a practical representational payoff. |
| CC-C26.4 | The text states the minimal admissible output. |
| CC-C26.5 | The text states a local stop or neighboring-pattern handoff. |
| CC-C26.Order | For a claimed prediction across orders, identify what is held fixed, what the update implies for an observable outcome and whether selection or missing answers could account for the comparison. |
| CC-C26.6 | The text inherits `QL-NQ` and does not repeat global physical-quantum exclusions as local guidance. |
| CC-C26.7 | A representation shortcut identifies its source, retained and lost distinctions, and the use they support. Add a specific excluded use or return condition where it affects the receiving conclusion, its grounds or the action; a separate card is optional. |
| CC-C26.8 | A comparative speed, cost, compression or tractability claim states a comparable baseline, operation/resource basis, claimed gain, relevant loss/error conditions and support. A linearity claim states the operator or law that is linear; it does not by itself establish a performance advantage. |
| CC-C26.9 | The support matches the receiving claim and reliance described in :12b. A prediction, model-adoption, assurance or comparative-performance conclusion receives its needed account; a conditional explanation reused under the same assumptions retains its sufficient account. |
| CC-C26.12 | The claim's subject and necessary scheme, scope, probe/model and comparison conditions are recoverable. A claimed empirical-grounding relation uses C.2.1's coverage predicate; known nonobtaining and unresolved support are distinguished. Exact identity fields are included when the receiving use consumes them. |
| CC-C26.13 | Any viewpoint use has one `U.ViewpointRef` resolving to exact P; the evaluator, P, and the reference remain distinct. |
| CC-C26.14 | A positive QL use rests on a named contextual-model obstruction under its stated assumptions. An inconclusive examination preserves the unresolved premise; local outputs remain in their own algebras unless a justified comparison route exists. |
| CC-C26.15 | A `BoundedModelUseStructure` is selected independently for a named receiving use, and any subject crossing has its own exact direct governor and occurrence. |
| CC-C26-CAUSAL-EXIT | If the question under repair is intervention, counterfactual comparison, causal effect, causal fairness, causal policy, off-policy causal evaluation, or realizability of counterfactual-rung data, the text redirects the claim or question to `C.28` before retaining QL-lite or QL-NQ. |

### C.26:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Quantum-like as prestige word | The case is only complex, uncertain, nonlinear, discrete or hard to measure. | Use the adequate subject account. A QL use requires the named obstruction, assumptions and consequence under :4. |
| Precautionary suppression | QL wording is rejected because it is unusual without testing the claimed contextual-model obstruction. | Recover the exact claim and apply its ordinary subject patterns. Retain QL-lite only if a named contextual-model obstruction survives and changes the admissible inference or action. If that comparison is unavailable, keep the proposed QL use unresolved; absence of a named ordinary pattern alone does not activate it. |
| Physical overread | The text sounds as if organizations, services, or teams are physically quantum systems. | Cite inherited `QL-NQ`; rewrite the claim as mathematical or representational. |
| Passive dashboard | A metric or score is used as a neutral fact after its publication or operational use changed behavior. | Use measurement and evidence patterns and, if needed, `C.26.1`. |
| Faithful-copy export | A survey, report, API response, or context map is treated as the live state itself. | Use bridge/export loss, `C.26.2`, or ordinary publication patterns. |
| Unsupported property or advantage | A shortcut is called linear, fast, cheaper or compressed without the grounds for the asserted property or comparison. | Establish a linearity claim from the operator, domain and linearity argument. For a comparative advantage, use the baseline, quantity, conditions and support required by :4.5; retain the losses, use limits, alternatives and return conditions relevant to that conclusion. |
| Hidden search problem | The option menu is frame-bound, but the text tries to solve it by naming QL. | Use the applicable search method to construct alternatives; examine a separate contextual-model obstruction only if it changes that work. |
| Cell-like service jump | A service or access bearer is called cell-like because it has a boundary or internal state. | Use `A.6.P:4.11a` to recover the service or access claim. Establish each required boundary, exchange, repair or continuity claim under its own rule. Keep the analogy as a cue where helpful. A QL use needs the separate result in §4. |

Near misses remain ordinary uses unless the separate :4 activation test establishes a contextual-model obstruction.

| Near miss | Why not QL by itself |
| --- | --- |
| Feedback loop | Use dynamics/control to recover the effect on reading, export or comparison before testing a further obstruction. |
| Metric gaming | Publication-induced behavior and its effect on a state reading can remain an ordinary metric/incentive problem. |
| Uncertainty | Ordinary epistemic uncertainty unless an exact probe/model frame, comparison frame, or effective reference scheme changes variable identity or comparison law and one named contextual-model obstruction remains. |
| Complexity | Complexity and a difficult shortcut, export or probe issue do not themselves identify a contextual-model obstruction. |
| Compression | `A.6.3.CSC`, `A.6.3.RT`, modeling, or implementation pattern first; QL only for state-representation residue. |
| DDD bounded-context cue | Direct boundary, local-sense, work, and model-use subject patterns first; the label does not identify a universal object or activate QL. Retain C.26 only when a named probe, order, comparison, or export obstruction changes the admissible inference. |
| Low-bit or quantized implementation | Engineering representation first; not QL because it is "quantized". |
| Collective behavior | `A.15`, distributed cognition, routines and evidence patterns can support a bounded state reading without QL. |

#### C.26:8.1 - Cluster conformance scenarios

Use these as quick applicability tests. The ordinary result, including a result supplied by C.26.1–C.26.3, may be sufficient. Only a further named contextual-model obstruction activates C.26; the scenarios do not establish one merely by mentioning a child pattern.

| Scenario | Expected route | Avoid | Expected output |
| --- | --- | --- | --- |
| Teams prioritize the checks displayed on the readiness dashboard. | Use `C.16` and `A.15` to establish what was measured when. Use `C.26.1` if the interaction affects the intended reading. | Taking a change in the displayed score as proof of greater readiness for release. | Match existing observations to the checks and times specified by the applicable release rule. If a missing result could change the verdict, seek evidence for that check at the relevant time. |
| Workshop "discovers" a boundary but also creates alignment and local meaning. | `A.6` / `A.15` first; `C.26.1` for false pre-probe discovery reading. | Exporting the workshop result as a timeless domain fact. | Record window, participants, carriers, unresolved rivals, and bridge/export limits. |
| API read warms cache and changes later timing. | Recover interface semantics and the sampling/write sequence; use `C.26.1` while the output's interpretation is unresolved. | Treating all timings as observations of the same cache regime. | Retain the supported pre-read or post-read quantity, or name the missing timing premise. |
| Two service health reports use different measurement frames. | `C.16` / `F.9` first; `C.26` only if no admissible shared comparison frame remains. | Averaging the scores as one posterior-looking value. | Name the frame difference and either build an admissible comparison route or stop comparison. |
| Team survey says "aligned", but incident behavior contradicts it. | Recover the observed work and use `C.26.2` for the collective-state question. | Treating survey output as the team state. | State the bounded reading and any serious alternative that changes it. |
| Market "expects" a feature because many actors change behavior. | Identify the bearer or trace population and examine the domain, incentive and evidence account. | Inferring expectation or a collective System from parallel traces alone. | Retain the supported behavior or state claim, distinguishing it from the explanation of the movement. |
| Latency is green while support load and customer promise degrade. | Use C.25 and C.16 for the quality and measurement questions. Use C.26.3 for viability under disturbance. Only a further obstruction under §4 warrants QL. | Calling one green metric viability. | Establish which limits hold or fail. For a proposed response, check what can change in time and at what cost. |
| Summary compresses an architecture decision for executives. | Use an adequate coarsening account; retain QL only for a named residual obstruction. | Assuming the summary retains every decision-relevant distinction. | Use the summary where its contents suffice; recover omitted detail when the receiving decision depends on it. |
| Diagram translates the same system into graph form. | `A.6.3.RT` first; no QL unless incompatible representation, probe, or export cue remains. | Calling any diagram a QL state model. | State how the representation language or the reasoning medium changed and which source content must remain recoverable. |
| Low-bit model approximates expensive simulation. | Modeling, approximation, compression, or implementation pattern first; QL only if the shortcut claim depends on QL state, probe, or frame admissibility. | Treating low-bit or linear form as QL activation. | State the approximation and its relevant loss or error and use limits. If a performance advantage is claimed, supply its comparison under :4.5. |
| Assurance load is raised because a QL explanation is published, reused or written formally. | Identify the receiving conclusion and what support it needs under :12b. | Making a fuller record without resolving a consequential question. | Reuse the adequate account; add only the missing mathematical, empirical or assurance contribution needed for the new use. |
| Author claims QL is faster or better than a classical method. | Supply the named baseline, comparison quantity, conditions and grounds under :4.5. | Accepting superiority rhetoric. | State the supported comparison, or qualify or withdraw the unsupported advantage. |

The ordinary accounts and any supported QL finding can inform design options to test under the subject patterns:

| Problem | Design option to test |
| --- | --- |
| Dashboard changes behavior destructively. | Delay publication, split private and public metrics, add independent sampling, or publish confidence and loss boundaries. |
| Workshop creates alignment but is reported as discovery. | Record pre-workshop hypotheses, post-workshop commitments, and created boundary meaning separately. |
| API read disturbs state. | Try a non-mutating or separate channel, a shadow read or another sampling time. Idempotence under repetition still allows the first read to change the state. |
| Metrics in two contexts are not comparable. | Establish a basis for the particular comparison or leave it open. Check meaning under F.9 where needed and comparability of measurements under C.16. |
| Summary is overused as source. | Recover the omitted distinction needed by the receiving use, or retain the summary when its contents suffice. |
| Viability scalar hides damage. | Build envelope variables and actuators; add a failure-mode sensor. |

#### C.26:8.2 - AI and LLM work-cycle route examples

LLM-mediated work cycles can involve false passive reads, overused summaries, unsupported shared comparison frames and shortcuts without loss limits. The routes below recover the ordinary claim first. A C.26 child can supply its ordinary result; QL still requires the :4 activation test.

| AI case | Route |
| --- | --- |
| LLM summary of an architecture record | `A.6.3.CSC`, `A.6.3.RT`, and `A.10` as applicable; overuse of a summary alone does not activate QL coarsening. |
| Prompted model evaluation changes model or prompt behavior | Use `C.16` and `A.10` for the measurement and its use, `B.3` for any assurance claim. Use `C.26.1` if the prompt could affect which state the output supports. |
| An agent reports what a user asked for or infers a need from the user’s work | Trace the interaction and its evidence through `A.15` and `A.10`. For a request, check its terms under `A.6`. Use `C.26.1` if the interaction could have shaped the request, the work or what the record reveals. To establish an earlier need, check what the user could do and what hindered the work before the interaction. |
| Synthetic personas "represent market state" | A simulation establishes what the model produced. A claim about actual customers needs evidence or a warranted model relation covering that population. An order to hear from particular respondents calls for their own responses. Use `A.10` for evidence use and `B.3` for a named assurance claim. Use `C.26.2` to infer a collective state only where the participants form an identified System. |

### C.26:9 - Consequences

The test can rule out a common law even when the local accounts agree on every shared variable (§4). If several laws fit, compare the answers they permit before seeking more data. For an account that specifies how a question changes the state, derive a prediction on which competing accounts can differ (§4.6). This pattern gives FPF a single place to define QL-lite and the inherited non-quantum boundary. That reduces repeated disclaimers in child patterns and makes ordinary use lighter.

The gain is a better-bounded reading: probe-dependent evidence is not treated as a passive copy, comparison uses a shared frame, and export names what the target use may rely on. Where ordinary patterns already carry the claim, their result finishes the question.

The additional work is to establish any surviving contextual-model obstruction and state the inference or action it changes. Coarsening may make a state description cheaper to use; its declared losses and reopen conditions limit that gain to the intended use.

### C.26:10 - Rationale

The common lens relates a contextual-model obstruction to the inference it constrains. Probe effects, distributed-state evidence and viability envelopes have their own objects and operations in the child patterns. Their ordinary results can stand alone; a surviving obstruction determines when they need the common lens.

The lens earns its use when a named contextual-model obstruction changes the admissible inference or action. The inherited non-quantum boundary keeps that mathematical contribution separate from a physical claim.

Literature supports the modeling move; local evidence supports the local state, export, or probe claim. A source anchor can justify why order effects, contextual probability, instrument-like readings, or open-system modeling are legitimate modeling patterns.

Claims that this dashboard changed this team's state, this workshop changed a boundary, or this export lost the live coordination need their own proof or evidence under `A.10`, `C.16`, `A.15`, `B.3`, and the ordinary pattern for the local claim.

### C.26:11 - SoTA-Echoing

| Pattern claim | Practice source | Pattern implication |
| --- | --- | --- |
| Mathematical objects can be transferred as modeling lenses without claiming the target domain is made of the source-domain stuff. | Wigner on mathematical usefulness, Jaynes on probability as logic of science, and Khrennikov on quantum formalism outside physics. | Treat QL as a math-lens transfer card: explain the useful structure first, then state the inherited boundary. |
| Quantum-like is a mathematical or representational modeling lens, not a physical claim about the modeled system. | Basieva, Khrennikov, and Ozawa on quantum-like modeling in biology with open-system and instrument language. | Retain the distinction between a mathematical representation and a separate physical claim; apply the :4 test to the proposed QL use. |
| Linear information-state dynamics can simplify a selected representation; that mathematical form alone supplies no general computational-speed or empirical-stability comparison. | Basieva, Khrennikov and Ozawa, §8.4, discuss linearity, compression and stabilization in their proposed biological information-state account. | Specify the represented dynamics and establish the mathematical property being used. When a computational-cost or empirical-performance advantage is claimed, supply its comparison under the receiving model using :4.5. |
| Quantum probability is useful where inference is contextual, previous judgments change state, or possibilities interfere, but QL is not automatically the only formal route. | Quantum cognition work, quantum-instrument work, and process-theory cautions about classical instrument alternatives. | Test the specified contextual-model question and compare adequate ordinary alternatives where the receiving use requires it. |
| DDD, microservice, active-inference and measurement accounts can already answer the ordinary subject question. | Domain analysis, measurement-as-action and performative-prediction accounts. | Reuse a sufficient account; retain QL only for a further named contextual-model obstruction. |

#### C.26:11.1 - Selected operational source anchors

The following anchors support the pattern's operational modeling moves.

| Claim | Source family | Practical implication |
| --- | --- | --- |
| Mathematical formalisms can be transferred as modeling lenses without claiming the target domain is made of the source-domain stuff. | [Wigner on mathematical usefulness](https://www.organism.earth/library/document/unreasonable-effectiveness-of-mathematics), [Jaynes on probability as logic](https://openlibrary.org/books/OL22584017M/PROBABILITY_THEORY_THE_LOGIC_OF_SCIENCE), and Khrennikov's quantum-like modeling line. | Treat QL as a math-lens transfer: name the useful structure, the ordinary FPF pattern, and the local stop before any claim requiring additional evidence or authority. |
| Quantum-like open-system and instrument formalisms can model state and probe interaction without physical quantum ontology. | [Basieva, Khrennikov, and Ozawa](https://www.sciencedirect.com/science/article/pii/S0303264720301994) and [arXiv](https://arxiv.org/abs/2010.15573), plus [Khrennikov on open systems](https://www.mdpi.com/1099-4300/25/6/886). | Use the source's instrument or open-system construction when it supplies the needed mathematical contribution under :4; retain `QL-NQ`. |
| Which accounts of order effects can a further question separate? | Adopt [Wang et al. on the QQ equality](https://jbusemey.pages.iu.edu/quantum/PNAS2014.pdf#page=5) for fixed binary projective questions. Adapt [Ozawa and Khrennikov on response replicability](https://arxiv.org/abs/2010.10444) and compare the [classical alternatives in process theories](https://arxiv.org/abs/2604.08604). | A memory rule can fit the two ordered tables. In §4.6 we derive a quantitative constraint on repeating an answer, including what the screened data can already force (§5.2). The extra observation costs a third question. Reopen the comparison if its announcement changes the preparation or the update differs. |
| Which answers should enter a joint test? | Adapt [Dzhafarov and Kujala on distinguishing measurements by content and context](https://arxiv.org/abs/1604.04799). | In §4 test the proposed identification of repeated variables explicitly. A failure in §5.1 rules out that particular common law. With different marginals across contexts first decide what weaker relationship the use requires. A test of identical values alone cannot settle it. |
| Viability and active sensing often mix reading and acting, but ordinary control and measurement patterns remain primary. | [Free-energy and quantum-cognition link](https://www.frontiersin.org/articles/10.3389/fnbot.2022.910161/full), [physiological regulation and FEP](https://www.sciencedirect.com/science/article/pii/S0149763423004281), [active inference behavior](https://www.sciencedirect.com/science/article/pii/S0301051123002612), and [smart-building active inference](https://arxiv.org/abs/2503.18161). | Recover the envelope and observation/action account first; retain QL only for a further named contextual-model obstruction. |
| Boundary and DDD-locality questions are already disciplined by ordinary architecture practice. | [Computational boundary of a self](https://philpapers.org/rec/LEVTCB-3), [Markov blankets of life](https://philarchive.org/rec/KIRTMB), [Azure domain analysis](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis), and [DDD 2025 SLR](https://www.sciencedirect.com/science/article/pii/S0164121225002055). | Apply direct boundary, local-sense, work, model-use, interface, and Bridge subject patterns first. If Markov-blanket wording is present, recover its exact claim and subject pattern; retain C.26 only where a named probe, order, comparison, export, or state-reading obstruction remains load-bearing. |
| Low-bit, tokenized, compressed, geometric, or neural representations may be useful shortcuts without being QL activation. | [1-bit LLMs](https://arxiv.org/abs/2402.17764), [implicit continuity in language models](https://arxiv.org/abs/2504.03933), [emergent quantumness in neural networks](https://arxiv.org/abs/2012.05082), and [covariant gradient descent](https://arxiv.org/abs/2504.05279). | Keep the geometry, compression and implementation claim under its subject account; QL additionally needs the :4 result. |
| Unknown alternatives and regime movement are search/generation problems, not QL claim authority. | [Open-endedness](https://arxiv.org/abs/2406.04268) and [quality-diversity through AI feedback](https://openreview.net/forum?id=owokKCrGYr). | Use search or regime methods to construct alternatives; a suspect frame alone does not establish a QL contribution. |

### C.26:12 - Relations

**C.28 causal-use relation.**

- C.28 governs causal-use question, causality-ladder rung, causal estimand, identification, counterfactual sampling realizability, causal evidence support basis, causal-use verdict, causal fairness, causal policy, and causal method parity.
- This pattern keeps residual quantum-like probe, frame, order, export, or coarsening discipline after ordinary causal-use explanation has been tried.
- Non-admissible use: intervention, causal effect, causal fairness, causal policy, counterfactual comparison, causal method parity, or counterfactual-rung-data realizability do not activate quantum-like modeling by themselves.
- Exit: when the question under repair is causal, cite `C.28` before retaining QL-lite or QL-NQ.

**C.27 temporal-claim relation.**

- C.27 may flag: ordinary state/rate/rate-change, effort-window, rhythm, braking, coasting, or intervention-timing claims before any quantum-like cue is considered.
- This pattern keeps: residual quantum-like probe, frame, order, export, or coarsening discipline.
- Non-admissible use: discreteness, finite differences, typed states, state-space reduction, tokenization, dashboards, probes, measurement plans, speed words, rhythm words, or Dyn2 words do not activate quantum-like modeling by themselves.
- Boundary: use C.27 and ordinary FPF patterns first; use §4 to test any remaining probe, frame, order, export or coarsening question. Retain QL only for an obstruction that changes an inference or action.

**Other relations.**

- Builds on: `E.8`, `E.9`, `C.11`, `C.16`, `C.25`, `A.6`, `A.6.P`, `F.9`, `E.24.PUB`, `E.17`, `E.17.EFP`, `A.15`, `A.10`, `B.3`, `A.3`, `C.18`, `C.19`, `A.19`.
- Constrains: QL wording in `C.26.1`, `C.26.2`, and `C.26.3`.
- Carries: state-representation coarsening as a card inside `C.26:4.5`, not as a separate pattern.
- Does not cover: physical quantum claims, a generic probe ontology, a generic state ontology, a service/cell pattern, or a field-like synchronization pattern.
- Name boundary: `Quantum-Like Modeling Lens` is a pattern label for a modeling lens and modeling discipline.

### C.26:12b - C.29 mathematical-lens use relation

> `C.26` is a C.29-compatible specialization for quantum-like modeling. Use its pre-filled adequacy profile for the inference at issue. Explain how the model represents the relevant relations, such as the order of operations, the effect of a probe on later answers or the probabilities under each condition of observation. Identify what follows under the assumptions, what the observations support where relevant and which distinctions the mapping omits. The canonical stop condition `QL-NQ` rules out inferring a physical quantum ontology from that mapping.
>
> A QL-lite note retains its lightweight use. Apply C.29:4.4's reliance rule when more is needed: a conditional comparison or reusable explanation within the same assumptions may stay small; reliance as an adequate phenomenon model for prediction, a consequential decision, model adoption, benchmark/assurance input, Bridge-dependent use or transfer to further cases needs the full applicable account.
>
> Reuse the supplied C.26 profile and adequate existing validation rather than filling a blank FullCard.

### C.26:End
