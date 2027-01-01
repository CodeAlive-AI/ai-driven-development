## C.26.1 - Probe-Coupled Boundary Interaction

> Type: Architectural pattern
> Status: Stable
> Normativity: Normative unless marked informative

### C.26.1:1 - Problem frame

Use this pattern when a boundary read, meeting, metric, API read, dashboard, workshop, survey or message is used as evidence of state, and a possible effect of that interaction on the reported state could affect what you can conclude or decide. Recover which state the output supports before deciding whether the read is passive, probe-coupled, or unresolved.

The useful move is to recover what the interaction read, what it changed and which state its output can support. That ordinary result can finish the use. Add QL only under the separate C.26 activation test.

If reversing two checks seems to change the result, begin with the cases that actually reached each check (§4.4.1).

| Working surface | Value |
| --- | --- |
| Primary reader | Architect, platform lead, domain modeler, or manager judging a boundary read, workshop, dashboard, metric, API read, or bridge result. |
| Boundary interaction under concern | A boundary interaction being used as evidence, export, comparison, or decision input. |
| Boundary-interaction decision use | Establish which state and time the output supports, correct a false passive-read or lossless-transfer inference, and redesign or use a neighboring method when needed. |
| Outside work | Ordinary message passing, causal intervention, API semantics or Bridge loss whose output interpretation is already adequate for the receiving use. |
| What changes in practice | The team traces how and when the output was produced and retains only the state claim that the procedure and evidence support. |

Plain glosses:
- `passive read`: treating a workshop, metric, dashboard, API read, survey, or message as if it only reports state.
- `probe-coupled`: the interaction affects the state or meaning of the output in a way that matters to the intended reading.
- `coupling channel`: the concrete workshop, metric, message, API, dashboard, meeting, bridge, or event stream through which the effect travels.
- `export loss`: what the carried output cannot faithfully carry into another context or decision.

### C.26.1:2 - Problem

Architecture work often treats boundary interactions as passive. A dashboard "shows readiness". A workshop "discovers the context map". An API read "returns state". A meeting "collects alignment". A message "transfers a decision".

Sometimes that is good enough. Sometimes it is false for the current decision. Check whether the interaction changed behaviour, timing, meaning or which cases entered the record before relying on it (§4.4).

When the false passive reading survives, the team may keep the wrong boundary, trust the wrong export, combine incomparable outputs, or redesign the system around an artifact that partly created what it reports.

### C.26.1:3 - Forces

| Force | Tension |
| --- | --- |
| Boundary discipline vs probe sensitivity | `A.6` and `F.9` already govern boundaries and bridges; this pattern adds only a probe-coupled reading of the state-changing or export-changing interaction. |
| Intervention vs readout | An action can intentionally change the world. This pattern examines what its output establishes about the state before, during or after that action; QL needs the additional C.26 activation condition. |
| Lean use vs evidence-support class | A short explanation can support local recognition. A release, audit or measurement claim needs the evidence and subject account on which that use relies. |
| Coupling words vs relation tokens | Words such as coupling, interaction, and export can remain local explanatory wording. A reusable name under `F.18` designates an already settled relation; use `A.6.P` when the relation or participants remain unclear. |

### C.26.1:4 - Solution

Examine how the interaction produced the output and whether its effects matter to the state claim being used. A supported passive reading can finish the inquiry. A supported probe effect calls for a qualified reading; insufficient information leaves that interpretation unresolved.

A probe-coupled interaction may be useful and intentionally state-shaping. Its output may still report a pre-probe quantity accurately. The relevant question is which quantity was read, at what point in the interaction, and how the result is used.

*Identify the subject and the time the claim concerns. Reconstruct the interaction from its first possible effect through sampling to delivery. Keep the histories that could produce the observed record. Use what holds across them and seek a distinguishing trace for any further conclusion (§4.4).*

Start from the ordinary boundary, bridge, work, measurement or viability account. Identify the boundary or interface and any direct relation crossed or queried under its own pattern. Use §4.6 for the observable, procedure, instrument, channel, output and evidence carrier.

Where the interpretation depends on it, distinguish a change to the system or its work from a change in interpretation, carrier, emitted result, formal model or update law. Recover the pre-probe hypothesis, state at sampling and subsequent effects (§4.4). Look for changes in traces, labels, timing, priorities, decisions or exported meanings that would distinguish the live accounts. Include memory, hysteresis or frame dependence where they affect the reading. State what remains inferred, approximate or disputed.

This can be a short explanation. For a further use add the support it needs (§4.9). Consider a less disruptive probe or a more faithful transfer where that could improve the finding or decision (§4.2). A QL claim also needs the particular obstruction under C.26 §4.

#### C.26.1:4.1 - Activation boundary

Use this pattern while a possible state-changing interaction leaves an unresolved question about the interpretation of its output. A positive probe-coupled claim needs grounds for the relevant effect; suspicion alone does not establish it.

A meeting that changes attention may still accurately report a fact observed before discussion. A mutating API operation can return the old or the new value according to its interface semantics. Identify that timing and meaning before treating either output as a false passive read.

Performative-prediction analysis can explain behavior changed by a deployed prediction, score or metric. Use that account directly, with `C.16` for measurement, `A.10` for source recovery and bounded reliance, and `B.3` for a named assurance claim. C.26.1 can connect the supported probe effect to the corrected use of its output without QL; use it only while that question remains unresolved.

#### C.26.1:4.2 - Finish conditions

Give the supported interpretation or the gap. A change of procedure or further inquiry may also be warranted.

| Result | Meaning |
| --- | --- |
| Supported passive or time-qualified read | The procedure and evidence support the stated quantity at the stated time, including when a later probe effect leaves that reading intact. |
| Unresolved interpretation | Name the missing operation, timing or effect premise and restrict only the conclusion that depends on it. |
| Keep boundary, mark probe-coupled | The boundary remains, but the output is interpreted with its supported probe effect. |
| Redesign probe/order/frame | If a change could supply the reading with less distortion, compare it with using existing evidence under §4.4, step 5. |
| Redesign bridge/export | Preserve the state, timing and use conditions lost by the attempted export; state confidence or a return-to-source condition when the receiving use needs it. |
| Reconsider the boundary arrangement | If a corrected reading changes what you think the work needs or what each arrangement could supply, compare what the affected arrangements would let the participants do in that use. Check separately whether any agreement has changed. Establish any change actually made from the work that put it into effect. |
| Apply `F.9` | Only bridge and loss remain live. |
| Apply `C.16` | The probe is a standard measurement with declared scale, method, evidence, and result. |
| Apply `A.15` | The question concerns work enactment rather than probe-coupled reading. |
| Apply `C.26.3` | Viability-envelope regulation is primary. |

#### C.26.1:4.3 - What did the inquiry change about the division of work?

Use the [workshop in §5](49-c-26-1---probe-coupled-boundary-interaction.md#c2615---archetypal-grounding) to see why an accurate final map can leave a question about earlier practice open.

**What did the inquiry itself settle?** Start with an action that depends on the boundary. For each participant recover who could decide, which local distinctions the action used and what crossed the boundary. Work back to the first proposal or question that could have changed the answer. Recover what each participant could do and what each actually did before that point. Include decisions a service could already make under its own rule.

Compare the earlier work with the proposed division, the agreement in force and its later use. A map can record an agreement made while drawing it. Check who could bind whom and for which decisions. To establish earlier agreement look for earlier grounds. To establish a change in the work follow the first affected decision through to its consequences.

Before carrying a term across the boundary, compare the actions that its local meanings permit. Which cases treated alike in the export must the recipient still distinguish? Recover their correspondence in F.9. If the distinction has disappeared, restrict the use, restore it or change the proposed arrangement. The evidence about an inquiry can change a design choice without conferring authority to make it (§5).

**Did the trial make the split work?** A bounded context sets the scope of a domain model. Where is the first decision one service makes using a reply from another? Could they still work together if the teams deployed their changes independently? What did the test harness tell the receiver before it acted? It might identify the sender’s version. In operation a log may identify it only later, when someone investigates [which reply the service used](50-c-26-2---enacted-distributed-state-evidence.md#c262431---did-the-next-participant-use-the-result).

Follow a request through the [versions that could be in use together](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia41---what-will-participants-rely-on-during-the-change). Include replies still in transit during a change. At the decision, take all the cases the receiver cannot distinguish, allowing for what it knows locally and for a reply that may never arrive. Which responses would meet the commitment in every one of those cases? If none would, could the sender convey the missing distinction in time, make the decision instead or change what it supplies? If there is a common response, can we [combine the choices](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or45---who-needs-to-learn-the-difference) across the services? Cover [every change the teams are free to make](77-c-31-ia---group-changes-for-independent-adoption.md#c31ia45---can-we-make-the-switches-we-have-promised), including changes in combination. Compare the freedom gained with what it costs to maintain compatibility. If the teams must coordinate the switch, which changes have to go together?

#### C.26.1:4.4 - Boundary interaction under concern and operational sequence

The boundary interaction under concern is used as evidence, export, comparison input or architecture decision input. Identify the concrete operation, any instrument or channel it uses, and the output being interpreted.

The useful result is a supported reading of that output, a corrected use, or the unresolved premise. A redesign is a further result only when it is needed and justified.

Operational sequence:

1. State the quantity or condition needed for the finding or decision, its bearer and relevant time. Locate the output in the procedure, interface description, question sequence or available trace.
2. Reconstruct the order of operations that can affect that quantity: notice of the proposed check, preparation, sampling or questioning, state changes, output construction and later use. Read interface contracts, query definitions, timestamps, question wording or observed actions for those steps. Keep an unavailable step explicit rather than filling it with an assumed passive read.
3. Trace how the operation could affect the reported quantity, including changes to the subject, the participants’ actions and the production or selection of records. Establish the effect with evidence about the mechanism or a supported causal comparison (C.28.CM). Sequence alone leaves the cause open.
4. Determine whether the output concerns the state before, during or after that effect. Compare the intended interpretation with the procedure and observations. An operation that changes later state does not automatically invalidate an earlier reading. Distinguish an actual change in the subject from a changed label, carrier or interpretation. If the performer could anticipate the check, work back to the first difference in what they expected. A record made before questioning can already reflect an announced review. For the effect of asking, compare procedures from that earlier point ([C.28.CM §4.6.2](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm462---what-if-asking-changes-the-answer)).
5. Retain the effects, export losses, order, memory or frame conditions that matter for this use. Seek an existing trace or procedural fact that distinguishes material alternatives. For an optional comparison or probe, weigh the attainable gain against the cost (C.11.DUA §4.2). Meet any separate measurement or reporting obligation. If the distinction remains open, state its consequence.
6. Return the supported reading and choose any needed continuation: qualify the output, redesign the probe or export, change the boundary arrangement, or use the subject method for the remaining question. A sufficient reading finishes here.

Locate the sampling interval relative to any change the operation could cause. For an earlier value, check whether it was sampled then and the reading survived delivery. A later reading can also help. Start with each possible earlier condition, apply the changes and the sampling rule, and retain the histories consistent with all the evidence. If no history fits, revisit the evidence and assumptions (C.16.IR §4.4). Otherwise check the requested claim across the surviving histories. The evidence determines an earlier value exactly when all surviving histories agree on it. Where the recipient needs to use it, show how they can recover it in time. With a short finite list they can take the value from any surviving history. For an inverse calculation or sufficient bound see [C.16.IR §4.3](29-c-16-ir---determine-what-a-measurement-indication-can-resolv.md#c16ir43---obtain-values-or-bounds-without-losing-alternatives). A coarser claim may be settled even when that value varies. If the change and sampling can overlap, compare the readings possible under each allowable order. Can the receiver still draw the same conclusion? Obtain the missing timing or restrict the claim if the conclusion depends on it (§5.1).

##### C.26.1:4.4.1 - Why did reversing the checks change the results?

**Follow one case from entry to use of its result.** Who fixed the order and stopping rule, who implemented them and which rule actually ran? Start with the cases offered, including those screened out. Distinguish a check never made, a missing record and a recorded failure. Compare the readings with the report under the same case identifiers, units, cutoffs and times. A change of grouping, a retry counted twice or a lost link may explain the difference.

**Try selection alone.** Suppose each case has a fixed pass or fail on A and on B. In either order only passes continue and every such case gets a second result. In a common intake of `n > 0` cases let `a` pass A, `b` pass B and `k` pass both. For the whole intake the success proportion stays `k/n`. With A first, B now tests `a` cases and its pass proportion when `a > 0` is `k/a` instead of `b/n`. Reverse the roles to obtain the load and rate for A. Compare each operation with itself, including what work it receives.

The two second stations test different properties on different groups. A difference between their pass rates can arise even with fixed answers. To decide whether reversal is feasible, use the **numbers reaching** the stations and the work required there. To assess an effect on results, follow what happens to the same cases on the same test (§5.2).

**Can fixed answers explain the record?** Compare AB and BA on the same n distinct cases, once per order, with equivalent starting conditions. Establish how the initial state was restored or reproduced, including any memory of the first run. Use the same test meanings, with accurate recording and no other losses. Let a and b count first passes in AB and BA respectively. Let u and v count passes on both in those same runs.

With case identities, intersect the two sets of first passes. Each set of double passes must equal that intersection. This also suffices for compatibility. Assign each case its two observed first answers and check the second answers they predict.

With only totals and no other restrictions on pairing, fixed answers fit exactly when

    u = v = k,     max(0, a + b − n) ≤ k ≤ min(a, b).

Indeed the four groups passing both, A alone, B alone and neither must have sizes k, a−k, b−k and n−a−b+k. Nonnegative whole sizes construct a fit. Agreement of the double-pass counts alone leaves the lower bound untested.

**How many cases must conflict even after the links are lost?** Count a case once if its two records disagree on any check observed in both. With the same coverage and unrestricted pairing, the least possible count is

    max(abs(u − v), a + b − n − min(u, v)).

Pair as many double passes as possible. They agree only with double passes, giving min(u,v) agreements. Among records without a double pass, each compatible pair needs at least one first failure. Two records of pass then fail in opposite orders conflict on both answers. Match each pass followed by failure with an opposite first failure as far as possible, then pair spare first failures with each other. This covers the smaller remaining side or exhausts all first failures. It gives min(n−u, n−v, 2n−a−b) further agreements. Subtract both agreement counts from n. The calculation uses four tallies and the intake size.

If some links survive, this remains a lower bound. Where only permitted pairs and one-to-one matching constrain the links, give a conflicting pair cost one and any other allowed pair cost zero. Minimize the total over complete matches ([SIE.5 §4.1.1](../../dpfs/engineering-dpf-suite/sie/25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together)). Include any constraints on combinations before claiming the minimum is attainable. If no complete match is possible, revisit coverage, identities and recording assumptions.

**What would distinguish two accounts?** With totals alone, the pairing that explains them may differ from the one that occurred. Before discarding links, compute the overlap of the two first-pass sets. Equality of its size with both double-pass counts can still leave open whether the same cases passed. A second-pass set could exchange a member of the overlap for another first passer in that order. If the finding, its required grounds or the next decision needs that identity, compare membership while the links remain available. To test the account against actual work, use the observed links and establish which procedure produced the results. A possible matching alone cannot supply those facts.

If the two counts agree, test whether the observations you can still retain would differ between a selection account and a change in what the second test finds. Preserve enough detail to resolve the intended question. A count may distinguish two specified accounts while leaving open which individual to retest (§5.2).

**Change the stopping rule.** At the first previously untested branch, determine the result **after** the first failure. The reverse order can tell us the second test’s answer when given first. To transfer that answer establish that the failed operation leaves it unchanged. If both preservation and a change still fit, obtain the result in the required state or restrict the conclusion. Check whether announcing continuation would itself change the first result.

If a fixed reading fails, locate the first conflict where links permit. Check preparation, elapsed time, state updates between readings and the actual reporting rule. To separate elapsed time from exposure, compare the second reading with a reading at the same elapsed time after the same preparation with the first operation omitted. A change during the wait can mimic a probe effect. Establish what else is held fixed and how assignment was made before drawing a causal conclusion (C.28.CM §§4.4–4.6). Without reproducible starts, fresh comparable groups can support a rate comparison under its own assumptions. They supply no pairing of individual histories. For a testable restriction on ordered response probabilities and on repeating an answer see [C.26 §4.6](48-c-26---quantum-like-modeling-lens.md#c2646---what-can-reversing-two-questions-predict).

**Before changing the order**, distinguish the decision from its explanation. A breach under the actual rule can settle today's decision (C.25 §19.3). For a guarantee, check what the authorized performer could do after each attainable observation, including silence, in the state the observation leaves (C.24 §4.1, C.26.3 §4.5). If access will end, decide what needs preserving for another developer. Retaining linked first answers may be the last chance to distinguish the accounts. Use C.39.MC §4.4.1 for checks known to leave each other unchanged. When checking can consume what the response needs, [choose the observation and response together](52-c-26-3-or---choose-observations-and-responses-within-a-share.md#c263or43---which-checks-must-we-make).

**Can we change tomorrow's order using only AB?** Suppose the same n cases will return and there is independent reason to rely on fixed answers. Reversing to BA still gives u double passes. But how many cases will reach A? Of the a cases that passed A, exactly u passed B. Among the n−a that failed A, the answer to B is missing. If these are the only constraints, the load on A can be any whole number from u to u+n−a. For a proposed load t in that range, assign t−u of the untested cases a pass on B and the rest a failure.

Compare this range with the number of such checks A can perform in the available window. If cases require different resources, also establish which mix can be handled. If the whole range fits, no further test is needed for that limit. If even u exceeds capacity, the switch cannot fit. Otherwise, if permitted and still feasible, recover B results only for the cases that failed A. After p additional passes and f failures the range is [u+p, u+n−a−f]. Stop the optional checks as soon as the comparison is settled. If the missing tests would change later work, check the continuation before running them.

To **revise a search**, distinguish recounting what was tested from applying another rule to the old queue. At the first different choice, can the successor obtain the skipped input and establish the outcome in the required state? If the new choice alters subsequent proposals, even complete records of old trials may omit the next candidate. Recover the means and authority to generate and test it, or establish what the mechanism implies. A new run can show what happens now. Keep the historical count separate.

#### C.26.1:4.5 - Well-formed probe-coupled boundary state

A positive probe-coupled claim identifies the interaction, the relevant state or output meaning it changes, the grounds for that effect, and the consequence for the intended reading. Include the boundary, instrument, carrier, state history and confidence qualification when they carry that claim. A before/after reconstruction may be partial; do not turn missing information into an asserted change.

A useful result remains incomplete when the receiving use still depends on an unexplained output-producing step, an unsupported effect or a lost condition. State that specific gap. Evidence, command, measurement and semantic correspondence retain their distinct relations when more than one is used.

State which observation still bears on which conclusion or decision and under what operating conditions. Give the time of the state it describes and the change that restricts later use. Mark any further application that needs its own evidence. For a question about prior practice, return to §4.3. For a reversal or a different stopping rule, return to §4.4.1.

#### C.26.1:4.6 - Probe, observable, output, and carrier split

Distinguish what is being read from the method used to read it, the resulting output, and the output carrier.

| Role | Boundary-facing question |
| --- | --- |
| Observable or output dimension | What readiness, status, alignment, failure, response, risk, split, promise, or boundary condition is being read? |
| Probe method | How is the dashboard, API read, workshop order, survey, canary, incident review, event stream, or meeting format used to probe the situation? |
| Measurement / interaction scheme | What timing, threshold, sampling rule, question order, aggregation, publication path, or access path shapes the output? |
| Output or result record | What score, label, context map, API response, survey answer, incident class, readiness status, or bridge field was emitted? |
| State update | What behavior, alignment, meaning, trust, priority, escalation, or timing changed because of the probe? |
| Evidence carrier | Which log, dashboard export, meeting note, trace, decision record, ticket history, context map, or API result carries the output? |

Locate the rule for producing the reading, the instance delivered, any effect of its use on the next observation and the separate rule for deciding. A change to any one of these can require a new comparison (§5.1).

#### C.26.1:4.7 - Reroute and disambiguation guide

Use this guide when a draft says that a boundary, system, team, or service is "coupled", "aligned", "interacting", "measured", "exported", "synchronized", or "read".

| Intended use | Question that changes use | Supported effect | No relevant effect established |
| --- | --- | --- | --- |
| Assess readiness | Did publishing or using the score change the behavior that this output is taken to report? | Qualify the readiness claim using the supported effect and timing. | Use an adequate reporting or measurement account; if the effect remains material and unknown, retain that uncertainty. |
| Recover an earlier boundary | Did discussion change the local meaning, ownership or agreement described by the final map? | Distinguish the resulting arrangement from the pre-workshop arrangement; add `F.9` only for an actual cross-context sense correspondence. | Use the supported domain account, or state which step or effect remains unknown. |
| Read a state through an interface | What value is sampled relative to cache updates, mutations and response construction? | Interpret the output at that point in the sequence; if the needed state cannot be recovered, limit the claim and consider a different way to observe it next time. | Use adequate interface semantics, measurement or freshness grounds; do not infer a pre-state or post-state value from the verb "read" alone. |
| Act on a transmitted decision | Did transmission or reception change the authority, trust, timing or meaning needed by this use? | Qualify the carried claim and use the applicable work or authority method. | Keep the supported transfer; identify any unresolved relation needed by the receiving use. |
| Evaluate a proposed split | Does the evaluation depend on a change caused by the split or by the observation procedure? | If there was a trial, check what it supplied to the services. For an agreement reached during the inquiry, establish when it took effect (§4.3). Use `C.26.3` for the conditions the work must meet and §4.4 for the affected observation. | Use an adequate boundary or quality account, retaining a material unknown where necessary. |

Use the direct relation pattern when the relation and participants are known, `A.6.P` when their meaning remains unclear, and `F.18` when the settled relation needs a reusable name.

#### C.26.1:4.8 - How using an output can change later observations and the choice of predictor

**Did using the output change what we next observe?** To decide whether a probe changed the reported state, look for changes in the work, starting when the probe could first be anticipated (§4.4). Locate any change relative to the probe and receipt of its output. Trace possible responses to what the participants could know then, and check whether the operation itself changed the subject. Compare this account with changes in reporting alone and with independent causes of a change in the work. Recover the evidence that would tell them apart. Compare the interventions and near misses in §5.1.

**What would happen under the rule we are about to use?** If a prediction guides action, trace who sees it, how they can respond and whose outcomes then enter the record. Separate a change in reporting from a change in outcomes. Compare each proposed rule on the cases, responses and conditions that would arise under it. Include changes in who takes part and whose outcomes can be observed. To reuse the old observations, justify the transfer to those conditions. Where comparable outcomes are unavailable, identify which comparison remains open (§5.1).

Which predictors minimise the loss on the distribution produced by the current predictor? The current predictor is performatively stable if it is among them. To predict whether retraining will reproduce the current predictor, establish which data and fitting rule it uses and how it resolves ties. To choose what to deploy, ask instead how each predictor would fare on the distribution **it** would produce. A predictor can be best on its own data even though a different deployment would lead to lower loss. Revisit both questions when access, incentives or the action taken on a prediction changes.

If the ordinary measurement, domain or causal account already answers the question, use it directly. Retain a quantum-like model only when a specified obstruction survives that account and changes what can be inferred or done (C.26 §4).

#### C.26.1:4.9 - Evidence posture for probe-coupled claims

Use the least-committing evidence posture that still supports the intended use.

| Evidence posture | Admissible use | Typical support |
| --- | --- | --- |
| `QLP-0` recognition | Flag a likely probe-coupled situation for local discussion. | Meeting note, dashboard screenshot, issue comment, context-map draft. |
| `QLP-1` local working use | Change a local probe/order/frame, bridge note, or boundary decision in a team setting. | Before/after labels, changed tickets, changed dashboard query, changed escalation path, changed architecture note. |
| `QLP-2` decision-bearing use | Use a probe-coupled reading for a named boundary, probe, export, or other decision whose answer needs more than the current local account. | The rival explanations that could change the finding, its grounds or the action, declared loss and receiving-use limits, and observations or comparisons that this decision consumes; reuse adequate existing contributions. |
| `QLP-3` assurance use | Answer a named assurance question about the probe-coupled claim, its empirical adequacy, or comparative advantage. | The applicable A.10 and B.3 support for that conclusion, with C.16 measurement or a Bridge/loss account only where the conclusion relies on it; retain adequate existing support and its limits. |

Recognition or local working use may remain at `QLP-0` or `QLP-1` when its account is sufficient. Select additional support from the receiving conclusion under C.26:12b; publication, reuse, or formal wording alone does not require escalation or recollection of adequate evidence.

### C.26.1:5 - Archetypal Grounding

A team runs a service-boundary workshop after a series of incidents. The first map says “Payments is separate from Checkout.” During the meeting, participants agree that failure to update a customer's payment status will enter checkout incident triage. The signed decision records the new triage rule. The next week's incident log cites it when two such incidents are redirected.

The meeting record establishes the new agreement. The later log shows two applications. To decide whether earlier incidents of the same kind already went to checkout triage, examine earlier routing records for failures to update payment status. Check when the labels were applied. If old entries were reclassified, look for the original dispatches and acknowledgements before the workshop. Payments can be a separate service while Checkout handles those incidents. Establish the service boundary from the relevant interfaces and responsibilities if the decision requires it. The records leave open whether a different question order would have changed the agreement.

Use the recorded rule for the handoff it governs. If another team will apply it, compare which incidents each team calls a failure to update payment status and whether a difference changes routing. Use `F.9` for a cross-context correspondence when needed.

**Recover what the map omits (§4.3).** In this workshop suppose that comparing recovery paths leads the teams to adopt a new escalation rule. What can a participant infer about their earlier practice?

| Question | Workshop evidence and use |
| --- | --- |
| Case | A product organization considers splitting payment handling out of a checkout bounded context after repeated payment-failure incidents. |
| Ordinary DDD finding | Checkout and Payment use different local meanings for `Order.status`, `PaymentFailure` and `Retryable`. Test the correspondence needed to carry the rule across these meanings under `F.9`. |
| Probe / intervention | The event-storming workshop starts from payment-failure dashboards and asks teams to place incidents by owner, customer impact, and recovery path. |
| Post-probe reading | Product, Support, and Payment start treating payment failure as a customer-risk gate, not only a technical retry condition. |
| Subsequent observations | After agreement, incident labels are reclassified, escalation changes, backlog priority changes, and the dashboard query is rewritten. |
| Export loss | Copying `PaymentFailure = customer risk` into both contexts loses the difference between retryable technical failure, promise breach, and support escalation trigger. |
| Decision output | The agreement supports the new rule. Earlier agreement and the cause of later changes need separate grounds. Recover the separate local senses and their `F.9` correspondence/loss before export. Assess the proposed split and escalation promise under their ordinary design and authority grounds. The probe effect alone does not select or authorize them. |

#### C.26.1:5.1 - Which reading survives the intervention?

Suppose an API request measures a cold-cache response and then fills the cache. The first response time can still support a cold-cache claim. A later response time cannot be used as that same cold-cache observation without further grounds. Recover the cache initialization, write point and measured interval from the procedure or trace. When those are unavailable, the unresolved point is which cache regime the timing represents. If the trace shows the sample was taken before the write and passed unchanged into the response, the response preserves the earlier value (§4.4).

These cases stipulate the effects.

| Case | Supported C.26.1 use | Near miss and neighboring-pattern handoff |
| --- | --- | --- |
| Readiness dashboard | The readiness score changes team behavior: teams stop surfacing borderline failures because the dashboard is watched by release management. The score is probe-coupled evidence, not a passive readiness copy. | If the dashboard only reports a well-defined measure with no behavior-changing or frame-changing effect, use `C.16` and the direct pattern for any evidence claim that is current. |
| API consistency check | The first request warms the cache. A later warm response alone cannot establish the first latency. | If the interface and measured interval already settle that question, use the adequate API and measurement account directly. |
| Survey order | Asking "who owns incidents?" before "which context owns payment failure?" changes the resulting context map and escalation plan. | If different answers merely reveal unresolved meanings, use `F.9` / `A.6.P` first. |
| Event-storming workshop | The workshop produces a map and also changes team alignment, local vocabulary, and backlog priority. | If it only documents known differences, use ordinary DDD and bridge fields. |
| Service split | To learn how Checkout normally handles failures, the team separates Checkout and Payment during a trial. Its routing log then records recovery under the split. To apply that reading to the original service, establish which recovery paths the trial preserved or use evidence from the original arrangement. | A prediction of how a proposed split would affect support load can be assessed under the boundary and quality patterns. |
| Incident metric | Publishing "cache failover is the primary risk" shifts attention, staffing, and reproduction work. | If the metric is only a report of already-carried evidence, use `A.10` for any source-recovery or bounded-reliance question, and `B.3` only for a named assurance claim. |

Establish any effect in your own work from the interaction (§4.4). Use an adequate ordinary explanation directly. Retain QL only for a contextual-model obstruction that survives the ordinary explanation and changes what can be inferred or done (C.26 §4).

**Would a stable score be the best choice (§4.8)?** A course can publish one of two forecasts for the chance that a study group will form. People are more likely to enrol when they expect a group. Suppose on comparable offerings a forecast of 0.3 leads to group formation in 40% of cases and 0.7 in 90%. Score the forecast by its mean squared error against outcomes of zero or one. For this comparison suppose retraining picks a forecast with the least loss at the given frequencies.

* At the current forecast of 0.3 the loss is 0.4 × 0.7² + 0.6 × 0.3² = 0.25. Applying the forecast of 0.7 to these same outcomes gives 0.4 × 0.3² + 0.6 × 0.7² = 0.33. Retraining on these outcomes selects 0.3 again. With formation in half the cases instead, both losses would be 0.29. We would need the tie rule.
* Publishing 0.7 changes the outcomes. Its loss is 0.9 × 0.3² + 0.1 × 0.7² = 0.13. If deployment loss is the criterion, choose 0.7. This conclusion needs the response to publishing 0.7. Rescoring the old records cannot establish it.

#### C.26.1:5.2 - Can the checks change places?

**Selection (§4.4.1).** Of four cases, one passes both tests, one only A and two only B. Under fixed answers and stopping at the first failure, the second station passes one out of two with A first, one out of three with B first. **Compare B with itself.** It passes three out of four when first and one out of two when second. Either order admits one out of four. With B first the second station has to do one more check.

**Could we have promised the switch?** Before trying BA we know only the AB counts. Of two A passes, one passed B. The two A failures might both pass B or both fail it. Reversal could send one to three cases to A. If A has only two places in its new window and tests are harmless, look for a B failure among the two previously untested cases. One such failure settles that the load fits. Finding two passes rules out the move. The stipulated intake gives two passes.

**Was selection the whole story?** Return to the four cases yielding one in four. The totals also fit two cases initially able to pass both, one passing only B and one passing neither, if for one of the first two cases either first test spoils the second. Two cases now pass both *first* tests, against one under the original assignment of fixed answers. If you can link first results only before removing identifiers, count that intersection while you can. One number distinguishes these accounts. Identifying a particular case for retesting needs more. If the linked records show the larger intersection, fixed answers cannot explain the observed double passes. Even without links, some totals would suffice. For instance, with four cases and three first passes each way, one double pass each way is too few. At least two must belong to both sets. Equal totals alone miss this contradiction.

**Change the stopping rule.** Suppose A fails when first. In reverse order B passes and A then fails. Every observed result fits fixed answers. If you now continue after A fails, what will B do? It could still pass, or the failed A could have damaged what B tests. The missing result is B *after that failure*. Obtain it under those conditions or establish it from the mechanism before relying on it. If it is the probability of an answer on fresh starts that matters, [try a comparison that could disprove a particular update](48-c-26---quantum-like-modeling-lens.md#c2652---when-would-a-third-question-settle-more-than-a-second).

### C.26.1:6 - Bias-Annotation

This pattern biases authors toward examining how an interaction affects the interpretation of its output. That bias is useful when dashboards, workshops, surveys, and API reads are treated as if they carry state without changing it.

The pattern also biases authors against overusing QL. When no probe-coupled reading remains, the ordinary questions of intervention, message passing, bridge loss, API semantics, and work enactment stay with their existing FPF patterns.

### C.26.1:7 - Conformance Checklist

| ID | Check |
| --- | --- |
| CC-C26.1.1 | The boundary, role relation, authority relation, bridge, split, or queried system edge is named. |
| CC-C26.1.2 | Identify the probe operation or interaction separately from its Method, instrument/channel and output carrier when those distinctions carry the claim. Quantum-instrument wording remains a modeling analogy unless supported by a formal account. |
| CC-C26.1.3 | Observable, probe method, measurement scheme or interaction scheme, emitted output or result record, update class, and evidence carrier are separated when they carry the claim. |
| CC-C26.1.4 | An ordinary reading can stand alone. A retained QL conclusion identifies a contextual-model obstruction, its assumptions and what changes for the inference or action (C.26 §4). |
| CC-C26.1.5 | The state, timing and output interpretation needed by the receiving use are stated. |
| CC-C26.1.6 | The relevant output-producing sequence is recovered; pre-probe, read-time and post-probe states are distinguished where needed, with missing information preserved. |
| CC-C26.1.7 | A claimed probe effect has support, and material uncertainty is retained. |
| CC-C26.1.8 | State history, memory, path dependence or order/frame sensitivity is stated when load-bearing. |
| CC-C26.1.Order | An explanation by order accounts for selection into the later check, starting conditions and what linking or summarizing the records preserved. |
| CC-C26.1.9 | The result distinguishes a supported passive reading, a supported probe effect and an unresolved interpretation; only the positive effect claim asserts a change caused by the interaction. |
| CC-C26.1.10 | The output meets the applicable finish conditions. |
| CC-C26.1.11 | The decoupling, probe-redesign, order-redesign, frame-redesign, bridge-redesign, or boundary-redesign option is stated when the task calls for a better procedure and it could help. |
| CC-C26.1.12 | The receiving claim retains the evidence and uncertainty qualifications it needs; reuse of an adequate account alone requires no additional posture record. |
| CC-C26.1.13 | Ordinary intervention, bridge, work, measurement, and viability routes are tried before QL wording is retained. |
| CC-C26.1.14 | Coupling or interaction wording becomes a reusable relation name under `F.18` only after the relation and participants are settled under their direct pattern; `A.6.P` is used when their meaning remains unclear. |
| CC-C26.1.15 | The pattern inherits `QL-NQ` from `C.26` instead of restating the inherited boundary as local law. |

### C.26.1:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Symptom | Repair |
| --- | --- | --- |
| Every interaction is QL | Any message, meeting, or API call is called probe-coupled or QL. | Examine a material question about what the interaction's output supports; require grounds for a positive probe effect and the separate C.26 activation test for QL. |
| Causal action mistaken for probe | A deployment or command changes the world, and QL is invoked. | Use intervention or work-governing patterns unless the action is being used as a readout of the state it changes. |
| Bridge loss alone | Export loses local meaning, but no state-changing probe is live. | Use `F.9` with loss notes. |
| Context-word drift | *Context* hides source-local meaning, a selected model-use organization, ClaimScope, a probe frame, or a measurement setup. | Name what *context* denotes here. Retain *bounded context* only when using the established DDD term. |
| Relation token leakage | `coupledBy(...)` appears as if already ratified. | Keep it as local drafting form; recover the relation and participants through `A.6.P` when unclear, and use `F.18` only for a reusable name of the settled relation. |

### C.26.1:9 - Consequences

Reconstructing when an interaction affected the subject lets the reader distinguish evidence about an earlier state from evidence of a change. A conclusion holds across the histories that fit the record, or needs a fact that separates them (§4.4). An agreement reached in a workshop may settle tomorrow’s rule even while earlier practice remains open. A dashboard can support a readiness judgement at sampling while its publication changes the next response.

Dashboards, workshops, surveys, API reads and messages remain useful. A supported probe effect changes only the readings it affects; an unresolved effect limits the dependent conclusion.

### C.26.1:10 - Rationale

An output depends on the operation that produced it. When that operation also changes the represented state, the user must recover which state the output supports before using it in a decision. A supported ordinary account can establish that relation without QL.

Use this account while the interaction leaves a material uncertainty or error in the interpretation of its output. An already adequate subject account is sufficient.

### C.26.1:11 - SoTA-Echoing

| Pattern claim | Practice source | Pattern implication | Adoption stance |
| --- | --- | --- | --- |
| A probe or instrument can produce both an output and a state update; the output alone does not specify the operation. | [Quantum-instrument modeling of question order, response replicability, and QQ-equality](https://www.sciencedirect.com/science/article/pii/S0022249620301152). | In §4.4.1 test selection before inferring an update. Compare the predictions on an omitted or repeated response (C.26 §4.6). | Adapt the instrument/update lesson. |
| Contextual judgment and order effects are common enough to be a practical modeling cue. | [Quantum Cognition](https://www.annualreviews.org/content/journals/10.1146/annurev-psych-033020-123501). | Treat question order, workshop order, and dashboard framing as possible state-shaping operations when their effects could change the interpretation or the decision. | Adopt as a recognition cue. |
| Classical instrument models may explain some sequential-decision data, so QL is useful but not uniquely necessary by default. | [Quantum-like Cognition in Process Theories: An Analysis](https://arxiv.org/abs/2604.08604). | Use ordered histories to fit the two tables and ask what happens on repetition. Recheck which memory and updates the model permits. | Use as non-exclusivity discipline. |
| A prediction, score, or metric can change the target distribution because recipients act on it, without requiring a QL probe reading. | [Perdomo et al., Performative Prediction, Definitions 2.1 and 2.3](https://proceedings.mlr.press/v119/perdomo20a/perdomo20a.pdf#page=3). | In §4.8 distinguish minimising loss on the induced distribution from choosing the best deployment. To repeat an actual fit we also need the selection rule. Choosing what to deploy may require comparing the responses to each policy (§5.1). Reopen if incentives or coverage change. | Adopt as a classical rival path that sharpens when C.26.1 is useful. |
| Boundaries can be modeled by what a system can measure, model, and affect, while mathematical boundary descriptions are not new worldly substances. | [The Computational Boundary of a Self](https://philpapers.org/rec/LEVTCB-3) and [The Markov blankets of life](https://philarchive.org/rec/KIRTMB). | In §§4.3–4.4 recover what the participant can sense or change. A claim of conditional independence needs a specified distribution and evidence of that independence. It cannot by itself establish what the participants agreed. | Adapt for boundary-function discipline. |
| Bounded-context and microservice practice already governs ordinary domain cuts and integration points. | [Use domain analysis to model microservices](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/domain-analysis) and [DDD in software development: a 2025 SLR](https://www.sciencedirect.com/science/article/pii/S0164121225002055). | Use the domain account for meanings and interfaces. In §4.3 distinguish [independent deployment](https://learn.microsoft.com/en-us/azure/architecture/microservices/model/microservice-boundaries) from agreement on meanings. Follow [which API versions a client can use](https://learn.microsoft.com/en-us/azure/architecture/microservices/design/api-design) and what the workshop or trial itself changed. Check also what changed during negotiation of the map itself. Reopen on a newly recovered earlier practice. | Use DDD as baseline; add C.26.1 only for the probe-coupled support load. |

Apply these source contributions:

- start from the ordinary FPF pattern before QL wording;
- show the concrete operation that produced the output;
- show which state the output supports, including any change, loss or unresolved premise that affects the interpretation;
- keep relation wording local; use `A.6.P` for unresolved relation meaning and `F.18` for a reusable name only after the relation is settled under its direct pattern;
- keep source-formalism language as modeling support, not as pattern-body ontology.

### C.26.1:12 - Relations

- Builds on: `C.26`, `A.6`, `A.6.B`, `A.6.P`, `F.9`, `A.15`, `C.16`, `A.10`, `B.3`, `C.25`, `A.1.1`.
- Coordinates with: `C.26.2` when the interpreted output contributes evidence about how parts of a collective acted together; `C.26.3` when the boundary interaction changes a viability envelope.
- Use §4.3 to recover the earlier division of work. For the interpretation of a reading use §4.4. Check whether selection alone can explain different results in different orders (§4.4.1). When a prediction guides action, distinguish stability on the resulting data from performance under another deployment (§4.8). See §5 for the limits of a new agreement as evidence of prior practice, and §§5.1–5.2 for applications of these comparisons.

### C.26.1:End
