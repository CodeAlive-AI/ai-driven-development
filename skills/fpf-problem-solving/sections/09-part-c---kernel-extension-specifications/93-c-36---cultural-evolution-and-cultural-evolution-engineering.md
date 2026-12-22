## C.36 - Cultural Evolution and Cultural-Evolution Engineering

> **Tech-name:** `CulturalEvolutionEngineering`
> **Plain-name:** cultural evolution and cultural-evolution engineering
> **Type:** Conceptual and project-use pattern (C)
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.36:1 - Problem frame

Use this pattern when you need to explain or influence how a community generates, recognises, selects, changes or passes on ways of working. What can the next generation still do? What has it lost or learnt to improve? Ask this about a dance tradition, a discipline or the practices through which developers shape a family of products or AI agents.

#### C.36:1.1 - What goes wrong if missed

A performance can become widely known while the technique for varying it disappears. An archive of designs can grow while fewer teams know how to produce a new one.

#### C.36:1.2 - What this buys

Identify the relation that explains the change or that you can usefully alter. When a change of participants, tools or questions puts a shared method out of reach, C.36.RP helps restore its use and renewal.

#### C.36:1.3 - First useful move

What does a school need to know about an amended score? To keep an archive for the next class, it may suffice that teachers and learners retrieved and played a variant under comparable conditions. To trace transmission, establish who received the amendment from whom. For learning, establish what learners have acquired or retained. To credit a teacher for a change in playing, trace what the players used to that teacher’s contribution. To estimate spread, identify the eligible classes and how their use was observed. The history may matter even when the school will teach the same score either way. State what the evidence supports and what to do next or where to stop.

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

`@Context` helps retrieve the card. `CaseScopeOrModelUseBoundary` bounds the claim about the practice. Keep a local trend local. Variants can be generated, inherited, retained or observed. For an archive or front use C.18 or C.19.

`PublicationRefs` may name the E.17 source-backed face or E.24.PUB publication occurrence, publication form, presentation carrier, audience-declaration episteme, bounded-use-declaration episteme, or availability claim needed by this case. Establish actual access, reliance, use and Work separately.

#### C.36:1.4 - Working scope

A decision to adopt a Method may suffice to schedule its introduction. One performance can establish use on that occasion. Evidence of recurrence in a group can suffice without identifying individual participants.

For each occurrence claimed as `U.Work` recover each performer and their assignment through A.13. Independently admit the dated Work and enacted Method under A.15.1. Only for precise assignment-bound attribution add A.2.1 assignment references and F.6. Omitting the fields leaves the A.13 requirement intact. Failed F.6 attribution alone leaves independently grounded Work intact.

### C.36:2 - Problem

What does “style” mean here? Like genre, scene, discipline, tradition, technique or regime, it can name different things. Which of the following does the claim concern?

- a method family or method relation structure
- a work family or family of performed works
- a local system-role kind, its classification judgment, or a separately obtaining system-role-assignment occurrence
- a discipline or collective holon
- a canon or memory episteme
- a recognition, selection, measurement, or visibility relation
- a mediation system, product architecture, platform architecture, or algorithmic mediator
- an archive, front, current pool, selected set, lineage, or edition set
- a publication label or cross-context term bridge.

Keep clear local terms. When it matters, expand the optional card with the relevant distinctions (§§4.1–4.4). Identify participation or position, assignment species, Method descriptions, characteristic spaces or refresh conditions on their own grounds. A card records what the evidence establishes. A search can yield many variants and still leave open which practices reproduce them.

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

**What can successors do, change and pass on?** What must persist and what may vary? Who can renew the permissions, capabilities, material and help in time? Where the practice requires the same participants, follow them.

**What had to vary?** Fix the step and help available. Would one answer always work? With a complete finite list take a remaining answer and seek an occasion that defeats it. Strike out every answer that fails there (C.39 §4.3.5). If none remain but each occasion admits an answer, success throughout requires variation. A fixed procedure can supply it. If one occasion defeats them all, information alone cannot help. An interrupted search can leave the question open.

**Who chose?** *Who could vary the answer? → What did they know while the choice was open? → What had someone settled for them? → Who could change the choice next time?*

Answers may follow changing recommendations. Keep help that belongs to the practice. To see who can choose, let participants decide before advice arrives. If it alone supplied their grounds, find another source. Even the exercise can suggest a method. For learning compare earlier and later capability under comparable conditions.

**Where does a variant gain ground?** Specify population, occasions and period. What can vary within one Method (A.3.1:4.7)? Trace what recipients acquired, retained or used. Shared origins and independent invention can look alike. Identify the first inventor only when it matters.

* **Exposure.** Who chose the examples and who saw them? One teacher reaching more learners can change the mix while each teacher keeps showing the same examples.
* **Reconstruction.** What did the learner take from each source? What did a colleague or tool supply or change (C.36.MC:4.5–4.6)? Learners may repeatedly devise a variant seldom shown. How? Is it worth keeping?
* **Selection.** For comparable tasks, which variants could participants use? Who assigned the work or supplied a default? To infer preference, find who could choose otherwise. Did the mix of tasks change?
* **Transmission.** Which performances become examples? Selection changes what others can learn. Reconstruction changes what they can select. Could successors recover a missing variant (C.36.RP:4.3–4.6)?

**What comparison does this practice exclude?** *What did we learn to reproduce? → Which earlier choice made it possible? → What else did that choice settle? → Where can we vary one feature alone? → How can we obtain that comparison? → What should we now produce, select and pass on?*

Borrow a way to vary one contribution. Compare accounts (A.6.3.RT.OE §4.1.1). Revisit the synthesis if its explanation merges achievements practitioners can distinguish or fails to show how either can be obtained ([C.39.SMS](100-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md)).

A class records pitch changes in semitones. Who supplied the starting pitch? Vary it within range while keeping the steps. Then vary the tune while keeping the start. What can singers now discern (variation theory, §11)? One version per sequence of steps precludes the first contrast in that collection (C.40 §4.2). A teacher can create it by transposing.

Who still needs to find the starting pitch? A teacher might sound it. Remove that cue and habit may supply the customary pitch. For a different intended start, can the singer recover it from the preceding chord and the score without the teacher’s cue? If no permitted source distinguishes the intended starts, the exercise cannot establish this ability (C.40.OD §4.9).

Who noticed the difference, who devised the comparison and who could produce it? Trace the choice while open (A.15.11 §4.3). Did learners invent the move, learn it or devise it together? Show how you noticed the choice of starting pitch. Let them find another dependence before you choose examples. Revisit when access or participants change.

**Which comparison next?** Link versions shown equal on one feature. If disconnected groups can differ, compare across them directly or through a reference. A disagreement settles it. Each confirmation joins two groups. Connecting $k>0$ groups takes $k−1$ such links if available. Count singletons and any added reference. Can participants make them (C.36.RP §4.6)? Matching pitch then matching rhythm establishes neither throughout. Even on one feature, approximate agreement may fail to carry.

For comparable population averages, weight each source by its share in the later practice when the full allocation has grounds. For partial attribution use the unassigned term in C.40 §4.2.5. Ask how much the population average would move by that reweighting alone. Compare this with what the recipients actually achieved on the same basis (C.40 §4.2.5). A group can supply most of the demonstrations and contribute little to the practices participants adopt. If one participant supplies a variation and another makes it recognizable, preserve both contributions and their connection. A division of credit may be unavailable even when the joint dependence is clear.

**At which scale did the balance shift?** With fully allocated contributions and a characteristic averaged over individuals, put each predecessor in one group. Give each group its share of contributions to the next generation, keeping the old proportions within that group. Then use the actual contribution shares of its members. The two changes of the mean add up to the reweighting in C.40 §4.2.5. A variant can gain weight within each contributing group and lose overall if the groups where it was common contribute less. Before intervening, investigate what changed at each scale. For an ability that belongs to a working combination, compare the combinations themselves.

**How can a joint practice survive a change of participants?** *What do we want to keep doing together? What makes our actions fit? Which parts do people acquire together, which separately? Who can now work with whom? What could go wrong when they combine what they learned? How could they recognize and correct the mismatch in time? What will the next participants inherit from that change?*

Trace the same work twice. First follow what each participant picked up, from whom and with what changes. Then follow who actually works together, which choices they make and what each can tell about the others’ choices in time to respond. Keep the links between those accounts. A new assignment can bring two familiar routines together for the first time. Conversely, regrouping participants can preserve a practice without anyone changing a routine.

**Example of a change that counts of individual use would miss.** Two groups use the same two marks for ‘ready’ and ‘waiting’, with the meanings reversed. Half the senders follow each convention and so do half the recipients. Everyone sends or reads one message and uses their own convention. Pair people who share a convention and every message is read as intended. Pair them across groups and every message is misread. The frequencies of the two conventions in each role are identical in the two arrangements.

**Back to the practice.** Are the new combinations possible at all? Trace an assignment, a common source or a coordinating action that allows or prevents them. Before restricting a local choice, find which successful collaboration would be lost with it ([C.39:4.3.4](99-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39434---devise-and-revise-families-of-methods-of-thought-and-action)). If a wider choice of partners matters, find what each partner would have to distinguish and when ([C.32.LCA:4.4](77-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)). Test separately what changes when the same partners lose a source of information and when different partners have the same means of communication. Keep assistance that belongs to the practice.

A participant may have learned to follow a partner’s lead. Someone who knows a convention may also have to remember to signal it. Reconstruct what they had agreed before judging their interpretation. To check whether they remember to signal during other work, observe the occasion before asking them to recall the agreement. The question itself could remind them ([A.15.8:4.2.1](../07-cluster-a-v---constitutional-principles-of-the-kernel/22-a-15-8---work-performance-configuration-and-recovery-testing.md#a158421---recover-the-past-and-remember-what-to-do-in-time)).

Can newcomers learn, signal and renew the convention in time (C.36.RP §4.6)? For an unchanged team with continuing support, established performance may suffice.

**How did the combination arise?** Trace where contributions met and who learnt to choose among them. One tradition might preserve unexplained cases. Did they reach people who could invent rival explanations? Did an explanation change what others collected? An author can devise the connection or recognise and teach what collaborators already do. A wider audience alone leaves that history open.

**What did we select? What did we select for?** A feature can spread with another (§4.2). What else do all our examples have in common? A newcomer might learn to select for that very feature. Which change would first make the two rules disagree?

Suppose an ensemble admits only rotations of the rhythm in C.36.RP §5.2. Every rotation also fits “any three onsets in eight pulses”. No number of accepted rotations separates the rules. Allow one onset to move independently. In the rotation `0,2,5` move 5 to 4. Clap both. The cyclic gaps change from `2,3,3` to `2,2,4`. Rotation preserves the gaps up to cyclic shift.

Which rule do players use? Give each the same changed phrase with its onsets marked. Ask whether to admit it and why. Of the two proposed rules, only the broader one admits it. A third rule requiring three onsets with no adjacent pair also admits it. Try `0,2,3` to separate those two. To test whether players can hear the change, compare performances without the marks. To infer a change in criteria, establish the earlier choice on comparable grounds. To teach the distinction, keep a phrase one rule accepts and another rejects and let learners invent another test.

**How widespread is the practice?** Specify who counts as a user and when. Count plays as events. Count distinct recipients for reach and distinct users for uptake. Date both use and confirmation. For a sample justify representation and report uncertainty relevant to the decision. Growth alone may raise the count without raising the proportion. Compare opportunity and use among continuing members.

Five ensembles each season from the same seven give at least three in common across two seasons. Counts with entries and departures may suffice. For a named ensemble or a path of transmission trace the links.

Confirmed uses can meet a minimum. To rule it out, show that even including unreported and still possible uses we must fall short. Can the uses we promise take place together with one shared teacher or session? Where undecided, report the confirmed count and what could change the answer.

**Should we investigate further?** Those empowered to act locally may have enough grounds to do so. A forecast may suffice while the explanation remains open. Keep plausible alternatives that could change the action, forecast or use, with the uncertainty that matters (B.5, B.5.2). For a state space and transition law use A.3.3. For causal claims distinguish rival causes (C.28). Take evidence to A.10, measurement to C.16 and time to C.27.

What attainable finding could justify the cost of inquiry, including design, description, delay, burdens and displaced work (C.11.DUA)? For a deciding System with a bounded choice use C.11. For the next action during Work use A.15.7. Design and conduct the inquiry by the relevant field Method or DPF. An unavailable or unhelpful inquiry leaves independently supported claims intact.

Use the smallest form needed to keep existing FPF meanings together.

- `CulturalEvolutionCaseCard@Context` connects several relations.
- `StyleTraditionTermBridgeTable@Context` connects local labels to those meanings.
- `CulturalEvolutionInterventionCard@Project` identifies a proposal, Work or effect for use or later comparison.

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

Who would do what differently? Could access or presentation change what participants try? Which relation could you alter? Why might someone still decline?

**Which examples should we pass on?** A reviewer explains when to seek new sources. A reader can follow such a choice in C.39.SMS §5.1. Will the next author explain that choice?

Each author gets one randomly assigned example and reviews new material. With probability `x` the example explains the choice. Authors explain it with probability `a` after such an example and `b` otherwise. The overall probability is `xa + (1−x)b`. At fixed rates, changing `x` to `x′` changes it by `(x′−x)(a−b)`. Increasing `x` raises that probability exactly when `a > b`.

**Within a generation** take `x` as the share of one style and `a,b` as the fixed frequencies of a second feature within it and outside it. That feature can spread even if only style affects selection.

**Across generations** keep the shares of explanations among examples and new reviews fixed. Vary the pairing. At `x = ½` both repetition (`a=1, b=0`) and reversal (`a=0, b=1`) give probability ½. Now increase `x` with each pair of rates fixed. The effects are opposite. Link each review to its assigned example. Where both kinds occur, estimate `a,b` separately by the proportions explaining the choice. Is the direction clear within the uncertainty? Self-selection leaves the effect open (C.28).

Authors may explain the choice while a specialist does the searching. To study independent action, vary whether new sources are needed. With comparable access, observe before prompting who decides to seek them and who does it. Estimate the two rates again for that outcome (E.23.CDI §4.2.2).

For explanations, draw each next example uniformly from the new reviews. If the same conditional rates hold at each step (A.3.3), each step multiplies the difference between two expected shares by `a−b`. For `|a−b| < 1` the initial effect fades even if the practice stays common. Can examples change what authors learn to ask (C.40.OD §4.9)? Compare responses to one question and across the questions they choose.

At fixed rates no mixture raises the expected share above `max(a,b)`. An observed class can exceed it. In evolutionary search with one parent per offspring compare the frequencies of a trait among offspring of parents with and without it. Observe them before selection (C.40 §4.2.5). To raise the expected share above this bound, change a rate, perhaps through the variation operator or how authors learn.

Compare work and repertoires with and without the change. Who can sustain it, at what cost? Distinguish shared conditions from collaboration (§4). A coordinator choosing partners can deprive participants of chances to learn how. Let successors try with grounds and feedback.

Use the card for later comparison. Record the action, the relation to change and grounds to continue, revise or stop. For a plan use A.15.2. For an intervention performed apply §1.4. To count classes using the method, check what they did. Reaching a class can leave individual users unidentified.

Recover unresolved claim-bearing *role* wording through E.10.ROLE. A local system-role kind and classification judgment remain independently optional. `AffectedMediationSystemOrArchitectureRefs` names actual mediating Systems or architectures only. For publication apply the distinction following the first card (§1.3). Use only the fields needed.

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

A proposal omits Work and attribution fields. `PerformedInterventionWorkRef` names admitted Work (§1.4). For precise attribution, `PerformedInterventionWorkAttributionRefs` and the assignment fields refer to the same obtaining A.13 assignment. A local system-role kind and a classification judgment remain separately optional. Assignment establishes no classification, Work, capability, functioning, authority or responsibility.

**Responsibility and change.** A positive responsibility claim needs an admitted domain predicate through `TargetedRelation` or `EffectClaimOrRelationRefs`. Use A.6.RCD’s `missing-governor` only if there is no applicable predicate. If a required fact is unknown, leave the claim open. `ActualTransformationRefs` may cite only changes independently identified under A.3.4.

**Flow representation.** `TransformationFlowStructureRef` may cite an E.18 transformation-flow structure selected under A.22. Membership or adjacency in that structure proves neither actual change nor a Work-to-change link.

**Work-to-change.** A positive link from intervention Work to an actual transformation or effect needs a direct predicate that obtains for those participants, an A.6.1 application binding when that declaration supplies the link, or an admitted A.6.RCD local claim. If none applies, return the reason-specific non-assertability result.

**Effects and production.** A.15.PROD answers only its production-work, entity-inception, or completion question. It does not supply the Work-to-change link. An effect that does not require Work stays on its own relation. Observing a value alone does not prove the effect.

Use E.18.1 for P2W carry-through. The card confers no authority and establishes no effect.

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

For example, a dance school asks how earlier festival feedback might change what students practise. Follow the feedback into a draft syllabus, then find the editorial action or rule that put the revision into effect. Did instructors receive it in time? Which tasks did they set and what did students practise? Each link suggests a different intervention if the preceding link already works. To credit earlier feedback, establish what else changed and what grounds the comparison (§4).

**Example of choosing where to intervene in transmission.** A music school wants new ensemble leaders to be able to bring players in silently at a concert. The method uses a preparatory gesture that lets the players anticipate the beat on which they enter. In rehearsal a spoken count also works. Six of twelve leaders use the gesture in their recorded rehearsals. Should the school change which rehearsals trainees observe, change the teaching or keep the present arrangement?

Suppose the school gives trainees recordings of the twelve rehearsals. If the camera shows only the players, it leaves the six silent cues out of view. Check what other opportunities they have to see the leader. With only those recordings, changing the camera angle can make the gesture available. That change addresses access. It still leaves the school to find out what the trainees can do.

Suppose instead that all twelve recordings show the leaders clearly. In a trial with the players, trainees imitate the downbeat but omit the preparation. The players enter late. The complete cue was visible. To tell whether trainees noticed the preparation then, look for evidence from that viewing. On a new recording ask what lets the players time their entry, before mentioning the preparation. Naming it first tests prompted recognition. Have them compare entries with and without the preparation, then conduct a new entrance and listen to the result.

Now suppose all twelve leaders can already bring players in silently, and a rehearsal director assigned a spoken count to six and a gesture to six. The observed split then reflects the assignments. If the trainees also succeed in their concert work and can demonstrate the method to their successors, keep the arrangement for that purpose. If the next leaders must choose the cue themselves, let them decide with the performance setting known and the cue left open. If an experienced director will keep making that decision for them, the ability to carry it out may suffice.

The count of six was consistent with all three accounts. To choose an intervention, establish which part of the practice the successors need, how it could reach them and what they would still have to supply. For a claim about the effect of a change, compare what the successors achieved with what they could have achieved under the earlier arrangement.

For a practice that changes as it spreads, trace a variant from what was available to what people actually took up and passed on. Which new work would change your account of transmission?

#### C.36:5.1 - Engineering Product Family

An engineering lead must keep several lines of cooling modules current. The archive and the front for energy use and maintainability show candidates for reuse (C.18, C.19). What has the next design team inherited?

Pick a later design. Which earlier module, design rule or test did the team obtain? Follow the decision to find what they reused, changed and passed on. If two teams chose the same module, check for a common supplier before crediting transmission between them. If they chose different modules, did they pass on a rule for generating or comparing variants? Trace that rule into the next review. A change to that rule could affect several lines at once.

Use E.18.1 to follow the engineering problem into Work. For an architecture candidate, state the supported use of the result and any outstanding condition (C.35) before combining it with other contributions (C.32).

#### C.36:5.2 - Music And Dance Style Engineering

A festival uses “contemporary” for performances, a way of teaching and a body of recognised work. A jury can recognise a movement variant, a platform can recommend its video and a class can take it up. Which of these changes would justify a shared rehearsal?

Identify the variant in the festival archive. Agree with teachers which features students must practise for the class to count. If the point is to coordinate a duet lift, a class practising only the floorwork in the same clip does not qualify. Recover from lesson records which classes taught the lift. Check the correspondence again if the choreography or syllabus changes (§4.1).

Suppose the festival needs six of its eight partner classes to teach the variant before it commissions a shared rehearsal. The timetable lists all eight classes, the archive records 90 plays of the clip, and judges scored the festival performance highly. These records can support scheduling, a report on recorded plays and an account of jury recognition. To make the rehearsal decision, count distinct partner classes in which the variant was taught during the agreed period. If six distinct partner classes document teaching it, the festival can commission the rehearsal on that criterion. Two confirmations and six outstanding reports justify saying that at least two classes taught it. After the period closes, suppose three classes confirmed teaching and three established that they taught no session using the variant. Even if both remaining classes taught it, the total could reach only five. The target was missed. If the period is still open, check which classes have time to teach and which share an instructor or a session before committing the festival. To credit the clip with a change, trace which part teachers used and how it changed their teaching. They might already have taught that way.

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

Now suppose the school is considering archive-only study for the next class. The current observations do not support that receiving condition. The school has an authorized preparation session in which the learners can try a representative task with only the access and support allowed for independent use, and its result will determine whether the archive-only arrangement can be used or teaching support must remain.

Select the trial if its expected benefit warrants the effort and the teacher can arrange it without giving away the step under test. This completes the recommendation to test, not the trial or a transmission claim for the new condition. A later tested-change claim must use the actual receiving Work and observations; causal explanation remains a separate question.

### C.36:6 - Bias-Annotation

**Scope:** Limited to cultural-evolution questions about variants and their generation, transmission, recognition, selection, retention, loss, mediation, and deliberate influence across one named practice, population, collective, or Discipline boundary. C.36 is not a universal culture ontology, a project-authority rule, or a claim that every evolving engineering object is cultural evolution.

| Lens | Likely drift | Repair |
|---|---|---|
| **Gov** | A case card, project choice, intervention proposal, or observed population trend is read as authorization, responsibility, acceptance, or policy. | Keep each project decision and authority claim with the pattern for that claim; C.36 records only the cultural relations and intervention distinctions at issue. |
| **Arch** | One platform, archive, genre tree, lifecycle, or dashboard is treated as the cultural architecture. | Recover the relevant Methods, Work, subjects, memory epistemes, mediation, recognition, selection, measurement, and refresh relations; use architecture patterns only for architecture claims. |
| **Onto-Epist** | A familiar label, publication, model, score, or intervention card becomes the practice, population, variant, relation, performed Work, or effect. | Recover the object and relation under the applicable pattern; keep descriptions and records distinct from the subjects and occurrences they describe. |
| **Prag** | Every optional card field is filled, while the project still cannot say what is supported or worth continuing or changing. | Start with the one-sentence case and open only fields whose identities change the conclusion, proposal, Work, effect, comparison, or return. |
| **Did** | Specialist evolutionary language or formal relation lists hide the recognizable project situation. | Identify what the participants pass on or change in terms they can use. Keep the notation or explanation they need to see what follows and where it stops. |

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
| **CC-C36-12 — Learning to revise a practice** | When it matters, establish who found, made and recognised the comparison, what the selected material concealed and what participants can still vary when support changes. |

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
| [Group and individual selection, §2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7133510/) and [El Mouden et al. on cultural influence](https://doi.org/10.1111/jeb.12296) | Separate changes of weight between groups and within them when the group characteristic is a mean. | A statistical partition identifies the causes of change or measures a joint capability. | In §4 recover the links of influence in the practice and the basis for any division of contributions. |
| Michael Chimento and Lucy M. Aplin, [Understanding the Role of Naive Learners in Cultural Change](https://doi.org/10.1086/730110), 2024 | Their model separates the composition of repertoires from how agents that know both behaviours value them. | A rate of participant replacement from a simulation prescribes how to staff a project. | In §4 compare the alternatives available to each chooser and the choices made when several were available. The model's results depend on its learning and network assumptions. |
| [Kullberg, Runesson Kempe and Marton](https://link.springer.com/article/10.1007/s11858-017-0858-4) on variation in teaching and [socially guided individual learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC13678623/) | Compare noticing a variation with devising one. | An opportunity establishes learning, or passing on a heuristic always beats showing a solution. | §4. In a human experiment on room assignments, recipients of a heuristic explored more widely. Both groups could improve on their sources. Reconsider when the task, learners or means of generating variants change. |
| [Saral et al. on cognitive appeal](https://pmc.ncbi.nlm.nih.gov/articles/PMC13661520/) | Compare what people try when presentation changes and the possible solutions stay the same. | Fewer variants imply a change in how people choose whom to copy. | §4.2. In exploratory analyses of a virtual farming task, participants tried fewer distinct solutions with coloured plants than with grey ones. Revisit with different representations and participants. |
| [Griffiths, Kalish and Lewandowsky](https://cogsci.syr.edu/wp-content/uploads/2021/03/GriffithsKL2008.pdf#page=4) on transmission chains | Follow how each generation forms the next one's inputs. | An observed frequency predicts the effect of changing exposure. | §4.2 uses two responses. Revisit them if learners influence one another. |
| [Yeh et al. on cultural linkage](https://pmc.ncbi.nlm.nih.gov/articles/PMC6939269/) and [Mackintosh et al. on intentional transmission](https://storre.stir.ac.uk/handle/1893/38360?mode=full) | Trace what travels with a chosen feature. | Each trait that spreads was valued. | §§4, 4.2. In a model, linked traits could spread together. In a human task, strategic choice of information improved on random sampling. |
| Koçak and Warglien, [organizational codes in triads](https://doi.org/10.1186/s41469-020-00078-9), 2020, Tables 4 and 7. Mohan and Biro, [conventions in human pairs](https://doi.org/10.1371/journal.pone.0341532), 2026, Discussion. | Investigate whether a convention holds across partners and whether one participant follows a visible choice. In the latter experiment most pairs that had coordinated kept doing so when visibility changed. For three pairs that lost coordination when they could no longer see each other’s choices, the authors suggest that one partner had been copying the other. | The same explanation or frequency applies to a different community. | In §4 vary the partners and access to their actions separately where continuation depends on either. |
| Hu et al., [Other-Play](https://proceedings.mlr.press/v119/hu20a.html), 2020. Wolski et al., [evaluation across implementations](https://arxiv.org/abs/2608.03644), 2026, preprint. | Test cooperation between independently trained agents. Identify which differences among partners the comparison covers. The later study found similar performance across training seeds and across the implementation variations it tested for Other-Play. | Every new partner or implementation will cause a loss, or agreement on these tests assures cooperation with any future partner. | In §4 and C.36.MC:4.6 select changes of partner that could affect the practice and keep the contribution of training separate from help during use. |
| Brinkmann et al., `Machine Culture`, arXiv:2311.11388; DOI `10.1038/s41562-023-01742-2`. | Treat intelligent systems as possible mediators or generators of cultural variation, transmission, and selection. | AI agents, recommenders, platforms, or toolchains are only external aids. | Use `MediationOrMeasurementRefs` for the mediator and `TransmissionRecognitionSelectionOrMemoryRelations` for the relevant relations. |
| Czaplicka, Baumann and Rahwan, [algorithmic mediation and cumulative culture](https://arxiv.org/abs/2410.00780) | Use the model to identify how social learning and algorithmic mediation can interact under different network conditions. | Its simulated effect is assigned to an actual platform on the strength of a resemblance. | The model supplies a mechanism to examine. A claim about a particular platform needs evidence that the relevant exposure, choices and transmission occurred there. |
| Yaman, Tian, and Lindstrom, semantic knowledge and cultural evolution, arXiv:2510.12837; DOI `10.1073/pnas.2530750123`. | Keep method families, work families, characteristic spaces, canon or memory epistemes, and recognition regimes explicit. | Culture is shared vocabulary, random variation alone, or a genre tree. | Recover the families, canon or memory and characteristics on which the semantic-knowledge claim depends; add references when their identities matter. |
| Tchernichovski et al., editing constraints in cultural evolution, arXiv:2502.16694. | Treat editing constraints as constraints on variant sets, characteristic spaces, and effect measurement. | Style engineering is unconstrained idea generation or one scalar taste score. | Identify the variants, characteristics and observations needed when an intervention targets constraints. An actual constraint change uses A.3.4; a link to performed Work needs its separate Work-to-change basis. |
| Marjieh et al., cultural-evolution mechanisms in experimental social networks, arXiv:2502.12847. | Keep topology, selection, reproduction, social-learning, and mediation relations recoverable. | Cultural evolution is one isolated innovation channel. | Recover the participating collective or population and the selection, recognition or mediation relations needed by the claim. Add local-kind, classification or assignment identities only when independently established and used. |
| Lee et al., melody and rhythm coevolution, arXiv:2605.05982. | Allow several feature-specific characteristic spaces inside one style or tradition case. | A style label proves one monolithic trajectory. | Describe the relevant feature spaces in `VariantRefsOrDescription` before relying on the style label. |
| Gautheron et al., [popularity feedback in cultural markets](https://arxiv.org/abs/2602.09997), and Salganik, Dodds and Watts, [experimental music market](https://www.princeton.edu/~mjs3/salganik_dodds_watts06_full.pdf) | Compare what participants could see with what they selected, downloaded or changed under the study conditions. | A count of views or downloads alone identifies acquired capability or the cause of wider uptake. | Define the behavior, eligible population and comparison needed for the receiving use. The experiment supports conclusions about its particular interventions and outcomes. |
| Current QD and open-ended-engineering rows, including the 2026 Quality-Diversity survey DOI `10.1016/j.swevo.2025.102240`. | Keep archives, fronts, current pools, selected-set result declaration, evaluator relations, generalization pressure, and refresh distinct from the cultural-evolution case. When publication is current, also keep the source-backed face and source return distinct from the publication occurrence and audience availability. | C.36 absorbs archive, front, pool, selected-set, publication, or refresh semantics. | Use `C.18` for archive and front relations, `C.19` for current-pool treatment, `G.5` for selected-set result declaration, `G.11` for currentness and refresh, `E.24.PUB` for publication occurrence, form, carrier, audience, bounded use and availability, with `E.17` when a source-backed projection is used. Use C.36 only for the cultural-evolution case. |

**Source-use currentness.** One row's adopted move, rejected overread, and named field or boundary form the smallest source-use decision and stay current only until its cited edition changes, a materially newer cultural-evolution or algorithmic-mediation result challenges that transfer, the current QD/OEE line changes its archive, front, pool, selection, or refresh account, or a directly consumed FPF interface changes. At that trigger, recheck only the affected row and field or boundary; revise or withdraw an unsupported transfer and leave unrelated rows current.

### C.36:12 - Relations

Builds on: `A.1`, `A.2.1`, `A.3.1`, `A.3.2`, `A.3.4`, `A.15`, `A.15.1`, `A.15.6`, `A.15.PROD`, `A.22`, `C.18`, `C.19`, `C.20`, `C.23`, `E.18`, `E.18.1`, `F.6`, `F.9`, `F.17`, `F.18`, `G.5`, and `G.11`.

Coordinates with: `E.10.DEV` for generic development or evolution wording before the cultural case is known, `E.10.MOVE` for a remaining independent trajectory or path ambiguity, `C.36.P` for cultural-evolution wording repair, `A.3.3`, `A.6.1`, `A.6.RCD`, `C.11`, `C.11.DUA`, `C.16`, `C.27`, `C.29`, `C.30`, `C.30.AD`, `C.30.ASV`, `C.32`, and `C.35`.

### C.36:End
