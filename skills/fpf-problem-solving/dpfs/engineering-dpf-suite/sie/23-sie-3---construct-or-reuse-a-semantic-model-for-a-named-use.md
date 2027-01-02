## SIE.3 - Construct or Reuse a Semantic Model for a Named Use

> **Type:** Method pattern
> **Status:** Stable
> **Normativity:** Normative method guidance within SIE; examples are constructed and non-normative.
>
> **Primary working result:** a `UseFitSemanticModel@Use`: a reused, extended, or constructed semantic model qualified for the questions and distinctions that its receiving use requires.

### SIE.3:1 - Problem Frame

**Use this when** an integration needs to express a meaning or answer a question and the adequacy of its available models is unsettled. For example, check what a source calls an inspection requirement. Does it specify a property of the feature, prescribe a check, or do both? The receiver may need to distinguish each from what someone actually observed on the configured feature.

Start with the question the model must help answer. Use its required distinctions and any examples needed to identify them. A contract or governing definition may settle the meaning. When local practice leaves open a difference that changes the answer, obtain a distinguishing record or ask a participant who can substantiate which meaning is in use. The first useful result can be confirmation that an existing model is sufficient, with its applicable edition and use conditions.

The object is the semantic model for that use: its concepts, relation meanings, constraints, and relevant commitments. The practical gain is a model whose distinctions can guide correspondence and mapping work. A stronger claim, such as adequacy for additional questions or valid inference in a formal language, needs evidence for those additional conditions.

If the supplied model is qualified for the unchanged use, reuse that result. If the only open question is a correspondence between adequately understood source meanings, use SIE.4. A new integration endpoint alone does not create a model-construction requirement.

### SIE.3:2 - Problem

Available models often look adequate because their terms resemble the receiving question. A field named `inspection` may cover a plan, a limit on a feature, an instruction to inspect it, an actual inspection or its result. Mapping every such field to one class can remove the distinction the receiver needs.

The opposite failure is to construct a larger ontology whenever a model question arises. That incurs design and maintenance work even when an existing model can answer the question. Both failures begin before formalization: the required meaning and its useful boundary have not been established.

### SIE.3:3 - Forces

| Force | Tension |
| --- | --- |
| Reuse | Existing meanings and tools save work, while an unrecognized gap can invalidate the receiving answer. |
| Domain understanding | Participants know their practice, while familiar words can hide different concepts, grains, or temporal commitments. |
| Expressiveness | Richer formalization can support useful inference, while its cost and restrictions may exceed the use. |
| Modularity | An extension can preserve reusable content, while incompatible commitments may require a different model. |
| Maintenance | Consumers need a stable reference, while the domain and its required questions can change. |

### SIE.3:4 - Solution

Select or develop only the semantic content needed for the named use. Qualify it against the required questions and any conditions that distinguish the answers and make its maintained edition accessible to the consumers who will rely on it.

#### SIE.3:4.1 - Pattern-Use Unfolding

1. **State the questions and answer distinctions.** Establish what the recipient needs to determine or decide, about which subject and at what grain or interval. Use the agreed question where it settles these distinctions. Obtain the participant’s own judgement when the commission requires it. Before a model exists, try varying the job, part or time while keeping the available descriptions fixed. Look for a change in the warranted answer, permissible action or its grounds (SIE.1 §4.1). For a proposed model, group cases by what the model and other information available at the time of use let the recipient distinguish. For an exact answer, those states must agree on the answer. To design a guaranteed response, find a permitted action that works throughout that group. If the model must preserve a choice, check that the recipient can identify, justify and carry out each promised option from one preparation made before the choice. A guarantee under a rule that leaves the choice open must cover every permitted continuation. If the action requires presenting evidence, check that the model distinguishes the fact from the evidence the recipient must supply. For successive choices, a guarantee also requires a feasible continuation on the information each participant will have when choosing. For a [target fraction of successes](21-sie-1---bound-the-receiving-use-and-semantic-contract.md#sie151---which-service-should-get-the-query), test the resulting rule across the agreed population. A model can suffice for that target even if it omits a distinction needed for a guarantee. Keep every choice within the permissions that apply in each case. Keep the grounds for any explanation they owe. Two fields can each replace the other while removing both loses the distinction. Restore a needed relation or constraint, then choose an encoding for the resulting model.
2. **Recover the available meanings.** Use the relevant SIE.2 results or directly supplied source meanings. Inspect candidate models' definitions, relations, constraints, examples, edition, access, and maintenance conditions where those can affect the use. Source labels alone cannot settle suitability.
3. **Try sufficient reuse.** Apply the model's definitions, relations and constraints to the questions. Use a discriminating case where its adequacy remains open. When its content and applicable conditions suffice, return that model and the qualification. This completes the Method. Leave an uncovered question explicit if a permitted narrower use can continue.
4. **Locate the gap.** Identify the missing distinction, relation, constraint, or incompatible commitment. Extend a module when the addition can preserve the existing commitments that consumers still use. Construct a different model when reuse or such an extension cannot supply the required content. Keep the reason tied to the gap.
5. **Develop the meaning before encoding it.** Trace a difference the model missed back to the work. Take situations the model leaves indistinguishable. For different answers, a pair can suffice. For a required action, keep the whole group in view if each pair admits an action but none works throughout. Work back from the warranted answers or allowed actions to what they concern and what would establish them. Describe what differs. To propose a relation, keep the roles in that description and vary what fills them (§5.2). State what can fill each role, at what level of detail and for which times. If the answer depends on who or what took part together on one occasion, try changing those combinations while retaining every pair the model records. Could each pair belong to a different occasion? If that changes the answer, preserve the complete relation or a way to trace its participants back to the same occurrence. Check the proposed definitions and constraints across the group. Where candidate meanings still give different answers, use a case that distinguishes them. If the difference turns on a tacit convention, examine a distinguishing case from the practice. An adequate existing account can settle its meaning for that use. Seek the practitioners’ interpretation where the meaning remains open or where their own judgement is commissioned. Obtain the stipulated agreement when adopting a definition requires one. Preserve a source disagreement that affects use. SIE.4 can establish a qualified correspondence between different meanings.
6. **Choose sufficient formalization.** A maintained vocabulary and relation description can be enough for some uses. When exchange, constraints or inference require a formal language, try expressing the needed relation and a consequence the recipient must be able to draw. Compare profiles on whether they can express the difference and support the inference. For a conclusion claimed to follow under every permitted interpretation, establish that at least one interpretation fits and derive the conclusion for all of them under the selected semantics. Read any competing interpretation back in the terms of the work. If it changes the answer, find the missing premise or limit the inference. If the recipient must compute the answer, work back from each result to entries and relations they can actually use. Suppose you can make a finite list of all possible combinations of source contents and observations and calculate the required answer in each case. For one feasible way to obtain the observations together, group the cases by what the recipient can tell in time. If each group gives one answer, you can tabulate that answer against the information available. Check that the recipient can use the table in time. For questions answered by matching rows, try [constructing the query on the available reports](../../../sections/09-part-c---kernel-extension-specifications/108-c-39-sc---track-structural-coordinates-in-reasoning.md#c39sc431---can-i-get-the-answer-by-matching-rows-in-shorter-reports). Check the limits there on source constraints and duplicate rows. Check the properties claimed under that choice as well as the domain cases. Repair or qualify a model that passes an encoding check but answers the domain question incorrectly.
7. **Return a maintained, use-qualified model.** Identify the edition or stable content, covered questions, material limits, and the access and maintenance arrangement its consumers need. Return its meanings to correspondence or mapping work and its cases and qualifications to validation. A missing authoritative definition can leave one question unresolved while independently supported questions finish.

A small model can express these obligations in one short maintained description. When formalizing the model, obtain the assurance the selected language and use require. Formalization does not change which domain question the model must answer.

#### SIE.3:4.2 - Record the Result

| Result position | Content needed by the receiver |
| --- | --- |
| Named use | Questions, expected answer distinctions, and applicable subject, grain, time, or configuration. |
| Selected model | Reused model or developed module, its edition, definitions, relation meanings, and required commitments. |
| Reuse or development decision | The adequacy evidence, or the gap that justified an extension or different model. |
| Qualification | Covered cases, any counterexamples found, limits, unresolved questions, and any selected formal checks. |
| Continued reliance | Access, maintenance responsibility, relied-on source conditions, and change conditions that can reopen the result. |

The result can refer to an existing qualified model instead of reproducing it. Record a reason only where it helps a consumer interpret or rely on the selection.

#### SIE.3:4.3 - What Changes in Practice

The integrator can explain which distinctions the recipient needs the model to preserve. Can the recipient establish the answer or choose a permitted action with what the model and other available information let them distinguish (§4.1)? For guaranteed action, the choice must work across the whole group of cases still indistinguishable at that point. For a target fraction, assess the rule over the agreed population. A mapping author receives the meanings, distinguishing cases and grounds for reusing, extending or replacing the model. Develop only what the available model leaves unsupported.

### SIE.3:5 - Archetypal Grounding

#### SIE.3:5.1 - Reuse for Provider Availability

The receiving interface returns separately attributed provider quantities. Its questions are “How much is on hand now?” and “How much can this provider promise under its reservation and time-horizon rules?”

An available model distinguishes both measures, their provider, unit, observation time, and relevant horizon. The integrator checks the following cases:

| Case | Required model interpretation |
| --- | --- |
| Provider A reports 12 on hand; provider B reports 9 available to promise. | Two qualified quantities with distinct measure meanings. |
| Both values equal 12. | Numerical equality does not remove the difference between the measures. |
| The provider changes the promise horizon. | The horizon remains part of the promise meaning used by the receiver. |

The model represents these cases and has suitable access and maintenance conditions. The completed result references that edition for the two questions. It supplies no common quantity formed by adding the values; that operation would require a separately justified receiving meaning.

#### SIE.3:5.2 - Extend an Inspection Model

In this example the product definition sets limits on a characteristic of feature F in configuration R. The source calls this provision “requirement Q”. Which observations, if any, concern Q for that feature and configuration? The source model describes F and Q but represents no actual observation.

| Model content | Development and case |
| --- | --- |
| Existing feature and requirement | Reuse their qualified definitions and configuration applicability. |
| Observation | Keep the plan with no observation before the inspection. For a performed inspection, represent each observation separately, even on a repeat under that same plan. Distinguish a missing record from evidence that no inspection took place. |
| Observation relation | State which configured feature and applicable requirement it concerns. |
| Unit and time | Express the interpretation required for this observation and question. |
| Counterexamples | A planned inspection is not an observation; an observation of another configuration does not answer this question. |

The domain participants confirm those distinctions and identify any unresolved source-specific interpretation. The module can then supply SIE.4 and SIE.7 with the required meanings. In an AP242/QIF installation, its actual profiles, configuration relations, and inspection meanings must come from the qualified source results; the constructed model above is the working example, not a claim about a particular exchange's conformance.

### SIE.3:6 - Bias-Annotation

| Lens | Likely drift | Repair |
| --- | --- | --- |
| Governance | One participant's preferred vocabulary silently becomes the shared meaning. | Obtain the meanings needed by the receiving use and preserve unresolved authority or source disagreement. |
| Architecture | A platform choice determines the model's concepts. | State the questions and distinctions before selecting formalization or realization. |
| Ontology/Epistemology | A feature limit, an instruction to inspect, a plan, an observation and a result collapse because they share a label. | Keep the label and value fixed. Vary what the source could have recorded under its rules. Which readings would change the answer or the grounds the recipient can give (§4.1)? |
| Pragmatics | A new ontology is built despite adequate reusable content. | Try the existing model and finish when the use is supported. |
| Didactics | Readers cannot tell what follows from the diagram for their question. | Show how the model answers the question. If two cases need different answers or grounds, show how the recipient can tell them apart. |

### SIE.3:7 - Conformance Checklist

- [ ] The receiving questions and material answer distinctions are recoverable.
- [ ] Available model content is compared with those questions before development is selected.
- [ ] Sufficient reuse can complete the result.
- [ ] Developed content answers an identified gap and preserves relied-on commitments or qualifies the affected use.
- [ ] The grounds cover the promised questions. A case that would distinguish permitted from unsuitable use is examined where the answer depends on it.
- [ ] Formal checks match the selected encoding and claimed inference or exchange use.
- [ ] The reference available to the receiver identifies the applicable edition and its limits. The access arrangements cover that recipient and use.

### SIE.3:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| Model from familiar labels | Recover relation meanings and replay a discriminating question. |
| Construction as proof of progress | Return adequate existing content when it supports the use. |
| Hidden repair in a transformation rule | Develop the missing semantic distinction and give the rule a qualified premise. |
| Language validity used as domain adequacy | Check the domain answer as well as the selected formal properties. |

### SIE.3:9 - Consequences

A qualified model makes correspondence and mapping decisions more explicit and reusable. Small integrations can finish with a small model. Extensions expose their commitments to later consumers.

Count the work this use actually requires. An agreed definition can settle the question at the cost of locating and applying it. Competing meanings may call for a discriminating case, a conversation with those who know the local practice, or a formal check. A choice reserved to the source authority remains open until that authority decides. Larger scope creates additional content and maintenance obligations.

### SIE.3:10 - Architectural Rationale

Questions and counterexamples locate the distinctions that an integration must preserve. Reuse is therefore judged by its contribution to the question; extension is justified by a specific gap. Keeping model content, its maintained edition, its formal encoding, and its instances distinct makes both adequacy and later change easier to assess.

### SIE.3:11 - SoTA-Echoing

Try answering the recipient’s questions with the available definitions and relations. For the inspection in §5.2, check whether the model distinguishes the limits in Q, a plan to check the characteristic and an observation on the specified feature. Develop only what that trial shows to be missing. This adapts [LOT](https://doi.org/10.1016/j.engappai.2022.104755) and its [maintained resources](https://github.com/oeg-upm/LOT-resources).

A serious alternative for that same unsettled question is to develop the model together with a small knowledge-graph prototype, adapting the ontology-and-graph work described by [LOT4KG](https://lot.linkeddata.es/LOT4KG/). The prototype can reveal a missing relation when the receiving query is executed. Compare a bounded prototype with bounded model qualification, rather than charging it for a complete production platform:

| Answer to the same inspection-model question | Comparable work and useful evidence | Choice and accepted trade-off |
| --- | --- | --- |
| Qualify or extend the model before selecting its realization | Apply the definitions to distinguish a feature limit, a prescribed check, a plan, an inspection and its result at the required configuration, unit and time. Consult participants on unresolved conventions and obtain any judgement or agreement due (§4.1, step 5). Keep the model and cases sufficient for that query. | **Adapt** LOT in §4.1 (steps 1–5) and §5.2. This settles the semantic distinction without choosing graph encoding or query machinery. It supplies no evidence that an executable mapping or query is correct; SIE.7 and SIE.10 still need that evidence for their own claims. |
| Qualify the model through a small graph and executable query | Examine the same definitions and cases, then encode representative instances and the query. This adds encoding and execution work but can expose errors that a prose-only model trial misses. | **Adapt** the LOT4KG route when execution can settle an uncertainty material to model adequacy, especially when graph realization is already selected. In §5.2, the first unresolved issue is what counts as an observation; executing a query over a class that also includes plans cannot settle that domain meaning. The model-first route is selected for that issue, accepting deferred execution evidence. |

The comparison is qualitative and scoped to the same questions and counterexamples. A prototype's additional effort earns its place when it can change the qualification. Neither route can replace domain meaning with successful execution.

The remaining contributions constrain that choice:

| Source and comparison role | Operative move and limit |
| --- | --- |
| [LOT](https://lot.linkeddata.es/) expresses ontology requirements as questions the model should help answer or as statements. It covers implementation, publication and maintenance. | **Adopt** domain questions and participant validation where their judgement is needed. **Adapt** §4.1.3 and §4.1.7 so sufficient reuse can finish and the receiver can rely on a maintained model. The source does not decide local meanings or establish this model's adequacy. |
| LOT4KG supplies the coupled ontology/graph alternative. | **Adapt** its separation of ontology work and graph construction to the comparison above; **reject** treating graph construction as the only way to qualify a model. Its description explains how to try this alternative. A claim that it outperforms model-first qualification needs comparative evidence. |
| [OWL 2 Overview](https://www.w3.org/TR/owl2-overview/) supplies language and profile choices when formal semantics matter. | **Adapt** §4.1.6: check the properties claimed for the chosen language as well as the domain cases. Encoding validity cannot replace the model-adequacy question. |
| The public [ISO/IEC 21838-1](https://www.iso.org/standard/71954.html) scope supplies a possible top-level basis. | **Adapt** §4.1.2/6 only when that basis contributes needed coherence. It establishes neither a universal upper-ontology requirement nor local maintenance and versioning rules. |

Reopen the comparison if one required answer depends on a selected query or inference behavior that the model-only trial cannot settle, if a bounded prototype exposes a missed distinction, or if an available model can now answer the same cases with less qualification work. Return only to the affected question and §4.1.2–6. A qualified model for an unchanged use remains the sufficient direct result in §4.1.3.

### SIE.3:12 - Relations

- SIE.1 supplies the receiving question, preserved distinctions, and permitted scope.
- SIE.2 supplies source meanings and identifies model gaps.
- SIE.4 uses model meanings to establish qualified correspondences; SIE.7 uses them in executable mappings.
- SIE.10 validates the integration's claimed receiving result using the relevant model qualification.
- SIE.11 follows a changed model premise to affected uses. Use SIE.12 when independently governed participants depend on shared semantic modules and need arrangements for maintaining them.
- FPF guides claims about terms, kinds, relations and evidence. Establish the relevant domain meanings from the governing definitions, records of practice and participant judgements needed for this use.

### SIE.3:End
