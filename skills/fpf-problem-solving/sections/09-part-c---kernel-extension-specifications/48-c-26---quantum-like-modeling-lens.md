## C.26 - Quantum-Like Modeling Lens

> **Type:** Architectural pattern
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.26:1 - Problem frame

FPF already has local patterns for decisions, boundaries, bridges, work, measurement, search, and quality bundles. Some architecture cases break when those patterns are applied as if every read, question, dashboard, workshop, bridge, or simplified representation were a passive view of a stable state.

Use this pattern to examine a possible contextual-model obstruction that the ordinary subject account does not yet settle and that could change the inference or action.

Retain a QL use only when a named obstruction is established under stated assumptions—for example, failure of a proposed joint probability law, incompatible probe algebra or an order-sensitive instrument result. A label, diagram, ordinary locality or model plurality does not establish that result. The claim is relative to the specified construction and use; it is not proof that every non-QL treatment must fail.

**What goes wrong if missed.** A dashboard, workshop, metric, bridge, export, or coarsened model is treated as a passive faithful readout even when the probe, frame, publication, or representation shortcut changes what can be inferred.

**What this buys.** The user keeps the ordinary FPF pattern in charge and adds the minimum quantum-like lens needed to prevent that representational mistake.

**Identify the claim before the lens.** Name its subject and the interpretation, scope, probe/model frame and comparison conditions on which it depends. Recover an exact C.2.1 episteme or `U.ClaimScope` when the receiving use consumes that identity. For an empirical-grounding claim, test the exact covered claims and direct mappings under C.2.1:4.3; known absence and an unresolved grounding assertion remain different.

If a viewpoint matters, record one `U.ViewpointRef` that resolves to the `U.Viewpoint` episteme P.

When a particular dated evaluation Work is claimed, recover the actual performer System through A.13 and let A.15.1 independently admit the dated Work with its enacted Method.

Cite the same obtaining A.13 assignment occurrence, its declared species, and F.6 only when the receiving use consumes precise assignment-bound attribution. Name a non-performing participant by its evaluation relation and position. Keep these neighboring values separate from the QL-use fields.

In FPF, `quantum-like` names a detached mathematical and representational lens, not a physical claim about the target. It is comparable in use to probability, calculus, optimization, or state-space modeling. A QL-lite note can supply a small recognition or conditional comparison. Choose additional mathematical or empirical support from what the receiving use needs the claim to establish, following :12b.

| Working view | Value |
| --- | --- |
| Primary reader | Architect, method author, steward, or manager deciding whether QL wording improves a concrete FPF representation. |
| Primary EntityOfConcern | A local use of quantum-like mathematical language in pattern prose or work guidance. |
| Admissible move | Admit, select another applicable pattern body, narrow, or escalate the QL wording by ordinary FPF pattern, QL cue, payoff, minimal admissible output, and local stop. |
| Outside work | Physical quantum claims, general ontology, ordinary uncertainty/complexity, ordinary DDD locality, ordinary compression, and search/regime generation. |
| What changes in practice | The writer identifies the representational mistake that the lens prevents. |

Ordinary modeling questions that can expose a QL need are listed below. C.26.1–C.26.3 also supply independently useful ordinary accounts of probe effects, distributed-state evidence and viability envelopes. Using one of those accounts does not activate QL; the lens requires the residual obstruction stated above.

| Modeling question | Practical gain |
| --- | --- |
| Probe-aware design | Design a workshop, dashboard, API read, survey, readiness check, or metric publication as a state-shaping interaction when it is not only a readout. |
| Comparison-frame discipline | Notice earlier that two options, scores, or judgments cannot be compared in one frame without a bridge, coupling, or declared joint-comparison route. |
| Export limits | Prevent false cross-context substitution: a carried value, report, or label may not export the same state for the intended use. |
| Low-recoverability distributed-state reading | Talk about team, organization, market, or service-mesh behavior without reducing the state to one report. |
| Envelope-first viability | Move from "which single metric wins?" to a viability envelope with variables, sensors, actuators, costs, and failure modes. |
| Admissible coarsening use | Use a cheaper state representation when it helps, while keeping source, loss, admissible use, non-admissible use, and reopen condition visible. |

Plain glosses:
- `quantum-like`: a detached mathematical or representational lens, not a claim about what the target is made of.
- `probe`: an operation that both produces an output and may change the represented state or admissible use of the output.
- `frame`: the exact probe frame, measurement frame, comparison frame, or model frame selected by its subject pattern; the effective reference scheme remains a separate part of the claim-use account.
- `state`: the represented condition relevant to the current decision.
- `state update`: a typed update claim. When load-bearing, name the kind of update: system change, work change, epistemic reading update, carrier update, emitted-output update, formal model update, or update-law change.
- `context`: when locality may matter, recover the exact claim scope, reference scheme, local-sense endpoint, selected model-use structure, qualification window, viewpoint relation, or direct subject relation that the sentence needs.
- `export`: a carried representation whose use may lose timing, coordination, system-role or participation relations, use conditions, confidence, or relation structure.
- `coarsening`: an intentionally cheaper state representation with declared loss and reopen conditions.

Phrase hygiene:

| Risky phrase | Better FPF phrase |
| --- | --- |
| Dashboard changed the state. | Name the reported measure and its time. If publication changed how the work was done, identify the change and how it was established. |
| Metric acted as observer. | Measurement/publication regime functioned as a probe interaction. |
| Organization knows. | Coordinated work traces support a low-recoverability state reading over a declared collective bearer. |
| Market is entangled with product team. | Market participants and the product team respond to each other; identify the observed responses and the model used to relate them. |
| Boundary collapsed after workshop. | State which boundary participants agreed to use, or which practice changed and how the change was established. |
| State cannot be copied. | No faithful-enough export supports the named receiving use under its effective reference scheme and declared loss. |
| Same metric in two contexts. | Same-named results under independently recovered measurement and comparison frames; compare only through an admitted joint-comparison route. |
| Quantum-like service health. | Viability-envelope reading affected by probe, export, or coarsening cue. |

Example style:

| Style | Example |
| --- | --- |
| Bad | The team's quantum-like distributed state collapsed after the readiness dashboard observation. |
| Better | A snapshot captured before publication shows which checks had passed at that time. After publication the team gave priority to the displayed checks. |
| Best | Use the dated snapshot for the checks it records. If release also depends on later work or on a condition the display omits, recover evidence for that condition under `A.15`, `C.16` or `B.3`. Use `C.26.1` if sampling or publication leaves the reading in doubt. |

Read these terms by the distinctions the model needs.

| Term | What to preserve in use |
| --- | --- |
| Probe | An interaction that elicits a reading. Measuring an existing quantity and inserting a physical sensor are two possible cases. |
| State reading | A claim about the state inferred under the stated conditions. |
| Frame | Say what governs the comparison, probe or model. A reference to the surrounding context alone leaves this open. |
| Instrument | The operation that produces a reading may be carried out with a physical device. Identify what the operation does. |
| Distributed state | Give the observations and the distributed-state reading they support. A new entity requires its own grounds. |
| Faithful-enough export | State which properties the receiving use needs the transfer to preserve and which losses it permits. |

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
3. State the proposed inference: for example, reading pre-probe state from an output, combining local probabilities, exporting a state claim or using a coarsened representation. Identify the premise that is unsupported or contested.
4. Use the available observations, procedures or formal objects to test that premise. The ordinary subject method may settle it. For a joint-probability question, compare local outcomes, their overlap marginals and the conditions of the proposed common law; :5.1 gives a finite construction and impossibility argument. For a probe effect, use C.26.1's procedure-and-timing reconstruction; for another formal obstruction, use its stated definition and argument.
5. Return the supported result: an adequate ordinary account, an unresolved premise, or a named obstruction and its consequence. A QL-lite note can carry the last result in ordinary prose; the vocabulary alone supplies no argument.
7. Identify what the result will be used to establish. Add the applicable account when prediction, model adoption, comparative performance, assurance or another relied-on conclusion needs it. A reusable conditional explanation within the same assumptions can remain small; apply :12b and reuse adequate existing support.

C.26 ordinary output: produce one of these, then stop or select the neighboring applicable pattern body:

- an adequate ordinary account without QL;
- the exact unresolved premise that prevents the requested inference;
- a QL-lite explanation of a supported obstruction and its bounded consequence;
- a C.26 child result, which may stand without QL;
- further mathematical, empirical or assurance work only when its contribution is needed by the receiving claim.

Keep the entry cost proportional to the use. A QL situation does not begin with a full record.

| Working view | Use it when | Ordinary output |
| --- | --- | --- |
| Recognition note | A concrete probe, frame or export question could change the receiving answer. | A short explanation of that question and the useful next action; a cue alone does not establish QL activation. |
| Decision-bearing account | The QL reading changes a boundary, bridge, work, measurement, viability or representation decision. | The premises, construction, support and use limits needed by that decision; add carrier, time, rival or further-route details only when they affect it. |
| Assurance account | A receiving question needs a justified prediction, model-adequacy, comparative-performance or other assurance conclusion that the current explanation does not support. | The mathematical argument, observations, measurement relation, comparison or assurance result needed for that claim. Reuse adequate existing contributions; select the remaining subject work. |

The everyday pattern move is a small recognition note plus a bounded action. Add a decision-bearing or assurance account when its receiving use requires one.

Choose detail by the receiving question:

| Receiving question | Useful account |
| --- | --- |
| Recognize a possible probe, frame or export mistake | A short explanation of the cue and the action it changes. |
| Derive or reuse a conditional consequence | The assumptions, construction and comparison needed to recover that consequence. |
| Predict behavior or adopt a model for a consequential use | The model-adequacy account required by :12b for that use, using existing validation where adequate. |
| Claim an advantage over an alternative | A comparable baseline, result quality, cost and mathematical or empirical support for the stated advantage. |
| Establish a mathematical property | The definitions, assumptions, argument and limits needed for the mathematical claim. Empirical premises require their own support when the use consumes them. |
| Answer an assurance question | The applicable `B.3` and `A.10` contributions, and `C.16` when a measurement relation is needed. |

Apply the same selection when writing, checking or reusing a pattern. The role of the reader does not determine the form or amount of support. Use `C.11.DUA` when deciding whether additional work can improve the receiving decision enough to justify its cost.

Checking discipline:

| Checking failure | Repair |
| --- | --- |
| "QL word appeared, escalate to assurance." | Ask what claim and evidence demand are being made. |
| "This sounds metaphorical, remove it." | Ask what representational mistake the wording prevents. |
| "Use ordinary FPF only." | Name the ordinary FPF pattern that carries the residual claim. |
| "No quantum-like unless mathematically formalized." | Allow QL-lite when it prevents local false reading and no formal claim is made. |
| "Everything with feedback is QL." | Apply `C.16`, `C.25`, or `A.15` first to ordinary feedback, control, and metric-gaming cases. |

Cluster maxim: retain the support adequate for the receiving question. Add assurance work when a consequential unresolved premise requires it; reuse, publication or a formal notation alone does not change what has to be established.

Use a cited pattern for the contribution needed by the claim you are making. A citation to `C.26` opens the lens only for the residual contextual-model obstruction. `C.26.1`, `C.26.2` and `C.26.3` can instead supply their ordinary probe, evidence or envelope result without QL. The citing pattern's action guidance remains primary; neither citation requires every field or every child pattern.

**Model-use structure and crossing boundary.** Select a `BoundedModelUseStructure` only when the organization of one exact model episteme, admitted model-use holons, obtaining applicability/use/coherence relations, applied constraints, invariants, and one named receiving use changes the decision. Compare two such structures only after each is independently selected on that basis. Assert a subject crossing only when an exact direct governor makes one direction-sensitive crossing occurrence obtain among those exact structures. When the direct governor is absent, return the missing-governor blocker.

QL boundary selection:

| Gate question | Applicable FPF pattern |
| --- | --- |
| Is this ordinary boundary, interface, API, or protocol ambiguity? | `A.6` and the direct boundary or interface pattern. |
| Is this ordinary Bridge between exact local senses, publication/export, substitution, or declared loss? | `F.9`, publication, representation, and loss-accounting patterns. |
| Is this ordinary measurement, metric gaming, scale, coordinate, or noise? | `C.16`. |
| Is this ordinary evidence, provenance, method, or carrier issue? | `A.10` and, when assurance-bearing, `B.3`. |
| Is this ordinary work, routine, incentive, alignment, or authority issue? | `A.15` and neighboring work/authority patterns. |
| Is this ordinary quality-bundle, viability, feedback, or dynamics tuning? | `C.25`, `U.Dynamics`, and measurement or work patterns. |
| Is this ordinary representation transition or controlled coarsening? | `A.6.3.RT`, `A.6.3.CSC`, and ordinary representation patterns. |
| After the ordinary subject patterns, does one named contextual-model obstruction such as no-global-section, incompatible probe algebra, or order-sensitive instrument behavior still change the admissible inference or action? | Use `C.26` or the relevant `C.26.*` child with the minimum sufficient field set; otherwise omit QL wording. |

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

Examples of the decision difference to recover, whether the ordinary account is sufficient or a residual QL obstruction remains:

| False reading | Repair | Decision diff |
| --- | --- | --- |
| Dashboard passively shows release readiness. | The dashboard reports the recorded checks. Examine whether publication also changed how the work was performed or recorded. | Use checks that bear on the release decision. If reporting practices changed, establish which readings remain comparable. |
| Workshop discovered the boundary. | Establish whether the workshop record contains a proposal or a decision by participants authorized to settle the boundary for this use. | An agreement can govern the cases within its scope. To establish earlier use, or the workshop’s effect on practice, examine the relevant work. |
| Service is healthy because latency is green. | The latency reading meets its bound. The service commitment also covers the currency of information shown to customers. | Check that condition before confirming the joint commitment. A verified breach already settles a decision requiring both. |
| Summary preserves architecture state. | The summary omits distinctions from the source. | Use it where the retained distinctions support the receiving decision; consult or reconstruct omitted detail when that decision depends on it. |

Minimum ordinary-pattern return from the QL activation test:

```text
Ordinary patterns: C.16 + A.15.
Disposition: no QL wording. The stated facts establish a performative metric effect; no contextual-model obstruction surviving those ordinary patterns is established.
Claim: Did DeliverySystem-12 meet all required release checks at the end of W?
Probe effect: In this constructed case the team recorded its decision to reprioritize work in response to the published dashboard. Its work log shows that change taking effect during W.
Decision: Match the timestamped results to the required checks and their times. One established failure answers the question for this joint rule. Report a pass when every required check is supported at the required time. If the existing evidence still permits either verdict, recover evidence for the condition that could change it.
Stop: The recorded decision and its enactment explain the change in work priorities.
```

The changed priorities can be assessed under the work and measurement patterns. Reopen C.26 when a named contextual-model obstruction survives that account and changes a conclusion or action. Existing evidence can settle the decision.

Finish with the useful result the receiving question needs. A mathematical consequence or corrected reading may be sufficient. Use `C.11` only when a choice remains.

| Result | Continuation |
| --- | --- |
| Supported bounded reading or consequence | Use it within its established conditions and stop if it answers the receiving question. |
| Action-changing uncertainty | Name the missing premise. Reuse available grounds, or consider a further probe or inquiry when its attainable answer justifies the cost. |
| Another subject question | Use the pattern that supplies the needed operation or criterion. |
| No QL contribution needed | Keep the sufficient ordinary account. |

Retire QL when the residual cue disappears. If `A.6`, `F.9`, `C.16`, `A.10`, `B.3`, `A.15`, `C.25`, `A.6.3.CSC`, `A.6.3.RT`, or another ordinary FPF pattern now carries the claim without a false passive read, false shared frame, false faithful export, unsupported distributed-state reading, or QL-specific coarsening residue, remove QL wording from the active working note or pattern prose.

Retain the lens only when both sides of the activation test support its use. C.26 remains active only when one named contextual-model obstruction survives the ordinary subject patterns and changes an admissible engineering inference or action: for example, a no-global-section result, an incompatible-probe algebra, or an order-sensitive instrument effect.

Bridge loss, feedback, coupling, openness, compression, coarsening, vocabulary, graph shape, and DDD locality are not QL cues by themselves.

Preserve each local result in its own algebra unless an independently admitted joint-comparison route exists; do not assume a global frame or infer a structure crossing from comparison.

Cue families for examining a proposed obstruction. Every row remains subject to the activation test above; the listed effect alone is insufficient.

| Cue family | Question to examine |
| --- | --- |
| Probe, order, or frame | The operation changes the admissible reading of the output, comparison, or represented state. |
| Export or bridge | The export is not faithful enough for the intended use, and ordinary bridge and loss discipline does not fully carry the remaining export/use issue. |
| Distributed-state reading | Coordinated behavior, traces or work support a collective-state reading that a single report may not preserve. Its causal explanation is separate; QL still needs a contextual-model obstruction. |
| Viability envelope | Probe, sensor, actuator, export, boundary condition, or coarsening changes the admissible viability reading. |
| Coarsening | A reduced representation may lose a distinction needed for this use. Establish the loss and its consequence; retain QL only when the separate contextual-model obstruction condition is met. |

Apply both sides of the activation test:

| Positive activation pressure | Negative activation test |
| --- | --- |
| A named obstruction is established under the specified model, probe and receiving-use conditions and changes the inference or action. | General uncertainty, complexity, feedback, distributed work, locality or representation change alone does not establish that obstruction. |

Keep incompatible-probe outputs in their own algebras. A common label or diagram does not supply a joint probability space, comparison relation, grounding relation, or cross-structure occurrence.

Read the observation and its intended use before choosing a more precise formulation. Ordinary FPF methods can settle the following questions:
- For “the metric reported readiness,” identify which check passed. To claim that publication changed behavior, trace the change in the work through which the metric was produced or used.
- "two risk scores disagree" becomes "the two scores may come from non-shared comparison frames with no declared admissible joint comparison route";
- For “the workshop discovered the split,” identify what participants recorded or agreed. Attribute a change to the order of questions only when the procedure and evidence support that effect.
- "the team knows" becomes a bounded claim about the coordinated work evidenced, with its relevant interpretation limits;
- "this smaller model is enough" becomes a claim that its retained distinctions suffice for the named use, with any actual loss and limit stated.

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

1. Measurement, metric, scale, method, evidence, or assurance load goes first to measurement and evidence patterns: `C.16`, `A.10`, or `B.3`.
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
5. Quality, viability, feedback, or control-tuning question goes first to quality, dynamics, and measurement patterns: `C.25`, `U.Dynamics`, and `C.16`.
6. If an option seems to be missing, ask whether anyone could construct it, whether the search produced it and what excluded it. Use `B.5.2` for competing explanations and `C.40` to change available material and test a variant. Use `C.18` for evidence of which options were produced or retained and `C.19` for how to divide effort among live options. For a plateau or a change of basin, check the coordinates and state predicates under `A.19`.
7. Retain QL only when the remaining cue identifies a contextual-model obstruction under :4 and changes the admissible inference or action.

When the readings use different comparison frames or lack an agreed basis for a joint comparison, check whether the contextual obstruction in §4 remains. Use the applicable construction method for missing options and `C.11` to choose among eligible options and assess the decision.

The last column locates a possible remaining modeling question. Apply the :4 activation test to it; an ordinary probe effect, missing comparison or export loss alone is insufficient.

| If the question under repair is mainly... | First FPF pattern | Remaining question to examine |
| --- | --- | --- |
| Choice, comparison, or question order | `C.11` | incompatible probes, order effects, non-shared comparison frames, or no declared admissible joint comparison route change the choice-state reading. |
| Boundary interaction or interface reading | Use the subject pattern selected by step 4 above. In particular, use `A.6.C` only when recovered contract, SLA, protocol, or agreement-like wording bundles several contract-side claims, and use `A.6.B` only for L/A/D/E boundary-package classification. | the probe or interaction changes the represented state, export validity, or viability decision. |
| Bridge between exact local senses or publication/export | `F.9`; `E.24.PUB`; `E.17` or `E.17.EFP` only for the separately current multi-view or explanation-faithfulness question | one named probe/export obstruction survives the exact Bridge, publication, representation, and loss account and changes the admitted receiving use. |
| Work enactment or coordinated behavior | `A.15`, with `A.10` / `B.3` for evidence | coordinated work evidences a low-recoverability distributed-state reading not faithfully exportable as one representation. |
| Measurement, metric, score, or dashboard | `C.16`, `A.10`, `B.3` | the measurement regime, publication act, or operational use functions as a probe interaction that updates the represented state. |
| Viability or quality bundle | `C.25`, `U.Dynamics`, `A.6`, `A.15` | envelope regulation depends on probe, boundary condition, actuator, export, or coarsened state representation. |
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
| M0 - no math | Everyday FPF use. | Plain-language QL-lite note: false passive read, output, admissible use, and stop. |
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
| `QLP-0` recognition | Example, teaching case, or local recognition prompt. | Claim, example, ordinary FPF pattern, QL cue, and local stop. |
| `QLP-1` local working use | Local architecture discussion, triage or provisional design reasoning. | The construction and support needed for the bounded result; empirical observations retain their carriers, relevant time and uncertainty. |
| `QLP-2` decision-bearing use | A boundary, export, viability, work or representation decision relies on the result. | The applicable premises, support and use limits; compare serious rivals and recover loss or further subject grounds when that decision depends on them. |
| `QLP-3` assurance use | A named receiving question requires an assurance conclusion about the QL claim, its empirical adequacy or comparative advantage. | Retain the applicable `QLP-2` comparison and use the `A.10` and `B.3` support needed for that conclusion. Add a `C.16` measurement relation or a Bridge/loss account where the conclusion relies on it. Existing adequate support remains usable; state the limits that affect its use. |

#### C.26:4.4 - Recognition case matrix

| Case | First applicable pattern body | QL cue to test | Local stop |
| --- | --- | --- | --- |
| Domain workshop changes the split | Direct boundary/Work patterns, then `F.9` for exact cross-local-sense interpretation and `C.26.1` only for a surviving probe obstruction | The workshop is both evidence and intervention; question order or facilitation frame changes the recommendation, team alignment, or exact local sense. | Do not replace DDD or direct relation law with QL; keep exact claim scope, reference scheme, local-sense endpoint, and bridge/export loss visible. |
| Same label in different semantic localities | `F.9`, designation, and direct scope or model-use patterns | An admitted probe or export changes operational state, or the carried expression loses load-bearing local sense. | Same spelling is not same sense and does not establish a Bridge, grounding relation, joint algebra, or subject crossing. |
| Organization acts from a latent decision | `A.15`, `A.10`, `B.3`, `C.26.2` | Coordinated Work under exact system-role assignments, records, commitments, traces, and routines evidence a low-recoverability state no participant faithfully reports. | Do not infer a group mind or timeless culture. |
| Survey, dashboard, policy, or API read of culture | `C.16`, `A.10`, `F.9`, `C.26.1`, `C.26.2` | The probe may change the state it evidences, and the export may lose load-bearing structure. | Treat the output as carrier/probe, not as the state itself. |
| Service boundary under load | `C.25`, `A.6`, `A.15`, `C.26.3` | Viability depends on changing caching, throttling, routing, staffing, protocol, Bridge, or selected model-use boundary. | Do not reduce viability to one green metric. |
| Moving body or sensor to see the missing face | active or embodied inference accounts, `C.26:4.5` state-representation coarsening card | The system spends energy, time, risk, attention, or coordination to obtain a discriminating observation. | Do not call ordinary sensing or active inference quantum-like without a QL cue. |
| Glass memory / hysteresis | `C.26.1`, `C.26.3`, `U.Dynamics` | Prior state constrains current response; state history or retained trace changes admissible reading. | Include dynamics variables only when the claim depends on them. |
| Cell-like service or access analogy | `A.6.P:4.11a`, then only the exact boundary, interaction, Work, viability, repair, or other subject pattern needed by the claim | Cell-like criteria may suggest questions about boundary, controlled exchange, protected invariants, repair, state-continuity, or a resource analogue; they do not make those claims obtain together. | Retain the analogy only when one recovered direct claim changes the decision and an ordinary subject pattern does not already carry the residual QL issue. |
| Suspect option menu | `B.5.2`, `C.40`, `C.18`, `C.19`, `A.19` | Current options may be products of the current measurement frame. | Recover what the measurement frame excludes. If needed, vary it and test which options become distinguishable. A QL use also requires the result in §4. |

#### C.26:4.5 - State-representation coarsening card

Use this section when a fuller state representation is too costly or detailed for the work and you need to establish what a coarser representation can still explain or support. Begin with the ordinary account of the reduction. Use the QL lens if the remaining obstruction meets the conditions in section 4.

For a shorter rendering of the same claims, use `A.6.3.CSC`. For another way to represent the same selected entity, use `A.6.3.RT`. When comparing a more abstract model with a more concrete one, use `B.5.MR:4.2–4.3` to establish what the concrete model preserves and which alternatives it excludes. `A.19` and `U.Dynamics` govern state and change. Use C.26 when the decision also encounters the contextual-model obstruction tested in section 4.

Question-to-pattern map:

| Main question | First FPF pattern or relation |
| --- | --- |
| Coarsened rendering of source episteme or source publication for narrower use | `A.6.3.CSC` |
| Same-selected-entity representation-language or reasoning-medium transition | `A.6.3.RT` |
| Cross-context equivalence, substitution, projection, export, or loss | `F.9` for an exact SenseCell Bridge and its bounded-use claim; `F.9.1` only for an optional stance note about that claim. Use the subject pattern for other export or loss claims. Keep the lens-specific preserved and lost structure here. |
| Measurement coordinate, scale, score, result, or dashboard reading | `C.16` |
| Evidence carrier, provenance, method, support, or time window | `A.10` |
| Assurance claim, release support, audit, readiness, or compliance use | `B.3` |
| Search-space pruning, option generation, or missing alternatives | `B.5.2` for new explanations, `C.40` for constructing and testing variants, `C.18` for what was generated or kept, `C.19` for treatment of the live pool, `A.19` for the space in which the change is described |
| Named contextual-model obstruction remaining after the applicable ordinary account | `C.26` |

To decide from a coarser reading, identify what detailed states or histories could produce it under the model. If none can, check the reading and the model before using them together. If every compatible history permits the proposed action, the missing detail cannot rule out that action. A shared reading may still leave open which action is best. If one compatible history permits an action and another rules it out, recover what distinguishes them before relying on the reading for that choice. For a decision based on probability or expected value, use the applicable probability model and its evidence.

When the commission is to explain a result, follow the proposed explanation through the histories that the coarser representation treats alike. Different mechanisms can warrant the same immediate action. A common ground for the result may explain it across all those histories. If the recipient needs to know which mechanism operated on this occasion, recover the distinguishing relation or report the alternatives the evidence still supports.

For a bounded coarsening use, start with these questions. An adequate ordinary explanation can answer them without a separate card.

| Mini-entry | Question |
| --- | --- |
| Source | Which fuller state representation, trace set, model, measurement scheme, or dynamics account loses distinctions in the shortcut? |
| Shortcut | What smaller representation will the recipient use, and which explanation, comparison or action must it support? |
| Loss | Which precision, distinction, uncertainty, comparability, traceability, or relation structure is lost? |
| Admissible use | Which requested conclusion, explanation or action does the reduced representation still support, and on what grounds? |
| Return condition, when needed | Which change in premises or receiving use would require recovering omitted detail or re-evaluating the shortcut? |

When the receiving use needs a more detailed account of the shortcut, add the relevant distinctions below to that same explanation.

| Field | Question |
| --- | --- |
| Source representation | Which fuller model, state space, trace set, measurement scheme, probability model, dynamics model, or representation loses distinctions in the shortcut? |
| Coarsened representation | Which typed, symbolic, finite, operator-like, Hilbert-like, rough-set, low-bit, or source-loss-affected representation is used instead? |
| Shortcut mechanism | Which projection, typed-state reduction, finite-dimensional representation, operator-like update, rough-set approximation, state aggregation, compression, or linearization is doing the representational work? |
| Shortcut purpose | What work requires this representation, and what must the recipient be able to establish or do with it? |
| What is lost | Which precision, distinction, uncertainty, compatibility, traceability, causal detail, or cross-context relation is lost? |
| Loss budget | Which distinctions, accuracy and grounds must survive for the commissioned use? |
| Admissible use | For which conclusions, explanations or operations does the shortcut preserve the distinctions and grounds they require? |
| Non-admissible use | For which claims, audits, bridges, comparisons, future actions, or high-stakes decisions does the shortcut lack the required distinctions, source support, or recoverability? |
| Ordinary explanations still active | Which ordinary abstraction, causal abstraction, approximate causal abstraction, state aggregation, representation learning, POMDP simplification, heuristic compression, CSC, RT, or low-bit implementation account remains sufficient if the QL cue is absent? |
| Evidence or formal source | Which model, trace, experiment, source, or formal argument supports the shortcut? |
| Reopen trigger | Which dispute, drift, threshold crossing, failure, audit, bridge demand, or decision change requires consulting the source representation or checking the exact subject assertion under an ordinary FPF pattern? |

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

### C.26:5 - Archetypal Grounding

If publishing a measure can change the work it measures, what would justify using it in the next decision? For example, a reliability dashboard says "Ready" after a new readiness metric is published. Before publication, teams treated incidents as local triage. After publication, they change priorities to satisfy the metric, while unmeasured recovery work gets delayed.

The delivery system, teams, dashboard, incident-handling cycle, and release decision form one operational situation. The dashboard is not only a window; it is part of the work ecology because it changes attention, escalation, and behavior.

The ordinary account uses C.16 and A.15 for the metric and changed work, A.10 for evidence use, and B.3 only if the release-assurance question is current. Its useful result is to treat the dashboard as evidence affected by publication and behavior, not as a passive readiness read. No surviving contextual-model obstruction is supplied, so this case returns without QL wording.

Second ordinary-pattern return: a large state-space model is too expensive for triage, so the team uses four typed operational states. Use the direct modeling and state-abstraction method to establish the retained distinctions, loss, bounded use, and reopen trigger. Reduction to four states does not activate C.26; a named residual contextual-model obstruction would be a separate premise.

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

### C.26:6 - Bias-Annotation

This pattern biases authors toward ordinary FPF patterns before QL vocabulary. That bias prevents prestige use of the word `quantum-like` and keeps the mathematical lens focused on its declared representational payoff.

It also biases authors toward minimal admissible outputs. In ordinary use, the right result is often "apply the neighboring FPF pattern", "do not merge these comparison frames", "mark this dashboard as an instrument", or "return to the source representation if the shortcut fails".

The pattern may under-admit some mathematically valid QL models when the author cannot explain the practical payoff. That is acceptable for FPF pattern prose: a model that cannot say what it buys the working reader does not yet support this pattern's practical use.

### C.26:7 - Conformance Checklist

| ID | Check |
| --- | --- |
| CC-C26.1 | The text names the ordinary FPF pattern before admitting QL wording. |
| CC-C26.2 | The text names the contextual-model obstruction, its assumptions and its consequence under the :4 activation test; a general probe, frame, export or coarsening effect alone is insufficient. |
| CC-C26.3 | The text states a practical representational payoff. |
| CC-C26.4 | The text states the minimal admissible output. |
| CC-C26.5 | The text states a local stop or neighboring-pattern handoff. |
| CC-C26.6 | The text inherits `QL-NQ` and does not repeat global physical-quantum exclusions as local guidance. |
| CC-C26.7 | A representation shortcut identifies its source, retained and lost distinctions, and the use they support. Add a specific excluded use or return condition where it changes the receiving action; a separate card is optional. |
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
| Cell-like service jump | A service or access bearer is called cell-like because it has a boundary or internal state. | Use `A.6.P:4.11a` to recover only the boundary, controlled-exchange, state, viability, behavior, coupling, resource, invariant, repair, or continuity claim the current decision needs, then use that claim's subject pattern. Do not assemble the possibilities as one service bundle. Retain the analogy only for a residual QL issue that changes the decision. |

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
| Teams prioritize the checks displayed on the readiness dashboard. | Use `C.16` and `A.15` to establish what was measured when. Use `C.26.1` if the interaction affects the intended reading. | Taking a change in the displayed score as proof that the release condition improved. | Use existing evidence for the conditions it covers. Recover another observation when the release depends on an unresolved condition. |
| Workshop "discovers" a boundary but also creates alignment and local meaning. | `A.6` / `A.15` first; `C.26.1` for false pre-probe discovery reading. | Exporting the workshop result as a timeless domain fact. | Record window, participants, carriers, unresolved rivals, and bridge/export limits. |
| API read warms cache and changes later timing. | Recover interface semantics and the sampling/write sequence; use `C.26.1` while the output's interpretation is unresolved. | Treating all timings as observations of the same cache regime. | Retain the supported pre-read or post-read quantity, or name the missing timing premise. |
| Two service health reports use different measurement frames. | `C.16` / `F.9` first; `C.26` only if no admissible shared comparison frame remains. | Averaging the scores as one posterior-looking value. | Name the frame difference and either build an admissible comparison route or stop comparison. |
| Team survey says "aligned", but incident behavior contradicts it. | Recover the observed work and use `C.26.2` for the collective-state question. | Treating survey output as the team state. | State the bounded reading and any serious alternative that changes it. |
| Market "expects" a feature because many actors change behavior. | Identify the bearer or trace population and examine the domain, incentive and evidence account. | Inferring expectation or a collective System from parallel traces alone. | Retain the supported behavior or state claim, distinguishing it from the explanation of the movement. |
| Latency is green while support load and customer promise degrade. | `C.25` / `C.16` first; `C.26.3` for multi-characteristic envelope regulation under disturbance when a candidate intervention, boundary condition, adaptation cost, or failure mode matters. Retain `C.26` / QL only when the residual contextual-model obstruction condition holds. | Calling one green metric viability. | Add envelope variables, actuators, costs, and failure mode. |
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
| API read disturbs state. | Add non-mutating read, shadow read, sampling window, idempotence declaration, or separate observation channel. |
| Metrics in two contexts are not comparable. | Build a bridge or coupling record or stop comparison. |
| Summary is overused as source. | Recover the omitted distinction needed by the receiving use, or retain the summary when its contents suffice. |
| Viability scalar hides damage. | Build envelope variables and actuators; add a failure-mode sensor. |

#### C.26:8.2 - AI and LLM work-cycle route examples

LLM-mediated work cycles can involve false passive reads, overused summaries, unsupported shared comparison frames and shortcuts without loss limits. The routes below recover the ordinary claim first. A C.26 child can supply its ordinary result; QL still requires the :4 activation test.

| AI case | Route |
| --- | --- |
| LLM summary of an architecture record | `A.6.3.CSC`, `A.6.3.RT`, and `A.10` as applicable; overuse of a summary alone does not activate QL coarsening. |
| Prompted model evaluation changes model or prompt behavior | `C.16` / `B.3` first; `C.26.1` only if the eval output is treated as a passive model-state read. |
| Agent work cycle "discovers" requirements | `A.15` / `A.10` / `A.6` first; `C.26.1` only if the interaction created the requirement framing. |
| Synthetic personas "represent market state" | A simulation establishes what the model produced. A claim about actual customers needs evidence or a warranted model relation covering that population. An order to hear from particular respondents calls for their own responses. Use `A.10` or `B.3` for the evidential use and `C.26.2` where a bounded, low-recoverability state reading is at issue. |

### C.26:9 - Consequences

This pattern gives FPF a single place to define QL-lite and the inherited non-quantum boundary. That reduces repeated disclaimers in child patterns and makes ordinary use lighter.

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
| Question order, contextual judgment, and instrument-like operations are practical cues, but not automatic proof that QL is necessary. | [Quantum instruments for question-order effects](https://www.sciencedirect.com/science/article/pii/S0022249620301152), [Quantum Cognition](https://www.annualreviews.org/content/journals/10.1146/annurev-psych-033020-123501), and [process-theory non-exclusivity](https://arxiv.org/abs/2604.08604). | Use order or frame effects to locate the question, then establish the specific obstruction and consequence; retain adequate classical instrument, Bayesian, causal or measurement accounts. |
| Same-content-looking measurements under different probe or measurement frames should not be silently treated as the same random variable or as jointly distributed. | [Contextuality-by-Default](https://www.sciencedirect.com/science/article/abs/pii/S0022249616300207). | Use C.26 only when the exact frames change variable identity, joint availability, or admissible comparison and a named obstruction survives ordinary measurement and Bridge patterns; otherwise keep those ordinary subject patterns. |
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
- Boundary: use C.27 and ordinary FPF patterns first; use C.26 only where residual probe, frame, order, export, or coarsening cue remains after those relations are named.

**Other relations.**

- Builds on: `E.8`, `E.9`, `C.11`, `C.16`, `C.25`, `A.6`, `A.6.P`, `F.9`, `E.24.PUB`, `E.17`, `E.17.EFP`, `A.15`, `A.10`, `B.3`, `A.3`, `C.18`, `C.19`, `A.19`.
- Constrains: QL wording in `C.26.1`, `C.26.2`, and `C.26.3`.
- Carries: state-representation coarsening as a card inside `C.26:4.5`, not as a separate pattern.
- Does not cover: physical quantum claims, a generic probe ontology, a generic state ontology, a service/cell pattern, or a field-like synchronization pattern.
- Name boundary: `Quantum-Like Modeling Lens` is a pattern label for a modeling lens and modeling discipline.

### C.26:12b - C.29 mathematical-lens use relation

> `C.26` is a C.29-compatible specialization for quantum-like modeling. It carries a pre-filled adequacy profile: preserved structure includes order, probe and contextual-probability effects when supported; loss names distinctions omitted by the selected mapping; physical quantum ontology is not implied by that mapping; the canonical stop condition remains `QL-NQ`.
>
> A QL-lite note retains its lightweight use. Apply C.29:4.4's reliance rule when more is needed: a conditional comparison or reusable explanation within the same assumptions may stay small; reliance as an adequate phenomenon model for prediction, a consequential decision, model adoption, benchmark/assurance input, Bridge-dependent use or transfer to further cases needs the full applicable account.
>
> Reuse the supplied C.26 profile and adequate existing validation rather than filling a blank FullCard.

### C.26:End
