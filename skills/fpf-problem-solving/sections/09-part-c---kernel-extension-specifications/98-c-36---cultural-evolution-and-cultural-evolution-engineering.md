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

Trace what participants saw, what they could try, what they did and what reached the next participants. A break in that sequence can tell you where an intervention might help. When a change of participants, tools or questions puts a shared method out of reach, C.36.RP helps restore its use and renewal.

#### C.36:1.3 - First useful move

Start with something people or agents have done or would like their successors to be able to do. For a handover, follow the work to the first step or choice the successors would face. What can they learn from an available performance, description or rehearsal, and what would they have to work out for themselves? If you have observed a change in the practice, compare what participants could do before it with what they can do now. For continued access, try retrieving and using the variant under the conditions ahead. For transmission, trace it from source to recipient. For learning, find what the recipient acquired and can still do. To credit a source, locate what participants took from it and where they used it. For spread, recover the opportunities to use the variant across the population and how use became visible. The history may matter even when the same action would serve either way. When that is enough to act, say what to do now and what the history still leaves open.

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

`@Context` helps retrieve the card. `CaseScopeOrModelUseBoundary` bounds the claim about the practice. Keep a local trend local. Variants can be generated, inherited, retained or observed. Use C.18 for an archive or front and C.19 for the policy over a live pool.

`PublicationRefs` may name the E.17 source-backed face or E.24.PUB publication occurrence, publication form, presentation carrier, audience-declaration episteme, bounded-use-declaration episteme, or availability claim needed by this case. Establish actual access, reliance, use and Work separately.

#### C.36:1.4 - Working scope

A decision to adopt a Method may suffice to schedule its introduction. One performance can establish use on that occasion. Evidence of recurrence in a group can suffice without identifying individual participants.

For each occurrence claimed as `U.Work` recover each performer and their assignment through A.13. Independently admit the dated Work and enacted Method under A.15.1. Only for precise assignment-bound attribution add A.2.1 assignment references and F.6. Omitting the fields leaves the A.13 requirement intact. Failed F.6 attribution alone leaves independently grounded Work intact.

### C.36:2 - Problem

Someone wants to teach a style that audiences can already recognise. Start with what a new performer has to learn. Try giving the audience the same work with a different treatment, or having the performer use that treatment on other material (§4.1). What counts as the same style can differ between the two tasks. A similar difficulty arises with genre, scene, discipline, tradition, technique or regime. Trace the intended use of the term to the relevant subjects below.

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

*What did participants have a chance to learn? → What did they take up or change? → With whom could they use it? → Which of their results reached the next participants? → Where could a change keep the practice going or let it develop?*

**Try the successor's work.** Take an occasion for which the practice is valued and follow the work to the result the participants need. In a rehearsal or in thought, let someone else take over. At the first step they could miss, trace what the earlier practitioner had to see, know, arrange or invent. If something will be missing, look for another source by tracing how the earlier practitioner obtained it. Could a witness, a working example or a trial with the available tools supply the missing part? Try the next step with that help. Check which changes the participants can accept and what the agreement requires even when the result looks the same. Work back from the next occasion to who can renew the permissions, capabilities, material and help in time. Where the practice requires the same participants, follow them.

**What had to vary?** Fix the step and help available. Would one answer always work? To find a candidate, take what a participant did on one successful occasion or work back from the result to a step that might give it. Try the answer where its grounds could fail. For a complete finite comparison, list the permitted answers and take one still in play. Seek an occasion that defeats it. Strike out every answer that fails there (C.39 §4.3.5). If none remain but each occasion admits an answer, success throughout requires variation. A fixed procedure can supply it. If one occasion defeats them all, information alone cannot help. An interrupted search can leave the question open.

**Who chose?** *Who could vary the answer? → What did they know while the choice was open? → What had someone settled for them? → Who could change the choice next time?*

A recommender can narrow the field while leaving the recipient a choice. Work back from what was done. Which alternatives did the recipient see? Who set the rule, who or what applied it and [who acted on the recommendation](../07-cluster-a-v---constitutional-principles-of-the-kernel/15-a-15---system-role-method-work-alignment.md#a154---solution)? Follow any veto or substitution through to the result. Could a new provider give the same answer while taking away the means to revise the rule? Follow two choices separately. Who or what selected the material, and who or what brought people into contact? A proposed contact can be declined. Seeing someone's work can prompt an approach even without an introduction. Check what contact took place and what became available through it (§§4.2, 5.6).

Keep help that belongs to the practice. For a claim of independent choice, look for a decision made before the advice arrived. What grounds did the participant have then? If the advice supplied a missing fact, trace it to its source. Could the participant consult that source before receiving the recommendation? [Asking for a decision can itself suggest a method](57-c-28-cm---construct-and-challenge-a-causal-model.md#c28cm462---what-if-asking-changes-the-answer). For learning compare earlier and later capabilities under comparable conditions.

**Where does a variant gain ground?** Specify population, occasions and period. What can vary within one Method (A.3.1:4.7)? Trace what recipients acquired, retained or used. Shared origins and independent invention can look alike. Identify the first inventor only when it matters.

* **Exposure.** Who selected the material and the sources? Who encountered each of them? Weight what each source offered by the occasions on which it actually reached the recipients. Reaching more people can change the overall mix without any change of content.
* **Reconstruction.** Compare the material that reached the learner with their own first attempt. Look in their earlier work for what they could already do. Trace what they used from each source. Identify help a colleague or tool supplied before or during the attempt and what changed afterwards (C.36.MC:4.5–4.6). Check which properties and uses the learner knew about while developing the attempt. Follow a proposed change back to the relation that made it worth trying. Could another person who saw the same products find that relation and use it on new work (§5.1)?
* **Selection.** For comparable tasks, which variants could participants use? Who assigned the work or supplied a default? To infer preference, find who could choose otherwise. Did the mix of tasks change?
* **Transmission.** Which performances become examples? Selection changes what others can learn. Reconstruction changes what they can select. Could successors recover a missing variant (C.36.RP:4.3–4.6)? Check for independent discoveries as well. Several people who know the same useful relation may repeatedly devise a variant seldom shown.

**What comparison does this practice exclude?** *What did we learn to reproduce? → Which earlier choice made it possible? → What else did that choice settle? → Where can we vary one feature alone? → How can we obtain that comparison? → What should we now produce, select and pass on?*

For a choice that newcomers must learn, identify a feature that should affect it. If you need to find one, follow the alternatives into use. With only one example, trace a required effect to what supplied it. Try varying that contribution within the permitted range and work out what would change. Try the next operation with the changed result. Locate what could now fail or breach a limit. If several alternatives qualify, ask those entitled to choose what difference in use, if any, would make them prefer one. Which feature could account for the difference? Check its effect in use. For evidence of a choice, compare the preferred option with one that was rejected or passed over. If no such comparison survives, try the proposed variation as a new choice. Look for another difference between the two that would have led to the same choices on all the material the newcomers saw. Try keeping one feature while changing the other. If they always change together, find the operation that ties them. Can you alter one part of its output before the next operation, or [offset one effect](106-c-39-inv---invent-a-method.md#c39inv431---how-could-i-make-the-difference-observable) while keeping the other? Look for a practice that already varies them separately. Check how that practice keeps the second feature steady, what participants can do as a result and whether the same means would work here.

Compare accounts (A.6.3.RT.OE §4.1.1). Revisit the synthesis if its explanation merges achievements practitioners can distinguish or fails to show how either can be obtained ([C.39.SMS](109-c-39-sms---build-and-revise-a-methodological-synthesis-acros.md)).

For each proposed contrast, ask what participants should notice, what the available variations let them discern and what they actually learnt. Hold the other features fixed, then vary them to see where the distinction still guides the choice. Can participants make the contrast themselves? Trace how they obtain the feature they need to vary and who supplies its starting value (§5.2).

**What could be learnt from this material?** What could the practitioner tell if one particular cue gave no answer? Keep the support the work requires. If a signal is part of the practice, look for occasions when following it and following another cue call for different actions. Look for such occasions in the material the practitioner actually used. Check what they could see and which cue they followed, using the response before help and any evidence of how they chose. If that material never separated the cues, try a new contrast and report what it shows about that new attempt. If you can leave a cue out, hold the remaining information fixed. Which occasions could the practitioner now confuse? Check whether any one choice still works for all of them. If none does, find a timely way to tell enough of them apart (C.40.OD §4.9) or change what the practitioner can do. Compare what follows from showing a result and from showing how to generate one.

Who noticed the difference, who devised the comparison and who could produce it? Did participants invent it separately, devise it together or borrow it? Follow each decision while it was open. Choosing what to show can itself supply the comparison. When learners must find a dependence for themselves, see what they do **before choosing the material for them**. Then show how to look for it and let them devise a further comparison (A.15.11 §4.3). Return to that choice if the participants or their access change.

**Which comparison next?** For equality on a single feature, group versions already connected by established equalities. Include untested versions as singletons. Compare across groups whose agreement is still in doubt. A disagreement refutes equality throughout. A confirmation joins two groups by transitivity. Each pairwise comparison can join at most two groups. Thus linking $k>0$ groups by such comparisons takes at least $k−1$ comparisons and that many suffice if the available comparisons connect them and all agree. Count any new reference as another group. If a group remains out of reach, [work back to the means of comparison](154-c-36-rp---sustain-and-renew-shared-ways-of-working.md#c36rp46---keep-the-means-of-renewal-available). Agreement within a tolerance need not carry along a chain. Nor does agreement on different features.

For comparable population averages, weight each source by its share in the later practice when the full allocation has grounds. Ask how much the population average would move by that reweighting alone. Compare this with what the recipients actually achieved on the same basis. For partial attribution [keep the unassigned share in the comparison](137-c-40-ev---explain-and-shape-evolvability.md#c40ev44---separate-changes-in-the-contributors-shares-from-changes-along-the-lines-of-descent). A group can supply most of the demonstrations and contribute little to the practices participants adopt. If one participant supplies a variation and another makes it recognizable, preserve both contributions and their connection. A division of credit may be unavailable even when the joint dependence is clear.

**At which scale did the balance shift?** With fully allocated contributions and a characteristic averaged over individuals, put each predecessor in one group. Give each group its share of contributions to the next generation, keeping the old proportions within that group. Then use the actual contribution shares of its members. The two changes of the mean add up to the reweighting in C.40.EV §4.4. A variant can gain weight within each contributing group and lose overall if the groups where it was common contribute less. Before intervening, investigate what changed at each scale. For an ability that belongs to a working combination, compare the combinations themselves. If several groups contributed to the same result, [how far does the conclusion depend on dividing up the credit?](../../dpfs/dtm/13-dtm-5---separate-selection-within-and-among-collectives.md#dtm543---decompose-the-aggregate-change)

**How can a joint practice survive a change of participants?** *What do we want to keep doing together? What makes our actions fit? Which parts do people acquire together, which separately? Who can now work with whom? What could go wrong when they combine what they learned? How could they recognize and correct the mismatch in time? What will the next participants inherit from that change?*

Trace the same work twice. First follow what each participant picked up, from whom and with what changes. Then follow who actually works together, which choices they make and what each can tell about the others’ choices in time to respond. Keep the links between those accounts. A new assignment can bring two familiar routines together for the first time. Conversely, regrouping participants can preserve a practice without anyone changing a routine. To judge the joint result from separate counts, try reassigning partners within those constraints. If two possible assignments give different verdicts, find which pairings occurred or what restricted them.

**What did working together contribute?** Shared material or common conditions can produce similar choices without collaboration. Trace what actually passed between them. What could each participant change in response to another? Recover what each saw before choosing. Could a change of partners alone reverse success while leaving the frequencies of the separate routines unchanged (§§4.2, 5.6)?

Are the new combinations possible at all? Trace an assignment, a common source or a coordinating action that allows or prevents them. Before restricting a local choice, find which successful collaboration would be lost with it ([C.39:4.3.4](105-c-39---find-and-develop-a-way-to-obtain-a-result.md#c39434---devise-and-revise-families-of-methods-of-thought-and-action)). If a wider choice of partners matters, find what each partner would have to distinguish and when ([C.32.LCA:4.4](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)). Test separately what changes when the same partners lose a source of information and when different partners have the same means of communication. Keep assistance that belongs to the practice. If the practice is intended to survive independent implementations, distinguish retraining the same implementation from people independently working out how to implement the same instructions (§5.3).

A participant may have learned to follow a partner’s lead. Someone who knows a convention may also have to remember to signal it. Reconstruct what they had agreed before judging their interpretation. To check whether they remember to signal during other work, observe the occasion before asking them to recall the agreement. The question itself could remind them ([A.15.8:4.2.1](../07-cluster-a-v---constitutional-principles-of-the-kernel/23-a-15-8---work-performance-configuration-and-recovery-testing.md#a158421---recover-the-past-and-remember-what-to-do-in-time)).

When an experienced participant joins a new partner, do they establish a convention? If so, how soon and which one? Compare the new agreement with the earlier one on choices where the conventions could differ. Check what the experienced participant could still recall before attributing a change to the new partner. Can newcomers learn, signal and renew the convention in time (C.36.RP §4.6)? For an unchanged team with continuing support, established performance may suffice.

**How did the combination arise?** Follow each contribution to where it met the others. Compare what each participant could explain, propose and choose before and after that encounter. Look for an unresolved difficulty in one participant's work that another could explain. Check which possible explanations reached them and which, if any, changed what they looked for. Trace any new proposal back to what became available through the exchange or through other sources. Earlier drafts or demonstrations may show that an author taught a connection collaborators already used. A later account alone can leave open who made the connection, who learnt to use it and what prompted the search.

**What did we select? What did we select for?** A feature can spread with another (§4.2). To infer a possible rule, compare an accepted variant with one of the alternatives available at the time. Look for differences the chooser could have noticed or the selection procedure could have tested. Propose that one of them governed admission and check it against other choices made under the same conditions. Try changing how the same feature counts, or use another feature that went along with it. Look in the brief or the chooser’s explanations for another limit or reason that fits the observed choices. With only successes to go on, start with a feature they share and try allowing or excluding a change to it (§5.2). With the two proposals in hand, try to meet every condition of one while violating a condition of the other. Then try the reverse. If all starting variants satisfy both rules and each available operation preserves that joint property, every product still satisfies both. Further admissions among those products cannot separate the rules. Work back from a variant on which the rules disagree. Which property of that variant would the present operations never produce? Find where another practice supplies it ([C.39.INV §4.4.1](106-c-39-inv---invent-a-method.md#c39inv441---what-would-a-new-operation-have-to-do)).

**What if the archive contains only accepted work?** Search the author’s drafts, submission records and the material shown to the chooser. Where can you [locate the missing variant](122-c-40---develop-branching-search-from-reusable-material.md#c404210---where-did-an-option-disappear-and-how-could-we-get-it-back)? If the record fits both a refusal and no proposal, it cannot settle which occurred. A variant constructed now can distinguish the rules in a new decision. It cannot establish what the earlier chooser saw.

To find out who notices a difference, observe the choice before anyone points it out. To learn what the chooser will accept once the difference is clear, show it. Compare the choice and its grounds with what each rule predicts. One disagreement can rule out a proposed rule under the stated conditions. Agreement leaves every rule predicting that choice in play. Vary what the chooser can perceive separately from what they will accept. To establish a change of criterion, seek an earlier judgement on comparable grounds. If none survives, keep the new judgement as a basis for later comparison.

**How far can the permitted edits take us?** Keep a distinguishing variant you already have. Otherwise take a proposed one. Find the edits that could have produced it in one step and the material each would have required. Repeat from each of those starting points. When you reach material you have, try the edits in order. In a finite search, include remaining means, permissions and limits in each state. Mark each permitted final state for that variant. For every newly marked state, mark all its permitted predecessors, keeping an edit that leads forward from each. If the search ends without reaching an available starting state, the target is unreachable. To exclude every distinguishing variant, cover all such targets. An unsuccessful attempt by itself leaves other routes open. Check what must remain admissible after each change, what can be repaired before anyone has to use the result, and who can still compare with an earlier version. A restriction on each step can protect a valued feature or put a needed comparison out of reach. Vary the restriction while keeping the available effort and the basis for judging the result comparable (§5.2).

If a proposal fails, did anyone get to consider it? Separate a restriction on what can be produced from a restriction on what can be submitted, perceived or admitted. To see which change to make, offer the missing comparison at the first step that could still use it. A later decision can show what is now acceptable even if the original failure remains unexplained.

**How widespread is the practice?** Specify who counts as a user and when. Count each performance as an event. Count distinct recipients for reach and distinct users for uptake. Date both use and confirmation. For a sample justify representation and report uncertainty relevant to the decision. Growth alone may raise the count without raising the proportion. Compare opportunity and use among continuing members.

**How many used the method both times?** Take everyone eligible at either date. Of these `N` participants, let `m` be eligible at both dates. Of the `v` later users, at most `N−u` can be outside the `u` earlier users. Thus between `max(0,u+v−N)` and `min(u,v,m)` used it both times. With only these counts and eligibility known, try filling the two groups with the same participants first to attain the upper limit. For the lower limit use those eligible only once first, then fit the rest into the shared population with as little overlap as possible. For uninterrupted use, rule out a lapse and return. To name a returning participant, trace identities. For transmission, trace the source (§5.2).

Confirmed uses can meet a minimum. To rule it out, show that even including unreported and still possible uses we must fall short. Can the uses we promise take place together with one shared teacher or session? Where undecided, report the confirmed count and what could change the answer.

**Should we investigate further?** Those empowered to act locally may have enough grounds to do so. A forecast may suffice while the explanation remains open. Keep plausible alternatives that could change the explanation, forecast, action or grounds for relying on them, with the uncertainty that matters (B.5, B.5.2). For a state space and transition law use A.3.3. For causal claims distinguish rival causes (C.28). Take evidence to A.10, measurement to C.16 and timing to C.27.TA. Use C.27 to judge what the temporal claim supports.

Meet any requirement to investigate. What attainable finding could justify the cost of further inquiry, including design, description, delay, burdens and displaced work (C.11.DUA)? For a deciding System with a bounded choice use C.11. For the next action during Work use A.15.7. Design and conduct the inquiry by the relevant field Method or DPF. An unavailable or unhelpful inquiry leaves independently supported claims intact.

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

A term for a style can also name a scene, a school of practice, a technique or a body of recognised work. Ask what someone is expected to recognise, learn, perform or admit under that name (§5.2).

When the claim concerns a retained style, name the relevant features of the works being compared. Vary what is represented while retaining a way of representing it, then keep the content and vary its treatment (§5.2). Which changes count for this use? Follow the features separately before claiming a joint history. Does one change when another stays the same? Compare the occasions, populations and means of measurement before attributing a common cause or independent development.

A stylistic similarity alone does not establish that an audience recognizes or likes the work, that a performer can reproduce it, or that its method has been transmitted; those conclusions need the corresponding recognition, response, performance or transmission relation.

#### C.36:4.2 - Intervention Card

Start with what the participants want to keep doing or learn to do. Find the first occasion on which the means now available could fail them (§4). If the material never reaches them, find where delivery or access fails and try a remedy there. If it reaches them but leaves the choice invisible, show what changes with the choice. When finding that choice unaided matters, first observe their attempt (§4). If they know how to act but lack an opportunity or a partner, work on those arrangements. Ask the people concerned what they would gain or give up before counting on their participation. Keep a satisfactory arrangement when no change is needed.

**Which change would let people work together?** Count the occasions that call for joint work, including any for which nobody found a partner. On that same set of occasions record what each side could do in time. For two required contributions available on fractions `p` and `q` of those occasions, the fraction with both lies between `max(0,p+q−1)` and `min(p,q)`. The upper end puts the rarer contribution entirely with the other. The lower end puts as much of it as possible where the other is absent. These limits are attainable with only the two fractions given. They concern joint availability. To infer success, establish what happens when the contributions meet.

If only certain ways of working fit together, put the alternatives for the two roles along the sides of a table. Count each occasion once at its actual combination, including absence. Sum the cells that permit the required action. With only separate totals, vary the cells subject to those totals and the restrictions on who can work together ([DTM.3 §4.4](../../dpfs/dtm/11-dtm-3---couple-change-within-carriers-to-spread-between-them.md#dtm344---choose-an-aggregation-that-preserves-the-needed-effect), [DTM.6 §4.3](../../dpfs/dtm/14-dtm-6---model-competition-and-facilitation-between-variants.md#dtm643---build-the-dependence-from-the-relation)). For a proposed reassignment, can the same participants cover all the promised occasions? Choose together the assignments that must be made before you know the responses. If a new partner changes what someone takes up or does, derive the responses again under that arrangement (DTM.2 §4.4).

**Can the pairing alone change the result?** One choice can concern the variant someone encounters and another the partner they meet. Take two alternatives for each and a common set of occasions with one of each choice per occasion. Use rows for the variants and columns for the partners. Write `p` for the first row’s share and `q` for the first column’s. Write `t` for the fraction with both first alternatives. The four fractions must be `t, p−t, q−t, 1−p−q+t` in row order. Check which values of `t` within the overlap limits above can occur under the actual restrictions.

Suppose the chance of success in each cell, `s11, s12, s21, s22`, is known and remains fixed under the proposed reassignments. Multiply each fraction by its chance and add. Increasing `t` by `d` adds that share to each diagonal cell and removes it from each of the other two. The expected fraction of successes therefore changes by `d × (s11 + s22 − s12 − s21)`. If the two sums agree, all feasible pairings with these margins give the same expectation. Otherwise use the extreme feasible overlaps to bound it. When the sums differ and the expected share falls below a target, move the overlap in the improving direction by at least the shortfall divided by the absolute difference of the sums. Can we arrange that change, given what we can know and arrange in time (§5.6)?

An unchanged total can conceal different beneficiaries. Follow each proposed pairing to what the participants could obtain or do. Where a particular participant must succeed, use the occasions and partners possible for that participant to check the claim or promise about them. If pairings change what participants learn, what help they receive or how they respond, compare those consequences as well. When matching two lists with more alternatives, [vary the feasible pairings](../../dpfs/engineering-dpf-suite/sie/25-sie-5---resolve-cross-source-identity-without-erasing-identi.md#sie5411---what-can-the-records-establish-together) and check what remains true across them.

Could these partners ever start working that way? Someone who would benefit once the others had switched may have no reason to go first. Find [what a joint start would make possible](154-c-36-rp---sustain-and-renew-shared-ways-of-working.md#c36rp46---keep-the-means-of-renewal-available). Who can begin together by agreement? Who needs a partner who has already learnt the method? If a group cannot start even with all outsiders ready, [where would help have to reach](154-c-36-rp---sustain-and-renew-shared-ways-of-working.md#c36rp46---keep-the-means-of-renewal-available)? Who could still supply what the others need once the help ends? Follow what each subsequently uses and passes on.

**Which variants should we pass on?** A change in what reaches recipients can change what they produce, even when they respond as before to each kind of input. Start with one exposure and one subsequent opportunity to act per recipient. Count a missing observation separately from an observed failure to act. Choose the feature of the source and the response you care about. They can differ. Distinguish explaining a choice, making it independently on fresh work and carrying it out (§5.7).

**Is the practice passed on or made anew?** Take a step you want people to be able to perform, or a mistake you want to prevent. Describe it by what someone does and what happens as a result. For each attempt, look for that step in the material the participant received and in what they produced before correction. Include attempts where the material lacked the step and where no product appeared. Then follow which products were revised, which were offered as models and which reached successors. Compare the same occasions through these stages. Keep unknowns separate.

If the step is often introduced where the material lacked it, changing just that material may leave a way of working that repeatedly produces it. Look for a shared instruction, another source or a difficulty that invites the same response. To distinguish these accounts, vary access to the proposed source and vary the instruction separately, where the work permits it. Compare first attempts on equivalent work and check the effects on the recipients. To assess a gain attributed to transmission, compare with repeated practice by one person over the same total time when that could explain the gain. To establish what passed between participants, trace the contribution to the work of the recipient. For a technical agent, check the context, tools and earlier answers available on each attempt (C.36.MC §4.6).

For a fully observed group, weight each eligible recipient equally. For a probability model, use the same recipient population throughout. Let `x` be the probability of exposure to that feature, `a` the probability of the response given exposure to it and `b` the probability of the response otherwise. To estimate the rates in a complete record, count the recipients who responded in each group. Divide each count by the number in that group if it is nonzero (§5.7). An empty group supplies no rate. Combining two groups of known rates gives `y = xa + (1−x)b`. If only the mix changes to `x′`, every added share receiving the feature replaces an equal share without it. The new response rate is `y′ = y + (x′−x)(a−b)`. For a forecast, justify keeping both rates. Changes in who gets each input, interaction among peers or a new definition of success could alter the rates. With self-selection, the difference could come from the recipients. For the effect of assigning the feature use C.28.

**What can the two totals settle?** Imagine matching the responses back to exposures. Let `t` be the probability that a recipient both encountered the feature and gave the response. By the overlap argument above, the possible range with only `x,y` known is `max(0,x+y−1) ≤ t ≤ min(x,y)`. For `0 < x < 1`, divide within each group to get `a = t/x` and `b = (y−t)/(1−x)`. As the overlap grows, one rate rises and the other falls.

The forecast is a straight-line function of the overlap. Evaluate it at both limits to bound it in either direction. If both meet the required minimum, or both fall short, that decision needs no further matching. Otherwise seek links or constraints that could change it. One place to look is a dated assignment, a record of what each participant actually saw and the corresponding attempt. A list of what was on offer can leave exposure unknown. With a known population size, a count of joint occurrences can suffice. If a group was absent, set its unknown rate first to zero and then to one, keeping the observed rate in the other group. Allow for sampling uncertainty when estimating the rates.

**Can we promise an increase just by changing the mix?** With only the two totals, no direction chosen in advance assures a strict gain under this model. In a probability model the overlap `t = xy` is always compatible. Both response rates can then equal `y`, including a possible rate for an unobserved group. For exact finite counts the product need not give a whole number of matches. The two attainable overlap limits still bracket it. Since the predicted change is linear in the overlap, for either direction at least one limit yields no gain.

When the bounds straddle the target, ask which overlaps would put the forecast on either side. Count the links you can establish. Bound how many more there could be by the numbers of unpaired exposures and responses, taking account of who could have encountered what. If both ends of the narrowed range lead to the same decision, you can settle it without reconstructing every match. Compare the resulting decision with the one we could already make. If the purpose is to establish whether the input caused the response, return to how exposure was assigned (§5.7).

**Which change could meet the aim?** For two features in one generation take `x` as the frequency of the first, and `a,b` as the frequencies of the second among those with and without the first. If the first spreads with `a > b` and those rates stay fixed, the second spreads without anyone having to select for it. In evolutionary search with one parent per offspring, take the pair to be the parent and offspring. Count each parent once per offspring and [observe offspring before selection](137-c-40-ev---explain-and-shape-evolvability.md#c40ev42---separate-what-develops-from-what-shows-up-in-use). At fixed rates no mix can raise the expected share above `max(a,b)`. If the rates are probabilities, the share in a random sample can exceed both. The overall share in an observed group cannot exceed both rates measured in that same group. For a higher expectation, follow an unsuccessful attempt from the input to the first difficulty. Which variation, explanation or opportunity to practise could supply what was missing? Test the changed rates (§4, C.36.RP §4.2).

**Will the change last?** Suppose each participant produces one item, the response is inclusion of that same feature and each next input is drawn uniformly from the new items. With the same conditional rates each round, compare two initial mixes. Subtract the two predictions `xa + (1−x)b` for the next round. The constant `b` cancels. Each round multiplies the difference between expected shares by `a−b`. If `|a−b| < 1`, the effect of changing only the initial mix fades even when the practice stays common. A feature can even return after being removed from every example. Set `x = 0`. The expected fraction in the next products is `b`, provided the response rate in the absence of the feature still applies. For example, if one author in four adds it to material without it, we should still expect a quarter of the new products to have it, given one product per author. If participants produce different numbers of items or select what to pass on, count what actually reaches the next group before applying the calculation again (A.3.3). Some successors may have no example at all. Check how they respond separately. A different mix of examples can change the forecast even if the same fraction of authors included the feature.

**Do participants ask different questions?** First let them face the work before suggesting what to investigate. Compare what they choose to ask and what they can do with the answers (C.40.OD §4.9). On comparable work, supply a common question to study how they answer it. Take account of anything the earlier attempt may have taught them. Compare both performance and the alternatives still available with and without the proposed change. Trace the support each requires to those who could sustain it and the cost to them.

To pass on the choice of partners, compare a pairing the coordinator accepted with one they ruled out. Which mismatch, if any, did the coordinator spot? Can successors recognise such a mismatch before committing and reach a compatible partner in time? If they must learn to choose, [give them access to the alternatives](154-c-36-rp---sustain-and-renew-shared-ways-of-working.md#c36rp461---who-will-find-the-next-piece-of-work) while the choice is open and let them see what follows from their proposal. A successful assignment alone can conceal the need for that preparation.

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

**Responsibility and change.** To say who was responsible, start with the action or result at issue. Find the rule, agreement or appointment that assigns the duty, to whom and for what period. Check that it applied on that occasion. In `TargetedRelation` or `EffectClaimOrRelationRefs`, give the admitted domain predicate that expresses this responsibility and the grounds for applying it. Use A.6.RCD’s `missing-governor` only if there is no applicable predicate. If a required fact is unknown, leave the claim open. `ActualTransformationRefs` may cite only changes independently identified under A.3.4.

**Flow representation.** `TransformationFlowStructureRef` may cite an E.18 transformation-flow structure selected under A.22. Membership or adjacency in that structure proves neither actual change nor a Work-to-change link.

**Work-to-change.** Trace what the intervention changed in the material, means or opportunities available to people or systems. Check what reached them, if anything, how they responded and what evidence connects the claimed effect to the intervention (§4, C.28). To assert that link between the Work and the actual transformation or effect in the formal account, use a direct predicate that obtains for those participants, an A.6.1 application binding when that declaration supplies the link, or an admitted A.6.RCD local claim. If none applies, return the reason-specific non-assertability result.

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

Use clear domain meanings. Recover the object or relation when platform, regime or attractor wording leaves an ambiguity that affects the claim or action.

- Platform, recommendation environment, visibility infrastructure, algorithmic mediator, or platform-regime wording may name a System, a System classified under a local system-role kind, another relation participant, a system or product architecture, recognition or selection relation, measurement or visibility relation, publication relation, model-use boundary, project scope, or source-currentness relation.
- Measurement regime wording may name a characteristic space, measurement relation, visibility relation, publication relation, dashboard relation, source-currentness relation, or comparison setup.
- For a claim about an attractor, a basin or stable dynamics, say what changes from one occasion to the next and how to represent it. Give the rule of change, the starting conditions covered and what approaches or stays close to what. In §4.2, for instance, the difference between two expected proportions can approach zero while successive authors still use different techniques. A trend in a few observations leaves the rule open. For this or any other mathematical claim, establish the model and its conditions of use. Use `A.3.3` for the state space and transition law, `C.27` for a temporal-adequacy question, and `C.29` when a separate representation, transfer, or reliance question remains.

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

Suppose two teams independently propose cooling a second component through the mounting plate. Both learnt which alloys conduct heat well. Before crediting a transfer of the design itself, look for what each team knew about the plate and which properties it used to propose the change. Give the next team access to material properties. Can it identify another usable path before seeing the earlier proposals (§4)?

Use E.18.1 to follow the engineering problem into Work. For an architecture candidate, state the supported use of the result and any outstanding condition (C.35) before combining it with other contributions (C.32).

#### C.36:5.2 - Music And Dance Style Engineering

A festival uses “contemporary” for performances, a way of teaching and a body of recognised work. A jury can recognise a movement variant, a platform can recommend its video and a class can take it up. Which of these changes would justify a shared rehearsal?

Identify the variant in the festival archive. Agree with teachers which features students must practise for the class to count. If the point is to coordinate a duet lift, a class practising only the floorwork in the same clip does not qualify. Recover from lesson records which classes taught the lift. Check the correspondence again if the choreography or syllabus changes (§4.1).

The programme also uses labels such as “prog”, “post-prog”, “hip-hop”, “battle” and “TikTok dance”. Does “school” identify the institution or what it teaches? What counts as “technique” or enters the “canon”? For a poster series, the jury asks for a new scene in the earlier visual style. A designer depicts the same scene in a different style. The designer has preserved the subject while changing what the jury asked to retain. Ask which features the jury will judge (§4.1). A trend in timing need not track a trend in pitch intervals.

Suppose the festival needs six of its eight partner classes to teach the variant before it commissions a shared rehearsal. The timetable lists all eight classes, the archive records 90 plays of the clip, and judges scored the festival performance highly. These records can support scheduling, a report on recorded plays and an account of jury recognition. To make the rehearsal decision, count distinct partner classes in which the variant was taught during the agreed period. If six distinct partner classes document teaching it, the festival can commission the rehearsal on that criterion. Two confirmations and six outstanding reports justify saying that at least two classes taught it. After the period closes, suppose three classes confirmed teaching and three established that they taught no session using the variant. Even if both remaining classes taught it, the total could reach only five. The target was missed. If the period is still open, check which classes have time to teach and which share an instructor or a session before committing the festival. To credit the clip with a change, trace which part teachers used and how it changed their teaching. They might already have taught that way.

Five ensembles each season from the same seven give at least three in common across two seasons. If all five returned, both counts would still hold. To invite a particular returning ensemble, recover the names (§4).

**Can singers find the starting pitch?** A class records pitch changes in semitones. Who supplied the starting pitch? Vary it within range while keeping the steps. Then vary the tune while keeping the start. One version per sequence of steps precludes the first contrast in that collection (C.40 §4.2). A teacher can create it by transposing. If the teacher sounds the start, a singer can follow. Without it, habit may supply the customary pitch. For a different intended start, can the singer recover it from the preceding chord and the score? Before giving the class a transposed pair, let learners choose the versions to compare. Supplying that pair can reveal which difference to investigate (§4).

**What will the ensemble admit?** Suppose only rotations of the rhythm in C.36.RP §5.2 reach the ensemble. Every rotation also fits “any three onsets in eight pulses”. No number of accepted rotations separates the rules. Allow one onset to move independently. In the rotation `0,2,5` move 5 to 4 to obtain `0,2,4`. Clap both. The cyclic gaps change from `2,3,3` to `2,2,4`. Rotation preserves the gaps up to cyclic shift (§4).

With the onsets marked, ask players whether to admit the change and why. Acceptance fits the broader rule. It also fits a third rule requiring three onsets with no adjacent pair. Try `0,2,3` to separate those two. To test whether players can hear the change, compare performances without the marks. To teach the distinction, let learners invent another test.

The project's next move may concern the archive (`C.18`), the pool of variants (`C.19`), a declared selection (`G.5`), teaching, recognition or platform mediation. Use `E.24.PUB` for a publication occurrence or audience availability and `E.17` for a source-backed projection.

If the case also claims a new relation between parts and wholes, a new holon, model-use or scope reframe, feedback-down relation, whole reidentification, cross-scope frustration residual, or ethical conflict, keep the C.36 result and test the additional claim separately.

For example, use B.2 or B.2.P for MHT and whole reidentification; A.1 or the applicable System or holon pattern for kind and boundary claims; B.2.5 for an obtaining supervisor-subholon feedback relation; C.30.ILC and C.29 for cross-scope architecture residual or mathematical-lens use; and D.2, D.3, or D.4 for value, harm, responsibility, or admissible sacrifice affecting different participants, groups or uses.

#### C.36:5.3 - AI-Agent Framework Culture

A team sees the same agent patterns rising in its benchmark rankings and appearing in more community projects. The team can report the observed co-occurrence within the rankings and projects actually examined. The rankings could have influenced the projects. A change in the work teams undertake, a common template, or a change in which projects become visible could also produce this record.

Suppose the benchmark rewards passing fixed examples and the team's own commission requires agents to adapt to changed inputs. The team can change its evaluation to test that commission directly. To claim that the changed dashboard altered other teams' choices, establish which teams could see it, what choices they made, and what comparison or other causal evidence distinguishes dashboard influence from the alternatives. A repository history can already establish one team's use of a particular template. It can leave open why the template became more frequent across the community. Record the project decision with `C.11`, and examine transmission, selection or retention across the practice here when that wider conclusion matters.

Teams have coordinated two agents trained by separate runs of their own software. A new collaborator implements the published training rule independently. Insert the collaborator’s agents in the same tasks, holding the information available during play fixed. Does cooperation survive? If it fails, compare the choices each team made where the rule allowed several implementations. If it succeeds, which implementation differences have actually been tested (§4)?

#### C.36:5.4 - Neighbor boundaries

| If the current question is... | Use... |
|---|---|
| method, technique, algorithm, practice, or developmental-machinery wording as a way of doing work | `A.3.1`, `A.3.2`, `A.15`, and `C.23` as applicable |
| what forms a discipline, or how two fields compare | `C.20` for each field’s composition. For a comparison, identify what will be compared and on what grounds (`C.20` §4.9, `A.19.CPM`). |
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

Select the trial if its expected benefit warrants the effort and the teacher can arrange it without giving away the step under test. This completes the recommendation to test, not the trial or a transmission claim for the new condition. A later tested-change claim must use the actual receiving Work and observations. Causal explanation remains a separate question.

#### C.36:5.6 - Recommend a demonstration or introduce a partner?

Two groups use the same two marks for ‘ready’ and ‘waiting’, with the meanings reversed. Half the senders follow each convention and so do half the recipients. Everyone sends or reads one message and uses their own convention. Pair people who share a convention and every message is read as intended. Pair them across groups and every message is misread. The frequencies of the two conventions in each role are identical in the two arrangements.

Now a service suggests a demonstration to each new sender and proposes a recipient. Suppose everyone follows both suggestions and each sender uses the demonstrated convention. The service can distribute each convention to half the senders and keep the membership of both groups of recipients fixed. How many introductions have to change?

Count first-convention demonstrations as row one and first-convention recipients as column one. Keep the demonstrations fixed. Give each person one turn. The success chances are 1 on the diagonal and 0 elsewhere. For 20 messages with ten in each row and each column, four first-to-first contacts imply four second-to-second. Eight messages are read correctly. To reach sixteen, we need four more first-to-first contacts (§4.2). Swap the recipients of two mismatched senders of opposite conventions. Each swap repairs two messages, so four such swaps suffice if all are allowed. Each sender who keeps a mismatched recipient would still fail. At least eight senders must change recipients. If participants decline introductions or adapt their marks, recover the actual contacts and responses before using that calculation again.

To teach the choice of partner, let a successor see the demonstrations and the available recipients and choose the introductions before the service suggests them (§4.2). Success with the service might leave the successor unable to notice a mismatch.

#### C.36:5.7 - Does an explanation help the next author decide?

A reviewer explains when to seek new sources (C.39.SMS §5.1). Each new author sees one review and writes another. Half see such an explanation and half include one themselves. All could be repeating what they saw or all could be doing the reverse. Neither increasing nor decreasing exposure promises an improvement on those figures alone (§4.2). If those responses hold, raising exposure to three quarters would produce explanations in three quarters or one quarter of the reviews respectively.

Can we expect explanations in at least three fifths of the new reviews? For the earlier overlap `t` in §4.2, the response rates were `2t` and `1−2t`. At the proposed exposure the expected share is `1/4 + t`. With the rates fixed, it suffices to establish whether at least 35% of all authors both saw and supplied an explanation. If each new review instead becomes equally likely to serve as the next model, repetition carries the difference in starting shares forward. Reversal preserves its size but reverses its sign at every step.

An author may learn to explain the choice while a specialist does the searching. To study independent action, vary whether a new source is needed and keep access comparable. Observe who decides to seek new sources and who does the searching before offering a prompt (E.23.CDI §4.2.2).

Now suppose the reviews often ask, “Which earlier designs did you miss?” but give newcomers no way to find them. Try removing the question from the examples. Authors might still be instructed to flag omissions and turn the instruction itself into a question. Keep the job of helping new designers examine the alternatives the same. Try two instructions, each with and without the example. One tells reviewers to flag omissions. The other tells them to check for omissions and show how they searched, including when they found none. Compare first drafts before any corrections. A reviewer might trace the chosen feature back to the first proposal that introduced it and inspect competing proposals from that stage. To test transfer, give the next author a different project to review before mentioning omissions. Check what they notice and how they look. Then, if needed, ask them to look specifically for missed designs. Compare with what they could already do under comparable conditions and account for other help before attributing a gain to the review. Use project records to check for omissions. Some projects may already cover the alternatives. Count an unwarranted addition as well as a missed design. Punctuation alone tells us little about what the successor can do.

### C.36:6 - Bias-Annotation

**Scope:** Limited to cultural-evolution questions about variants and their generation, transmission, recognition, selection, retention, loss, mediation, and deliberate influence across one named practice, population, collective, or Discipline boundary. C.36 is not a universal culture ontology, a project-authority rule, or a claim that every evolving engineering object is cultural evolution.

| Lens | Likely drift | Repair |
|---|---|---|
| **Gov** | A case card, project choice, intervention proposal, or observed population trend is read as authorization, responsibility, acceptance, or policy. | Keep each project decision and authority claim with the pattern for that claim; C.36 records only the cultural relations and intervention distinctions at issue. |
| **Arch** | One platform, archive, genre tree, lifecycle, or dashboard is treated as the cultural architecture. | Recover the relevant Methods, Work, subjects, memory epistemes, mediation, recognition, selection, measurement, and refresh relations; use architecture patterns only for architecture claims. |
| **Onto-Epist** | A familiar label, publication, model, score, or intervention card becomes the practice, population, variant, relation, performed Work, or effect. | Recover the object and relation under the applicable pattern; keep descriptions and records distinct from the subjects and occurrences they describe. |
| **Prag** | Every optional card field is filled, while the project still cannot say what is supported or worth continuing or changing. | State in one sentence what changed or could change in the practice and for whom (§1.3). What could still differ under that description? Add an optional field only when identifying the participant, variant, action or other subject it refers to matters to the conclusion, proposal, Work, effect, comparison or later return. |
| **Did** | Specialist evolutionary language or formal relation lists hide the recognizable project situation. | Identify what the participants pass on or change in terms they can use. Keep the notation or explanation they need to see what follows and where it stops. |

### C.36:7 - Conformance Checklist

| Check | Passing observation |
|---|---|
| **CC-C36-1 — Recognizable case** | The text names the practice, population, collective, or Discipline boundary; the variants; the cultural-evolution relation at issue; and the next action or stop. For an intervention, it explains how the chosen relation could change the intended practice. |
| **CC-C36-2 — Small first result** | A cold reader can use the one-sentence case or small case card before encountering the assurance expansion. Each optional field identifies something the reader needs to distinguish to justify a later claim or action. |
| **CC-C36-3 — Recovered objects** | Familiar words such as *culture*, *style*, *tradition*, *practice*, *platform*, *regime*, and *technique* do not stand in for several unseparated FPF objects or relations. |
| **CC-C36-4 — Project choice** | Where an authorized decision selects a variant, that act can establish the selection. A permission can establish who may choose. Establish subsequent transmission, use, retention and the effect of an intervention from grounds for those claims. |
| **CC-C36-5 — Proposal, Work, and effect** | A proposed intervention, planned Work, performed Work, actual transformation, Work-to-change relation, and measured effect remain separate. Every asserted Work occurrence has A.13-qualified performers and independent A.15.1 admission. Assignment and F.6 refs appear only when the card or receiving use expressly represents precise assignment-bound attribution. |
| **CC-C36-6 — Population observation** | The account specifies the change claimed, the unit and period of observation, and how each counted case meets the criterion. For a group conclusion, the coverage or justified inference from the observations supports the decision. For a joint practice, could the same counts conceal different partners, assistance or opportunities to act together? Claims about a particular transmission or an intervention effect identify their own grounds. |
| **CC-C36-7 — Mediation** | Name the kind of intermediary and what it made available, to whom and when. For recommendations check the material shown, the contacts proposed and the actual encounters. To attribute a preference, establish what else the chooser could have selected. Transmission alone establishes neither selection nor value nor authority to direct the practice. |
| **CC-C36-8 — Separate effect test** | The intervention's expected effect, observed value, measurement relation, and effect claim are recoverable separately; observing a value alone does not prove the effect. |
| **CC-C36-9 — Neighbor boundary** | Use the patterns for archive/front, pool, selected-set, local-choice, publication, architecture, currentness, transformation, Work, and mathematical-model claims when those claims are at issue. |
| **CC-C36-10 — Source and refresh** | Every adopted SoTA move retains its stated limit and currentness trigger; a source label or newer date alone does not establish a cultural relation. |
| **CC-C36-11 — Possible development** | When the question is how the practice may develop, retain credible hypotheses that could change the explanation, forecast, action or their grounds. Report the relevant uncertainty. A bounded forecast or continuation can suffice. Meet any requirement to investigate. For an optional observation or intervention, check feasibility and weigh the attainable gain against the full burden, including study design and displaced work. Use `B.5`/`B.5.2` for needed hypotheses and consequences, `C.11.DUA` for a questionable inquiry demand, `C.11` for an already formed bounded choice, and the DPF or field Method for selected inquiry. The method itself prescribes no hypothesis count or further probe. Actual tested change, temporal, dynamics, and causal claims keep the evidence conditions set by their own patterns. |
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

- practitioners can identify the cultural-evolution question and finish a qualified current account or warranted continuation, selecting an optional inquiry only when it contributes enough to the receiving use;
- style, tradition, practice, platform, regime, and technique labels remain usable without becoming root kinds;
- engineering development loops, cultural-evolution cases, archive and front relations, selected-set result declaration, publication, and refresh stay distinct; practitioners apply the definition and test for each claim they make;
- music, dance, science, medicine, pedagogy, organization, product-family, and AI-agent cases can share one FPF modeling line.

Costs:

- first use must name more than one value; a cultural-evolution case is not captured by one label;
- projects must decide whether their question is variant-set generation and retention, cultural-evolution structure, architecture work, local choice, or refresh;
- durable style and tradition terminology may need F.17 term accounts; cross-context substitution or claim transport uses a Bridge when required.

### C.36:10 - Rationale

Knowing how often a practice occurs can leave us unsure what anyone had the chance to learn. By following the work from one participant to the next we can find where to intervene, what to pass on and where the evidence runs out. Familiar terms can stand when they serve that inquiry (§4.1). Where their meanings matter, use the existing distinctions in FPF. The patterns for Method, Work, system-role kind and assignment, discipline, episteme, selection, architecture, publication and refresh supply the tests for claims about each.

### C.36:11 - SoTA-Echoing

| Source or source family | Adopted FPF move | Rejected overread | Field or boundary used |
|---|---|---|---|
| Alex Mesoudi, [Cultural selection and biased transformation](https://doi.org/10.1098/rstb.2020.0053), 2021 | Compare which variants contribute to later work with how recipients transform what they obtain. Both processes can change the distribution. | Every increase in frequency identifies a preferred variant. | In §4 distinguish the sources that contributed, what recipients reconstructed and the opportunities for choice. |
| [Group and individual selection, §2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7133510/) and [El Mouden et al. on cultural influence](https://doi.org/10.1111/jeb.12296) | Separate changes of weight between groups and within them when the group characteristic is a mean. | A statistical partition identifies the causes of change or measures a joint capability. | In §4 recover the links of influence in the practice and the basis for any division of contributions. |
| Michael Chimento and Lucy M. Aplin, [Understanding the Role of Naive Learners in Cultural Change](https://doi.org/10.1086/730110), 2024 | Their model separates the composition of repertoires from how agents that know both behaviours value them. | A rate of participant replacement from a simulation prescribes how to staff a project. | In §4 compare the alternatives available to each chooser and the choices made when several were available. The model's results depend on its learning and network assumptions. |
| [Kullberg, Runesson Kempe and Marton](https://link.springer.com/article/10.1007/s11858-017-0858-4) on variation in teaching and [socially guided individual learning](https://pmc.ncbi.nlm.nih.gov/articles/PMC13678623/) | Adopt the distinction between the intended contrast, the contrast made available and what the learner actually learnt. Compare noticing a variation with devising one. | An opportunity establishes learning, or passing on a heuristic always beats showing a solution. | §§4, 5.2. Check what the selection of teaching material has already revealed. In a human experiment on room assignments, recipients of a heuristic explored more widely. Both groups could improve on their sources. Reconsider when the task, learners or means of generating variants change. |
| [Saral et al. on cognitive appeal](https://pmc.ncbi.nlm.nih.gov/articles/PMC13661520/) | Compare what people try when presentation changes and the possible solutions stay the same. | Fewer variants imply a change in how people choose whom to copy. | §4.2. In exploratory analyses of a virtual farming task, participants tried fewer distinct solutions with coloured plants than with grey ones. Revisit with different representations and participants. |
| [Griffiths, Kalish and Lewandowsky](https://cogsci.syr.edu/wp-content/uploads/2021/03/GriffithsKL2008.pdf#page=4) on transmission chains | Follow how each generation forms the next one's inputs. | An observed frequency predicts the effect of changing exposure. | In §4.2 we derive what the two response rates imply for the persistence of a difference in exposure (§5.7). Revisit them if learners influence one another. |
| [Perez et al., Fig. 1](https://arxiv.org/html/2407.04503v4), on transmission through language models, and [Derex et al., Figs. 2–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC11621820/), on comparisons with individual learning | Compare how a feature changes on the first attempt and over successive transmissions under different instructions. Compare with repeated practice by one participant when that could explain the gain. | A change in the wording of a text establishes a change in how its recipients work. | In §§4.2 and 5.7 follow the opportunity to learn and the performance separately. The language model study tracked properties of texts. For a claim about acquiring a method, observe the work. Reconsider the comparison when the available time, help or participants change. |
| [Yeh et al. on cultural linkage](https://pmc.ncbi.nlm.nih.gov/articles/PMC6939269/) and [Mackintosh et al. on intentional transmission](https://storre.stir.ac.uk/handle/1893/38360?mode=full) | Trace what travels with a chosen feature. | Each trait that spreads was valued. | §§4, 4.2. In a model, linked traits could spread together. In the grid search, adults scored higher on average when the preceding player chose which three squares to show than when chance chose them. See [age groups and conditions](154-c-36-rp---sustain-and-renew-shared-ways-of-working.md#c36rp112---what-should-remain-available-before-its-later-use-is-known). |
| Koçak and Warglien, [organizational codes in triads](https://doi.org/10.1186/s41469-020-00078-9), 2020, Tables 4 and 7. Mohan and Biro, [conventions in human pairs](https://doi.org/10.1371/journal.pone.0341532), 2026, Phase II, §3.3, Fig. 4A–C and Discussion. | Investigate whether a convention holds across partners and whether one participant follows a visible choice. In the latter experiment most pairs that had coordinated kept doing so when visibility changed. For three pairs that lost coordination when they could no longer see each other’s choices, the authors suggest that one partner had been copying the other. Among pairs that reached a convention, those with one experienced participant needed fewer trials on average. The comparison did not establish an increase in the proportion reaching one. The comparison did not establish transfer of the earlier colour ranking. Few experienced participants recalled it accurately. | The same explanation or frequency applies to a different community. | In §4 vary the partners and access to their actions separately where continuation depends on either. |
| Hu et al., [Other-Play](https://proceedings.mlr.press/v119/hu20a.html), 2020. Wolski et al., [evaluation across implementations](https://arxiv.org/abs/2608.03644), 2026, preprint. | Test cooperation between independently trained agents. Identify which differences among partners the comparison covers. The later study found similar performance across training seeds and across the implementation variations it tested for Other-Play. | Every new partner or implementation will cause a loss, or agreement on these tests assures cooperation with any future partner. | In §4 and C.36.MC:4.6 select changes of partner that could affect the practice and keep the contribution of training separate from help during use. |
| Brinkmann et al., [*Machine Culture*, Fig. 4A–B and Table 1](https://arxiv.org/pdf/2311.11388#page=7), [published article](https://doi.org/10.1038/s41562-023-01742-2). | Adopt the distinction between recommending contacts and recommending items. A system can also generate material. Content can lead to new contacts. | Suggested contacts establish collaboration or viewing establishes transmission. | In §4 trace what the system offered and what people actually did. In §4.2 we derive when the pairing can change the outcome with both frequencies held fixed (§5.6). Recheck if the participants respond differently to new partners. |
| Czaplicka, Baumann and Rahwan, [algorithmic mediation and cumulative culture](https://arxiv.org/abs/2410.00780) | Adapt the comparison of social learning and algorithmic mediation. In their model the best mix varied with network density. | Its simulated effect is assigned to an actual platform on the strength of a resemblance. | When ties change, recover who could see whose work and what they could learn (§§4, 4.2). A claim about a particular platform needs evidence that the relevant exposure, choices and transmission occurred there. |
| Yaman, Tian and Lindström, [semantic knowledge and cultural evolution](https://doi.org/10.1073/pnas.2530750123), [preprint](https://arxiv.org/abs/2510.12837). | Adopt their question about knowledge of properties and functions. In their model and experiment it guided the generation of new solutions. | Exposure to products makes the relations used to devise them available to everyone. | In §4 trace what participants knew that enabled a new proposal (§5.1). Check whether that knowledge travels with the products, the methods, the stored descriptions or the teaching. What would let a recipient recognise where to use it? Reconsider when the task changes. |
| Tchernichovski et al., [editing constraints in cultural evolution](https://arxiv.org/abs/2502.16694). | Compare the effects of limiting each edit. In their experiments, smaller permitted changes improved ratings of melodies and reduced ratings of images. | The same limit protects valued features across media and uses. | In §4 test which differences remain reachable and what the constraint protects (§5.2). Recheck the outcome and the effort involved in each medium. Use A.3.4 for an actual change of constraint. |
| Marjieh et al., [experimental social networks](https://arxiv.org/abs/2502.12847). | Adapt their joint study of availability, selection and reproduction. In the singing task, differences associated with network structure diminished when the authors removed selection or reproduction bias. | A network comparison alone predicts the effect of changing partners. | In §§4, 4.2 check which alternatives participants could see, what they selected and how they reproduced it before carrying response rates to a new arrangement. |
| Lee et al., [melody and rhythm across countries](https://arxiv.org/abs/2605.05982). | Adopt the separate comparisons. They found no significant correlation between their measures of melodic and rhythmic diversity. | A style label establishes one trajectory, or that result establishes independence. | In §4.1 and §5.2 compare the histories of the features that matter here. In `VariantRefsOrDescription` identify the features and measurements used. Reconsider with a different repertoire, observation period or extraction method. |
| Gautheron et al., [popularity feedback in cultural markets](https://arxiv.org/abs/2602.09997), and Salganik, Dodds and Watts, [experimental music market](https://www.princeton.edu/~mjs3/salganik_dodds_watts06_full.pdf) | Compare what participants could see with what they selected, downloaded or changed under the study conditions. | A count of views or downloads alone identifies acquired capability or the cause of wider uptake. | Define the behavior, eligible population and comparison needed for the receiving use. The experiment supports conclusions about its particular interventions and outcomes. |
| Current QD and open-ended-engineering rows, including the 2026 Quality-Diversity survey DOI `10.1016/j.swevo.2025.102240`. | Keep archives, fronts, current pools, selected-set result declaration, evaluator relations, generalization pressure, and refresh distinct from the cultural-evolution case. When publication is current, also keep the source-backed face and source return distinct from the publication occurrence and audience availability. | C.36 absorbs archive, front, pool, selected-set, publication, or refresh semantics. | Use `C.18` for archive and front relations, `C.19` for current-pool treatment, `G.5` for selected-set result declaration, `G.11` for currentness and refresh, `E.24.PUB` for publication occurrence, form, carrier, audience, bounded use and availability, with `E.17` when a source-backed projection is used. Use C.36 only for the cultural-evolution case. |

**Source-use currentness.** One row's adopted move, rejected overread, and named field or boundary form the smallest source-use decision and stay current only until its cited edition changes, a materially newer cultural-evolution or algorithmic-mediation result challenges that transfer, the current QD/OEE line changes its archive, front, pool, selection, or refresh account, or a directly consumed FPF interface changes. At that trigger, recheck only the affected row and field or boundary; revise or withdraw an unsupported transfer and leave unrelated rows current.

### C.36:12 - Relations

Builds on: `A.1`, `A.2.1`, `A.3.1`, `A.3.2`, `A.3.4`, `A.15`, `A.15.1`, `A.15.6`, `A.15.PROD`, `A.22`, `C.18`, `C.19`, `C.20`, `C.23`, `E.18`, `E.18.1`, `F.6`, `F.9`, `F.17`, `F.18`, `G.5`, and `G.11`.

Coordinates with: `E.10.DEV` for generic development or evolution wording before the cultural case is known, `E.10.MOVE` for a remaining independent trajectory or path ambiguity, `C.36.P` for cultural-evolution wording repair, `A.3.3`, `A.6.1`, `A.6.RCD`, `C.11`, `C.11.DUA`, `C.16`, `C.27`, `C.29`, `C.30`, `C.30.AD`, `C.30.ASV`, `C.32`, and `C.35`.

### C.36:End
