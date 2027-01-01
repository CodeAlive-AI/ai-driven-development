## PSDA.3 - Construct Complementary Situation and Option Models

> **Type:** Method pattern body
> **Status:** Stable
>
> **Primary working result:** a **multi-model decision account** that identifies which models answer the receiving questions, where their claims correspond or conflict, and what the evidence supports. One sufficient model may answer the inquiry.

### PSDA.3:1 - Problem frame

**Use this when** one diagram, spreadsheet, simulation, or agreed story is being asked to explain a contested situation, represent everyone's concerns, predict consequences, and identify the best intervention. Also use it when several models exist but their different subjects, assumptions, or meanings make their combined result unclear.

Start with the question the recipient needs to answer. Use a model that can answer the question or supply a needed part of the answer. To look for an omission, compare possible situations the model treats alike. Would the recipient need different answers (§4.2)? Add another when it addresses a material omission, supports a needed comparison or provides independent grounds for a claim the recipient will rely on.

The account connects a model’s claims about its subject with the diagram, table or other expression through which the reader can inspect those claims. If you have only the expression, follow one entry back to how it was obtained and forward to how it is used. Check the labels against the source and the work. A pump rating and a measured flow may have the same units and value. If the distinction remains open, give the conclusions each reading would support.

Use an already qualified calculation or model directly when it answers the whole question. Refer a calculation’s validity to the relevant modeling, engineering, scientific or evidence practice if that issue remains open. Revisit formulation or scope if the intended question is still unclear.

### PSDA.3:2 - Problem

A capacity calculation cannot show whose service standard should govern. A rich picture can reveal attributed concerns without estimating a failure probability. A scenario can expose a vulnerable condition without predicting how often it will occur. Treating any one of these as a complete account hides questions it was never built to answer.

Two models may reuse the same data, use incompatible units or populations, or label different quantities “risk”. Check what their agreement or disagreement establishes. If a dashboard combines their results, preserve any difference in meaning or shared dependence on evidence.

### PSDA.3:3 - Forces

| Force | Tension |
| --- | --- |
| Discrimination | A model can answer a question, expose an omission or improve the grounds for retaining a conclusion. Exploratory modeling may bring the question itself into view. |
| Plurality | Material perspectives deserve distinct expression, while collecting every imaginable model makes the engagement unaffordable. |
| Correspondence | Related models need interpretable connections, while forced translation can erase their different meanings. |
| Credibility | Consequential reliance requires qualified evidence, while a preliminary model can still be useful for recognizing a missing premise. |
| Revision | A shared boundary permits comparison, while a model may reveal why that boundary must reopen. |

### PSDA.3:4 - Solution

Choose the models the questions require. For each one, identify its subject, use, assumptions, evidence and relevant omissions. Compare overlapping claims where their meanings can be aligned. Return the supported findings, any consequential disagreement and the limits on use.

#### PSDA.3:4.1 - Recover the questions and current boundary

Where competing formulations identify claims or intervention mechanisms a model must distinguish, use the relevant results of `PSDA.1`. Identify the subject, question, conditions, horizon and grounds for reopening scope. Use a compatible `PSDA.2` result when it supplies them.

A qualified direct source may supply the formulation or scope. If a necessary premise remains unavailable, out of date or incompatible with the intended use, name the gap or answer within the narrower supported scope.

Turn each material difference into a question. What would have to be true for the same proposed intervention to have a different consequence, or for the same result to call for a different decision? Keep the question, assumed conditions and proposed intervention separate. See [§5.1](20-psda-3---construct-complementary-situation-and-option-models.md#psda351---flood-pump-models-that-answer-different-questions).

#### PSDA.3:4.2 - Choose complementary contributions at the needed grain

Start from what the recipient must decide or explain before choosing a notation or tool. For a first model, trace how the result would come about or how someone would use it. Where someone uses a contribution, try changing what arrives or when it arrives. Follow the effect on the result. If an action is proposed, sketch how it could change that step. Select a form below that lets you follow that change, then try to account for the result with it. To choose which distinctions to keep, look for permitted arrangements the model treats alike. Could both give this total yet place the loss on different parties, require different actions before a deadline or support different explanations of what happened? Keep or recover whatever distinguishes the required answers. A common action or a bound can suffice while the underlying arrangement is still unknown. When advice must cover later choices, establish what the chooser can learn before each choice.

| Needed contribution | A possible model | Limit to preserve |
| --- | --- | --- |
| Make different interpretations and concerns discussable. | A rich picture, purposeful-activity model or attributed cognitive map. | The rendering expresses the interpretations attributed to its contributors. Agreement on the rendering, agreement on an intervention and evidence for a causal relation require different support. |
| Examine a proposed mechanism or dependency. | A causal, stock-and-flow, network or dependency model. | An arrow may represent a hypothesis or structural assumption. A claim about what causes an observed outcome needs evidence for that relation. |
| Explore changed conditions and intervention responses. | A scenario or conditional simulation. | A scenario is not a probability estimate; a simulated response depends on the model and inputs. |
| Expose objectives and distinguish consequences. | An objectives hierarchy, criteria model or consequence table. | To use weights or trade one concern against another, establish the meaning and comparability of the measures and the applicable value and authority premises. |
| Test a technical feasibility premise. | A domain calculation or qualified engineering model. | Feasibility holds only within its configuration, operating envelope, evidence, and uncertainty limits. |

Keep the models needed for the material questions and assurance requirements. A single model can suffice. A qualitative model may expose a question worth quantifying. A numerical model may expose a missing qualitative distinction. Retain a further model when it supplies a distinct contribution, including independently grounded evidence for or against another model’s claim.

How many models do we need? Try answering all the questions with one model withheld. For the inquiry you may omit it if every needed answer and its grounds remain available and the undertaking leaves you that choice. Repeat on the remaining set until no single removal works. This rules out every proper subset of the retained set if enlarging any adequate, permitted subset within it always preserves both adequacy and permission. Otherwise try permitted removals together. A different model might replace several. If the fewest models are required, compare eligible sets in order of increasing size or show why every smaller set fails. Count the work of connecting the models separately. See [§5.1](20-psda-3---construct-complementary-situation-and-option-models.md#psda351---flood-pump-models-that-answer-different-questions).

A concern map can complete the task of making the participants’ concerns discussable. For a separate question about a cause or the effect of an intervention, use an adequate causal model if one exists. Where the relations still need construction or comparison, use `C.28.CM` to build models from subject knowledge and proposed mechanisms. Return the assumptions, conditional consequences and unresolved alternatives. Qualify causal claims for their intended use under :4.5.

When the question concerns participants' intentions, their dependence on one another and possible alternatives, [PSDA.20](36-psda-20---explore-a-situation-through-goals-and-dependencies.md) develops the whole inquiry from a working difficulty. It explains how to construct the actors-and-goals model, select what a view reveals, turn a question into analysis assumptions, interpret the answer and return to an omitted assignment when the result exposes a conflict. Use an adequate existing model directly. Where the needed questions, assumptions or connections remain missing, use that Method to construct them.

#### PSDA.3:4.3 - Make each model's use intelligible

For each model, identify its subject, the question it answers and the conditions of the supported use. Give the assumptions, evidence source and relevant interval, important omissions, and any known observation that would narrow or invalidate reliance. Identify the model content or edition where a changed value could alter the result.

For a mathematical formalism, simulation, or learned representation, use `C.29` §4.1 when the choice of object or operation, its interpretation or a loss of information affects the claim. Take a move the model permits. Show how the practitioner could carry it out, or say what the model alone establishes, such as a bound or a possibility to investigate. Where the representation loses a distinction, try to supply it from another model or direct evidence for the same conditions. Could the omitted fact reverse the answer? If so, establish it or retain the different conditional answers. See [§5.1](20-psda-3---construct-complementary-situation-and-option-models.md#psda351---flood-pump-models-that-answer-different-questions).

Use local definitions, units, scope and evidence where they suffice. Use `A.1.1` for a question about whether a model applies to the stated subject and claim, whether an assigned performer used it in work on that subject, or whether fixed model and expression contents meet a stated coherence criterion under a comparison scheme. Use the broader account when the relations among these claims matter to the receiving inquiry.

#### PSDA.3:4.4 - Reconcile overlaps without forcing one model

For a material overlap, compare the subjects, configurations, populations, horizons, units, definitions, assumptions and evidence on which the claims depend. Two models may describe one object or related objects. Which conditions in one establish the premise the other needs? For claims about work, compare the events and criteria that establish completion. Carry over as much as the first result establishes for the second. To use the results interchangeably, check the reverse implication too. See [§5.4](20-psda-3---construct-complementary-situation-and-option-models.md#psda354---what-does-the-report-establish).

**From a map of concerns to a comparison.** For each connection ask whose concern it expresses and which end, means or condition it identifies. Trace the proposed objectives back to the map. Has a means been valued again for the same outcome? Has a distinct loss disappeared? Hold the outcome fixed and vary the means where possible. Check whether the stated values give a separate reason to prefer one means. Trace each distinct loss into the comparison. If the commitments leave the answer open or agreement is due, consult those entitled to speak for the concern. To compare changes in achievement, specify the ranges to be compared and obtain the relevant judgements or the rule for the comparison ([PSDA.6 §§4.2–5](23-psda-6---represent-values-and-trade-offs.md#psda642---distinguish-ends-means-and-repeated-consequences)). Prominence in a discussion alone determines no weight. See [§5.1](20-psda-3---construct-complementary-situation-and-option-models.md#psda351---flood-pump-models-that-answer-different-questions).

To [compare two models for refinement](../../sections/08-part-b---trans-disciplinary-reasoning-cluster/33-b-5-mr---compare-models-by-refinement-and-abstraction.md#b5mr42---test-preservation-and-strictness), keep the question and its interpretation fixed. For each case the proposed model admits, recover the events or quantities the earlier assertions concern. Apply the earlier counting, timing or other interpretation rules to those same cases. If at least one such case exists and every case so read satisfies the earlier assertions, the proposed model refines the earlier one. What answer could the earlier model give that no remaining case yields? That difference establishes strict refinement for this question. Excluding a possible arrangement need not exclude an answer. A change of notation can preserve all the answers. If the new detail answers a different question, establish how the answer bears on the original inquiry. See [§5.4](20-psda-3---construct-complementary-situation-and-option-models.md#psda354---what-does-the-report-establish).

Locate the source of a material mismatch in the questions, assumptions, meanings or evidence. Correct a unit or input error where it occurs. Retain plausible alternatives where their truth remains open. Carry out any agreed checks. If further investigation could matter to the conclusion or the grounds for relying on it, compare its attainable contribution and cost with returning the qualified alternatives or a narrower answer through `C.11.DUA`. Use `A.15.9` for a selected outside-practice contribution and its acquisition burden.

Keep unlike outputs in their own measures. Scenario counts need a probability basis before they can support a probability estimate. When two models draw on one dataset, identify that shared dependence. The account can explain how the models inform one another while retaining their different subjects or assumptions.

Establish how the model results bear on the same question. When the conclusion depends on several conditions holding at once, establish that they can hold together in the proposed arrangement. A conclusion across cases can instead follow from showing it for each case and establishing that the cases cover the promised range. Check exactly which conclusion holds in each case. A different workable intervention in each one need not give the recipient a way to act. Where that is required, build a choice that works across the cases still indistinguishable when each commitment falls due (§4.2 and PSDA.5 §4.2). For a succession of operations, establish how one output becomes a later input. To compare alternatives, use the circumstances the comparison calls for and preserve the features that differ between the alternatives. When several operations rely on the same means, test joint availability for all the demands that can coincide. To use the worst component values as a bound, show that their combination bounds the result throughout the permitted range. One sufficient reason is that the rule holds throughout the range up to the combined extremes and moving each component in its adverse direction can only worsen the result or leave it unchanged. Such a bound can be safe even if the extremes cannot occur together. Carry what the bound establishes back to the question. See [§5.1](20-psda-3---construct-complementary-situation-and-option-models.md#psda351---flood-pump-models-that-answer-different-questions).

#### PSDA.3:4.5 - Match assurance to the claim being used

A sketch and a plausible contrast may suffice to identify a question. For reliance on an answer, check the claims that carry it. As applicable, examine source qualifications, implementation or calculation, fitness for the intended use, validation, sensitivity and extrapolation. Assess sufficiency through the practice responsible for the claim.

Distinguish confidence in the modeler from internal consistency, fit to the evidence, sensitivity to assumptions and authority to decide. If reliance changes, check what changed in the model, the evidence or the risk the recipient is willing to take. Who made the model, and who presented the result on whose authority each time? Did the grounds for trusting either of them change? Check the decisive prediction against results obtained under the intended conditions where possible. A change in confidence alone leaves that prediction untested. A model whose recommendation depends on an unresolved premise may already establish which premise matters. See [§5.2](20-psda-3---construct-complementary-situation-and-option-models.md#psda352---development-advice-across-two-holders).

Return the supported claim, its narrower scope or the particular difference the models cannot resolve. An open safety, rights, legal or technical premise can block a proposed use. Seek the competent result for a stronger use when it is attainable and its contribution warrants the effort.

#### PSDA.3:4.6 - Return the account and its reopen basis

Keep enough content for the recipient to recover:

- the subject, question, receiving use, configuration, and horizon;
- each selected model's distinct contribution, current content, source basis, assumptions, and losses;
- the material correspondences, conflicts, and shared evidence dependencies;
- what the account supports, what remains hypothetical or unknown, and which alternatives or claims it can discriminate; and
- an observation or change in conditions that would reopen the model, a connection, the formulation or its boundary, where one is material.

This can be a short annotated comparison. If no model combination answers the question, say so.

The account may inform Method selection, alternative generation, uncertainty treatment or reconciliation of simultaneous inquiries. Supply the current, compatible contribution needed for the receiving question. Make any further judgement under the conditions of that task.

#### PSDA.3:4.7 - What changes in practice

Ask which claims need a model, what each selected model contributes and which differences affect a conclusion or its use. When several models remain useful, explain their overlaps and limits.

### PSDA.3:5 - Archetypal Grounding

#### PSDA.3:5.1 - Flood-pump models that answer different questions

In this illustrative continuation of the flood-pump inquiry, the board needs a pre-season decision-support return about permanent pumps, mobile capacity, maintenance, staffing, and access. The current formulations distinguish capacity shortage, deployment reliability, unequal service, and transferred downstream consequences. Consider downstream effects and any rights affecting this season. Leave permanent relocation and watershed redesign open. Does the service remain available when road access is lost? Whose loss does the aggregate service measure omit?

The team builds the following account from the assumptions of the example.

| Question and model | Account slice | Consequence for inquiry |
| --- | --- | --- |
| Can nominal capacity meet the assumed inflow? A capacity calculation. | With the stated units operating, the nominal pumping rate in each branch matches or exceeds the assumed inflow. Check the rate again if any unit is unavailable. The calculation omits deployment time. | Nominal capacity alone cannot discriminate reliability or access. |
| Can mobile units reach and serve the district? An access-and-deployment scenario model. | With the main road unavailable, the mobile branch has no supported arrival-time claim. A second route is a hypothesis requiring an operations result. | Keep the mobile branch conditional; arrival time remains unsupported. A route/deployment request is selected only if its obtainable contribution warrants acquisition for this decision. |
| What counts as adequate service, and for whom? An attributed concern map. | The residents' association emphasizes property protection. A separately consulted group of residents with limited mobility needs help that can still reach them when roads close. Neither statement represents all residents. | Check both the protection of property and access to help. A discharge figure alone settles neither the relation between them nor their relative priority. |

The capacity calculation supports both branches under its assumptions. The mobile branch still depends on access. The two groups raise different concerns about protecting property and getting help to residents. The account leaves the investment ranking open. In the board discussion an engineer can put both models to work in one judgement. “In our hydraulic model this trailer pump is a source of discharge. I can include its rated flow in the capacity estimate under the assumed operating conditions. For East District to receive that flow during the flood, the pump must also reach its operating site in time to be set up and run. Which route can the crew still use, and when can pumping start?” With deployment times from operations, the engineer can test what the available flow from that start time would do to flooding at the properties in question. Comparing the result with any agreed level of protection still leaves the question of who can get help.

**Which models could we omit (§4.2)?** For rated flow with all units running, the capacity calculation suffices. To promise timely protection, put the route and deployment conditions back. A road map with travel times can still omit residents’ access rights and give no evidence that a crew can carry out the procedure (§4.3). The pump crew might also be the only crew able to take residents to a refuge. Could both calls arrive together? A nominal capacity shortage and an inability to reach a refuge are different failures. With one crew we need times and a joint assignment for both jobs (§4.4). If their demands never coincide we may be able to keep the simpler estimates.

If the board values discharge solely for preventing property damage, crediting the discharge and the damage prevented would count the same benefit twice. Leaving out access to the refuge could conceal a separate loss. Would the association accept any increase in property risk to improve access? Its request for property protection gives no rate of exchange. Return to [PSDA.6 §4.4](23-psda-6---represent-values-and-trade-offs.md#psda644---separate-conditions-from-compensable-objectives).

If verified access evidence closes the transport gap, only the affected model claim and its dependent uses reopen. If no feasible pump branch supports the service concern, the problem boundary reopens. Repeated use of the same inflow dataset by both technical models supplies one evidence dependency, not two confirmations.

Suppose the board additionally asks whether securing an alternative road would get mobile pumps operating sooner during a main-road closure. Two mechanisms remain plausible: road access delays an otherwise ready crew and pump, or the flood also disables power at the staging site, preventing pump preparation even with another road. Use the causal-construction branch in :4.2 to compare road availability, pump-and-crew readiness and time to operation under the same assumed flood conditions. In the first account a usable alternative road removes the named access delay; in the second, preparation remains a limiting condition. These are conditional consequences of the proposed mechanisms. The scenario provides no evidence to choose between them or assert an arrival time.

Return the narrowed answer: another road could remove the access delay, while pump preparation remains a premise that can change its practical benefit. An operations result about readiness and the alternative route could resolve that distinction; :4.4 governs whether obtaining it is worthwhile. The residents' two service meanings remain as stated in the concern map.

#### PSDA.3:5.2 - Development advice across two holders

Two service teams appear to need the same training. To estimate the effect on queues, model each team’s own demand and staffing. Suppose the adviser has those data only for Team A.

For Team B, retain the plausible training direction with its unknown demand and performance contribution; Team A's benefit estimate does not transfer. A trial is a further choice whose attainable contribution must warrant its burden. More detailed modeling of Team A would not repair the absent Team B evidence. Both managers may rely on the same experienced adviser. Would the estimate for B survive a check against observed waits on comparable shifts there? Agreement with the adviser cannot substitute for that check (§4.5).

#### PSDA.3:5.3 - Cheap non-use

For the choice between one suitable model and several, see [PSDA.3:1](20-psda-3---construct-complementary-situation-and-option-models.md#psda31---problem-frame).

#### PSDA.3:5.4 - What does the report establish?

A technician travels to a plant to repair a machine. The travel-expense model closes the trip on return. The repair model closes the job on acceptance after a test. The travel report gives us no acceptance. If the technician signs off repairs only after returning, that signature establishes the return. Return alone still says nothing about acceptance. If the contract instead makes the signed test report the final evidence of completion for both claims, we can use it for that shared condition. Check what each still requires, including any receipts (§4.4).

The only two possible repair arrangements both meet the deadline. A later report rules one out. We now know more about the arrangement, but have we strictly narrowed the possible answers about meeting the deadline? No. If a third arrangement could finish late, excluding every late arrangement while retaining a timely one would narrow that answer ([§4.4](20-psda-3---construct-complementary-situation-and-option-models.md#psda344---reconcile-overlaps-without-forcing-one-model)).

### PSDA.3:6 - Bias-Annotation

**Scope:** models supporting bounded problem-structuring and decision-support questions. **Lenses:** **Onto/Epist** separates subject, model, expression, and evidence; **Prag** selects useful discrimination; **Arch** exposes model connections; **Gov** preserves later choice and direct authority; **Did** makes different model contributions readable.

Model-prestige bias favors the most technical representation. Agreement bias counts correlated outputs as corroboration. Model-availability bias turns measurable variables into the whole problem. Counter these by naming each model's question, inspecting shared assumptions and evidence, and keeping material unmodeled concerns visible. Plurality itself can become a bias: remove a redundant model when it changes no claim or assurance need.

### PSDA.3:7 - Conformance Checklist

- [ ] Using the account and sources available to the reader, trace the model result to its subject, question, use, configuration and horizon (§§1, 4.3).
- [ ] Needed formulation and scope inputs are current and compatible, or their exact gaps are returned.
- [ ] Each model supplies a distinct useful contribution. One sufficient model can serve alone. If cost matters, include the work of obtaining, using and connecting the models (§4.2).
- [ ] The subject, model content, expression, evidence, and possible intervention remain distinguishable.
- [ ] Assumptions, important losses, and limits accompany every relied-on output.
- [ ] The meaning and scope of overlapping claims fit their use. Each use of several results has the grounds its conclusion needs, such as compatibility within a proposed configuration, a warranted handoff, comparable alternatives or a sufficient bound. Shared evidence and unresolved differences remain visible.
- [ ] Where a claim depends on mathematical mapping, model applicability, performed use or expression coherence, the relevant relation has been established.
- [ ] The grounds fit the claim about recognition, validation, confidence, cause or decision authority.
- [ ] The return identifies supported claims and any unresolved differences or material conditions for reopening them.

### PSDA.3:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| “The simulation represents the situation.” | State the exact question, represented conditions, and omitted concerns. |
| “Three models agree, so the evidence is stronger.” | Recover whether their assumptions, data, or implementation errors are shared. |
| “Every perspective needs its own complete model.” | Retain only perspectives whose difference changes a present claim or use; use a smaller expression where sufficient. |
| “The qualitative map supplies the probabilities.” | Keep attributed beliefs separate from calibrated evidence; the missing calibration limits the claim, and acquisition needs its own receiving value. |
| “Consistency means validity.” | For a claim about the subject, use applicable evidence of the model’s validity or obtain a warranted missing check through the relevant practice. Where the relevant evidence is unavailable, leave that claim open. |
| “C.29 governs every picture.” | Open its mathematical-lens branch only for a real mathematical-lens choice that changes use. |

### PSDA.3:9 - Consequences

The recipient can see which questions each model answers and where the account stops. A contradiction may identify a useful inquiry. Reconciling assumptions and meanings costs effort, so examine the overlaps that matter to a conclusion or its grounds.

### PSDA.3:10 - Rationale

Models are complementary when their contributions jointly answer a question that the simpler account leaves open. Showing what each represents and omits makes the claims inspectable. Assurance concerns the claim about the subject and the use the recipient intends to make of it.

### PSDA.3:11 - SoTA-Echoing

| Practice question | Best-known line | Serious alternative or default | Defect overcome and pattern mutation | Source roles and limits | Reopen condition |
| --- | --- | --- | --- | --- | --- |
| How should models contribute jointly without hiding their different meanings? | Select models by the questions they answer and inspect the joins between problem structuring and analysis. | One comprehensive model is the serious default; an unconstrained collection is the rival expansion. | **Adapt:** In §§4.1–4 map a concern to an objective and test what a weight would mean before combining models. We distinguish an irreducible selection from a smallest one (§4.2). Compared with expanding one model, this deliberately accepts some correspondence work to preserve a material concern that the single model omits; it makes no universal claim of lower cost. | Marttunen, Lienert, and Belton's [2017 review of PSM–MCDA combinations](https://doi.org/10.1016/j.ejor.2017.04.041) is evidence about combination benefits and the difficulties of converting concerns to a value tree and assigning weights. The reviewed applications expose possible benefits and difficulties under their own conditions. A comparative advantage in another inquiry requires evidence for that comparison. The question-led selection and non-use rule are PSDA adaptations. | Reopen if a simpler model answers the same material questions with equivalent limits, or a new mismatch shows that the chosen combination loses a consequential meaning. |
| What justifies relying on a model-supported claim? | Qualify the intended use, evidence, and losses separately from confidence in the model or its producer. | Technical sophistication, modeler reputation, or participant confidence is treated as sufficient credibility. | **Adapt:** §4.5 asks what changed in the model, the evidence or the recipient’s tolerance for risk. It also asks who made the model, who presented the claim on whose authority and whether the grounds for trusting either changed. It then checks what supports the claim. §§4.3–6 retain applicability, evidence dependencies and unresolved assumptions. The extra assurance effort is accepted only where it can change reliance; sketches remain usable for recognition. | Schwarzburg, Trauer, and Rebentisch's [2024 confidence study](https://doi.org/10.1017/dsj.2024.14) supplies bounded empirical evidence that model-, modeler-, and stakeholder-related factors are associated with confidence and reliance. Its exploratory survey and proposed application model do not validate a particular decision model or establish causal decision quality. Current `C.29` supplies mathematical mapping and loss discipline, not validation, causality, or authority. `A.1.1` supplies the three model relations used above; it applies when their claims matter to the decision. | Reopen when direct validation contradicts a relied-on claim, the use leaves its qualification window, or a current modeling practice offers the same assurance at materially lower effort. |

### PSDA.3:12 - Relations

- Use `PSDA.1` formulations where their differences guide model discrimination. `PSDA.2` can supply scope and reopening conditions for the same subject and receiving question. A qualified direct source may already supply the premise. Return a specific gap when it remains open.
- `PSDA.4`, `PSDA.5` and `PSDA.17` may use model contributions when they help assess a Method, an alternative or simultaneous inquiries. An inference about the represented situation needs evidence for that situation.
- `PSDA.7` may use the account's evidence only for the same configuration and horizon; that evidence neither entails its uncertainty judgement nor authorizes action.
- `C.29` governs load-bearing mathematical-lens use. `A.1.1` governs claims about a model's applicability, its actual use in assigned Work, and the coherence of fixed model and expression contents under a declared criterion and comparison scheme. Direct scientific, engineering, causal, and evidence practices retain their own truth and adequacy questions.
- [FPF C.28.CM](../../sections/09-part-c---kernel-extension-specifications/57-c-28-cm---construct-and-challenge-a-causal-model.md) supplies causal construction when the needed relations are missing. Its conditional models join the account at :4.2–4.3; their causal support remains a separate question under `C.28` and :4.5.
- A model can expose a value conflict. Address its comparison and treatment on the applicable value grounds. Any subsequent choice belongs to its authorized holder.

### PSDA.3:End
