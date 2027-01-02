## SYSE.7 - Keep Engineering Descriptions Usable Together for Decisions

> **Status:** Stable

### SYSE.7:0 - Use This When

Use this pattern when an engineering decision depends on several descriptions. What would you do differently if you relied on one account or the other? Check which claims apply to the same system, which describe interacting parts, and whether the configurations, times, interpretations and evidence fit the decision.

The first move is to name one receiving decision and the claims that could change it or the grounds it requires.
For every description used by those claims, identify its subject, edition, reference scheme, intended use,
currentness, and the Work that relies on it. State a cross-description relation only when its participants and
meaning are recoverable.

The result is a **decision-bounded account of usable descriptions and their relations**: it names usable claims and refresh conditions,
together with any contradictions, unsupported correspondences or material omissions. Its technical label is
`EngineeringDescriptionEnsembleAccount@Project`, a project-local `U.Episteme`. The account remains distinct
from the described engineered System, the descriptions it selects, their publication carriers, configuration
baselines, and evidence that their claims obtain.

Use a simpler description directly when one episteme already supports the decision and no material
cross-description claim is being made. Use `SYSE.10` when the problem is the credibility of an evidence source—for example, a model, experiment,
or trial—for a named engineering claim; use `SYSE.13`, `SYSE.14`, or `SYSE.19` when configuration identity,
change, release, or a changed source edition is the governing problem.

#### SYSE.7:0.1 - Terms and Distinctions

When someone calls a statement a requirement, trace it to the work it concerns. Compare any request with what those doing or affected by the work need. For a proposed behaviour, follow its effect through that work, including any other system’s response. If there is a [test programme](23-syse-2---develop-linked-use-and-system-concepts.md#syse240---express-the-behaviour-of-the-black-box-as-acceptance-tests-atdd), check which behaviour it specifies and whether passing would deliver the intended result in use. Recover the assumptions of any calculation. Where a rule or agreement limits the designs, establish its scope and who can change it.

| Cue | Decision-usable interpretation in this pattern |
| --- | --- |
| description | One claim-bearing `U.Episteme` with a recoverable `EntityOfConcern`, claim content, effective reference scheme, edition, and current use. An expression or carrier—for example, a file, diagram, database row, screen, or spoken utterance—may carry it or be used in a publication occurrence; identify the episteme and publication relation separately. |
| model | For comparing descriptions here, identify the claims of the model, what they concern and how to interpret them. State its purpose, assumptions, omissions and range of validity whatever form carries it. When a physical setup serves as a model, distinguish it from its description. Establish what the setup can show about the target before comparing that finding with a design claim (§4, step 8). |
| view | The same episteme individual qualifies as `U.View` only when a `U.Viewpoint` episteme and obtaining `EpistemeViewpointConformanceRelation` are present under `E.17.0`. Establish that membership through the conformance relation; presentation labels—for example, a page title, diagram type, dashboard face, or `viewpointRef`—remain publication cues. |
| viewpoint | A claim-bearing episteme specifying concerns and conformance rules for a view. A cue such as a stakeholder name, discipline label, screen layout, or familiar view list qualifies only when it supplies that content. |
| representation | Here, an expression used under an interpreted correspondence to an object, relation, claim, or mathematical structure. Diagrams, tables, queries, graphs, or executable files can serve this use when the correspondence is established. Ground performed Work through Agent–Work attribution, authority through its own relation, and depicted claims through evidence. When the choice or interpretation of a mathematical representation matters (`C.29`), trace a quantity or relation from the work into that representation and the inference back to the work. Identify what makes the inference hold there and which differences the representation can hide. |
| publication | An `E.24.PUB` publication occurrence with its form, carrier, audience, bounded use, and selected source edition when those identities matter. Ground the described world-side relation independently and use `E.17.0` when `U.View` membership matters. |
| engineering data | Claim-bearing epistemes and values used in engineering Work, together with the identities, editions, reference schemes, provenance, applicability, and relations needed by that use. Ground their world-side subjects separately. |
| trace or link | A recoverable direct relation: for example, a claim depends on a source claim; a test result assesses a named claim; an interface description concerns a selected configuration; or a change affects a configuration item. A hyperlink or same-name token is only an index until the intended relation and participants are stated. |
| digital thread | A maintained arrangement of description, source, configuration, change, publication, and use relations across named engineering Work. State its bounded use, participating relations, Agents assigned to maintenance Work, and currentness conditions instead of inferring them from one chain or repository. |
| digital twin | A selected description, model, data, automation, observation, and use arrangement concerning a named subject. Support every additional claim—for example, about System kind, fidelity, synchronization, beneficial use, or completeness—on its own grounds. |
| ensemble | The selected description epistemes and relations needed by one bounded set of decisions. Identify each carrier and governing reference scheme independently. |
| consistency | A named set of claims can be jointly used under stated schemes, configurations, intervals, and tolerances. Establish it from claim content under those conditions; syntactic agreement, shared identifiers, and storage co-location are only comparison cues. |
| coherence | The selected claims and their correspondences support the receiving decision without an unresolved contradiction or missing distinction material to that use. Its scope is the named decision and material claims. |

Restore only the distinctions that can change the receiving decision or its required justification.

### SYSE.7:1 - Problem Frame

Specialists describe a system and its interactions for different purposes. Each can deliberately leave out something the other needs. When all use one model, an omission can disappear from view. With several models, the same name can hide different subjects, scales or assumptions.

### SYSE.7:2 - Problem

Which designs would you retain on the strength of the models? Does the installed system meet the assumptions of the calculation? The answer can depend on a distinction lost in translation between models. A link can identify two descriptions precisely yet tell us nothing about which observation would contradict the calculation or what else we would have to revise. What must survive the exchange?

### SYSE.7:3 - Forces

| Force | Tension to manage |
| --- | --- |
| Local specialist fitness and cross-specialist use | A local model should use the distinctions needed by its specialist Work; a receiving engineering decision needs explicit correspondences and limits. |
| Maintenance burden and missing perspectives | Each additional description adds claims to compare; continued reliance can also require maintenance. An omitted decision-changing claim can make the decision unsound. |
| Stable subject identity and changing configurations | Several epistemes may concern one enduring System while referring to different particulars—for example, parts, variants, versions, effectivities, or intervals. Recover the identity relation instead of relying on a shared name. |
| Human readability and machine-supported checking | Text and diagrams can reveal meaning to people; formal expressions and automation can expose selected contradictions. Warranted reliance requires an explicit interpretation, completeness boundary, and world-side correspondence. |
| Executable model and physical result | Simulation and generated code can shorten feedback; they can also reproduce shared assumptions and omit physical effects. |
| Shared model and federated descriptions | One common model can reduce translation for a bounded use; independently maintained descriptions can preserve needed expertise and authority. Choose from the receiving decision and the losses of each arrangement. |
| Current decision and future reuse | General data structures can enable later use; speculative completeness can delay the present decision and preserve obsolete distinctions. |
| Publication convenience and epistemic identity | Several epistemes can share a carrier, with their publication relations identified separately; one episteme can appear through several publication forms. Carrier consolidation leaves claim content and editions distinct. |
| AI-assisted production and warranted reliance | AI Systems can produce candidate descriptions quickly. The outputs need recoverable sources, subjects, error checks, and decision-specific acceptance. |
| Standards compatibility and present practice | Standards supply useful distinctions and exchange constraints. Treat conformance, official publication, and academic visibility as evidence of declared content; assess practical adoption, effectiveness, and current engineering Methods separately. |

### SYSE.7:4 - Solution

Use the engineering descriptions that the receiving decisions need, and maintain them when continued reliance requires it.
Make every material cross-description use explicit. Select descriptions from decisions and Work. Existing
document inventories, notations, process presentations, and tool repositories are candidate sources rather than
the selection rule.

Start with the project's existing descriptions and review results. Reuse results that still apply to the
receiving decision and whose subjects, editions and interpretations remain recoverable. When a material claim
lacks that basis, recover or establish the missing comparison through :4.1 and keep the usable results for
unaffected claims. This work can remain within the existing data-management arrangement.

#### SYSE.7:4.1 - Perform the Move

1. **Name the receiving decision and the claims that matter to it.** State the decision, decision subject,
   intended use, project focus, current option set, and the claims for which a changed value, contradiction, or
   evidence result could change the choice or the grounds required for it. To find them, try carrying out the proposed work. Trace the first disputed step back to what the design assumes and what the specialist or supplier actually supports.
2. **Recover each described subject.** Trace the designation in each claim back to the rule, observation or design that supplied it. For a measurement, follow the signal to the device, place and time of acquisition. Identify the subject or intended referent and
   retain its independently established kind. A description of an engineered System concerns that System;
   a description of a selected organization of relations concerns a `U.Structure`. Distinguish an individual
   from its kind, one selected structure from another, and an actual configuration from a possible-future
   candidate.
3. **Select descriptions at the resolution the question needs.** For a claim about a component, the installation or their interaction, vary what the description omits while keeping its statements true. Try a different installation or a different sequence of events between updates. Could they require different action or different grounds for the same decision? Expose the relevant difference in that description or obtain it through a qualified relation to another source. If the same supported answer holds across those states, the coarser account suffices. A drawing of a smaller part is not thereby a refinement of a model of the whole.
4. **Identify each episteme and expression.** Record claim content, `EntityOfConcern`, effective reference
   scheme, edition, source, provenance, modeled interval or effectivity, assumptions, omissions, and relying
   Work. Separately identify any material expression or publication object when its identity changes use.
5. **State how one model can support the decision made with another.** Establish the units, frames, assumptions, boundary conditions, inference procedures and limits used in the comparison. For the same question, identify which admissible cases one model combines or excludes. To use a bound from a wider model, show how every case of interest fits that model. Identify what the wider model bounds in those cases. If it is the same quantity under the same interpretation, the bound applies directly. Otherwise work out how far the quantity of interest could vary within the bound, using the relation between the quantities. Say what remains open if the relation or the bound is insufficient. For measured values, trace what was measured, where and when. Convert units where needed and allow for relevant errors. A design possible only in the wider set still needs an admissible realization. When the models concern different subjects, establish the interface, composition or other relation that carries the particular conclusion between them.

   **Should specialists share a model?** Translate a claim needed for design or testing into the proposed common model. Under the same conditions, look both for behaviour the common model would wrongly allow and for a permitted design it would exclude. To rely on the models as equivalent for this purpose, establish that the relevant limits carry across both ways. Where several claims enter one calculation, try keeping the values each specialist admits while changing which values can occur together. Does the common account still permit just the combinations the original evidence supports? Include links between alternatives. Even when the plant will use only one of two installations, the design may have to let the operator choose either after preparing the same unit. Which parts, dimensions and settings will both choices inherit? Try changing a local assumption that could change the design. If a needed distinction disappears, keep the distinction in the shared model or maintain the correspondence between the specialist descriptions. Where either works, compare the cost of subsequent revisions as well as the initial conversion.
6. **Recover cross-description relations.** For every material link, state its participants and relation:
   same subject under different schemes; part or interface correspondence; claim dependency; source derivation;
   configuration applicability; transformation from one expression to another; test-to-claim assessment; or
   another direct relation. If the project lacks a governed relation kind or evidence for that claim, record an unsupported
   correspondence rather than inventing a generic trace edge.
7. **Check the claims together for the original question.** Align the subject, configuration, interval, scheme and tolerance. If the team can choose and fix one configuration, find one that fits all the applicable descriptions and delivers the agreed result throughout the intended operating range. If the configuration is already fixed, check that one. If only one operating condition matters, check that condition. Pairwise agreement can hide a conflict. For an installed unit establish which configurations fit the evidence. Resolve contradictions before relying on the set. Check the actual configuration or cover all those still possible.

   **Can one setting serve several installations?** Start with what the technician knows when setting up the unit. For each installation still to be offered, work back from its operating limits to the settings that would meet them throughout the uncertainty that remains. Keep the settings the technician can apply and that all the installations admit. If the operator may adjust the unit later, work back instead from what the operator can then identify and correct in time.

   For a fixed correction that adds the same displacement in each installation, express the positions and limits along the same axis in the same units. Subtract each possible uncorrected position from both limits of its tolerance band. The resulting interval gives exactly the corrections that work for that position. A correction must lie in all the intervals. Including extra positions to simplify the calculation can certify a correction but may discard one that works.

   Sometimes you can rule out a shared correction directly. Compare the positions the same feature would have in two installations. Quantities that enter both positions as identical additions cancel in the difference, including the correction itself. If the separation must exceed the width of a common tolerance band, the two positions cannot both fit (APP-SYSE-06 §6.7). A smaller separation alone leaves open how far to move the unit when the absolute positions are uncertain.

   If the operator can adapt, start from each message and history they can actually have at decision time. Which situations could have produced them? These sets can overlap if the same situation can yield different observations. Choose an authorized action covering the entire set. Before committing, check that the action leaves a way to meet the promise with what the operator can learn and do later (`SYSE.17:4.1`). If no common action works, could more information arrive in time?

   Where choices are left independent, check the combinations they can produce. If the evidence covers only selected combinations, identify the choices for which the evidence still applies and those that call for another check (`SYSE.6:4.1`). Report the decision this supports or the conflict or gap that prevents it.
8. **Compare the descriptions with the system.** Identify the configuration behind each observation from production, integration, trials or use. Which design claim can it support or challenge? When relying on a prototype or a physical model, start with the property you need to establish. Trace the property to what determines it in each system. Match those features and check how any differences would affect the inference. For a claim about behaviour, compare how the loads, surroundings and construction produce it in each system. If scale or operating conditions differ, use the governing laws to compare the relative contributions to that behaviour (PHY.1 §§4.1–4.5). Carry over only the findings the comparison supports. Distinguish the intended configuration, the assumptions of a calculation and the observed behavior. When two accounts differ, first check whether both could be accurate. A calculation may assume more than a supplier guarantees. Find out what the installed system actually does or repeat the calculation with the bounds the supplier supports. If two sources report incompatible observations, check how the quantities were measured and which units and periods they cover. Establish which decisions depend on the disputed claim. Keep using the conclusions that have independent support. A corrected source can call for a fresh assessment under `SYSE.19`. A change to an installed part can also call for checking its interactions under `SYSE.11`.
9. **Choose publication forms for their users.** Keep required forms and those needed by the receiving Work and its
   users. For each task, take what that user already knows and can obtain in time. Derive the needed comparison or action from the proposed form on that basis. If different source claims would appear alike, check whether they warrant different conclusions or leave different choices open. Preserve the missing distinction or give a usable route to it. Reuse or author a viewpoint only when `U.View` membership and conformance matter. Keep the source
   episteme, view, publication occurrence, form, carrier, and audience use separate.
10. **Which changes have to go together?** When a description changes, [trace its consequences](40-syse-19---revalidate-engineering-decisions-when-a-relied-on.md#syse19413---find-the-engineering-consequences-and-the-boundary-of-propagation) to the calculations, tests and configurations that use it. If the descriptions change at different times, [find a permissible order of revision](../../../sections/09-part-c---kernel-extension-specifications/102-c-37-mm---coordinate-related-models-for-use-and-handover.md#c37mm44---reopen-only-the-dependent-conclusions). For each combination of parts and settings that could come into use in the meantime, repeat steps 7 and 8 with the editions that apply to it. Where a combination lacks support, obtain the missing evidence or keep it out of use. A drawing may be revised long before the first installation.

    For continued use, specify when to revisit the claims and who can update the descriptions, settle a contested interpretation, accept a correspondence or suspend reliance. Check that they have both the means and the authority.
11. **Return the bounded result.** Make the usable claims, contradictions, unsupported correspondences, gaps,
    reliance limits, and refresh conditions available to the named engineering decisions and dependent Work.

Description production, realization, checking, operation, and decision Work can overlap. Comparing claims
requires recoverable claim content and subjects.

**How far should the descriptions extend?** For an account of the whole system, relate the function, construction, spatial arrangement and cost over its life at the scales the enquiry calls for. Include the systems that create and change it and their methods when those fall within the enquiry. Distinguish the intended placement from evidence that the part is installed, the creator’s plan from work performed and an estimate based on resource prices from actual cost. Only an admitted system can hold a system role under A.2.1. For a narrower decision stop once the choice and any required justification are adequately supported.

**When a successor must check or reproduce the result.** To repeat, adapt or examine the original derivation, make its production method, inputs and assumptions recoverable. For an independent comparison, establish the target, configuration, conditions, units and meaning needed to compare the results. A conflicting measurement can challenge a prediction even when the original calculation is unavailable. An estimate based on field failures and one based on scheduled replacements can agree for the current design yet require different updates. A usable reference to the method and the applicable local inputs can suffice. C.37.MM gives the general coordination and handover method.

#### SYSE.7:4.2 - Record the Result

Keep a compact `EngineeringDescriptionEnsembleAccount@Project` for the receiving decision. Reuse applicable
existing results that supply the content below. Add what is missing or must change. The account is a project-local episteme.


| Field | Required content |
| --- | --- |
| receiving decision | Decision, decision subject, intended use, interval, and downstream Work that will use the result. |
| material claims | Claims whose value, contradiction, evidence, or absence can change the decision or its required justification. |
| description entries | For each episteme: source and edition, claim content, `EntityOfConcern`, reference scheme, configuration/effectivity, modeled interval, assumptions, omissions, and relying Work. |
| expression and publication entries | Material expressions, publication occurrences, forms, and carriers whose identities change use; identify each separately from the source episteme. |
| model-use conditions | Purpose, scale, units, coordinates, tolerances, boundary conditions, parameter sources, interpretation, calculation or inference Method, and validity limits needed by this use. |
| relations | Direct same-subject, part, interface, configuration, source, transformation, evidence, or other governed relations; unsupported correspondence hypotheses are marked as such. |
| comparison results | Jointly applicable claims for the required configuration or decision, explainable differences, contradictions, missing interpretations and missing observations. |
| realization correspondence | Actual configuration or occurrence, observation/evidence basis, and the decision claim it can confirm, weaken, or reopen. |
| maintenance assignments, when needed | For continued uses needing maintenance, the assigned Agents, their system-role assignments, authority, capability, Work, and acceptance conditions for producing, checking, changing, or retiring description uses. |
| return and refresh | Receiving Work and the Agents assigned to it, accepted reliance limits, current gaps, triggering observations, and the affected accounts or decisions to reconsider. |

The account can use existing publication forms. Its identity and sufficiency do not depend on one storage
technology.

#### SYSE.7:4.3 - What Changes in Practice

Engineers stop asking whether documentation or “the model” is complete. They ask whether the current
description ensemble can support a named decision without hiding a subject mismatch, configuration mismatch,
interpretation gap, contradiction, or unsupported world-side claim.

When the decision depends on how a description was produced, identify who performed the relevant modeling operations, what each produced and which resources they used. A modeling service may itself propose a correspondence. Establish who checked its grounds, who could accept it and what the intended use permits the recipient to rely on. Traceability becomes a collection of
testable relations rather than a link count.
A digital thread is a maintained arrangement for named engineering uses. Use
the local label *digital twin* only when its selected subject, descriptions, automation, observations, and use
are stated.

The account includes conditions for reconsideration. A change to, for example, a configuration, source edition,
environment, model assumption, trial result, or receiving decision can call for refresh. The assigned Agent then
refreshes the affected claims and relations. Unaffected descriptions remain usable under their stated conditions.

### SYSE.7:5 - Worked Case: Controller Architecture Description Ensemble

This example illustrates how to decide which design comparisons remain useful when the model assumes more than the supplier specifies. For the next three heating seasons, should the project use direct compressor modulation alone for plant configuration `HP-2`, or coordinate it with thermal storage? The engineers relate the descriptions of use, functions and equipment to the same decision about that plant.

| Entry | Subject and use | Material interpretation or relation |
| --- | --- | --- |
| use and operating-scenario episteme | The intended heat-pump plant in occupied-building use; supplies temperature, noise, maintenance, power-price, and grid-response situations. | Scenarios are possible use descriptions, not performed operation or test evidence. |
| functional-organization episteme | Candidate control organization: demand estimation, compressor modulation, storage dispatch, limit protection, and fault handling. | Treat the listed elements as functions until separate bearer and realization relations assign them to controller modules or software processes. |
| bearer-and-interface account | Candidate controller hardware, plant sensors, actuator connections, storage valve, communication interfaces, and allocations. | Names candidate Systems, physical interface specifications, and many-to-many function allocations for the decision. |
| equation-based plant model | Thermal plant and storage behavior under selected boundary conditions. | [Modelica](https://modelica.org/projects/language/) equations describe one selected physical abstraction; solver output is not observed plant behavior. |
| controller state and timing description | Control states, transitions, sampling assumptions, fallback conditions, and actuator commands. | The description concerns intended controller behavior and must correspond to the hardware timing and sensor claims. |
| component and wiring records | Sensor variants, controller I/O, update rates, error bounds, cable and connector configurations. | Catalogue claims apply only to component variants and conditions. |
| bench and commissioning results | Observations from controller-in-the-loop Work and later installed-plant trials. | Engineers use `SYSE.10` to qualify which engineering claims those results support and `SYSE.13` to keep tested configurations explicit. |

The plant model and the controller design assume a fresh supply-water temperature reading every half second with an absolute error of at most 0.1 K. For the cable length and filtering in this installation, suppose the supplier guarantees an interval of at most two seconds between updates and an error bound of 0.3 K. All three sources use the name `SupplyTemperatureSensor`. The first two describe what the calculation relies on. The third limits the gap between updates and the error. Its terms allow gaps longer than half a second. If the device in fact updates only every two seconds, that signal alone cannot supply the assumed fresh readings. Check the age of the measurement at use, including acquisition and delivery delays.

The engineers identify the procured sensor and its installed signal path. Using the supported timing and error bounds, they revise the model inputs and run a controller-in-the-loop trial. Direct modulation meets the trial criteria for the building profile tested. The storage calculation still relies on both original assumptions. Its prediction for this installation remains open. A fresh reading every half second would meet the timing assumption. Repeating an old reading at that rate would leave the controller waiting for fresh measurements. The supplier’s 0.3 K bound leaves open whether the error stays within 0.1 K.

For the storage decision the team can qualify the whole sensing or estimation path, including cable and filtering, against both assumptions. Or it can repeat the analysis with bounds justified for the available path. The board can use the direct modulation result within its tested scope. It needs the new evidence to judge the storage option. Adding storage later calls for its own decision about that configuration.

Suppose the supplier reports that one filter setting gives fresh readings every half second and another meets the accuracy limit. Can either setting meet both with the installed cable? Ask for the results by setting. If only one property has been tested at each setting, obtain the other result for the setting the team proposes to use. If the case rests on a particular setting, keep it or recheck the affected claims before changing it.

What if the firmware and the sensor change separately? Suppose each matched pair works for direct modulation. Before fitting the sensor first, check what the old firmware will make of its readings. If neither mixed pair works, fit both before returning the plant to service or provide and test a temporary conversion. Even a successful conversion needs checking for delay.

For a proposed storage option, suppose the calculation admits only profiles A and B, the firmware B and C, and the measurement chain A and C. Each pair shares a profile. The only one shared by the calculation and firmware, B, is unavailable on the measurement chain. To use A, change the firmware and check its response.

The team records the editions used, tested configuration, unresolved claim about the estimator and the changes that would call for another comparison, including changes in the requested response to the grid. Engineers working on the controller, procurement, integration, configuration and assurance can use different publication formats while tracing each claim to the source that supports it.


If the data-management review already distinguishes the sensor variants and relates the model assumptions to
the selected variant, the engineers reuse that result. When procurement later substitutes a variant, they
reconsider the affected timing and error claims and the dependent architecture branch. Unchanged descriptions
and qualified earlier results keep their stated applicability.

An AI assistant matches the sensor names correctly but proposes that the purchased variant meets the storage assumptions. Check the cited supplier edition and signal path. If the evidence allows both compliance and failure, mark the link as a hypothesis. Reject it for a path shown to violate either assumption. The assistant’s confidence score neither proves compliance nor gives it authority to change the design.

### SYSE.7:6 - Bias Annotation

This pattern resists four recurrent source and practice biases.

- **Artifact bias.** Sources such as standards, university curricula, tool vendors, and process descriptions
  often organize engineering around named documents or model kinds. The pattern preserves useful distinctions but begins from
  current decisions and Work.
- **Official-model bias.** A heavily published source—for example, a normative language, standard, ontology,
  or repository—may have limited or ceremonial use in projects. Official publication establishes scope and declared
  capability; assess practical adoption, beneficial use, shared interpretation, and current SoTA separately.
- **Software-transfer bias.** Software practices such as executable models, generated links, continuous
  integration, and automated checks can be valuable. Physical concerns—for example, realization, supply, installation, calibration, environmental
  exposure, or operating evidence—remain distinct and may require slower or destructive checks.
- **Academic-evidence bias.** A bounded study—for example, a prototype consistency checker, digital-twin
  mapping study, or one case—can sharpen a Method without establishing broad industrial effectiveness. Use the
  best available expert judgment with a stated epistemic status when comparative field evidence is unavailable;
  do not demand an unaffordable prevalence study or upgrade publicity to use evidence.

### SYSE.7:7 - Conformance Checklist

- [ ] One receiving engineering decision, its decision subject, and the decision Work are named.
- [ ] Applicable existing results are reused with recoverable interpretations and returns to the decision;
      added content answers a material gap.
- [ ] Every selected description has a source episteme and edition, claim content, `EntityOfConcern`,
      effective reference scheme, configuration or effectivity where material, modeled interval, and use.
- [ ] Each claim's subject or intended referent is identified without merging distinct subjects or kinds by name.
- [ ] Model purpose, assumptions, omissions, scale, units, tolerances, and interpretation are sufficient for the
      receiving decision.
- [ ] A `U.View` claim cites a viewpoint episteme and obtaining E.17.0 conformance; otherwise *view* stays
      ordinary source wording.
- [ ] Publication occurrence, form, carrier, rendering, and source episteme remain separate where their
      identities change reliance.
- [ ] Every material “trace” is resolved to a relation or marked as an unsupported correspondence.
- [ ] Cross-description comparison aligns or explicitly distinguishes subject, configuration, interval,
      reference scheme, scale, and tolerance. Where several descriptions support one decision, the account shows that the claims hold together over the uses and configurations the decision covers, or identifies the limits of that conclusion.
- [ ] Claims about physical realization, benefit, safety, compliance, and acceptance use their own evidence;
      description consistency supplies only its stated comparison result.
- [ ] AI-generated, transformed, or summarized descriptions retain source provenance, subjects, check
      results, and reliance limits.
- [ ] For continued uses needing maintenance, the Agent, assignment, capability, authority, triggering
      observations, and refresh Work are stated for the affected entries.

- [ ] The returned account explains what the descriptions jointly establish for the requested design, installed configuration or operating choice, and identifies any contradiction, unsupported relation or remaining uncertainty that affects the choice or its required justification.

### SYSE.7:8 - Common Failures and Repairs


| Failure | Repair |
| --- | --- |
| Treat a list of documents or views as the whole purpose | Deliver the documents the parties agreed on. For the engineering decisions, find the claims the team will rely on and add descriptions where the missing information could affect the work or its outcome. |
| Treat one repository as one model | Recover each claim-bearing episteme, source edition, subject, scheme, and use independently of storage co-location. |
| Treat same names as same subjects | For the time of each claim, look up what the name picked out. Compare installation and replacement histories for a unit, design specifications for a type, and the configurations to which each claim applies (§4.1, step 2). |
| Count links as traceability | For each material link, name its participants, relation, relying decision, and failure consequence. |
| Call every publication face a view | Apply `E.17.0` only when `U.View` membership matters; otherwise name the publication form and bounded use plainly. |
| Let a simulation stand for the plant | State the modeled subject, assumptions, validity boundary, and evidence needed for the physical claim under `SYSE.10`. |
| Freeze one baseline as lifecycle truth | Keep configuration and effectivity under `SYSE.13`; refresh affected claims and relations when the world or source changes. |
| Demand one shared ontology | Preserve distinctions specialists need. Share meanings where they coincide and the benefit justifies the work. Map the others explicitly or state the unresolved differences. |
| Create a digital twin by label | Name the selected subject, description/model set, automation, observations, current use, evidence, and maintenance Work; drop the label if it changes nothing. |
| Accept generated correspondence by confidence score | Treat it as a candidate episteme; inspect sources, subjects, relation, exceptions, and decision consequence. |
| Let specialists exchange files without a receiving use | Use `SYSE.9` to state the requested professional contribution, receiving decision, acceptance condition, and result to return. |
| Make the pattern or account act | Name the Agent, Method, and performed Work; epistemes describe, support, or constrain through use relations. |

### SYSE.7:9 - Consequences

**Benefits.** Decisions can use several specialist descriptions with their different boundaries intact.
Contradictions identify affected claims and decisions. Model, configuration, and evidence changes reopen bounded uses
rather than the whole project. Publication can be tailored to readers without changing source claims.
Automation can check more relations because the relation kinds and subjects are explicit.

**Costs.** Each comparison needs the subjects, editions, interpretations, applicable configurations
and selected correspondences to be recoverable. Continued reliance can require work to keep this information current. Some attractive links may remain unsupported. Specialists must expose enough of
their assumptions for the receiving decision, and the integration team must understand where formal checks stop.

**Risks.** The account can grow into a master-model bureaucracy. Require a receiving decision for each
maintained entry. Stop maintaining an entry when no current or required future use depends on that work.
Aggressive minimization can omit a slow feedback channel; ask what decision would become unsound if the
omitted claim failed.

### SYSE.7:10 - Rationale

An engineering decision can need claims from descriptions with different purposes and omissions. Preserving
their subjects and configuration applicability keeps the comparison about the intended case. Exposing conflicts and connecting
candidate and intended descriptions to evidence from actual realization and operation turns gaps into questions
for the engineering Work that can change the System or revise the decision.

The ensemble is decision-bounded because no description is complete for every use. The same plant can require
different selected structures and representations for control design and maintenance. Choose and relate
descriptions by the claims that must be jointly usable now.

### SYSE.7:11 - SoTA and Source Use

**Working question.** Once engineering descriptions are available and controlled, what further work makes
their claims usable together for one decision? The selected answer is an authored combination: retain adequate
data-management arrangements, then establish only the missing claim-level interpretation and applicability.
Keep that result available to the decision and to the changes that can defeat it.

[NASA's Technical Data Management treatment, §§6.6.1.2–6.6.1.3](https://www.nasa.gov/reference/6-6-technical-data-management/)
is a serious alternative. It selects needed data, addresses adequacy and consistent use, defines exchange
conventions and responsibilities, and weighs acquisition burden. It also permits existing contractor arrangements
when they meet project requirements. **Adopt** that selection and reuse principle. A tailored implementation may
already provide all the content review this decision needs. Retain an applicable result whose claim interpretation,
configuration basis and receiving use remain recoverable.

R8, *Systems Engineering*, on asynchronous development of system descriptions, motivates the return from a revised model to each installation in §4.1, step 10. The [Pact Broker](https://docs.pact.io/pact_broker/can_i_deploy) checks which versions have been verified together against software contracts. The same question arises for the sensor and firmware in §5. For physical use, check the installed path as well. Neither version history nor a successful exchange of messages establishes the age or accuracy of a reading.


Both arrangements need the specialist interpretation. This pattern additionally asks that the material
correspondence, applicability and return remain recoverable. Accept the work of recording and maintaining them
when dependent decisions or changes would otherwise require reconstruction or risk reusing the wrong result.
For a one-off decision, a short explanation in its existing record may suffice. A maintained shared account earns
its cost through Work that relies on it; stop maintaining entries under :9 when that work is no longer needed. Total effort depends on how often the
result is reused and how often its basis changes.

A shared semantic model is another serious alternative when recurring exchanges justify the conversion and
maintenance. The [landing-gear case in Wu et al. (2025)](https://doi.org/10.1016/j.aei.2025.103490) combines shared
model semantics, conflict handling, traceability and versioning. **Adapt** that joint treatment in :4.1 moves
4, 6 and 10. Use an existing common model when it retains the distinctions needed by the decision; use explicit
correspondences between specialist descriptions when conversion would lose a needed distinction or cost more
than maintaining those correspondences. For HP-2, either arrangement must preserve the sensor variant and its
timing and error bounds. **Reject** shared names or storage co-location as substitutes for that relation.
The case supplies a feasible arrangement, not evidence that one architecture wins across domains.

**Bound the reliance on each comparison.** [Riedmaier et al. (2021), §§2.5 and 7](https://doi.org/10.1007/s11831-020-09473-7)
distinguish validated conditions from the intended model application and examine uncertainty: **adopt** that
distinction in :4.1 moves 5 and 8. [Schwarzburg, Trauer and Rebentisch (2024), §§5.2–5.3](https://doi.org/10.1017/dsj.2024.14)
examine model history, competence, access and decision risk: **adapt** these as questions for a consequential
unresolved reliance under `SYSE.10`, without importing an exploratory confidence score as an acceptance threshold.
The study's small non-probability sample cannot establish comparative industrial effectiveness.
These sources limit what either data arrangement can warrant: internally consistent claims need a
qualified basis for the physical use.

For optional AI assistance, **adapt** the task-specific allocation proposed by
[Pradas Gomez et al. (2025), §§4–5](https://www.cambridge.org/core/journals/proceedings-of-the-design-society/article/team-of-three-the-role-of-generative-ai-in-the-development-of-design-automation-systems-for-complex-products/2DB8CA17B63C63EA1C0C57F349769C7E).
In :5, the AI System proposes correspondences; the assigned engineers check their sources and implications
before accepting reliance. Section 4.3 distinguishes the work each performer did from the resources used in it. The source offers a conceptual model for choosing
contributions. Its survey and literature review do not establish how well the proposed HP-2 arrangement works.
Decision authority must be established separately from that source and from assigning the work.

**Reconsider the choice** when a material relation cannot be recovered before use, a changed configuration or
source defeats its applicability, or a different arrangement supplies the same needed distinctions with less
total work. Reopen the affected claims and return them under :4.1 move 11 and :4.3. A credibility gap goes to
`SYSE.10`; a configuration-identity gap goes to `SYSE.13`; a changed description used by Work returns through
`SYSE.19`. Preserve the usable remainder. This is also the limit on :12's return to `SYSE.6`: only an account
applicable to the same architecture decision, configuration and horizon can inform it.



### SYSE.7:12 - Relations

- `C.2.1` supplies episteme identity, `EntityOfConcern`, effective reference scheme, and edition discipline.
- Use `C.2.P.DR` when a declarative description could suggest more than it warrants. Use `C.29` to choose or interpret a mathematical representation for the engineering question or to check a proposed transfer.
  Check which engineering relation it preserves, which differences it can hide and how far the inference carries.
- `E.17.0` supplies the dependent `U.View` membership and viewpoint-conformance relation; `E.17` and
  `E.24.PUB` keep selected episteme, publication occurrence, form, carrier, reader, and use distinct.
- `A.6.3.RT` helps an engineer change the representation of the same `EntityOfConcern` when the new language or reasoning medium supports a needed inspection, comparison or calculation. Establish the identity of the actual subject and the grounds for the resulting claim separately.
- `A.10`, `B.3`, and `G.11` govern evidence reliance, assurance, and source-edition currentness. `SYSE.10`
  specializes the return from research, models, and trials to engineering decisions.
- `E.15`, `C.27`, `SYSE.13`, `SYSE.14`, and `SYSE.19` govern configuration continuity, temporal claims, change,
  release, and revalidation when those are the current problems.
- A compatible `SYSE.1` result can supply the scope and intended-result frame for the same subject and decision.
  It does not prescribe Work order. If it does not fit, use a qualified direct source or record the missing
  result. Descriptions remain governed by their own subject patterns.
- A compatible `SYSE.7` account can inform `SYSE.6` when it supports retaining or changing the architecture choice
  for the configuration and horizon of that decision. The account neither authorizes nor entails that decision. If the account
  cannot serve the use—for example, because it is unavailable, stale, outside scope, or incompatible—`SYSE.6`
  uses a qualified direct source or records that missing result.
- `SYSE.7` supplies a MethodDescription or representation input to `SYSE.19` only for the named receiving use.
  Description order or conformance does not establish Method order or effectiveness. If the account
  cannot serve the use—for example, because it is unavailable, stale, outside scope, or incompatible—`SYSE.19`
  uses a qualified direct source or records that missing result.
- When the current problem is requesting and accepting a professional contribution, apply `SYSE.9` to that
  result and receiving decision. When other Work needs a description, the Agent performing it uses the source
  episteme through the subject, configuration, evidence and use relations its governing Method requires.
  Return the result of that Work to its named receiving use.
- Engineering profiles may require different description Methods when their subjects, formalisms, evidence,
  and realization relations change the working move.

### SYSE.7:End
