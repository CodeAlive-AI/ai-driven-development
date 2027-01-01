## PSDA.8 - Compare Consequences of Decision Alternatives

> **Type:** Method pattern body
> **Status:** Stable
>
> **Primary working result:** an **inspectable consequence comparison** for exact alternatives, affected subjects, conditions, horizon, value accounts, and evidence, including the relations that hold and those that remain unresolved.

### PSDA.8:1 - Problem frame

**Use this when** you need to establish what the alternatives would change, for whom, over what period and under which assumptions. A reported rank can leave those conditions unclear. A component score can also omit service, transition, interaction or protected-condition consequences of the whole arrangement.

Start with a material consequence and trace it for one alternative from the proposed change through the mechanism and conditions supported by the evidence. Identify who or what bears it. Compare the same consequence for the other alternatives within the scope the task requires.

Distinguish a forecast, a conditional model result, an observation and an untested hypothesis. The comparison identifies the relations those inputs support. A decision and a later outcome have different grounds.

Use an existing qualified comparison where it covers the alternatives and receiving use. A single missing calculation or effect estimate can be obtained through the relevant domain Method. For a remaining choice over adequate options, the decision holder can use `C.11` or other applicable guidance.

### PSDA.8:2 - Problem

A rank can hide an incomplete causal story. A larger pump does not by itself establish delivered flood service. A better-trained worker does not by itself remove a queue constrained by interfaces. A stronger model benchmark does not establish reliability of the deployed service arrangement.

Even accurate separate estimates can form a false comparison. Alternatives may use different baselines, populations, operating assumptions, or horizons. Shared benefits can be counted twice, losses shifted to excluded people, and an average used to hide a tail or distributional difference. Compare consequence accounts on compatible bases and retain material differences in population, risk and who bears a loss.

### PSDA.8:3 - Forces

| Force | Tension |
| --- | --- |
| Common basis and real difference | Alternatives need comparable questions, while their mechanisms and affected subjects can genuinely differ. |
| Detail and affordability | Transition, distribution, and dependencies may reverse a conclusion, while exhaustive modeling can miss the decision window. |
| Multiple values and synthesis | A recipient needs a usable comparison without losing protected conditions or incompatible value accounts. |
| Prediction and evidence | A conditional model can inform a future choice without becoming an observed or causal result. |
| Precision and partiality | Numerical relations can clarify a comparison, while absent or incompatible evidence may leave no defensible total order. |

### PSDA.8:4 - Solution

Develop consequence claims for the same receiving question. Align meanings that the evidence supports, apply the stated comparison rule and report the resulting relations. Preserve relevant uncertainty, value disagreement and limits on coverage.

#### PSDA.8:4.1 - Fix the comparison, not just its column names

Identify the question, subject or holder, configuration, horizon, affected subjects and alternatives. A compatible `PSDA.5` result can supply the candidate family. Keep a proposal conditional where a missing premise affects eligibility. Use the applicable criterion to determine which comparisons the evidence supports and which remain open.

Determine what the commission holds fixed. To judge two ways of handling the same jobs, compare their consequences for comparable jobs. To judge the service each arrangement would provide under the same external conditions, trace the work each would generate, prevent or shift to someone else. If who can enter the service changes, that difference belongs in the comparison. Start with those who would need the service. How could each obtain it, if at all? Where a request is needed, check who could submit one. Match recorded requests to those who needed help and follow each request through to the help actually provided, if any (§5.4 and PSDA.12 §4.2). A fixed set of past jobs may still answer a question about those particular jobs.

Use the relevant subject criteria, common measures and binding conditions. When the question depends on values or trade-offs, use a compatible `PSDA.6` account or other qualified basis. Identify whose values it represents or which rule or assumptions supply them, and any trade-offs still open. Use compatible `PSDA.7` results for claims and uncertainty within their configuration, evidence window and horizon.

Use qualified direct sources where they supply these premises. If a necessary premise is missing, outdated or incompatible, name the affected claim and narrow or withhold it.

#### PSDA.8:4.2 - Establish consequence paths at the needed grain

For each material alternative, connect the proposed change to intermediate conditions and the consequences relevant to the question. Where a value account is used, show which consequences enter it. Identify who or what bears each consequence, when it appears, whether it persists, and which enabling conditions it needs.

Include transition burdens, delayed effects and shifted losses. Compare feasible plans over the same period, under the same obligations and external conditions, allowing each plan its own response. Use an adequate comparison directly. For a missing estimate of the [contribution of a finite change](../../sections/09-part-c---kernel-extension-specifications/22-c-11-crc---configuration-relative-contribution-comparison.md#c11crc42---mathematical-and-model-routing-distinction), distinguish three questions. Would the proposed plan improve on the current plan? Could a different plan match it without the change? What could we achieve with the change compared with what we could achieve without it? Compare the feasible plans on each side that bear on the question. For a proposed purchase of extra capacity, the distinctions work as follows (§5.2).

**Would the proposal improve on the current plan?** Let D be the result of a feasible proposal. If the current plan still meets the obligations, compare D with its result A. Otherwise keep A only as a historical reference.

**Could we do as well without buying?** [Reconsider what we could do with existing means](22-psda-5---generate-decision-alternatives.md#psda545---challenge-coverage-and-stop-proportionately). A feasible plan matching D on all that matters can settle that question. If no plan with existing means meets the obligations, there is no baseline of that kind. Compare the proposal with another way to meet them. Assigning zero to an impossible plan would invent a gain or loss. If a best result B is attainable without buying, compare D with B, even if A is out. Take higher results as better. When all three plans are feasible and differences are meaningful on that scale, `D − A = (B − A) + (D − B)`. Replanning alone can yield `B − A`. The proposal can fall short of B even when it improves on A.

**What is the extra capacity worth?** To measure the increase in attainable output, optimize on both sides with only the capacity limit changed. If an existing plan already reaches an upper limit that still holds, extra capacity cannot increase that output. Can we still use that plan? What else could the change make possible? For a monetary comparison, count the full purchase price, the costs of inquiry and transition and the value of opportunities forgone, each once where it occurs. A feasible net return above an upper bound on returns without buying proves a gain. If even the upper bound on the gross gain falls short of the cost, rule out buying for that gain alone. A higher bound need not be attainable. Keep any other protected consequences in view.

Use applicable domain models or evidence for a mechanism or effect estimate. A diagram can represent a causal hypothesis. A before-and-after difference can establish an observed change. To attribute that change to an intervention, use evidence for the causal link. A qualitative pathway can identify a missing relation before its magnitude is known.

Do not extend a consequence beyond its qualified horizon without a stated model and source. If a short operating horizon excludes a material long-term lock-in or displaced loss, expose the exclusion and reopen the boundary where necessary.

##### PSDA.8:4.2.1 - Construct and question a qualitative consequence network

Use this branch to connect alternatives to consequences when a sufficient domain model is unavailable. It can supply conditional profiles and identify a missing transition. Use an existing qualified model directly if it answers the question. Timing, magnitude, feedback or joint risk may require a quantitative or dynamic model. Give a causal claim only with its subject-specific grounds.

1. **Recover the participants’ reasons.** Identify the desired state, proposed action, needed resources and criteria of the affected parties. Establish why a result matters to each party and how it could be obtained. Use attributable evidence about their reasons where it exists. Where the account is a modeler’s hypothesis, state it as such. Distinguish a required result from a prescribed task. Two ways can obtain a result while distributing work and discretion differently.
2. **Construct explicit relationships.** Take one result. Trace the work that could produce it back to its inputs. Try obtaining the result without one proposed input. Then suppose that input is available. Follow the work forward and look for a step that could still fail. What else would have to be available or happen there? Use the attempts to suggest a connection and check it against the work. For an existing arrow, check the author’s convention and write the connection as a sentence. For an external provision, identify who needs what, why, who could supply it and through which work. For a necessary combination, state which conditions must hold together; for alternative means, state whether either suffices and whether both may coexist. For a quality contribution, explain how an action or intermediate condition supports or impairs that quality. Keep necessity, sufficiency and a merely favorable contribution distinct. Name the conditions and evidence or attributed judgement supporting each sentence. Identify a plausible relationship as a hypothesis where its occurrence or strength remains open.
3. **Check the network before using it.** Trace each material consequence to the alternative and the affected party’s criterion. Use applicable records, direct observations or a qualified calculation to establish whether provision is possible. For a claim about what a party values, use their statement or other evidence that supports the attribution. Seek a provider’s commitment or a participant’s account when that contribution remains necessary. Locate missing steps, double counting and disagreement. Where a cycle matters, bound the time steps or use a model that represents feedback. A circulating label adds no evidence.
4. **Evaluate one complete alternative at a time.** Hold its configuration and initial assumptions fixed. Carry established or conditional results through necessary combinations and alternative means using their stated meanings. If a necessary condition fails or the conditions cannot hold together, the conjunction fails. Otherwise a necessary condition still in doubt leaves the conjunction open. One supported route suffices for a disjunction. An exhaustive account can also establish that at least one of the routes works in every admissible state while leaving its identity open. To turn that result into a service guarantee, establish that the working route will operate or that someone can identify and select it in time. For that guarantee, any choice due before the states can be distinguished must work throughout the states still possible. One established admissible failure defeats a guarantee covering every case. For a promised chance of success, check one feasible rule across the covered cases and retain any individual guarantees. The outcome of an individual future use can still be open. If failure is only suspected and the grounds settle neither its admissibility nor success throughout the promised range, report the limit. To decide whether any arrangement can work, consider the other permitted ways or a condition that covers them. If every modeled route fails, that modeled disjunction fails. Apply the same discipline to external provision: the receiver's result cannot be established through a provision whose availability is unknown. For contributions, retain the incoming supporting, opposing and unknown grounds together before judging the destination. Do not add signs, count arrows, or promote several weak claims to a strong claim merely because there are several. Distinguish no investigation, an investigated but unknown effect, and opposed grounds.
5. **Examine a disputed transition.** Compare the grounds and criterion to establish whether the conditions suffice, help, obstruct or leave the outcome unresolved. Use an applicable result or an attainable subject check. Seek the affected participant’s judgement for their concern or the qualified provider’s contribution where it is needed. Retain the scope of the answer, dissent and any unresolved conflict. If an unexpected result exposes a missing premise, revisit the relation or its evidence. Ask which grounds led to the judgement. If a different contribution arrives, check whether those grounds still settle the combined effect. Reuse the judgement only for conditions it covers (§5.4).
6. **Compare the resulting profiles.** Apply :4.3–:4.5 to the same consequences for all alternatives. Keep a supported trade-off separate from an unknown effect that could reverse it. Return the explanation paths with the profile; use a diagram if it helps the recipient reconstruct the explanation. Mark any judgement on which the comparison depends so that the recipient can challenge it.
7. **Work backward only when the question requires it.** To find how several outcomes could be achieved together, start from what each affected party wants to achieve or what the task stipulates (step 1). Trace each outcome back to the contributions that could produce it (step 2). For each result keep the alternative ways of obtaining it. For results needed together, combine one way of securing each, keeping shared choices and resources the same. For a guarantee, include ways that use different routes under different conditions (step 4). Could several routes operate together so that whichever conditions occur, at least one delivers? If a choice is needed, find when it is due and what the chooser can tell by then. For situations they still cannot distinguish, look for a choice that lets the work continue in all of them (PSDA.5 §4.2). If the chosen routes call for incompatible choices or compete for more than is available, try replacing at least one of those routes. Retain the alternative branches, including combinations that replace several routes. Ask what incoming conditions would justify each disputed intermediate judgement. Test the resulting arrangement forward under the same assumptions. Set aside a combination with an incompatible condition. Keep a combination with an unsupported decisive transition conditional, naming the missing relationship instead of treating missing evidence as refutation. A failed current combination is not proof that every possible design fails. Do not weaken the recipient's criterion merely to find a solution.
8. **Revise by dependence.** When a source or judgement changes, identify the changed relationship, re-evaluate the consequences and alternatives that depend on it, and recheck the comparison. Reopen the boundary if an omitted party or consequence appears. Preserve independent claims and the earlier result with its earlier conditions.

Use terms appropriate to the subject. If the analysis relies on a formal language or solver, identify the relevant version, propagation rules, treatment of unresolved or conflicting evidence and structural limits. A satisfying assignment establishes a model result. Participant commitment and realized service need evidence from their respective domains.

For an inquiry that also needs to construct and question the underlying actors-and-goals model, [PSDA.20](36-psda-20---explore-a-situation-through-goals-and-dependencies.md) connects this branch to the inquiry's purpose, model views, explicit initial assumptions and a return from unexpected results to new source questions. Its [car-park case](36-psda-20---explore-a-situation-through-goals-and-dependencies.md#psda2053---should-the-car-park-replace-its-guidance-system) follows a staffing conflict through a revised allocation and its limited use. The present branch supplies the consequence analysis within that larger inquiry.

#### PSDA.8:4.3 - Construct a consequence account before aggregating

Keep each relevant consequence profile visible. For values the comparison uses, identify the subject, meaning, unit or category, condition, time, source and any uncertainty or missing value. Use a brief parallel description or a table suited to the comparison.

Separate the consequence measures from their valuation. Compare values on their respective scales and keep the trade-off open where it is disputed. Establish which conditions must hold independently of any trade-off.

Where there is a distribution, preserve its event definition and dependence on the alternative and conditions. Expected values alone are insufficient when a tail, threshold, reversibility, or distribution across affected subjects can change the decision. If the evidence supports only scenarios or bounds, use those. A calculation under a stated hypothetical distribution remains conditional on that assumption.

Mark a missing value as unknown and identify the comparison it limits. Where a narrower account suffices, name the excluded material consequences.

#### PSDA.8:4.4 - Check dependencies and shared burdens

Check for shared causes, shared resources, overlapping accounts and interactions in a combination. For a human–tool arrangement, establish the consequence of the combined operation. Adding component effects can miss coordination costs or count one resolved case twice.

Use the dependence structure required by the selected model. Do not assume independent failures simply because separate estimates exist. Linearity can justify adding expected contributions without independence, but it does not justify duplicated quantities, unsupported causal contributions, or a joint tail probability.

Check whether a claimed dominance holds across the compatible joint conditions. Keep the conditions for all alternatives within the same scenario. Where the joint relation is missing, state what the known bounds establish and what comparisons remain open.

#### PSDA.8:4.5 - Apply only an admitted comparison rule

State what “better”, “equivalent”, “dominated”, or “incomparable” means for this use. A coordinatewise comparison may establish that one alternative is no worse on every included coordinate and better on at least one. That conclusion remains limited to those coordinates, conditions, and admissible alternatives; an overall recommendation requires the other material values, protections and authority relevant to that task.

Use the applicable priority, threshold, outranking or compensation rule. Give its source, such as attributable preferences, governing terms or assumptions supplied for this calculation. Preserve ordinal scales and stated ties. With several admissible value models, report what holds throughout them and what depends on the model.

Use `A.19.CPM` when the needed profile, comparator, admissibility and evidence conditions hold. Report its set-valued comparison with its application and evidence grounds. Distinguish the comparison outcome, a record expressing it and any subsequent selection or permission. Where those conditions do not hold, use a suitable direct comparison or name the outstanding gap.

Distinguish three important outcomes. Two alternatives can be tied under a rule, incomparable because of supported conflicting consequences, or not yet comparable because a necessary input is missing. Preserve the difference. If no candidate meets a protected condition, return that failure rather than ranking the least nonconforming candidate as acceptable.

For finite uncertain consequences, use an applicable supplied utility account and the probability model to compare expected utilities. If the utility input must be constructed from lottery judgements, **PSDA.6:4.5.6** shows how to construct it and compare over the compatible family. Reuse common consequence meanings and a qualified probability model. Where a scenario or noncompensatory rule already answers the question, use that result directly.

**An omitted concern comes back. Must I reopen the whole list?** First establish whose interests were overlooked and how that affects the [admissible alternatives and their effects](36-psda-20---explore-a-situation-through-goals-and-dependencies.md#psda2044---turn-a-working-question-into-an-analysis-then-recover-its-meaning). Suppose the only change to a Pareto comparison is one added criterion. Keep the same finite set of eligible alternatives, their original evaluations and their ordering on each old criterion, including every tie. Each criterion, including the new one, gives a complete, transitive ordering with ties allowed. The front consists of every alternative for which no eligible rival is at least as good throughout and strictly better on one or more criteria. Keep the identities of alternatives even when all their old evaluations coincide.

* **Which members of the old front stay?** Group members that tied on every old criterion. Within each group keep all those that do best on the new one. Why can no alternative outside the group displace one of its members? It would have to be no worse on all the old criteria, and a strict advantage on even one of them would already have displaced that member.
* **When is the old front enough?** For each alternative off the old front, look for a member of the old front that dominated it and is at least as good on the added criterion. One such comparison keeps that alternative out. Even a bound can suffice if the rival’s worst new result is at least as good as the excluded alternative’s best. If this accounts for every exclusion, the surviving members make up the new front. With a record of the old comparisons you need only check the added criterion against the relevant rivals.
* **What if no member of the old front still dominates a particular excluded alternative?** That alternative or one that dominates it belongs on the new front outside the old one. Follow successive dominators. Strict improvement cannot cycle, the list ends, and dominance carries through the chain. A last member on the old front would contradict the premise. Collect the previously excluded alternatives that no member of the old front now dominates. Compare them with one another. If a member of the old front still dominates a rival, it also dominates anything that rival dominates. So no other rival can exclude a member of this collection. Add the undominated ones to the survivors from the old front. If records are missing, distinguish failure to find a dominator from evidence that none exists.

Where the evidence is incomplete, apply this reasoning within each [jointly possible account](../../sections/09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c1844---front-and-archive-are-different-returns). Establish that at least one account fits. If the resulting fronts differ, say which alternatives always remain and which depend on the account. If the correction also changes eligibility, alters the old evaluations or suggests new alternatives, [revisit the affected comparisons](../../sections/09-part-c---kernel-extension-specifications/34-c-18---open-ended-search-archive-and-front-stewardship.md#c18441---which-exclusions-survive-a-change-of-candidates) on that basis. The revised front gives a set for consideration. A choice still needs its own grounds and authority. See §5.5 for the two different ways the list can change.

#### PSDA.8:4.6 - Return the relation and what would change it

Identify the alternatives, question, common basis, profiles, source limits and comparison rule. Give the supported relations and any material disagreement, exclusion or unresolved comparison. State which premises matter to later use and what could invalidate a dependent conclusion.

`PSDA.9` can use the comparison and its evidence to assess robustness under the same configuration and horizon. An adviser can use it for a recommendation and a decision holder for a choice. If the work includes a programme or work plan, establish its own basis. A report of subsequent work or its result needs evidence of that occurrence. Attributing an effect to the work needs grounds for the connection.

An unexplained rank can reveal a missing consequence path. For consequential use, establish the necessary model, source, calculation or implementation and relevant protections at the strength required by the domain. Reproducing a calculation checks a different claim from validating its empirical premises.

### PSDA.8:5 - Archetypal Grounding

#### PSDA.8:5.1 - A flood-service comparison with no scenario-free winner

Continue the illustrative next-season case with N, F, M, and S: continue the present arrangement, change fixed capacity, obtain a mobile reserve arrangement, or examine S, a proposed sequence whose first intervention is still open.

Suppose a later qualified deployment analysis now provides the previously missing conditional operating results for M. A compatible resource estimate and service model provide the following hypothetical analytical slice. Costs are incremental budget units above the common continuing baseline; service loss is hours when the specified pumping service is unavailable. Lower is preferred on both measures for this slice. No scenario probability is supplied.

| Alternative | Incremental budget units | Service-loss hours with normal access | Service-loss hours with road loss |
| --- | --- | --- | --- |
| N — continuing baseline | 0 | 7 | 11 |
| F — fixed-capacity change | 8 | 2 | 3 |
| M — mobile-reserve arrangement | 5 | 1 | 9 |
| S — staged combination | Not yet qualified | Not yet qualified | Not yet qualified |

The values are stipulated for this comparison. Reachable assistance and property-loss consequences remain outside the numerical slice. Their values and protected conditions may block an overall recommendation.

Under normal access, M costs less and has fewer service-loss hours than F. Under road loss, F loses fewer service hours but costs more. Thus the slice establishes no condition-independent dominance between F and M. N uses fewer incremental resources but loses more service hours; zero incremental cost does not mean that the baseline has no continuing obligations or consequences.

For S, identify the whole-arrangement result that is still missing. The narrower relations among N, F and M remain usable. They leave the complete four-candidate recommendation open.

#### PSDA.8:5.2 - Compare whole development arrangements, not component scores

In the ninety-day organization case, a course assessment and an AI benchmark cannot be placed directly into one service-reliability ranking. Suppose the adviser obtains a qualified allocation and operations comparison for two whole arrangements: I, internal development with covered service duties, and H, a mixed human–tool arrangement with oversight and fallback.

The hypothetical supplier result gives ninety-day unplanned service-loss bounds of 12–18 hours for I and 8–20 hours for H, on the same service definition and operating conditions. Both retain their separately qualified resource and security conditions. No joint relation between the uncertain losses is supplied.

The marginal bounds alone rule out neither lower nor higher loss for H relative to I. They establish neither a uniform ordering nor equality, and do not show that both orderings occur in feasible joint states. Report the ordering as unresolved. If the intended use needs a stronger relation, investigate how common operating or coordination conditions couple the two losses.

Keep the human capability finding, organizational allocation and version-specific AI evaluation tied to their respective subjects. Use a qualified account of their connection to the whole arrangement for a claim about service loss.

**Is the extra capacity needed (§4.2)?** The team can staff a desk for nine hours today. A contractor offers a plan covering nine and a half. Staggering breaks permits ten hours without the contractor, the full opening day, with all other duties covered. The offer gains half an hour over today’s plan but loses half an hour against the best use of the team. Even with the contractor we cannot cover more than the ten hours the desk is open. If the team can keep the staggered breaks and need not use the extra help, the maximum stays at ten. If the terms require a different rota, check whether it can still cover the day.

What work could the contractor free the team to do? Suppose a second desk must also be staffed. Lay the required desk hours side by side. Where one person cannot staff both, try assigning different people to the overlapping hours, keeping breaks and other duties across intervals. Try swaps if the next interval fails. If no plan covers both without help, compare ways of obtaining it. The team’s ability to staff one desk for ten hours still stands.

#### PSDA.8:5.3 - Cheap non-use

A current qualified comparison already covers two replacement arrangements, their transition costs, service consequences, and the recipient's value rule. Use that comparison for the requested assessment or the authorized holder’s choice. A second consequence table with the same content adds no new result.

#### PSDA.8:5.4 - Two feasible library services with opposed and unknown effects

A library must compare two ways of giving complex reference help during the next four weeks: A, booked consultations with preparation time; B, a walk-in desk with triage. Both have qualified staffing, access and budget arrangements. Neither is excluded for infeasibility. The following observations and judgements are stipulated for this four-week case.

The reader wants a usable answer; a shift worker also needs a way to seek help without knowing next week's schedule. The librarian wants uninterrupted preparation for difficult questions. The manager needs a service whose answer quality and accessibility can both be defended. These are distinct concerns, not interchangeable satisfaction scores.

The practitioner interviews the participants separately and constructs these relationships:

| Relationship in this case | Ground and limit |
| --- | --- |
| A usable specialist answer needs the reader's question, an accessible relevant collection, and competent librarian work together. | The service definition and a sample of completed requests support this necessary combination. Availability of the collection alone does not produce an answer. |
| The librarian depends on the reader providing enough detail before preparation can start. | The reader supplies the question; the librarian explains which missing details prevent preparation. The booking confirmation itself is not that provision. |
| Booking online or through the staffed telephone can obtain a slot. | Either route suffices for reserving an available slot; they are not mutually exclusive. Neither establishes that the reader can attend. |
| Advance detail and protected time allow preparation under A. Walk-ins under B interrupt it. | Librarians identify the interrupted work. Check the answers themselves to establish any difference in quality. |
| B permits a visit without a prior appointment; A requires attendance at a booked time. | The governing service rules establish this difference. Shift workers explain why the appointment condition can obstruct their access. |
| Reminders under A might improve attendance. | No evidence yet says whether these readers receive a reminder in time or can act on it. The effect is investigated but unknown. |

Now evaluate A. The resources and working arrangements support preparation. Answer quality remains open. Telephone booking provides another way to reserve a slot. Shift workers explain that this helps booking but does not establish their ability to attend at the fixed time. The reminder effect remains unknown, so overall accessibility is unresolved.

Compare B over the same four weeks. Readers can come without booking during desk hours. Triage may help, but the librarian still expects interruptions with this staffing. Compare preparation and access. Answer quality remains open for both services.

| Consequence | A — booked consultations | B — walk-in triage |
| --- | --- | --- |
| Preparation for difficult questions | Favorable grounds from advance detail and protected time | Adverse grounds from interruptions, not removed by triage |
| Access without a predictable schedule | Obstructed by fixed attendance; overall access unresolved | A request without booking is allowed during desk hours. Check who can attend then. |
| Actual attendance and completed help | Reminder effect unknown | Not inferred merely from an open desk |

There is no supported overall winner. The manager cannot substitute one aggregate satisfaction label for these differences. The return identifies a discriminating question: can the shift-worker group obtain help through A when its schedule changes, and under what continuation?

Can the service protect preparation while helping readers after a shift change? Work backward. For A, ask whether a reader can move a booked appointment in time. For B, compare the hours available to the reader after the change with the hours the desk is staffed. A reader who can reach the open desk can request help without rebooking, but the librarian still lacks protected preparation time. A possible combination is a booked service with staffed same-day rescheduling and protected preparation. Check whether the readers could use the available new slots and whether staff could handle the changes while protecting preparation.

Suppose a bounded trial shows that changed shifts overlap the booked appointments, preventing those readers from attending; reminders arrive after the changes, and appointments cannot be moved during the four-week service. This new ground settles one relationship: reminders do not restore access for the observed shift-worker situations. Reassess access under A. Retain A's independently supported preparation advantage and B's existing profile. If access after a schedule change was declared a protected condition, A now fails that condition for this scope; if it was a negotiable value, the result is a clearer trade-off, not automatic exclusion. The trial supports neither a claim about all readers nor the untested combined candidate.

Tell the manager where access fails and what must hold for the combined proposal. To assess quality, compare the answers to questions of similar difficulty under the two arrangements. For each question, take the step the reader needed to make. Using the answer and what the reader could be expected to know or obtain in time, work out whether that step is justified and how to take it. If actual use matters, look first for evidence in the work that followed. Compare coverage too, counting requests that got no answer. For access, look also for people who needed help but could never submit a request. A service change requires a decision by the responsible holder.

#### PSDA.8:5.5 - When an excluded offer returns

A library compared five eligible schedules by the number of consultations with advance preparation. To explore evening access, the library now wants to compare how many evenings it can staff. Its rules for opening and its staffing limits are unchanged. Whether readers can attend on those evenings remains a separate question (§5.4). Count prepared consultations and staffed evenings in the same month, preferring more of each.

| Schedule | Prepared consultations | Staffed evenings |
| --- | ---: | ---: |
| North | 30 | 3 |
| South | 30 | 2 |
| East | 26 | 3 |
| West | 26 | 5 |
| Central | 24 | 4 |

North and South made up the old front. North now displaces South and still excludes East. Neither old schedule offers as many staffed evenings as West or Central. Should both return? Compare them with one another: West does better on both counts. Only West joins North.

By §4.5, if Central had offered six evenings it too would return. If a rule instead set a minimum number of staffed evenings, check eligibility first. For a guarantee of access to particular readers, match their hours to the proposed openings and check that they can use the service then. Removing an ineligible rival can undo an exclusion even if the rival’s old scores stand.

### PSDA.8:6 - Bias-Annotation

**Scope:** consequence comparisons for bounded decision-support use. **Lenses:** **Onto/Epist** separates alternative, forecast, observation, and result; **Arch** exposes interaction and distribution; **Prag** fixes the receiving question; **Gov** preserves conditions and authority; **Did** makes the comparison replayable.

Ranking bias prefers closure over partiality. Baseline bias compares change with an empty world. Aggregation bias hides losers and shared burdens. Model precision can conceal missing applicability. Counter these by exposing consequence paths, testing the common basis, and stating the relation the evidence supports.

### PSDA.8:7 - Conformance Checklist

- [ ] The comparison identifies its subject, alternatives, receiving use, horizon and the conditions the commission holds in common. It identifies who would be affected and what work would arise under each arrangement. A comparison commissioned for a fixed cohort or set of jobs keeps that cohort or work in view.
- [ ] Candidate, value, and uncertainty inputs are current and compatible or their gaps are returned.
- [ ] Each material consequence has a stated subject, timing and evidence path, or the account identifies the missing link and its effect on the comparison.
- [ ] Where a qualitative network is constructed, relationships have distinct meanings and grounds; opposing and unknown evidence reaches the judgement without arithmetic cancellation.
- [ ] A backward proposal is tested forward as a whole; an unsupported transition or failed combination is not generalized to every possible design.
- [ ] Transition, interaction, shared burdens, and displaced losses are included where they can change the result.
- [ ] Measures, value transformations, protected conditions, and evidence retain their different meanings.
- [ ] Missing entries are not zero, equal, or silently favorable.
- [ ] The comparison rule and admissible operations are explicit.
- [ ] Ties, supported incomparability, and inability to compare are distinguished.
- [ ] The result states the relations supported under the applied rule, with any limits, dissent or changed premise that matters to its use.
- [ ] Any claim about robustness, recommendation, authority, subsequent work or effect has grounds for the claim being made.

### PSDA.8:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Repair |
| --- | --- |
| Compare a component's score with a whole arrangement's outcome. | Obtain consequence claims for the same receiving subject and use. |
| Use favorable conditions for each alternative. | Apply the same external assumptions or give the results under each stated assumption. Follow any changes in work or participation produced by the arrangements when those consequences matter to the recipient. |
| Sum separately advertised benefits. | Recover overlap, interaction, and the qualified whole-arrangement result. |
| Treat overlapping uncertainty intervals as equality. | State what relation the bounds support and what joint information is missing. |
| Rank a failed protected condition by compensatory score. | Keep eligibility separate and return the failure. |
| Call an archive front a consequence comparison. | Identify the comparator used and the profiles, conditions and evidence to which it applies. |

### PSDA.8:9 - Consequences

The recipient can inspect the basis and scope of each comparison. A missing domain result can leave a precise question or a valid partial answer. Work on dependencies and consequences costs effort. Concentrate it where it could change the conclusion or strengthen the grounds the intended use requires.

### PSDA.8:10 - Rationale

A consequence comparison connects proposed actions to values through qualified claims about affected subjects. Keeping that chain visible prevents a ranking from silently deciding the model, value system, or protected conditions. Separate comparison and choice allow a well-supported partial answer to remain a valid result.

### PSDA.8:11 - SoTA-Echoing

| Practice question | Best-known line | Serious alternative or default | Defect overcome and pattern mutation | Source roles and limits | Reopen condition |
| --- | --- | --- | --- | --- | --- |
| How should alternatives be connected to consequences? | Use explicit outcome models with the conditions and dependencies needed by the decision. | Rank isolated attributes or tool outputs without a consequence path. | **Adapt:** :4.1–:4.4 reconstruct only decision-changing consequence paths and shared burdens. The added effort is accepted when an omitted interaction could reverse the comparison; a qualified existing account is reused. | Borgonovo et al.'s [2026 decision-analysis review](https://doi.org/10.1016/j.ejor.2025.05.023) supplies the current graphical-model and uncertainty line. It does not validate a local mechanism or establish causal effects from arrows. `C.11.CRC` supplies a missing finite configuration-relative contribution, not field calculations. | Reopen when a changed configuration, mechanism, affected subject, or horizon invalidates a consequence path. |
| What comparison is justified by conflicting or incomplete values? | Use a declared preference model and preserve its partial or model-dependent relations. | Impose one total weighted rank. | **Adapt:** :4.5–:4.6 retain ties, incomparability, and missing-input distinctions. A partial relation can preserve a real difference in values even when no total rank follows. | Greco, Słowiński, and Wallenius's [2025 MCDA review](https://doi.org/10.1016/j.ejor.2024.07.038) is a comparison candidate for alternative preference and recommendation forms. Its finite-action methods do not supply local values, probabilities, or decision authority. | Reopen if elicitation or evidence changes the admitted model set or resolves a previously missing comparison. |
| How can early qualitative consequences be constructed and questioned before a complete domain model exists? | Make the intermediate relationships and their grounds explicit, carry each alternative through them, and use attributed domain judgement where evidence does not determine the result. | Draw influence arrows, count favorable signs, or declare a complete model necessary before any useful comparison. | **Adapt:** :4.2.1 and :5.4 supply construction, questioned propagation, conditional backward exploration and local revision; no new notation or solver is required. | Horkoff and Yu's [PoEM 2009 procedure](https://www.cs.toronto.edu/~jenhork/Papers/Horkoff_PoEM_2009l.pdf) and [ER 2010 backward analysis](https://www.cs.toronto.edu/~jenhork/Papers/ER_Horkoff.pdf) supply the forward use of human judgement for unresolved contributions and backward search from desired results respectively. We adapt both operations without inheriting label rules, solver guarantees or iStar 2.0 semantics. Qualitative support does not establish causal magnitude, participant commitment or realized success. | Reopen when a changed relation, stakeholder judgement or domain model changes a material consequence; use a stronger model when quantitative interaction or feedback decides the answer. |
| Does generic candidate stewardship already compare the consequences? | Keep profile comparison, finite contribution, and archive/front stewardship distinct. | Treat C.18 as a general consequence-ranking Method. | **Adopt:** :4.2 and :4.5 use the exact C.11.CRC and A.19.CPM contributions when needed; the PSDA consequence account retains its field question. No archive machinery is required for a small comparison. | Current `C.18` governs generation, archive, and front objects; `A.19.CPM` governs its admitted set-valued comparison; direct domain Methods supply consequence models. Their different result boundaries defeat the broader attribution. | Reopen when the question concerns archive stewardship or a direct comparison contribution changes. |

**When a criterion returns.** [Mäkelä and Nikulin (2008), §3.2, Theorem 2(2), p. 720](https://doi.org/10.1016/j.orl.2008.07.006) characterize when every newly efficient alternative was already efficient. Their condition examines members of the new front on the old criteria. We also use the old ties in Theorem 2(1) to test the reverse inclusion. [Malinowska and Torres, §3](https://arxiv.org/pdf/0706.1192#page=4) consider the stronger requirement that the sets coincide. We adopt the two separate questions. Our finite construction in §4.5 can decide inclusion for a finite list starting with the old comparisons. Check the grounds for excluding alternatives without having to find the new front first. Even if every exclusion stands, old ties can break and the set can shrink. Reopen the old comparisons if eligibility or an old ordering changes. The argument relies on transitivity of dominance. It gives no such shortcut for a general outranking relation.

### PSDA.8:12 - Relations

- `PSDA.5` supplies the alternative family, `PSDA.6` the value and trade-off account, and `PSDA.7` bounded evidence and uncertainty claims. Each is used only under compatible subject, configuration, horizon, and receiving conditions.
- `PSDA.9` may consume the comparison's evidence to test robustness for that same use. The comparison does not entail the robustness result.
- `C.11.CRC` supplies a missing finite configuration-relative contribution claim. `A.19.CPM` supplies an admitted profile comparison only when its own conditions obtain. Use `C.18` to establish what was generated, retained or on the front.
- Direct engineering, operations, human-development, AI/model, financial, scientific, and other practices govern their own consequence and evidence results. `A.10` qualifies reliance; `A.15.9` supports a needed bounded outside contribution.
- For a later choice, the decision holder can use `C.11`. Use an applicable qualified source for a missing or incompatible premise, or state the specific limit.

### PSDA.8:End
