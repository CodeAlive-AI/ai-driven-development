## C.36 - Cultural Evolution and Cultural-Evolution Engineering

> **Tech-name:** `CulturalEvolutionEngineering`
> **Plain-name:** cultural evolution and cultural-evolution engineering
> **Type:** Conceptual and project-use pattern (C)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.36:1 - Problem frame

Use this pattern when the project question is about how a culture, style, tradition, discipline practice, method family, work family, canon, recognition regime, selection regime, or mediating system changes and can be deliberately influenced.

When changing participants, tools or questions puts a shared method out of reach, C.36.RP helps make its use and development obtainable: locate the missing contribution, arrange its use and retain the means of renewal.

Typical first-use situations:

- an engineering group treats its product family, toolchain, platform family, research program, or AI-agent framework as an evolving set of variants rather than one fixed system;
- a scientific, medical, pedagogical, engineering, music, dance, organizational, or AI-agent discipline is changing through related methods, work products, training forms, memory epistemes, recognition regimes, and selected variants;
- a music or dance steward needs to compare style, genre, technique, scene, canon, platform, or tradition labels without assuming that the label names one root kind;
- a project lead wants to influence the evolving practice—for example by changing how variants are generated, transmitted, recognized, selected, remembered, measured, or refreshed, or by changing a Method family, Work family, assignment, mediating architecture, or performed intervention.

#### C.36:1.1 - What goes wrong if missed

The team treats culture as shared vocabulary, treats style as a genre tree, treats a platform as the cultural object, treats a QD archive as the decision, or treats one scalar popularity or quality score as cultural development. The project can then generate many variants but still lose the relations that make those variants transmissible, recognizable, selectable, retained, refreshed, or turned into work.

#### C.36:1.2 - What this buys

The practitioner gets one small statement of the cultural relations now supported, what is changing or worth continuing, and the next action or stop. Add collective holons, local system-role kinds, classifications, assignments, Work and Method families, canon or memory epistemes, architectures, measurements, and refresh relations only when the claim needs them.

#### C.36:1.3 - First useful move

What change in the practice is the recipient trying to understand or bring about? A school choosing whether to keep an archive for its next class can use evidence that a teacher and learners retrieved a variant and performed it under the conditions that class will have. If the teacher was to pass on an amended score, establish that the learners received that amendment from the teacher. A claim about what they learned requires evidence of the retained distinction or capability. To credit the teacher with a change in later playing, trace what the learners used in that performance to what the teacher supplied. To estimate how widely the change spread, identify the eligible classes and how their use was observed. A question about the history of a change can require distinguishing two sources even when the school plans to teach the same score next term. Pursue the connections that settle the question asked.

When a card helps retain or share the result, use:

```text
CulturalEvolutionCaseCard@Context:
  CaseRef:
  CaseScopeOrModelUseBoundary:
  CollectiveHolonOrDisciplineScope:
  VariantRefsOrDescription:
  TransmissionRecognitionSelectionOrMemoryRelations:
  MediationOrMeasurementRefs?:
  PublicationRefs?:
  CurrentEvolutionaryQuestion:
  ApplicablePatternRefs?:
  NextActionOrStop:
```

`@Context` is part of the card's context-qualified retrieval name. `CaseScopeOrModelUseBoundary` names the project, discipline, scene, product-family, publication, or model-use boundary of this case. This boundary stops a local trend from becoming the whole culture merely by wording.

`PublicationRefs` is optional: when a publication distinction matters, name only the E.17 source-backed face or E.24.PUB publication occurrence, publication form, presentation carrier, audience-declaration episteme, bounded-use-declaration episteme, or availability claim needed by this case. The card does not require a complete publication record.

Actual access, reliance, use, and Work stay outside this field unless their own relations or occurrences are separately current.

Variants may be generated, retained, inherited, or observed. An archive or front claim still uses C.18 or C.19.

Expand the card only when later use needs more detail. Possible additions include:

- direct participation or position relations;
- local system-role kinds, separate System-classification judgments, assignment species and obtaining occurrences;
- Work and Method families;
- Method relation structures and descriptions;
- canon or memory epistemes;
- recognition and selection regimes;
- mediation systems or architectures;
- characteristic spaces;
- style or tradition term rows;
- publication relations;
- measurement; and
- refresh.

Each addition identifies its own object or obtaining relation; the card creates none of them.

The card is optional and keeps the case's claims together; their definition and testing remain with the patterns for those claims.

#### C.36:1.4 - Working scope

Many current projects no longer develop one isolated object. They shape, for example, product families, methods, research directions, medical and pedagogical practices, AI-agent frameworks, artistic styles, engineering traditions, canons, archives, frontiers, and recognition regimes as these evolve. The project often generates variants cheaply, while the hard work shifts to the relations that determine what is produced, recognized, retained, selected, used, changed, or kept current. That work can include, for example, problem production, characterization, archive stewardship, comparison, selected-set result declaration, actual publication, local choice, performed Work, effect measurement, and refresh.

Cultural evolution is current when the question is how a collective or discipline generates, transmits, recognizes, selects, retains, or changes variants. Memory or canon epistemes, recognition and selection relations, comparison, platform or algorithmic mediation, and changing Method families may all matter.

When the case asserts a particular occurrence as `U.Work`, recover each performer through A.13 and let A.15.1 independently admit the dated Work occurrence and enacted Method. Evidence can establish the presence or recurrence of a practice in a group at the precision required for that claim while leaving the identities of particular participants open.

Include A.2.1 assignment refs and F.6 when the case or receiving use represents precise assignment-bound attribution. The A.13 assignment basis remains required for actual Work even when those fields are omitted; missing or failed F.6 attribution alone leaves independently admitted Work intact while its independent A.13/A.15.1 grounds still hold. A local system-role kind, classification judgment, assignment species, assignment occurrence, Work occurrence, Method, effect claim, responsibility relation, and family description remain separate.

This pattern provides a first-use cultural-evolution case. The same pattern can serve engineering product families, scientific research programs, medical disciplines, pedagogy, music styles, dance styles, organizational cultures, and AI-agent framework evolution because it begins with existing FPF objects and relations rather than domain labels.

### C.36:2 - Problem

Culture, style, tradition, genre, scene, practice, platform, regime, technique, and developmental-machinery wording is useful in source and project prose, but one label can refer to different objects or relations. For example, it may name:

- a method family or method relation structure;
- a work family or family of performed works;
- a local system-role kind, its classification judgment, or a separately obtaining system-role-assignment occurrence;
- a discipline or collective holon;
- a canon or memory episteme;
- a recognition, selection, measurement, or visibility relation;
- a mediation system, product architecture, platform architecture, or algorithmic mediator;
- an archive, front, current pool, selected set, lineage, or edition set;
- a publication label or cross-context term bridge.

If the project accepts the word as ontology, FPF grows a second ontology beside method, Work, system-role kind and assignment, discipline, episteme, architecture, selection, publication, and refresh. If the project hides the case as an example inside open-ended search, the cultural-evolution question becomes invisible and the first useful move is lost.

### C.36:3 - Forces

| Force | Tension |
|---|---|
| Domain recognizability | Music, dance, medicine, science, engineering, and organizations need familiar words such as style, tradition, technique, school, canon, platform, and regime. |
| Ontological parsimony | Familiar domain words can express existing objects or relations. Resolve an ambiguity when it changes the claim; do not infer a new root kind from the word alone. |
| Variant-set usefulness | Open-ended search, archives, fronts, pools, and selected sets help keep evolving alternatives visible. |
| Cultural-evolution specificity | Variant generation and retention alone do not name transmission, recognition, memory, canon, system-role assignment, method-family evolution, or mediation. |
| Continuation and intervention value | A project may keep a sufficiently supported practice or change an identified generation, transmission, recognition, selection, memory, Method, Work, mediation, measurement, or refresh relation. A proposed change must warrant its burden and displaced work. |
| Didactic economy | The first-use pattern must be readable without becoming a cultural-evolution textbook or a list of every possible overread. |

### C.36:4 - Solution

**What will the next participants be able to do, change and pass on?** A practice can become more common because more participants encounter it, because they favour it over alternatives or because they repeatedly turn different examples into much the same way of working. Each explanation suggests a different intervention. To tell them apart, follow what the participants could draw on, what they made of it, what they used and what became available to others as a result.

State which variants and cultural relations the evidence supports, for which population and period. Give the decision or the explanation the project needs and identify any uncertainty that could change it. Use the more detailed tests below where the claim calls for them.

An admitted System may perform dated Work, and that Work may enact a Method. Work and Method families may organize comparison. Variants may be preserved, transmitted, selected, suppressed, or refreshed through canon or memory epistemes, recognition and selection relations, mediation systems or architectures, measurement or visibility relations, and publication forms.


These are separate facts. For a particular occurrence asserted as `U.Work`, recover each performer through A.13 and let A.15.1 independently admit the Work. Add assignment refs and F.6 when precise assignment-bound attribution is represented; this does not make the A.13 assignment basis optional for actual Work. Keep families, assignments, Methods, epistemes, and selected structures distinct from the performers and Work.

Cultural-evolution engineering proposes or performs a deliberate change to one or more of these relations. Proposal, performed Work, actual transformation, measured effect, responsibility, authority, selected structure, and publication are different claims. Assert each as obtaining only when its own predicate is satisfied.

Ask what would count as the change for the decision at hand. A decision to adopt a method may already be enough to schedule its introduction. A first execution can settle whether someone used it on that occasion. To entrust another group with the work, establish what the recipients can do with the tools, instruction and help they will actually have. If the practice includes an adviser or a shared tool, successful use with that support can meet the commission. A claim about performing without that help calls for evidence under the changed condition.

For continuation through a change of participants, identify the operation or result that must persist and the variation the receiving use allows. Work through the occasions for which the practice is to remain possible. Check which permissions, capabilities and material the successors can use, which must be renewed, and whether earlier work leaves them available in time. The same participants need to remain involved only if that is part of the claim or a necessary condition. To report past continuation, establish the occurrences and links that the stated criterion requires.

To trace transmission, identify what was to pass from the source to the recipient and what would establish the outcome in question. A receiving archive can confirm delivery of an amended part before an ensemble plays it. For a claim about a practice, establish the distinction or operation acquired, retained or put to use as the claim requires. Decide what may vary while it remains that practice. Link the relevant outcome to the claimed source. One documented handoff can settle a question about receipt. Similar performances can also arise from separate invention or a common third source. The evidence may identify an immediate teacher, peer or publication while leaving the first inventor unknown. Seek that earlier history when the question depends on it.

To explain how a practice arose from contributions selected and transmitted by different groups, trace when and how those contributions reached the same work and what determined which were used. Who could choose among the variants? A specialist might have assigned work to others, or only one variant might have remained available. Where learning to choose is part of the explanation, establish who acquired that ability and how. That explanation may settle the inquiry. If the inquiry also reveals an achievement missing from the available methods, [C.39.SMS](100-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md) uses it to reopen the subject of a synthesis. Ask what a practitioner can now derive and which variants an intervention would make available for later use.

**Where does one variant gain ground over another?** Start with the population change you want to explain. Whose work is counted, on what occasions, over which period? Trace a difference between the ways of working that matters to the result. Decide which changes would still count as instances of the same Method (A.3.1:4.7). When a variant combines contributions, trace the source of each. A group can acquire the same operation through several routes.

* **Which variants reached whom?** Compare what different contributors could supply with what participants actually encountered. Who decided what to show? A few contributors may supply most of the examples. When contributors who favour a variant gain a larger audience, its share of what participants see can rise even if each contributor keeps offering the same mix.
* **What did recipients reproduce or change?** Compare what the recipient encountered with what they took from that source. What did they use or pass on? What did a colleague or a tool supply, omit or change (C.36.MC:4.5–4.6)? A recurring alteration during reconstruction can make one variant common even when its sources rarely supply it. Find where the alteration occurs. It may be an improvement worth keeping.
* **Where was there a choice?** Compare uses on occasions that called for the same result. Which alternatives could each participant actually use then? Who assigned the work? Who supplied a default, and who could choose another method? If assignments change, ask how often the occasion for each variant arose. To investigate preference, look for decisions where the alternatives were genuinely available to the chooser.

**Follow the result into the next round.** Which performances become demonstrations, who can learn from them and who can still introduce a different variant? A selection rule can change the material from which the next participants learn. Conversely, a practice that recipients routinely change can alter what the selectors will have to choose from. Where a tool, colleague or archive can restore an unused variant, check how a successor can obtain it in time (C.36.RP:4.3–4.6). Reopen the account when the participants or the means of access change. Use the comparisons that distinguish the explanations relevant to your decision. Several processes may be at work together.

**How can a joint practice survive a change of participants?** *What do we want to keep doing together? What makes our actions fit? Which parts do people acquire together, which separately? Who can now work with whom? What could go wrong when they combine what they learned? How could they recognize and correct the mismatch in time? What will the next participants inherit from that change?*

Trace the same work twice. First follow what each participant picked up, from whom and with what changes. Then follow who actually works together, which choices they make and what each can tell about the others’ choices in time to respond. Keep the links between those accounts. A new assignment can bring two familiar routines together for the first time. Conversely, regrouping participants can preserve a practice without anyone changing a routine.

**Example of a change that counts of individual use would miss.** Two groups use the same two marks for ‘ready’ and ‘waiting’, with the meanings reversed. Half the senders follow each convention and so do half the recipients. Everyone sends or reads one message and uses their own convention. Pair people who share a convention and every message is read as intended. Pair them across groups and every message is misread. The frequencies of the two conventions in each role are identical in the two arrangements.

**Back to the practice.** Are the new combinations possible at all? Trace an assignment, a common source or a coordinating action that allows or prevents them. Before restricting a local choice, find which successful collaboration would be lost with it ([C.39:4.3.4](99-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39434---devise-and-revise-families-of-methods-of-thought-and-action)). If a wider choice of partners matters, find what each partner would have to distinguish and when ([C.32.LCA:4.4](77-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)). Test separately what changes when the same partners lose a source of information and when different partners have the same means of communication. Keep assistance that belongs to the practice.

A participant may have learned to follow a partner’s lead. Someone who knows a convention may also have to remember to signal it. Reconstruct what they had agreed before judging their interpretation. To check whether they remember to signal during other work, observe the occasion before asking them to recall the agreement. The question itself could remind them ([A.15.8:4.2.1](../07-cluster-a-v---constitutional-principles-of-the-kernel/22-a-15-8---work-performance-configuration-and-recovery-testing.md#a158421---recover-the-past-and-remember-what-to-do-in-time)).

To rely on a convention after a replacement, find out how a newcomer can acquire it, recognize the occasion and act in time. Who will still be able to demonstrate, correct and renew it? If only one team will continue doing the same work with the same support, its established performance may already settle that choice.

For a claim about a group, specify the unit, period and criterion for use. Count plays as play events. For a count of people or teams, establish how many distinct recipients or users meet the criterion. If estimating a proportion from a sample, explain how the observations represent the population and how much uncertainty matters to the decision. Date the work as well as the arrival of its evidence. A growing file of confirmations may document earlier uses. When a network expands, the number of users can rise while the proportion using the method stays the same. For a claim about continuing members, compare their opportunity and use across the periods. Linked records can establish individual histories. Counts and known entries or departures can also settle a question about the group. If seven ensembles in all were eligible across two seasons and five distinct ensembles performed in each, at least three performed in both. A claim about one named ensemble, or about who transmitted the practice to whom, needs evidence of that particular connection.

For a target stated as a minimum, count the confirmed qualifying cases. Reaching the minimum settles that criterion. To decide whether it has been missed, include unreported cases that could have qualified during the period. For a deadline still ahead, include uses that could still take place. If even an upper bound falls short, the target is out of reach. Where several groups need the same remaining teacher or session, check which uses can take place together before promising the target can still be met. If the evidence settles neither outcome, report the confirmed count and what could change the decision.

A causal claim about an intervention needs grounds that distinguish its effect from other changes that would produce the same observations. Use C.28 for that inference. A project with the authority and a sufficient practical reason can decide its own next action while a claim about the wider population remains open.

When the question is how the practice may develop, retain credible hypotheses whose differences could change the continuation, forecast, or warranted use. State the uncertainty that matters; a fixed number of hypotheses is not a completion condition. Use `B.5` and `B.5.2` for a needed hypothesis account and its consequences. A bounded forecast or continuation may be complete on the available basis while a stronger explanation remains unresolved.

Select a new observation or intervention when its attainable result can improve that use enough to warrant its whole cost, delay, participant burden, and displaced work. Include the effort of designing and describing a proposed study, before treating it as an available option.

Use `C.11.DUA` when that connection between a demanded inquiry and its receiving value needs recovery, and `C.11` when a named deciding System and an already formed bounded choice exist.

Use the DPF or field Method that governs the selected inquiry to design and perform it; C.36 is not a general research-budget method. An unavailable or unhelpful probe withholds only the claim that needs it, not an independently supported current account.

Use `A.3.3` when the claim states a state space and transition law, `C.28` when the current use relies on a causal claim, and `A.15.7` for the next action during ongoing Work. Use `A.10`, `C.16`, and `C.27` for the evidence, measurement, and time questions that arise.

Use only the smallest form the task needs:

- `CulturalEvolutionCaseCard@Context` keeps a multi-relation case together;
- `StyleTraditionTermBridgeTable@Context` keeps a familiar local label connected to the recovered FPF value or relation;
- `CulturalEvolutionInterventionCard@Project` retains an intervention when proposal, Work, effect, or later comparison needs explicit identity.

These forms assemble existing FPF values; cultural labels retain the object or relation meaning recovered for this use.

#### C.36:4.1 - Style And Tradition Term Bridge

Retain a clear source-local meaning. When ambiguity changes the cultural claim, state which object or relation the label names. Use F.17 when a durable term account is needed, F.18 when a durable name needs restoration, and F.9 when cross-context substitution or claim transport requires a Bridge. The following optional table can retain those results:

```text
StyleTraditionTermBridgeTable@Context:
  SourceLabel:
  SourceContext:
  RecoveredFPFValueOrRelation:
  ApplicablePatternRef?:
  SenseCellRefs?:
  BridgeRefs?:
  AdmissibleUse:
  BlockedUse?:
  CurrentnessCondition?:
```

The table records the term meaning and any independently established Bridge used by the case. It need not introduce a new name, term row or Bridge when an existing interpretation suffices.

For music and dance, a label such as `prog`, `post-prog`, `contemporary`, `hip-hop`, `battle`, `TikTok dance`, `canon`, `school`, or `technique` may point to different FPF values in different contexts. Resolve the meaning needed for this use before relying on an ambiguous label.

When the claim concerns a retained style, name what varies and what the comparison retains. Depicting a new scene in a retained visual style changes the represented content; depicting the same scene in different styles changes the style. These are different preservation relations. Say which works or variants are compared, by what relevant features, and for which use.

A stylistic similarity alone does not establish that an audience recognizes or likes the work, that a performer can reproduce it, or that its method has been transmitted; those conclusions need the corresponding recognition, response, performance or transmission relation.

#### C.36:4.2 - Intervention Card

Work back from the change sought in the practice. Who would have to do what differently? Trace what participants can select, teach, adapt, use or retain. If they already receive it, establish what could change its use. Choose a relation the project can influence and explain how the change could reach the intended work. When the change depends on several contributions, explain how their arrangement and conditions can produce the required result together. Where one participant receives another’s contribution, trace what was preserved, changed or combined. Independent choices can also produce a common pattern under shared conditions. Identity of a variant matters where the claim requires it. An existing arrangement can already support the intended use.

For a proposed change, follow its consequences in both directions. If the selection rule favours one method, what would still prevent another method from being tried if the rule changed? If you make a second method available, who can choose it, and how would the result of trying it affect what is offered next time? Compare the resulting work and the repertoire it leaves with those under the present arrangement. If preserving an alternative matters, identify who can sustain it and what doing so will cost. A useful repair can be as small as giving the next person who has to choose access to the contributor who knows when the alternative works.

If a change makes a new combination of participants possible, carry the proposed arrangement back to the joint practice in §4. Does the work still provide occasions to learn how the parts fit? A coordinator who always makes the match can secure today’s result while removing those occasions. This matters if others will later take over the choice.

Use an intervention card when the project needs to identify a proposed or performed intervention later. State the action, the relation expected to change and what would warrant continuing, revising or stopping. For example, a festival might offer earlier jury feedback so instructors can use it in the next syllabus revision. An approved syllabus revision establishes which change the editor adopted. A draft produced from the feedback establishes what the proposed text says. To report adoption, identify the editorial action or the rule that put the revision into effect. To establish that classes used the selected variants, examine the teaching and work of those classes. To attribute a difference in use to earlier feedback, examine what else changed and what grounds the comparison. Use A.15.2 for the plan and A.3.4 for a claimed actual change.

Keep proposal and performance separate. The full card below is an assurance expansion, not a first-use form.

Open its Work, assignment, transformation, effect, architecture, and publication fields only when those identities matter. `AffectedMediationSystemOrArchitectureRefs` names actual mediating Systems or architectures only. Publication refs name only the objects needed by the intervention; omit them otherwise. Actual access, reliance, use, and Work stay outside this field unless separately at issue.

When the account identifies a particular intervention as `U.Work`, establish the A.13 basis for each claimed performer and admit the occurrence under A.15.1. An assertion of precise assignment-bound attribution also requires the relevant assignment and F.6 grounds. For a report on how many classes received an intervention, delivery evidence covering the relevant classes may suffice while individual operators remain unidentified. To report use in those classes, establish use at the claimed scale.

Add actual change and a Work-to-change relation only when each independently obtains. An effect can obtain without manufacturing a performer, assignment, or Work.

Recover unresolved claim-bearing *role* wording through E.10.ROLE; a local system-role kind and classification judgment remain independently optional.

```text
CulturalEvolutionInterventionCard@Project:
  ProjectWorkOccurrenceRef?: U.EntityRef constrained to U.Work
  InterventionCardProjectUseRelationRef?: U.RelationRef, only when a named pattern defines this project-use relation and the occurrence obtains
  InterventionRef:
  CulturalEvolutionCaseRef:
  ProblemCardRef?:
  TargetedRelation:
  AffectedMethodFamilyRefs?:
  AffectedWorkFamilyRefs?:
  AffectedAssignmentSpeciesRefs?: U.RelationKindRef, each constrained under U.SystemRoleAssignment
  AffectedAssignmentOccurrenceRefs?: U.RelationRef, each constrained to U.SystemRoleAssignment and paired with its species
  AffectedCanonOrMemoryEpistemeRefs?:
  AffectedSelectionOrRecognitionRegimeRefs?:
  AffectedMediationSystemOrArchitectureRefs?:
  PublicationRefs?: refs to the E.17 source-backed face or E.24.PUB publication occurrence, publication form, presentation carrier, audience-declaration episteme, bounded-use-declaration episteme, or availability claim needed by this intervention
  VariantSetOrPortfolioRefs?:
  TransformationFlowStructureRef?: independently selected E.18 TransformationFlowStructure
  P2WCarryThroughRef?:
  WorkPlanRef?:
  InterventionSystemRoleKindRef?: U.KindRef resolving to one local system-role kind
  InterventionSystemRoleClassificationJudgmentRef?: reference to the C.3.2 classification judgment
  InterventionAssignmentSpeciesRef?: U.RelationKindRef constrained under U.SystemRoleAssignment
  InterventionAssignmentOccurrenceRef?: U.RelationRef constrained to U.SystemRoleAssignment
  PerformedInterventionWorkRef?: U.EntityRef constrained to U.Work
  PerformedInterventionWorkAttributionRefs?: refs to obtaining F.6 performedUnderAssignment relations only when the card or receiving use expressly represents attribution
  ActualTransformationRefs?:
  WorkToTransformationOrEffectClaimRefs?:
  MeasurementRefs?:
  EffectClaimOrRelationRefs?:
  RefreshRef?:
```

`@Project` is part of the card's retrieval name. It establishes no project entity, composite-work identity, context, authority, viewpoint, or parthood.

When the card is used in a project, `ProjectWorkOccurrenceRef` identifies the composite `U.Work`, and `InterventionCardProjectUseRelationRef` identifies the relation by which that Work uses the card. The suffix or either reference alone establishes no project locality. The proposed intervention, card, and project Work remain separate.

Use the expanded identity fields only when a later claim or comparison needs them. For performed intervention Work, recover each performer through A.13 and let `PerformedInterventionWorkRef` name an independently admitted A.15.1 `U.Work`. `PerformedInterventionWorkAttributionRefs`, assignment-species refs and assignment-occurrence refs are optional fields used for precise assignment-bound attribution through the same obtaining A.13 assignment. The assignment basis remains required for actual Work when those fields are omitted.

A proposal omits Work and attribution fields. A local system-role kind and classification judgment remain optional and separate. Assignment establishes no classification, Work, capability, functioning, authority, or responsibility.

**Responsibility and change.** A positive responsibility claim needs an admitted domain predicate through `TargetedRelation` or `EffectClaimOrRelationRefs`; otherwise return A.6.RCD's `missing-governor`. `ActualTransformationRefs` may cite only changes independently identified under A.3.4.

**Flow representation.** `TransformationFlowStructureRef` may cite an E.18 transformation-flow structure selected under A.22. Membership or adjacency in that structure proves neither actual change nor a Work-to-change link.

**Work-to-change.** A positive link from intervention Work to an actual transformation or effect needs a direct predicate that obtains for those participants, an A.6.1 application binding when that declaration supplies the link, or an admitted A.6.RCD local claim. If none applies, return the reason-specific non-assertability result.

**Effects and production.** A.15.PROD answers only its production-work, entity-inception, or completion question; it does not supply the Work-to-change link. An effect that does not require Work stays on its own relation. Observing a value alone does not prove the effect.

The intervention card keeps the proposed intervention, targeted relation, and next applicable pattern together; it neither authorizes Work nor establishes that a targeted effect obtains.

For planning and performance, use E.18.1 for P2W carry-through, A.15.2 for work planning, A.13 and A.15.1 for actual performers and independently admitted Work, and A.2.1/F.6 only when precise assignment-bound attribution is expressly consumed. Use A.3.4 for actual change. A.15.PROD may answer one production-work, entity-inception, or completion question; the Work-to-change link still uses the direct predicate, A.6.1 binding, A.6.RCD local claim, or non-assertability result above.

For the next question, use:

| Question | Use |
| --- | --- |
| Archive or pool treatment | C.18 or C.19. |
| Selected-set result | G.5. |
| Local choice | C.11. |
| Generated or discovered result intended for architecture use | C.35's first result: a sentence identifying the result and its kind, the organization it concerns and whether the claim is established, refuted, unestablished, or a proposal, including any unresolved basis, the supported next use and any material condition, limitation or return. |
| Architecture question | C.30. |
| Refresh | G.11. |
| Audience availability | E.24.PUB for the publication occurrence, form, carrier, audience, bounded use and availability. |
| Publication as a source-backed projection | E.17. |

#### C.36:4.3 - Evolution Sense Split

When generic *development* or *evolution* wording still hides the changed or represented subject, needed continuity or membership, posture, direction or value basis, or direct owner, enter through `E.10.DEV` before this split. A recovered cultural-population or discipline-facing variant claim may continue here.

For a non-cultural population or lineage, use the domain-account branch of `E.10.DEV`: a sufficient supported account can finish the use; an architecture gap remains only when that FPF use needs a definition or relation the available account does not supply.

Open `E.10.MOVE` afterward only when a separately relied-on trajectory, route, path, ordering, posture, or representation ambiguity remains.

Then use this cultural split:

| Current question | Use |
|---|---|
| Generic development or evolution wording still hides the changed or represented subject, continuity or membership, posture, direction or value basis, or direct owner. | Use `E.10.DEV` first; return to C.36 only if the recovered claim is cultural-population or discipline-facing cultural evolution. |
| A bounded entity changes under conditions. | `A.3.4 U.Transformation`. |
| The question concerns a temporal aspect, currentness window, rhythm, cadence, or authored temporal claim. | `C.27.TA`, `C.27`, or `A.3.3` according to the claim. |
| An engineering project manages an evolving archive, front, current pool, selected set, edition lineage, or family of variants. | `C.18`, `C.19`, `G.5`, `G.11`, and `E.18.1`. |
| The question concerns a collective-holon or discipline-facing method, Work, system-role kind or assignment, canon, memory, recognition, selection, mediation, style, tradition, or intervention relation. | `C.36`. |

An engineering development loop may use C.36, but it does not automatically become cultural evolution. Use C.36 for that loop only when the question concerns the collective-holon or discipline-facing cultural-evolution relations above.

#### C.36:4.4 - Platform, Regime, And Attractor Wording

Use clear domain meanings. Recover the object or relation when platform, regime or attractor wording leaves an action-changing ambiguity.

- Platform, recommendation environment, visibility infrastructure, algorithmic mediator, or platform-regime wording may name a System, a System classified under a local system-role kind, another relation participant, a system or product architecture, recognition or selection relation, measurement or visibility relation, publication relation, model-use boundary, project scope, or source-currentness relation.
- Measurement regime wording may name a characteristic space, measurement relation, visibility relation, publication relation, dashboard relation, source-currentness relation, or comparison setup.
- For an attractor, basin, stable-dynamics, state-transition-law, or other mathematical-model claim, recover the model and the conditions supporting that claim. Use `A.3.3` for the state space and transition law, `C.27` for a temporal-adequacy question, and `C.29` when a separate representation, transfer, or reliance question remains.

  A clear style metaphor can remain ordinary wording; use `F.17`, `F.18` or `F.9` only for the unresolved term, naming or Bridge question.

### C.36:5 - Archetypal Grounding

For example, consider a dance school deciding how a festival’s feedback could change what students practise. Earlier feedback gives the editor an opportunity to change the syllabus. Instructors must then have access to the adopted revision in time to use it. What students practise depends on the tasks the instructors actually set. Each link suggests a different intervention if the preceding link already works.

**Example of choosing where to intervene in transmission.** A music school wants new ensemble leaders to be able to bring players in silently at a concert. The method uses a preparatory gesture that lets the players anticipate the beat on which they enter. In rehearsal a spoken count also works. Six of twelve leaders use the gesture in their recorded rehearsals. Should the school change which rehearsals trainees observe, change the teaching or keep the present arrangement?

Suppose the school gives trainees recordings of the twelve rehearsals. If the camera shows only the players, it leaves the six silent cues out of view. Check what other opportunities they have to see the leader. With only those recordings, changing the camera angle can make the gesture available. That change addresses access. It still leaves the school to find out what the trainees can do.

Suppose instead that all twelve recordings show the leaders clearly. In a trial with the players, trainees imitate the downbeat but omit the preparation. The players enter late. In this account, the trainees saw the complete cue and reproduced only its final movement. Have them compare entries with and without the preparation, then conduct a new entrance and listen to the result.

Now suppose all twelve leaders can already bring players in silently, and a rehearsal director assigned a spoken count to six and a gesture to six. The observed split then reflects the assignments. If the trainees also succeed in their concert work and can demonstrate the method to their successors, keep the arrangement for that purpose. If the next leaders must choose the cue themselves, let them decide with the performance setting known and the cue left open. If an experienced director will keep making that decision for them, the ability to carry it out may suffice.

The count of six was consistent with all three accounts. To choose an intervention, establish which part of the practice the successors need, how it could reach them and what they would still have to supply. For a claim about the effect of a change, compare what the successors achieved with what they could have achieved under the earlier arrangement.

The engineering-product-family and music-and-dance slices below show how unlike projects recover Methods, Work, variants, memory epistemes, recognition or selection relations, mediating Systems, and refresh without inventing one root culture kind.

The AI-agent slice separates a project's benchmark choice from performed change and from later evidence that a wider practice generated, copied, recognized, selected, retained, or lost variants. The neighboring-boundary table then gives reduced non-use cases for claims that stay with their direct patterns.

#### C.36:5.1 - Engineering Product Family

An engineering lead has an archive of candidate cooling-module designs, a Q-front over energy use and maintainability, competitor product families, and a roadmap pressure to keep more than one line current. The first C.36 question is not "which module is best?" but whether the project is shaping a product-family culture: shared methods, work products, review criteria, memory epistemes, local system-role kinds and any obtaining assignments needed for Work attribution, architecture-candidate generation, selection regimes, and refresh rhythm.

If the question is only archive or front treatment, use `C.18` and `C.19`. If the team is changing how the engineering organization generates, recognizes, retains, compares, and learns from module variants, explain those relations in a sufficient account, using the optional case card if helpful. Use `E.18.1` when problem-to-work carry-through is needed.

When that work yields a generated or discovered result intended for architecture use, use `C.35`'s one-sentence first result to state its supported use and any remaining condition before `C.32` candidate synthesis; the cultural-evolution case remains in C.36.

#### C.36:5.2 - Music And Dance Style Engineering

A dance community uses the same label for a battle practice, a theater style, a short-video platform format, a pedagogy, and a canon. C.36 first resolves the meaning needed for this case. A retained term row can state:

```text
StyleTraditionTermBridgeTable@Context:
  SourceLabel: "contemporary"
  SourceContext: festival choreography lab
  RecoveredFPFValueOrRelation: method family plus work family plus canon episteme plus recognition regime
  ApplicablePatternRef: C.36; A.3.1 and C.20 for the Method-family and discipline claims
  AdmissibleUse: compare variants inside this festival context and state what is being changed
  BlockedUse: treat the word as one root style kind across all dance contexts
  CurrentnessCondition: refresh when the festival, judging, pedagogy, or platform mediation changes
```

The term row identifies meaning. To consider a change to the style ecology, recover the relevant cultural relations. An expanded case card can show them:

```text
CulturalEvolutionCaseCard@Context:
  CaseRef: festival-contemporary-2026
  CaseScopeOrModelUseBoundary: festival choreography lab and its short-video circulation scope
  ParticipantsAndCollectiveScope: choreographer collective, dancers, teachers, judges, platform-mediated audience
  RoleWordRecoveryRefs: E.10.ROLE recovery for dancer, choreographer, teacher, judge, and viewer in this festival case
  DirectParticipationOrPositionRelationRefs: festival-performance, choreography-contribution, teaching, judging, and mediated-viewing relations when their domain predicates obtain; when an occurrence cannot be asserted, use A.6.RCD's reason-specific boundary: missing-governor, missing-information, factually unsupported, or the governing rule's inapplicable result
  WorkFamilyRefs: performance, rehearsal, teaching, judging, remixing, platform publication
  MethodFamilyRefs: floorwork method family, improvisation method family, duet-lift method family
  CanonOrMemoryEpistemeRefs: festival archive, teaching syllabus, exemplar video set
  SelectionOrRecognitionRegimeRefs: jury recognition, peer copying, platform recommendation, class adoption
  MediationSystemOrArchitectureRefs: short-video recommendation System
  PublicationRefs: festival programme form and published-video form under E.24.PUB
  MeasurementOrVisibilityRelationRefs: jury scores, replay counts, class adoption counts
  VariantSetRefs: choreography variants and teaching variants from the lab archive
  CharacteristicSpaceRefs: musical timing, body vocabulary, risk, teachability, audience recognizability
  affectedScopeRefs: festival scene, teaching network, platform circulation scope
  StyleOrTraditionTermRows: "contemporary" term row above
  CurrentEvolutionaryQuestion: change recognition and teaching methods without collapsing the style label into one root kind
  ApplicablePatternRefs: C.36; use C.18, C.19, G.5, A.3.1 and G.11 for the archive, pool, selected-set, Method and refresh claims made
  RefreshRefs: refresh when platform mediation, judging, canon, or teaching adoption changes
```

Suppose the festival needs six of its eight partner classes to teach the variant before it commissions a shared rehearsal. The timetable lists all eight classes, the archive records 90 plays of the clip, and judges scored the festival performance highly. These records can support scheduling, a report on recorded plays and an account of jury recognition. To make the rehearsal decision, count distinct partner classes in which the variant was taught during the agreed period. If six class records document it, the festival can commission the rehearsal on that criterion. Two confirmations and six outstanding reports justify saying that at least two classes taught it. After the period closes, suppose three classes confirmed teaching and three established that they taught no session using the variant. Even if both remaining classes taught it, the total could reach only five. The target was missed. If the period is still open, check which classes have time to teach and which share an instructor or a session before committing the festival. To credit the clip with supplying a change, look for its use in teaching or rehearsal.

The project's next move may concern the archive (`C.18`), the pool of variants (`C.19`), a declared selection (`G.5`), teaching, recognition or platform mediation. Use `E.24.PUB` for a publication occurrence or audience availability and `E.17` for a source-backed projection.

If the case also claims a new relation between parts and wholes, a new holon, model-use or scope reframe, feedback-down relation, whole reidentification, cross-scope frustration residual, or ethical conflict, keep the C.36 result and test the additional claim separately.

For example, use B.2 or B.2.P for MHT and whole reidentification; A.1 or the applicable System or holon pattern for kind and boundary claims; B.2.5 for an obtaining supervisor-subholon feedback relation; C.30.ILC and C.29 for cross-scope architecture residual or mathematical-lens use; and D.2, D.3, or D.4 for value, harm, responsibility, or admissible sacrifice affecting different participants, groups or uses.

#### C.36:5.3 - AI-Agent Framework Culture

A team sees the same agent patterns rising in its benchmark rankings and appearing in more community projects. The team can report the observed co-occurrence within the rankings and projects actually examined. The rankings could have influenced the projects. A change in the work teams undertake, a common template, or a change in which projects become visible could also produce this record.

Suppose the benchmark rewards passing fixed examples and the team's own commission requires agents to adapt to changed inputs. The team can change its evaluation to test that commission directly. To claim that the changed dashboard altered other teams' choices, establish which teams could see it, what choices they made, and what comparison or other causal evidence distinguishes dashboard influence from the alternatives. A repository history can already establish one team's use of a particular template. It can leave open why the template became more frequent across the community. Record the project decision with `C.11`, and examine transmission, selection or retention across the practice here when that wider conclusion matters.

#### C.36:5.4 - Neighbor boundaries

| If the current question is... | Use... |
|---|---|
| method, technique, algorithm, practice, or developmental-machinery wording as a way of doing work | `A.3.1`, `A.3.2`, `A.15`, and `C.23` as applicable |
| discipline-level composition and comparison | `C.20` |
| term durability, naming restoration, or bridges across contexts | `F.17`, `F.18`, and `F.9` |
| archive, front, Q-front, descriptor, distance, retained exploration value, or stepping-stone value | `C.18` |
| current pool treatment, exploration or exploitation policy, graduation, narrowing, or sunset | `C.19` |
| selector-facing retained set, shortlist, ranked shortlist, specialist handoff, abstain, or escalation | `G.5` |
| refresh, deprecation, edition, source currentness, lineage, or currentness reporting | `G.11` |
| generated or discovered result intended for architecture use, architecture candidate, selected structure, architecture description, or architecture structural view | `C.35` for the result's supported use, the organization concerned and whether the claim is established, refuted, unestablished, or a proposal, including any unresolved basis, and any material condition, limitation or return; `C.32` for candidate synthesis; and `C.30`, `C.30.AD`, or `C.30.ASV` for the architecture, description, or view question |
| new part–whole relation, new holon, MHT, whole reidentification, model-use or scope reframe, supervisor-subholon feedback, cross-scope frustration residual, or ethical conflict | keep the C.36 cultural-evolution result and use A.1, B.2, B.2.P, B.2.5, C.30.ILC, C.29, D.2, D.3, D.4, or the applicable holon, System, architecture, mathematical-lens, or ethics pattern |
| local choice among already available options | `C.11`; use `C.36` separately only when generation, transmission, recognition, selection, retention, or loss across a practice or population is also at issue |
| problem-to-work carry-through | `E.18.1` |
| dynamics, temporal adequacy, or mathematical-lens use | `A.3.3` for a state space and transition law; `C.27` for temporal adequacy; `C.29` for a remaining mathematical representation, transfer, or reliance question |

#### C.36:5.5 - Continue the Supported Practice or Select a Useful Trial

In a constructed dance-school case, the same teachers and learners have repeatedly used the current archive examples in the stated class, and the available teaching observations support that bounded transmission claim. No participant, access, or protection condition has changed.

Continue the arrangement for that class. The teachers' remaining time is needed to run it; an additional comparison would displace useful teaching without changing the present continuation. The account need not invent a rival explanation or a study, and it makes no claim about other schools or long-term retention.

Now suppose the next class must learn from the archive without teacher assistance. The current observations do not support that receiving condition. The school has an authorized preparation session in which the learners can try a representative task, access and support are available, and its result will determine whether the archive-only arrangement can be used or teaching support must remain.

Select that bounded trial through the teaching Method. This completes the recommendation to test, not the trial or a transmission claim for the new condition. A later tested-change claim must use the actual receiving Work and observations; causal explanation remains a separate question.

### C.36:6 - Bias-Annotation

**Scope:** Limited to cultural-evolution questions about variants and their generation, transmission, recognition, selection, retention, loss, mediation, and deliberate influence across one named practice, population, collective, or Discipline boundary. C.36 is not a universal culture ontology, a project-authority rule, or a claim that every evolving engineering object is cultural evolution.

| Lens | Likely drift | Repair |
|---|---|---|
| **Gov** | A case card, project choice, intervention proposal, or observed population trend is read as authorization, responsibility, acceptance, or policy. | Keep each project decision and authority claim with the pattern for that claim; C.36 records only the cultural relations and intervention distinctions at issue. |
| **Arch** | One platform, archive, genre tree, lifecycle, or dashboard is treated as the cultural architecture. | Recover the relevant Methods, Work, subjects, memory epistemes, mediation, recognition, selection, measurement, and refresh relations; use architecture patterns only for architecture claims. |
| **Onto-Epist** | A familiar label, publication, model, score, or intervention card becomes the practice, population, variant, relation, performed Work, or effect. | Recover the object and relation under the applicable pattern; keep descriptions and records distinct from the subjects and occurrences they describe. |
| **Prag** | Every optional card field is filled, while the project still cannot say what is supported or worth continuing or changing. | Start with the one-sentence case and open only fields whose identities change the conclusion, proposal, Work, effect, comparison, or return. |
| **Did** | Specialist evolutionary language or formal relation lists hide the recognizable project situation. | Use ordinary language first, then add only the terms and pattern references needed to make the claim and next action clear, including any boundary against a real overread. |

### C.36:7 - Conformance Checklist

| Check | Passing observation |
|---|---|
| **CC-C36-1 — Recognizable case** | The text names the practice, population, collective, or Discipline boundary; the variants; the cultural-evolution relation at issue; and the next action or stop. For an intervention, it explains how the chosen relation could change the intended practice. |
| **CC-C36-2 — Small first result** | A cold reader can use the one-sentence case or small case card before encountering the assurance expansion. Optional fields appear only when their identities change a later claim. |
| **CC-C36-3 — Recovered objects** | Familiar words such as *culture*, *style*, *tradition*, *practice*, *platform*, *regime*, and *technique* do not stand in for several unseparated FPF objects or relations. |
| **CC-C36-4 — Project choice** | Where an authorized decision selects a variant, that act can establish the selection. A permission can establish who may choose. Establish subsequent transmission, use, retention and the effect of an intervention from grounds for those claims. |
| **CC-C36-5 — Proposal, Work, and effect** | A proposed intervention, planned Work, performed Work, actual transformation, Work-to-change relation, and measured effect remain separate. Every asserted Work occurrence has A.13-qualified performers and independent A.15.1 admission. Assignment and F.6 refs appear only when the card or receiving use expressly represents precise assignment-bound attribution. |
| **CC-C36-6 — Population observation** | The account specifies the change claimed, the unit and period of observation, and how each counted case meets the criterion. For a group conclusion, the coverage or justified inference from the observations supports the decision. For a joint practice, could the same counts conceal different partners, assistance or opportunities to act together? Claims about a particular transmission or an intervention effect identify their own grounds. |
| **CC-C36-7 — Mediation** | A platform, recommender, archive, publication, or provider is named by its kind and relation. Mediation does not become selection, value, authority, or cultural control by label. |
| **CC-C36-8 — Separate effect test** | The intervention's expected effect, observed value, measurement relation, and effect claim are recoverable separately; observing a value alone does not prove the effect. |
| **CC-C36-9 — Neighbor boundary** | Use the patterns for archive/front, pool, selected-set, local-choice, publication, architecture, currentness, transformation, Work, and mathematical-model claims when those claims are at issue. |
| **CC-C36-10 — Source and refresh** | Every adopted SoTA move retains its stated limit and currentness trigger; a source label or newer date alone does not establish a cultural relation. |
| **CC-C36-11 — Possible development** | When the question is how the practice may develop, the answer retains credible action-changing hypotheses and relevant uncertainty; it may finish as a bounded forecast or continuation on sufficient available grounds. A selected observation or intervention has a feasible, worthwhile receiving contribution, including study-design effort and displaced work. Use `B.5`/`B.5.2` for needed hypotheses and consequences, `C.11.DUA` for a questionable inquiry demand, `C.11` for an already formed bounded choice, and the DPF or field Method for selected inquiry. There is no fixed hypothesis count or compulsory next probe. Actual tested change, temporal, dynamics, and causal claims keep the evidence conditions set by their own patterns. |

### C.36:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it fails | Repair |
|---|---|---|
| **Project choice means population selection** | A bounded decision says what the project chose, not what a practice or population later recognized or retained. | Keep the project choice with `C.11` or the decision pattern for that choice and state separately the cultural relations supported by current evidence. Withhold an unsupported stronger claim; obtain new cultural evidence only when its receiving use warrants that inquiry. |
| **Performed intervention means success** | Work can occur without producing the intended transformation or effect. | Keep performed Work, actual change, Work-to-change relation, measurement, and effect claim separate. |
| **Observed spread authorizes the intervention** | Popularity or persistence supplies neither authority nor a retrospective project decision. | State the observation and its limits; use the authority or decision pattern for any authorization claim. |
| **One platform controls culture** | A mediating System can change visibility, transmission, or selection conditions without becoming the culture or proving control. | Identify the System, architecture, mediation relation, scope, and observed consequence separately. |
| **Archive or front equals cultural selection** | Retention in an engineering set is not automatically social recognition, population selection, use, or canon formation. | Use `C.18`/`C.19` for archive, front, and pool treatment and C.36 only for separately supported cultural relations. |
| **Popularity score equals value** | Visibility and feedback can amplify variants while measuring neither practitioner value nor effect. | Name the measurement and proxy relation; use `E.13` and the applicable value/evidence patterns when reliance is current. |
| **Local label becomes a root kind** | *Style*, *school*, *tradition*, *technique*, or *regime* can hide different objects and relations across cases. | Recover the object or relation needed by the claim; retain clear local meaning and use F.17, F.18 or F.9 only for a needed durable term, naming or Bridge result. |
| **Card as permission or proof** | A case or intervention card is a working episteme; a recorded Work or effect claim still needs its own grounds. | Use it only to keep claims together, then apply the pattern for each decision, Work, transformation, effect, or publication claim. |

### C.36:9 - Consequences

Positive consequences:

- practitioners can identify the cultural-evolution question and finish a qualified current account or warranted continuation, selecting a new inquiry only when it contributes enough to the receiving use;
- style, tradition, practice, platform, regime, and technique labels remain usable without becoming root kinds;
- engineering development loops, cultural-evolution cases, archive and front relations, selected-set result declaration, publication, and refresh stay distinct; practitioners apply the definition and test for each claim they make;
- music, dance, science, medicine, pedagogy, organization, product-family, and AI-agent cases can share one FPF modeling line.

Costs:

- first use must name more than one value; a cultural-evolution case is not captured by one label;
- projects must decide whether their question is variant-set generation and retention, cultural-evolution structure, architecture work, local choice, or refresh;
- durable style and tradition terminology may need F.17 term accounts; cross-context substitution or claim transport uses a Bridge when required.

### C.36:10 - Rationale

C.36 keeps a complex practical situation usable by naming a small bundle of existing FPF objects and relations instead of minting a root kind for every source word. This preserves the gain from cultural-evolution and open-ended-engineering sources while leaving Method, Work, system-role kind and assignment, discipline, episteme, selection, architecture, publication, and refresh claims with the patterns that define or test them.

### C.36:11 - SoTA-Echoing

| Source or source family | Adopted FPF move | Rejected overread | Field or boundary used |
|---|---|---|---|
| Alex Mesoudi, [Cultural selection and biased transformation](https://doi.org/10.1098/rstb.2020.0053), 2021 | Compare which variants contribute to later work with how recipients transform what they obtain. Both processes can change the distribution. | Every increase in frequency identifies a preferred variant. | In §4 distinguish the sources that contributed, what recipients reconstructed and the opportunities for choice. |
| Michael Chimento and Lucy M. Aplin, [Understanding the Role of Naive Learners in Cultural Change](https://doi.org/10.1086/730110), 2024 | Their model separates the composition of repertoires from how agents that know both behaviours value them. | A rate of participant replacement from a simulation prescribes how to staff a project. | In §4 compare the alternatives available to each chooser and the choices made when several were available. The model's results depend on its learning and network assumptions. |
| Koçak and Warglien, [organizational codes in triads](https://doi.org/10.1186/s41469-020-00078-9), 2020, Tables 4 and 7. Mohan and Biro, [conventions in human pairs](https://doi.org/10.1371/journal.pone.0341532), 2026, Discussion. | Investigate whether a convention holds across partners and whether one participant follows a visible choice. In the latter experiment most pairs that had coordinated kept doing so when visibility changed. For three pairs that lost coordination when they could no longer see each other’s choices, the authors suggest that one partner had been copying the other. | The same explanation or frequency applies to a different community. | In §4 vary the partners and access to their actions separately where continuation depends on either. |
| Hu et al., [Other-Play](https://proceedings.mlr.press/v119/hu20a.html), 2020. Wolski et al., [evaluation across implementations](https://arxiv.org/abs/2608.03644), 2026, preprint. | Test cooperation between independently trained agents. Identify which differences among partners the comparison covers. The later study found similar performance across training seeds and across the implementation variations it tested for Other-Play. | Every new partner or implementation will cause a loss, or agreement on these tests assures cooperation with any future partner. | In §4 and C.36.MC:4.6 select changes of partner that could affect the practice and keep the contribution of training separate from help during use. |
| Brinkmann et al., `Machine Culture`, arXiv:2311.11388; DOI `10.1038/s41562-023-01742-2`. | Treat intelligent systems as possible mediators or generators of cultural variation, transmission, and selection. | AI agents, recommenders, platforms, or toolchains are only external aids. | `MediationSystemOrArchitectureRefs`, recognition and selection regimes, transmission, memory, and canon refs stay visible in `CulturalEvolutionCaseCard@Context`. |
| Czaplicka, Baumann and Rahwan, [algorithmic mediation and cumulative culture](https://arxiv.org/abs/2410.00780) | Use the model to identify how social learning and algorithmic mediation can interact under different network conditions. | Its simulated effect is assigned to an actual platform on the strength of a resemblance. | The model supplies a mechanism to examine. A claim about a particular platform needs evidence that the relevant exposure, choices and transmission occurred there. |
| Yaman, Tian, and Lindstrom, semantic knowledge and cultural evolution, arXiv:2510.12837; DOI `10.1073/pnas.2530750123`. | Keep method families, work families, characteristic spaces, canon or memory epistemes, and recognition regimes explicit. | Culture is shared vocabulary, random variation alone, or a genre tree. | Recover the families, canon or memory and characteristics on which the semantic-knowledge claim depends; add references when their identities matter. |
| Tchernichovski et al., editing constraints in cultural evolution, arXiv:2502.16694. | Treat editing constraints as constraints on variant sets, characteristic spaces, and effect measurement. | Style engineering is unconstrained idea generation or one scalar taste score. | Identify the variants, characteristics and observations needed when an intervention targets constraints. An actual constraint change uses A.3.4; a link to performed Work needs its separate Work-to-change basis. |
| Marjieh et al., cultural-evolution mechanisms in experimental social networks, arXiv:2502.12847. | Keep topology, selection, reproduction, social-learning, and mediation relations recoverable. | Cultural evolution is one isolated innovation channel. | Recover the participating collective or population and the selection, recognition or mediation relations needed by the claim. Add local-kind, classification or assignment identities only when independently established and used. |
| Lee et al., melody and rhythm coevolution, arXiv:2605.05982. | Allow several feature-specific characteristic spaces inside one style or tradition case. | A style label proves one monolithic trajectory. | `CharacteristicSpaceRefs` may carry several feature spaces before selected-set or bridge claims rely on the label. |
| Gautheron et al., [popularity feedback in cultural markets](https://arxiv.org/abs/2602.09997), and Salganik, Dodds and Watts, [experimental music market](https://www.princeton.edu/~mjs3/salganik_dodds_watts06_full.pdf) | Compare what participants could see with what they selected, downloaded or changed under the study conditions. | A count of views or downloads alone identifies acquired capability or the cause of wider uptake. | Define the behavior, eligible population and comparison needed for the receiving use. The experiment supports conclusions about its particular interventions and outcomes. |
| Current QD and open-ended-engineering rows, including the 2026 Quality-Diversity survey DOI `10.1016/j.swevo.2025.102240`. | Keep archives, fronts, current pools, selected-set result declaration, evaluator relations, generalization pressure, and refresh distinct from the cultural-evolution case. When publication is current, also keep the source-backed face and source return distinct from the publication occurrence and audience availability. | C.36 absorbs archive, front, pool, selected-set, publication, or refresh semantics. | Use `C.18` for archive and front relations, `C.19` for current-pool treatment, `G.5` for selected-set result declaration, `G.11` for currentness and refresh, `E.24.PUB` for publication occurrence, form, carrier, audience, bounded use and availability, with `E.17` when a source-backed projection is used. Use C.36 only for the cultural-evolution case. |

**Source-use currentness.** One row's adopted move, rejected overread, and named field or boundary form the smallest source-use decision and stay current only until its cited edition changes, a materially newer cultural-evolution or algorithmic-mediation result challenges that transfer, the current QD/OEE line changes its archive, front, pool, selection, or refresh account, or a directly consumed FPF interface changes. At that trigger, recheck only the affected row and field or boundary; revise or withdraw an unsupported transfer and leave unrelated rows current.

### C.36:12 - Relations

Builds on: `A.1`, `A.2.1`, `A.3.1`, `A.3.2`, `A.3.4`, `A.15`, `A.15.1`, `A.15.6`, `A.15.PROD`, `A.22`, `C.18`, `C.19`, `C.20`, `C.23`, `E.18`, `E.18.1`, `F.6`, `F.9`, `F.17`, `F.18`, `G.5`, and `G.11`.

Coordinates with: `E.10.DEV` for generic development or evolution wording before the cultural case is known, `E.10.MOVE` for a remaining independent trajectory or path ambiguity, `C.36.P` for cultural-evolution wording repair, `A.3.3`, `A.6.1`, `A.6.RCD`, `C.11`, `C.11.DUA`, `C.16`, `C.27`, `C.29`, `C.30`, `C.30.AD`, `C.30.ASV`, `C.32`, and `C.35`.

### C.36:End
