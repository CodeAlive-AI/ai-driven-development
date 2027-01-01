## C.18 - Open-Ended Search Archive and Front Stewardship

> **Tech-name:** `OpenEndedSearchArchiveAndFrontStewardship`
> **Plain-name:** open-ended search archive and front stewardship
> **Type:** C-pattern
> **Status:** Stable
> **Normativity:** Normative unless explicitly marked informative
> **Purpose:** retain candidates for exploration purposes and report the non-dominated set under a declared comparison, while preserving the basis needed to interpret either return.

### C.18:0 - Use This When

Use this pattern to recover what a search produced (§4.3), test what became possible (§4.3a), identify the current front, decide which variants to keep for further search and revisit those decisions after a change. Before discarding a dominated candidate, ask what you could build with it (§4.4.3). Before keeping only today’s selection, check [what a rejection can still change](34-c-18---open-ended-search-archive-and-front-stewardship.md#c18446---what-can-i-set-aside-before-more-candidates-arrive). Could a later arrival bring a rejected candidate back into the selection? Could its absence change which others you select?

**What does the recipient need?** One authenticated entry can establish presence at a given time. A complete inventory needs evidence of coverage. For the reason behind a choice, see §4.1. For a front, establish eligibility, comparisons and what to return. Do you need all nondominated candidates, the distinct values they attain or one candidate per value (§4.4)? Report settled memberships and any still open.

If unsure why to keep a candidate, source or failed attempt, use B.5 §4.1.2. What could it let you investigate or do, and under what conditions? Weigh that attainable contribution against the commitment to retain it (C.11.DUA §§4.2–4.2.1, C.19 §4.0 for a live pool). Use sufficient grounds directly. Give the decision or say which prospective use remains to be established.

A set and its explanation can suffice. Keep records for later reference or revision. You can generate variants without an archive or front (§4.3). In evolutionary search, does population diversity preserve the ability to produce a new behaviour? [Trace what develops and passes on](137-c-40-ev---explain-and-shape-evolvability.md#c40ev4---solution) before retiring a line.

#### C.18:0.1 - What Goes Wrong If Missed

You can mistake a front for a decision or a diversity score for dominance. Sending only today’s winners can leave the next developer without the means to build tomorrow’s best design.

#### C.18:0.2 - What This Buys

You can keep a dominated candidate for a particular construction, identify the current front and establish what to reconsider after an edition or policy change.

### C.18:1 - Problem Frame

Open-ended search and quality-diversity work keep leaders, promising intermediates and variants selected for coverage. A style variant alone establishes no new cultural kind (§4.5).

Identify the subject of the question. It can be a search, the possibilities under its rules, an archive or a front. Which variants were generated or retained? Under what descriptors, characteristic space, editions and lineage? For what further use?

### C.18:2 - Problem

An archive, Q-front, portfolio, style pool or candidate list may serve several purposes. Which do you need?

- Who is eligible and undominated under the declared comparison? Those candidates form the front.
- The archive preserves material under a retention policy for coverage, further exploration or later use.
- Telemetry can tell you about search health, coverage, novelty, diversity or lineage. How, if at all, should it affect selection (§4.4)?

For the selected-set declaration use `G.5`, for local choice `C.11`, architecture `C.30` or `C.32`, cultural evolution `C.36`, planning `A.15.2`, performed Work `A.15.1`, currentness and refresh `G.11`.

### C.18:3 - Forces

| Force | Tension |
|---|---|
| Exploration value | A retained variant may be valuable as a stepping stone even when it is not on the current front. |
| Front semantics | A front must preserve the declared comparator, dominance set, admissibility, and partial-order semantics. |
| Descriptor currentness | Descriptor maps, distance definitions, characteristic spaces, and family coordinates change over time. |
| Practical continuation | Engineering teams need selected sets, architecture candidates, work plans, and measurements from archives without letting the archive authorize those moves. |
| Cultural and style cases | Music, dance, science, medical, product, and AI-agent variants need source labels and term bridges without minting cultural root kinds. |
| Telemetry usefulness | Coverage, novelty, diversity, QD score, and lineage are useful signals but can be overread as value, proof, or decision. |

### C.18:4 - Solution

**What can I choose now? What else could I build from a rejected variant? Which comparison might I have to make again or change? What would I have to keep or be able to get back, and when would I know to start?**

Follow a candidate from how you obtained it to what someone could do with it next. A proposed explanation can direct a test. A design can supply a part for a different design. In either use, work back from the next operation to the contribution it needs. What else could supply it in time? A better answer to today’s question can replace the candidate for that decision and still lack this contribution.

* To return the **front**, apply the current comparisons among eligible candidates. To keep an **archive**, choose material for the continuations you want to make possible. Test the proposed omissions together (§4.4).
* For a policy over live lines of work, compare what the next effort on each line could change and what it would displace ([C.19](36-c-19---explore-exploit-live-pool-governor.md#c194---solution)). To devise a new comparison, [change the task or the method](122-c-40---develop-branching-search-from-reusable-material.md#c4046---develop-a-set-of-challenges-and-ways-of-handling-them). Would keeping only the winners have left you that opportunity?

Distinguish what ran, what the run produced and measured, what you retained and what anyone used. For a persistent account use an adequate existing description or the forms below.

#### C.18:4.1 - Archive Record

```text
ExplorationArchiveRecord@Context:
  archiveRef:
  variantSetRef:
  descriptorMapRef:
  characteristicSpaceRef:
  distanceDefinitionRef?:
  retentionPolicyRef:
  retainedExplorationValue:
  steppingStoneUse?:
  lineageOrEditionPins:
  telemetryRefs?:
  currentnessAsOf:
  currentStatus:
  stopOrRefreshReason:
  nextGoverningRelation: applicable pattern locator | none when the current question is complete
```

Keep an archive account when later work depends on its policy, lineage, coverage, novelty, diversity or what the material could enable. Which contribution could advance a construction, extend a curriculum or open a different search? Establish selection and permission for work separately.

To explain a past selection, recover the policy and inputs in use then. Evidence of following the rule and enough information to derive its result can suffice. Before crediting a tie-breaker, establish that the choice reached that tie. Where several explanations still fit, give what you can establish. A reason found today can justify keeping the candidate now.

**What must survive a change in the test?** Which verdicts might the next developer need on earlier trials? Try to find two histories with the same proposed summary and other available evidence. If any proposed criterion gives different verdicts, keep a way to recover the difference while the evidence is available. To show sufficiency, derive every required verdict (C.29.1 §4.4).

For an inclusive upper limit on every observed value, compare the largest with that limit if a largest value exists. For a finite nonempty set under a partial order, check all maximal values (C.16.P §4.1). Every value lies below or equals at least one of them. This works for any new common limit on the same values. For a separate adjustable limit on each item, any one value could decide the verdict. Consider numerical readings with freely chosen inclusive upper limits. Set the other limits high enough to admit both records. At the position in question use the smaller of two different readings as the limit. To decide for arbitrary limits you must then be able to recover each value with its identity.

Which changes to the test are actually allowed? Seek two possible readings with the same summary and a permitted change separating their verdicts ([§6.2](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1862---a-verdict-a-repair-and-a-change-of-test)). If the limits have to move together, the separate changes used in the argument above may be unavailable.

**Which modification could the developer make?** Group cases still indistinguishable at the time of choice, using all evidence then available. If the first attempt must work, take each group in turn. Can the developer find and make one change in time that works in every case in that group? Where cases allow repairs but share none, keep or obtain a distinguishing observation and check the new groups (C.43 §4.2).

A summary can settle the verdict while hiding which action would change it ([§6.2](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1862---a-verdict-a-repair-and-a-change-of-test)). If the verdict itself is uncertain, include the cases in which the design already passes. Could the change spoil it? Try each available response, including leaving the design alone when allowed, across the cases the developer still cannot distinguish. If even one such case permits none, consider that case on its own. Locate what prevents each response from working there. Try supplying a missing means or test whether a different result would serve the intended use. Agree on any change to a binding limit before relying on it. More detailed records alone cannot make the change possible.

**Return to the search.** Can the developer still obtain, change and test a design that now qualifies (C.40 §4.2)? A fresh run gives evidence about that run. To draw conclusions about earlier trials, explain the link.

#### C.18:4.2 - Front Record

```text
FrontRecord@Context:
  frontRef:
  candidateSetRef:
  comparatorOrDominanceSetRef:
  admissibilityRef:
  descriptorMapRef?:
  characteristicSpaceRef?:
  relationTokenSetRef:
  excludedTelemetryRefs?:
  selectedSetResultRef?:
  currentnessAsOf:
  currentStatus:
  stopOrRefreshReason:
  nextGoverningRelation: applicable pattern locator | none when the current question is complete
```

Keep a front account when later work depends on admissibility, nondomination, Q-front membership, the current comparator or preservation of a partial order. The front can supply candidates for selection. To declare a selected set use `G.5` with its own grounds.

#### C.18:4.2a - Filled Archive And Front Micro-Records

**What would I be able to recover from a filled record?** For an archive entry identify what a successor could try with that variant, where to recover the material and why its distinctive contribution matters. For a front entry recover which comparisons and eligibility decisions establish membership. Could the same references support the account after a change of policy, evidence or edition? Follow the decision that would need revisiting. [§6.1](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1861---which-parts-of-the-search-can-the-next-developer-recover) shows both records and when to change the next reference.

#### C.18:4.3 - Generation And Downstream-Use Record

Which generator ran, under whose instructions and with which settings? What did it produce? Keep descriptors, retention grounds and lineage for archive or front claims. When a change in sampling is requested, compare the decision and its grounds (C.19 §4.4) with the settings used. A pending request differs from a completed run with no output. Different settings can yield identical variants. If the output leaves the setting open, trace the run to the configuration the generator actually applied, including overrides at the time of the draw. If the evidence stops at the request, leave the setting open ([§6.1](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1861---which-parts-of-the-search-can-the-next-developer-recover)).

**What could I still make with a discarded variant?** It may have lost or never competed. Which edit does it suggest? Recover the parent and operator needed. [Could I make that edit with what would remain](122-c-40---develop-branching-search-from-reusable-material.md#c4047---develop-a-way-by-what-its-use-produces) if I let the variant go? To explain a past decision, recover what competed. For insertion into an archive cell, which offspring reached it, who held it then and which comparison applied? For selection as a parent, which entries could actually be drawn? A displaced incumbent may already have offspring. [What follows from winners alone?](122-c-40---develop-branching-search-from-reusable-material.md#c40484---what-can-i-learn-from-the-winners-when-i-do-not-know-who-competed)

Use C.40 to find material and vary it, C.40.CD to develop problems and solutions together. If gains disappear between runs, [trace what carries over](137-c-40-ev---explain-and-shape-evolvability.md#c40ev43---trace-selection-into-what-the-successor-receives). To obtain variants run the generator or perform the method another way. Establish improvement by evaluation. Use E.23 for repeated change and reassessment of one retained object under its declared evaluation, G.9 for parity and G.5 for declaring a selected set.

```text
OpenEndedVariantGenerationRecord@Project:
  problemCardRef?:
  generationMethodOrFamilyRef:
  sourceRefs?:
  evaluatorOrComparatorRef?:
  emitterPolicyRef?:
  insertionPolicyRef?:
  dedupThreshold?:
  deduplicationBasisRef?:
  deduplicationUnit?:
  variantSetRef:
  descriptorMapRef:
  characteristicOrDescriptorSetRef:
  archiveOrFrontRef?:
  architectureCandidateRefs?:
  culturalVariantRefs?:
  telemetryRefs?:
  projectLocality?:
    generationWorkOccurrenceRef:
    compositeProjectWorkOccurrenceRef:
    governingRelationPatternRef:
    exactGenerationToProjectRelationRef:
  workPlanOrMeasurementRef?:
  refreshRef?:
  currentnessAsOf:
  currentStatus:
  stopOrRefreshReason:
  nextGoverningRelation: applicable pattern locator | none when the current question is complete
```

Across the archive, front, and generation records, `currentnessAsOf` names the replay date or window together with the relevant pinned editions; `currentStatus` states whether the recorded archive/front/generation relation is active, held, closed, or stale for its declared use; and `stopOrRefreshReason` names the condition that ended it or the trigger that would reopen its currentness. These fields record the boundary but do not perform refresh. When source, descriptor, comparator, policy, evidence, or edition currentness becomes the question, `nextGoverningRelation` points to `G.11` and `refreshRef?` may cite the separately governed refresh record.

Here `@Project` is a compatibility and retrieval cue, not a project kind or relation assertion. Fill `projectLocality?` only after both Work occurrences have been admitted independently and the cited relation obtains under its direct governor. `generationWorkOccurrenceRef` names the exact dated generation `U.Work`; `compositeProjectWorkOccurrenceRef` names the selected composite project `U.Work`; and `exactGenerationToProjectRelationRef` cites, rather than creates, the exact work-part, containing-work, decision-use, source-use, or other governed relation. Use work parthood only when the complete `A.15.1` basis holds. Otherwise omit `projectLocality?`: the `@Project` suffix remains retrieval-only and establishes no project Work, parthood, authority, context, or viewpoint.

When all you can establish is use of an earlier result, cite that use. What would establish that the generation work itself formed part of the project? See the [generation run in §6.1](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1861---which-parts-of-the-search-can-the-next-developer-recover).

Every optional field whose name ends in `Ref?` points to a separately identified object, claim, policy profile, or measurement basis. `dedupThreshold?` is not a reference: it carries one declared scalar threshold value. `deduplicationUnit?` carries its unit literal.

Fill `emitterPolicyRef?` and `insertionPolicyRef?` only when the cited C.19 profile or insertion policy applies to the current pool treatment. If no threshold applies, omit the threshold, basis and unit. When an applied threshold is inherited, the cited profile supplies `dedupThreshold`, `deduplicationBasisRef`, and `deduplicationUnit`; when it is not inherited, carry the scalar in `dedupThreshold?` and its basis and unit in `deduplicationBasisRef?` and `deduplicationUnit?`. These references and scalars do not give C.19 a generation operation or change the archive and front relations stated through C.18.

In particular, `problemCardRef?` may cite a C.22.2 problem-side episteme but creates neither an actual Problem nor a `ProblematicForRelation` under `C.22.PFR`. Naming a generated variant, archive entry, front membership, telemetry value, or retained-exploration claim alone establishes neither an improvement-result nor a work-result identity and creates no relation from generation Work to a result.

`nextGoverningRelation` locates the next applicable pattern when another question remains; use `none` when the current result is sufficient. The locator does not itself make a choice, declare a selected-set result, authorize work, perform refresh or make any relation obtain.

Use this record when a generation account needs the retained references and history. For architecture moves involving candidates named in `architectureCandidateRefs`, use `C.30`, `C.30.ASV`, or `C.30.AD` as applicable. Use `C.36` for cultural-evolution cases involving variants named in `culturalVariantRefs`. Local choice uses `C.11`; work planning and performed work use the A.15 family; effect measurement uses its direct measurement and evaluation patterns; refresh uses `G.11`. P2W carry-through uses `E.18.1` when an accepted problem-side distinction must be preserved into the next relation.

#### C.18:4.3a - Distinguish exploration inside a space from change to the space

Use this distinction between exploring and changing the space to explain what became possible or when it could change retention, comparison, generation, architecture or the next decision. Describe or cite what determines the effective space here. Include the relevant candidate types or grammar, generator, operators, building blocks, evaluator or comparator, retention or reproduction rule, goals or actions and environment.

What has changed, and for which part of the search? One development may expand the reachable designs and transform how successors qualify. Establish each claim separately. Where the evidence leaves the mode open, report what it does establish.

| Mode wording | Required claim | Blocked overread |
| --- | --- | --- |
| **exploratory** | The candidate, trajectory, or recombination is new or distant under the declared descriptors but remains admissible under the same effective generator, types/operators, evaluator, retention rule, and environment. | Archive distance, novelty, local learning progress, or rarity does not prove that the space expanded. |
| **expansive** | A new dimension, candidate type, operator, building block, goal/action, or reachable region becomes admissible while the higher-order generation/evaluation regime remains sufficiently comparable for the stated use. | A newly visited region is not expansion unless it was unavailable under the earlier effective space. |
| **transformational** | The rule or representation that generates, admits, evaluates, retains, reproduces, or environmentally enables candidates changes so that what counts as a candidate, successor, or acceptable result changes. | Rewording, a new score, or one surprising candidate does not establish a changed regime. |

In one `C.2.1` claim give or cite both space descriptions, the change and any supported modes, the trajectory or counterfactual evidence, uncertainty, any stronger claim still open and the next relation. Use `C.28` for causation, `C.11.CRC` to compare a finite intervention with the current configuration and `C.11` to choose.

**What can you reach now?** Exhibit a construction. To look for one, start with a newly available input or take a changed operation and work back to what it needs. Show how to supply those inputs from an admitted start. Follow the permitted steps to a result. To test whether the old rules could produce it, trace a feature of that result through the old operations. What do they leave unchanged or keep within bounds? If an old attempt failed, what prevented it from supplying the feature (C.40 §4.2.10)? Look for a property shared by every old starting point and violated by the result. Show why each old operation on inputs with that property preserves it. Trace the new construction to the first step that breaks it, including a change of inputs. Failure to find the result earlier leaves reachability open. For a claim of strict enlargement also show how to recover every old possibility. A change can open some options and close others.

An established exploratory result can suffice. Revisit the claim when its conditions, evidence or use change. If the proposed operation is still to be built, the claim about its effects remains conditional. Obtain, compose or develop it. C.39.RO helps make a working construction reusable.

**Would the change affect what survives?** Apply both rules to the same available variants and evidence. Which successor could now qualify that formerly could not, or the reverse? If qualification changes who can produce the next variant, follow each search from the first changed decision. Establish separately what can now be generated and what can pass the test. A change to both may be needed ([C.40 §4.2.10](122-c-40---develop-branching-search-from-reusable-material.md#c404210---where-did-an-option-disappear-and-how-could-we-get-it-back), [§6.1](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1861---which-parts-of-the-search-can-the-next-developer-recover)).


#### C.18:4.4 - Front And Archive Are Different Returns


- Identify the population, compared candidates (`candidateSetRef`) and comparator reference for the characteristics and dominance rule. What could occur outside the evaluated or retained set that would change your answer?
- Compare eligible candidates. With incomplete evidence, trace the tests and supply conditions behind each entry. If two designs need the same approval, work out what granting or withholding it would mean for both. Consider all **joint accounts** of eligibility and performance consistent with observations and shared constraints. Require at least one. A candidate makes the front if eligible and undominated. To guarantee membership establish both in each account. Exclude it from every such front if, whenever eligible, it faces a superior eligible rival, possibly a different one each time. Two accounts with different verdicts leave membership open. A bound can settle it (§4.4.2 for fixed comparisons).
- **Must you commit before clarification?** Different rivals winning later can leave you with no replacement now. Compare what can be chosen on the information available at commitment, including any later switches still feasible ([C.32.LCA §4.4.2](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca442---can-we-still-make-the-earlier-choices-in-time)). Before discarding a candidate, check what you could build with it (§4.4.3) and whose future preferences matter (§4.4.4).
- Check which candidates and comparisons the records cover. Do they show a trade-off or leave the comparison open?
- Justify every inclusion and exclusion in each account. Tied candidates can all qualify. For distinct objective values give each nondominated vector once. For one realization per vector add one eligible candidate attaining each. For all efficient candidates give or make recoverable every qualifying identity ([§6](34-c-18---open-ended-search-archive-and-front-stewardship.md#c186---archetypal-grounding)). A bound may settle only the vectors.
- Which candidates did you keep for coverage, diversity, later use or further search? Occupied cells count retained niches under the specified descriptors. Two runs can fill the same cells after testing different regions. Use evidence of visits or tests, including discarded candidates when they count.
- **What is novel, and relative to what?** Fix the behaviour and quality of one candidate. If you measure novelty by distance to the nearest behaviour in a collection, adding a closer neighbour reduces that score. To judge diversity, compare the collections. What distinctions or regions does each cover (C.17)? Before discarding a candidate, work out what the rest could still supply together. Which distinctions would disappear?
- A collection of research traditions can preserve different questions or ways to tell explanations apart. A tradition may supply a useful distinction even when none of its methods leads on today's job. Keep the original collection recoverable (G.2 §4.6). Decide separately which line warrants the next search effort (C.19).
- State tie-breakers explicitly. A popular variant or a diverse collection may rank poorly on the declared objectives.
- Before using telemetry such as popularity in comparison, dominance or selection, ask which uses or values could suffer or become less reliable as the signal improves. Name affected archive or front uses and values, or where you checked if none suffer. Cite the policy or authority admitting the change and any trade-off. Without those grounds and authority keep the signal as telemetry. A bounded tie-break needs its own permission.
- For a variant retained for future use, state who could use it and what it could help them build or teach. If the aim is to reach a new frontier, qualify its archive membership with `RetentionIntent=steppingStone` (A.0).
- When reporting both, identify the present front and what the archive preserves for exploration.

##### C.18:4.4.1 - Which exclusions survive a change of candidates?

**Who counts as a rival?** If even ineligible candidates count, take the front over the full fixed population once, assuming unchanged comparisons (C.29.1 §4.3.1). Keep its eligible members. For uncertain eligibility, intersect that same front with the always eligible candidates for guaranteed membership and with the ever eligible candidates for possible membership.

In the rest of §§4.4.1–4.4.2 only eligible rivals count. One such rival dominating a candidate keeps it off the front, even if another dominates that rival. An eligible candidate returns exactly when **no** dominating rival remains eligible.

**Which comparisons can I reuse?** Include newly eligible candidates and reconsider former front members. A missing record can leave dominance open. A changed operating condition can reverse it. Recheck affected comparisons (§4.4). Check the comparisons required for a declared selection (A.19.SelectorMechanism §4.1) and, for a portfolio, check what the candidates can deliver together within the limits they share and against any rules for the combination.

For a finite set under a strict partial order, set aside candidates proved dominated in the revised population. Each has a nondominated rival above it (C.29.PO §4.2.1). Comparing the rest under that same order gives the whole front. When you only add candidates and preserve earlier comparisons, start with the old front and newcomers. Keep identities even at equal readings. [What if several candidates leave together?](34-c-18---open-ended-search-archive-and-front-stewardship.md#c186---archetypal-grounding) For other selection rules see [§4.4.6](34-c-18---open-ended-search-archive-and-front-stewardship.md#c18446---what-can-i-set-aside-before-more-candidates-arrive).

**Who can reach the front after withdrawals?** With fixed comparisons a surviving front member stays there. For any candidate ask whether an allowed loss can remove every dominating rival **and leave the candidate eligible**. If a source takes away tests that determine the comparison, see §4.4.5.

If up to *k* candidates can leave, stop at *k* + 1 distinct dominating rivals. One must survive. If any set of up to *k* can leave, every eligible candidate with at most *k* such rivals can reach the front. Remove all its dominating rivals.

Below the cutoff, deduct each reported rival loss once. If notices name only departing candidates, retain or recover rival identities (C.29.1 §4.4.2). Recompute comparisons from reliable readings when cheaper. Other designs may still merit exploration (§4.1).

**What if suppliers fail?** Suppose losses come only from failure of up to *k* arbitrary suppliers, one supplier per design. A dominating rival using the candidate’s supplier excludes it whenever the candidate survives. Otherwise count distinct suppliers of its dominating rivals. You need *k* + 1 to ensure exclusion. When each design needs several services, try to disable all rivals while sparing every service the candidate needs (C.40.OP §4.4.1).

For uncertain eligibility with fixed comparisons among eligible rivals use §4.4.2. If the comparisons can also change, use §4.4.

##### C.18:4.4.2 - Which eligibility questions can we leave open?

**Can I name a candidate sure to be on the front? Do I know the whole front?** Fix a strict partial order on a finite population. Only eligibility varies across the joint accounts (§4.4). In each, take the front among eligible candidates.

1. Pool the candidates eligible in **any** account, even mutually exclusive ones. Call this union *U*. Those eligible in **every** account form *I*.
2. Take the front of *U* **before** restricting to *I*. The guaranteed members are exactly `I ∩ front(U)`. Each always qualifies and has no possible dominator. A candidate in *I* beaten by any member of *U* loses at least where that rival qualifies.
3. The entire front is known exactly when every pooled front member is in *I*. Each then always qualifies. Together they dominate the rest (C.29.PO §4.2.1). Otherwise some pooled front member qualifies in one account and drops out in another. Where eligible it is undominated. [Which identities could still be in doubt?](34-c-18---open-ended-search-archive-and-front-stewardship.md#c186---archetypal-grounding)

**What should I check?** Resolve an uncertain pooled front member. Update all affected candidates. Removing one can expose another. Even an overestimate of *U* suffices if its entire front always qualifies. To show variation, establish both accounts.

**Can a cheaper test give the same front?** Treat the two eligible sets for one batch as the two accounts. By step 3 the fronts agree exactly when both tests admit the pooled front. Equivalently, each disputed candidate needs a dominating rival passing both. Such rivals exclude all disputed candidates. Under agreement the common front supplies them.

**Can I replace the test before I know the winners?** Check agreement between the tests within each possible situation. The test can be replaceable even when different situations give different fronts. To name the members in advance apply steps 1–3 across situations ([§6.2](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1862---a-verdict-a-repair-and-a-change-of-test)).

**Can the generator offer a disputed candidate without such a rival?** One such batch defeats the shortcut. For individual verdicts see A.6.2 §4.3.3.

Hold verdicts and comparisons fixed. For each disputed candidate take **only batches the generator can offer with it**. Check each with no smaller batch from that family inside it. In a finite family each larger batch with this candidate contains one of these and inherits its rival. Different batches can supply different rivals. Reuse that proof for a new batch containing a checked one. Otherwise test it afresh. Adding a rival can restore agreement (FPF.Reference §16.7.2).

**Can designs leave after the offer?** Could a disputed candidate survive the loss of all dominating rivals passing **both** tests? That loss separates the fronts (§4.4.1). With up to *k* arbitrary individual withdrawals, each minimal batch containing it needs at least *k* + 1 such rivals. For joint losses check which rivals can vanish together. Minimal batches still suffice if each allowed loss in a larger batch removes an allowed subset in the smaller one and changes nothing else.

##### C.18:4.4.3 - Can I build the next front just from this one?

**What can the next operation reuse?** From each effect the next operation needs, work back to what would supply it. Compare whole constructions with and without the input you might discard. Replacing it can save work here and force its partners to redo work later.

**Can I avoid trying every partner?** For sequential work with additive times, find a replacement that leaves every affected plan feasible. Bound the extra time its use could cost in the rest of any such plan. If the direct saving covers that bound, the best total time survives. Each plan using the discarded input has a replacement at least as fast. To preserve every fastest plan by identity, a strict saving throughout suffices, since no discarded plan could then be fastest. Equality leaves ties to check. A loose bound can leave the decision open.

To look for a loss, try a partner whose work depends on what the slower input leaves ready. How much work would the direct saving force the partner to repeat? Keep the changed timing together with the change that caused it ([§6.3](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1863---what-did-the-slower-test-leave-ready)).

**How small a case can expose a loss?** Choose X from inputs eligible for construction. A part can be useful even if it fails as a finished product. Let G(X) contain exactly the admissible outputs obtainable from X. Each can be built from at most *k* members of X. Adding inputs keeps all earlier outputs obtainable. Use finite sets and fixed strict partial orders. At each stage F takes all maximal members, including ties, without further filtering. When does `F(G(F(X))) = F(G(X))` hold for every X?

Take any set of up to *k* inputs and any output it can produce. Replace any one input by any that dominates it. If already present, just drop the dominated input. Can you still build the same output or one that dominates it?

* If always possible, drop dominated inputs one at a time. Use a dominator on the input front for each replacement. For each affected output, the replacement works on its small set of inputs and thus among all remaining inputs. Every maximal output survives. No new one can appear since deleting inputs creates no outputs and every lesser one still has a superior.
* Otherwise take those inputs and the dominator. The full output front contains the output or a superior one. Pruning removes the dominated input. If that front member were still obtainable, the replacement would have worked. A failure thus needs at most *k* + 1 inputs to exhibit it.

**May a supplier send any one representative per class?** Fix a partition of the inputs. Apply the same test with a strict total priority order within each class and no comparisons across classes. The input front now takes just the first available member of each class. Keep the original output order.

To allow every choice of representatives on every batch, test replacement by any other member of the same class. Each could have priority, and any choice on a given batch can be put first within its class. A tolerance rule that ties nearby values need not give a partition. Remember to try cases where both occur together. If the operation needs distinct inputs from the same class, a single representative may not replace them both.

For restricted batches, show that the small case can occur. A larger batch may offer another construction. If the customer can specify a partner, repeat the comparison within each permitted restriction ([B.1.5.RS §4.3](../08-part-b---trans-disciplinary-reasoning-cluster/08-b-1-5-rs---evaluate-a-method-replacement-in-its-encompassing.md#b15rs43---compare-the-contribution-under-those-conditions), [§6.3](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1863---what-did-the-slower-test-leave-ready)).

**Which inputs must I secure now?** Choose one package for any one request from a finite list. You learn which request before deciding how to use the package. For each request, which inputs suffice together and in time? To preserve a fixed output front, treat each member as a possible request (§4.4.1).

Can extra inputs interfere with execution? Can removing unused inputs make a package infeasible? If so, test whole packages (C.43 §4.2). Otherwise combine one sufficient set per request and check the union against capacity and cost. One failure leaves other combinations open.

For all inclusion-minimal packages use complete lists of sufficient sets. Their lengths multiply to give the number of combinations before pruning. For a manageable search, start with the empty set. For each request extend each union so far by one sufficient set, trying alternatives. Keep distinct unions, dropping strict supersets. Any package containing the larger union with later additions also contains the smaller one with those additions. Retain only feasible packages in the result. For a quick exclusion, take requests with disjoint pools of possible inputs. Add lower bounds on how many inputs each needs. If that exceeds the number of available places, no package fits. Otherwise, to claim impossibility account for all the alternatives.

**When must execution start?** If you must act before the request is known, group requests by what you can then distinguish. For each group try one feasible first action in common. Work out what that action could leave ready and what the performer would learn in time, including a possible delay in notice. Who makes the next choice? Group all the resulting situations by what the chooser can tell then, even if this brings together situations distinguished earlier. Repeat until each request is met. If no continuation works on all branches, rule out that combination of starts. Changing the start for one group can let you serve another group too. Try the other combinations before ruling out the package (C.43 §4.2). A stock that allows every plan separately can fail this test.

**If notice comes after ordering but before execution**, minimize the worst extra time due to that delay. For each request q find the best time t(q) with advance notice and the same limits. Assume these times are finite. If no package can serve every request, seek earlier notice or more access. Among packages X that can, minimize `max_q [T(X,q) − t(q)]` where T(X,q) is the best time with X when q is known before execution choices.

**Test a proposed worst delay `d`** by keeping for each request only ways that finish within `t(q) + d`. Apply the package construction above to these tighter requirements, including when dropping supersets. A package minimal for feasibility alone can be too slow. For finite complete lists with known times, the least attainable delay is one of the listed time differences from `t(q)`. Feasibility persists at larger delays, so test a middle candidate. If feasible, keep it as a bound and try smaller delays. Otherwise discard it and all smaller ones. Stop when the bounds settle the choice.

If instead the request can arrive after execution starts, apply the same delay limits to **one rule** for the choices before and after notice. Derive feasible continuations for each remaining request. Can you begin without knowing which is due and preserve all those continuations, or at least one within the limit for each request? Include the time that would pass while waiting ([§6.3](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1863---what-did-the-slower-test-leave-ready)).

If several jobs must run together, take their combined demands as one request. Check shared resources through execution (A.22.CGUS §4.1.1). Reachability leaves open how often a sampler finds a result (§4.3).

##### C.18:4.4.4 - What if the next developer changes the preference?

Before giving up access, work out which **complete methods** the developer could build from the inputs you propose to keep. Compare them with what could be built before the cut. Who sets the preference, when will the developer learn it and what will still be possible to build then?

Suppose each method has two comparable times `a, b` for two workloads. The customer will choose the weight `p` anywhere in `[0,1]` before the developer chooses a method. Minimize `(1 − p)a + p b`. Keep feasibility and both times fixed. One old score per method can hide which workload took longer. Given exact scores `u, v` for the same method at distinct weights `r, s`, recover the score at `p` as `u + (p − r)(v − u)/(s − r)`.

Use the times of the *complete* methods. What a procedure leaves ready can depend on the workload. Even when a procedure loses before the remaining work on every workload, check what that work will cost with it and without it ([§6.4](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1864---where-should-we-measure-the-cost-of-a-cut)).

**How much could the cut cost?** Use this test for two nonempty finite sets of complete methods, with the reduced set contained in the original. Each cost must follow a straight line (an affine function) on the same closed bounded interval.

**Can we decide with just two lower bounds?** At each end get a lower bound on the original minimum. Join them by a line *L*. Every original line lies above or on it, since the difference is affine. For an allowed loss *d* ≥ 0, a remaining method costing at most `L(p) + d` at weight *p* is close enough there.

**One pass through the available methods suffices for the coverage calculation.** For each cost line solve that single linear inequality. It covers the entire interval, nothing, a part starting at the left end or a part ending at the right. Keep the left part reaching furthest right and the right part reaching furthest left, with the methods that attain them. If the parts meet or overlap, these two methods suffice. Switch at any weight they share. If one method covers everything, it suffices alone.

**Can we keep those methods?** If their inputs cannot be retained together, another pair might still work. Compare the parts within an available package (§4.4.3). If you must commit to a method **before** learning *p*, test whether one method covers both ends. For an exact test of that early commitment use the original minima as the endpoint bounds. The chosen line’s excess over any original line is largest at an end. Meeting the tolerance against every rival at both ends therefore suffices throughout, and a violation at either end already defeats the commitment.

When these covered parts leave a gap, the available methods can still meet the tolerance. The line joining the endpoint bounds can lie strictly below the original minimum inside. At an uncovered weight, what would you have to know about the omitted methods to decide?

The same argument can exclude a whole branch of a search (C.2.P.DR §5.6). Use a line bounding that branch below. If the available alternatives match or beat the line throughout, nothing in the branch can strictly improve the result. For exact loss or ties with the original methods available, continue as follows.

1. Draw the lines for the **remaining** methods. Follow the lowest cost. Mark the two ends and each point where the lowest line changes. With a large implicit set, ask for a minimizing method and its line at each end. If one line wins at both ends it wins throughout. Otherwise ask at their crossing. If their common cost is optimal there, each wins from its end to the crossing. If a cheaper line appears, split there and repeat on both sides. Each strict improvement introduces a different winning line between the two under comparison. There are only finitely many.
2. At each mark subtract the original minimum from the remaining minimum. **The largest gap is the worst loss.** Between adjacent marks one remaining line wins throughout. Its difference from each original line is affine, so cannot exceed its larger endpoint value. The gap is the largest of these differences. Thus a zero worst loss secures at least one optimum for every weight.
3. To preserve **all** optimal methods, also check that every original winner at each mark can still be built. If the loss is zero, an original line tying the winning line inside a segment must tie it throughout. Otherwise it would beat it on one side. Even a dominated method can tie at an end. A service returning just one winner can conceal such ties.

Check the changes in the **remaining** minimum even if you know where the original winner changes. Between two changes of the original winner, the remaining minimum can switch from a rising line to a falling one. The gap can be largest at that switch ([§6.4](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1864---where-should-we-measure-the-cost-of-a-cut)).

**Which inputs should I keep?** Find the segments of the **original** minimum. For one optimum at each weight take one request strictly inside each segment. Any method winning there wins on the whole closed segment by the same tie argument. For all optima request each winning method at the ends and changes. For a single permitted weight use that weight directly.

Apply §4.4.3 to these requests. Even for one optimum, consider alternative ways to meet the request when choosing inputs. Two methods on the same line may need different parts. The method your supplier omitted might reuse a part needed elsewhere. To rule out a cheaper package account for those alternatives, including the operations and rights needed to build the methods.

If the preference also directs which variants get generated or tested, use C.40 §4.8.3 to find the first choice that would change. Changing the scores of old attempts cannot supply missing trials.

##### C.18:4.4.5 - Which choices could change after a source withdraws?

Which decisions rely on the evidence a source supplies? Keep the candidates fixed. Losing evidence can change the **comparisons** even when you can still build every candidate. Counting lost rivals (§4.4.1) would miss this effect.

**Put the candidates in rows and the sources in columns.** Suppose each choice minimizes the worst cost over the same remaining sources. For a maximum over individual trials, first take the maximum within each source. The maximum of those maxima is the largest individual cost since every trial belongs to a source and no source introduces a greater value. For Novelty defined as one minus maximum similarity (C.17 §4.1), use the greatest similarity within each source as its cost. For the remaining sources R take each row maximum `M(A,R) = max { cost(A,r) for r in R }`. Choose the smallest maximum with a fixed priority at ties.

Use a finite table of known comparable costs. A withdrawal removes a whole column everywhere. It leaves the other entries, offers and eligibility unchanged at each choice under study. Allow any loss of up to `k` columns leaving at least one. If the actual loss is known, cross out just those columns and compare again.

**What suffices for a new score?** Before giving up access, keep the largest `k + 1` entries per row with their source identities, or the whole row if shorter. At least one must survive. The largest survivor gives the exact new maximum. Break ties between sources arbitrarily for this purpose. Keeping several tests from the same source can lose them all at once. Check permission to retain and use the values. If the recipient must reproduce a test or build a discarded candidate, secure that access separately (§4.1).

If one loss can remove several columns, work with the permitted combinations of losses. The short row still suffices if `k` bounds the number of columns lost. Otherwise, for each distinct cost in descending order ask whether an allowed loss can remove every higher entry and leave one at that cost. Exactly those costs can be the surviving maximum. To compute it after a known loss, retain a way to tell whether each such cost still has a surviving entry.

**Could one set of withdrawals explain several choices together?** For each desired winner A and each rival B in that offer require `M(A,R) ≤ M(B,R)`. Require strict inequality if B wins ties. Start with every column present.

1. Find a failed comparison. Cross out a column where the desired winner attains its current maximum. Repeat across **all** the requirements.
2. Stop if you would exceed the allowance or lose the last column. The choices are impossible together. If all comparisons pass, the columns left give the largest set that works.

Why is that deletion forced? Keeping the column would preserve the losing cost. The rival’s maximum could only stay put or fall. Even a tie lost by priority would remain a loss. Thus every solution omits that column ([§6.5](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1865---can-the-same-withdrawals-change-two-choices)). With the short rows above, make at most `k + 1` passes. On each pass take the first surviving entry per row in descending order and check the comparisons. With restrictions on which columns can disappear together, forced deletions still rule out columns. Check that a permitted loss realizes the proposed result before claiming possibility. This establishes sensitivity to withdrawals. For the actual decision use the agreed sources.

If the permitted losses are restricted, look for a permitted loss containing **all** forced deletions. Run the comparisons again on what it leaves. A further loss can make a different rival win. One permitted success suffices, but failure of a single extension leaves other permitted combinations open.

**Return to the search.** To find the earliest vulnerable choice in a recorded run, take the offers in order. Ask of each rival separately whether it could beat the recorded winner. If one can beat it, the old winner is displaced even if a third candidate wins. Stop at the first such offer. All earlier winners survive every allowed loss, so this offer will still arise if the conditions in C.40 §4.8.3 hold. See C.40 §4.12.1 for what happens when the winner generates the next candidate.

Changing the encoder, averaging over neighbors or changing eligibility calls for a fresh derivation. Here one surviving entry fixes one maximum while its rival’s cannot rise.

##### C.18:4.4.6 - What can I set aside before more candidates arrive?

*What did I leave out? → What could make me choose it? → What else would it change? → Where could I see that coming? → What must still be within reach then?*

Try bringing back a rejected candidate. What would have to arrive for it to win? Could bringing it back change the choice **between other candidates**? Which evidence about one candidate also bears on another? Check whether separate claims rest on the same trial. Follow the effect into the comparison you intend to repeat. To recover the same **grounds**, the same **choice** and the same [opportunity for development](122-c-40---develop-branching-search-from-reusable-material.md#c40412---develop-and-use-materially-different-continuations) you may need different material.

**When do today's choices suffice?** Suppose you want exactly the same selection by identity. Apply the same rule to any finite set of candidates, choosing from that set alone. Allow any additions. You get to keep candidates, with their evidence, and apply the rule again on what you kept plus later arrivals. Repeated offers of the same item count once. No other record enters the choice. Two questions settle whether you can always keep just the selection.

* Could removing one rejected candidate change the selection? If so, after keeping just the selection, offer all the others again. Your reduced archive sees just those others. The full archive still has them all.
* Could adding one candidate bring a rejected one into the selection? Then the reduced archive would have to return something it no longer has.

If neither can happen, add the arrivals one at a time in thought. All old rejections stand. Remove the old rejects that did not arrive again, one at a time. The result stands. This explains why [the old front and newcomers suffice](34-c-18---open-ended-search-archive-and-front-stewardship.md#c18441---which-exclusions-survive-a-change-of-candidates) under fixed dominance. A rule that chooses its own test cases from the candidates needs its own argument.

**An old loser could win later.** If removing rejects is harmless on every set, keep precisely those old candidates that the rule could select after some addition, including none. To prove the need for one, exhibit such an addition. To justify an omission, show why it stays out. You can discard all such permanent losers together by the removal argument above. This is the least archive by inclusion under these conditions.

What if you can fetch candidates only once, before the final offer is known? When can you still order and have the candidates ready for selection? Try one such time. Group the possible additions by what you could know when ordering. Under the same removal condition, for each group have ready every old candidate that some addition in that group would select without supplying it again. If you can obtain those candidates together for each group and will see the final offer in time to choose, that suffices. If a group needs more than you can get, could you distinguish the offers better while there is still time to order? If you still cannot tell the offers apart when choosing, [what choice would work for all of them?](80-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence)

**Even a permanent loser can affect the choice.** Which old items could I lose together? Take a possible addition of new candidates. Find the groups of old items whose removal would change the answer with that addition. Keep track of each **minimal loss**, a group with no smaller such group inside it. Do this over all possible additions, including none. Each such loss tells you to retain **at least one** of its members.

Why? If you kept none, offer the new candidates and reoffer every old one outside that loss. You would get the changed answer. Conversely, if the answer changes later, take the old items still missing after the arrivals. Their absence changed it. Among them there is a minimal loss. [Choose a package meeting these needs](../08-part-b---trans-disciplinary-reasoning-cluster/31-b-5-rr---revise-reasoning-after-a-premise-or-question-change.md#b5rr431---which-losses-would-remove-every-ground-for-a-conclusion). Passing tests on isolated removals can miss a joint loss. A complete search can be costly. One damaging addition suffices to reject a proposed reduction. Where the rule tells you which comparisons could change, work back from those to the additions and omissions that could change them.

The same argument works for any result determined by the set. With arbitrary additions you can reduce separate batches, combine them and reduce again. Each reduction preserves the result with the others as additions. If only certain offers are possible, test the histories the supplier can actually produce. A proposed loss might require a reoffer that cannot occur. When selection steers what gets made, [start again where generation could first change](122-c-40---develop-branching-search-from-reusable-material.md#c404121---which-parents-can-replace-one-another).

**Could I fetch the rest later?** Choose what to keep at hand and which arrivals should start recovery together. Take one of the losses above and the additions that would make it matter. Could such an addition be in front of you before you could get the missing items back?

Suppose new candidates arrive one by one. Until recovery is complete, **any subset** of the old items you put aside might still be missing. Once ready, you have them all. You need the same answer at every decision. For each possible collection of arrivals, find its own minimal losses. The need for an old item can disappear as well as arise.

* From a proposed reserve, find the combinations of new arrivals for which a whole minimal loss could still be missing. [Choose warnings early enough](149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c44421---what-should-set-off-the-first-alert) to finish recovery by the first such need. If today's answer is already at risk, restore what it needs now.
* From a proposed warning, find each combination of arrivals that could precede full recovery. For each such combination keep at hand at least one item from every minimal loss that would matter then. Otherwise just that loss could remain when you have to decide. Meeting all those needs suffices by the same argument as above.

**Which combinations of reserve and warning work?** Take a finite list of new items arriving singly, without repeats, in any order respecting required precedences. The first watched arrival starts recovery. It completes after `d` further arrivals, in time for the decision on that arrival. With zero delay it completes at the alert. Earlier recovery is harmless. Check the selection at the start and after each arrival.

Take every collection that could have arrived, including all its required predecessors. In it, mark each watched item and every item that has to follow a watched one. Count each once. For **each minimal loss** at that collection you must either

* have at least one member of the loss already at hand, or
* have at least `d + 1` marks in the collection.

With enough marks, recovery has finished by then. Otherwise the collection can arrive first, unmarked items before marked ones, respecting precedences. No unmarked item needs a marked predecessor. Recovery would still be incomplete. If the reserve misses the whole loss, just those old items could be missing and change the answer. Conversely, before recovery finishes, an absence that changes the answer contains a minimal loss. Keeping a member of each prevents every such absence.

**What must we have ready however well we watch?** For collections of at most `d` arrivals, meet every minimal loss from the reserve. Even watching everything cannot bring the rest back in time. If you can watch everything, that reserve suffices. Every larger collection then has enough marks. With limited attention try replacing several warnings by one required predecessor ([C.44 §4.2.1](149-c-44---engineer-attention-control-for-work-with-multiple-dem.md#c44421---what-should-set-off-the-first-alert), [§6.6](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1866---which-arrivals-should-start-recovery)).

Compare the work of holding material ready, looking out for arrivals and fetching the rest, including false alarms. If you can choose what comes back first, test those actual intermediate selections. You may be able to keep less at hand.

#### C.18:4.5 - Cultural And Architecture Variant Boundaries

For architecture-candidate generation, C.18 records generation, archive, front, descriptor, telemetry, and retained exploration value. C.30 governs the architecture claim: `ArchitectureOf@Context`, selected structure or structure kind, affected characteristic, and next architecture move.

For cultural variants, C.18 records the generated or retained variant set and its descriptors, lineage, telemetry, and archive or front relation. To explain change in a practice, use C.36. Which variants could practitioners encounter? What did they recognise, use, alter or pass on? Trace how assignments, a canon, shared memory, a mediator, selection or an intervention could affect the work. An archive can grow without any borrowing. Practitioners can also learn from one another through it without forming an organisation. Use F.17 to identify local senses when needed, F.18 when a durable new name is required, and F.9 when a use depends on semantic correspondence between different local senses. Source-local labels such as style, tradition or genre can retain their cited meanings.

### C.18:5 - Conformance Checklist

- `CC-C18-1` Before generation, archive update, or front publication, name and pin the descriptor, characteristic, distance, and family-coordinate bases used by that operation.
- `CC-C18-2` Archive and front returns are separate from a selected-set result unless one is explicitly declared from them through `G.5`.
- `CC-C18-3` Telemetry remains telemetry unless a declared policy promotes it into the comparator, dominance set, or selected-set criteria and the governing record names the affected intended archive/front uses or values, or the checked loci when none worsened, together with the authority that admits the promotion and any trade-off.
- `CC-C18-4` For a reusable record of retained exploration, record the applicable retention policy, retained exploration value, lineage, and edition pins. A report confined to membership can use a sufficient account of the contents at the requested time. Support a claim about the grounds actually used in a selection with evidence of that decision. For proposed retention, justify the prospective use when the decision depends on it. When a stepping-stone use is claimed, record that use and its basis.
- `CC-C18-5` Use C.30 family patterns before making an architecture move with a candidate.
- `CC-C18-6` Use C.36 for cultural-evolution claims about variants, and term-bridge patterns when durable label or bridge work is needed.
- `CC-C18-7` Refresh uses `G.11` with the smallest affected archive, front, descriptor, edition, or lineage locus.
- `CC-C18-8` Agent-loop, harness-loop, workflow-store, or DPF-seed variants retained in an archive name their descriptor, lineage, and next governing relation, together with any telemetry on which the retained-exploration claim relies; archive membership alone establishes no quality improvement. Quality-improvement claims require their own re-evaluation; use `E.23` only for repeated improvement passes.
- `CC-C18-9` A filled `projectLocality?` names independently admitted dated generation and composite project `U.Work` occurrences, the subject pattern, and one exact obtaining relation; `@Project` alone remains retrieval-only.
- `CC-C18-10` Problem-card, result, selected-set, choice, work, and refresh references remain references to separately governed objects or next subject patterns and create none of those identities or relations.
- `CC-C18-11` Can the reader recover the source edition and grounds for use? On revision or contrary evidence reopen dependent claims through G.11. Retain unaffected results. When several decisions share a comparison corpus, could **one** allowed change support them together (§4.4.5)?
- `CC-C18-12` When the §4.3a branch applies, exploratory, expansive, or transformational wording names the earlier and candidate effective space declarations, changed component, counterfactual or trajectory evidence, uncertainty, blocked stronger claim, and next relation; distance, rarity, novelty, or local progress alone does not prove space change.





### C.18:6 - Archetypal Grounding

**System-facing case.** A robotics team uses gait variants to distinguish the speed–energy trade-off from the range of movement patterns retained for further search. Suppose two gaits run equally fast and use equal energy but coordinate their legs differently on the new terrain. Compare the leg movements under the archive’s descriptor rule. If they occupy different cells, retaining both represents both coordination patterns within that archive. The front records non-dominated speed and energy relations under declared measures. To justify a gait as a stepping stone, identify a change for the new terrain that depends on its coordination. What else could supply that starting point?

**Cultural case.** Two dance labs submit variants under different style names. In an archive organised by steps and timing the variants may occupy the same cell. An archive organised by lines of transmission can distinguish two lineages of the same sequence. Which difference must survive for the next search? Establish the local senses before matching names (F.17, F.9). To tell whether dancers have adopted a variant, investigate its use (C.36).

**Architecture case. How does the archive differ from the front?** Suppose three eligible cooling-module candidates have comparable readings for energy per operating cycle and time for the same service operation. Both quantities are minimized under the declared comparator.

| Candidate | Energy per cycle | Service-operation time |
| --- | --- | --- |
| A | 8 kWh | 20 min |
| B | 10 kWh | 25 min |
| C | 12 kWh | 15 min |

A dominates B because both readings are lower. A and C are incomparable: A uses less energy, while C takes less service time. The front is therefore `{A, C}`. The project's archive policy also retains one representative of every admitted connector family for later recombination. B is the only available representative of family J, so the archive retains B even though B is absent from the front. That retention is a coverage decision under the stated policy, not evidence that B performs better or will produce a successful later design.

Suppose a fourth eligible module matches A on both comparison coordinates. For these four modules the two nondominated objective vectors stay (8 kWh, 20 min) and (12 kWh, 15 min). A purchaser seeking one design per vector can use A and C. A request for the identities of every efficient module also requires the fourth identity. This conclusion extends to a larger eligible population only when the remaining designs are accounted for under the same comparison.

For the original three modules, return front `{A, C}` and retain B for recombination. Another member of J would reopen that retention decision. A change of measurement basis calls for rechecking the affected comparisons. To decide on a change to the cooling system, identify the structure and characteristic it affects (§4.5, C.30).

**Why retain comparisons after rejecting B?** Withdraw A and keep the other readings. B consumes less energy than C and takes longer to service. Both are now on the front.

Could we infer this from the old front and A’s dominance over B? At 13 kWh and 25 minutes B would have left both facts unchanged. Yet only C would remain after losing A. We need the comparison between B and C.

Restore B to 10 kWh and add A’s match. Losing A alone still leaves B off the front. Losing the common supplier of A and its match can remove both together. If B and C remain, B joins C (§4.4.1).

**Which records do we need?** Suppose B and C always qualify. Either A or its match qualifies, never both, and we do not know which. Pool all four (§4.4.2). A, its match and C form the pooled front. Only C is sure to be on the front. Comparing just B and C would wrongly include B. Either A or its match excludes it. We know both efficient vectors, (8 kWh, 20 min) and (12 kWh, 15 min). To name every efficient module we still need to learn whether A or its match qualifies. Now allow A and its match to drop out together. The same *I* and *U* still guarantee only C, but B can now join it.

#### C.18:6.1 - Which parts of the search can the next developer recover?

[Fill the archive and front accounts](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1842a---filled-archive-and-front-micro-records) for two different uses. In the dance lab the question is which material the next teacher can build on. Which variant won the jury vote would leave this open. Suppose a rehearsal recording shows two rare, teachable ways of passing the lead at the same tempo. The teacher can use the pair to practise recognising the handover. Did other groups adopt either way?

```text
ExplorationArchiveRecord@Context:
  archiveRef: dance-lab-variant-archive-2026
  variantSetRef: retained festival lab variants, including the two recorded handovers
  descriptorMapRef: timing, body vocabulary, risk, teachability, audience recognizability
  characteristicSpaceRef: festival style-engineering characteristic space
  distanceDefinitionRef: difference in timing and body-vocabulary descriptors
  retentionPolicyRef: keep rare but teachable variants and variants that open later combination work
  retainedExplorationValue: contrast the handovers at fixed tempo using the rehearsal recording
  steppingStoneUse: none claimed for this teaching use
  lineageOrEditionPins: lab session, teacher edit, platform-publication edition
  telemetryRefs: replay counts, class adoption counts, jury notes
  currentnessAsOf: lab records and platform-publication edition reviewed through 2026-07-31
  currentStatus: active for retained exploration and teaching use
  stopOrRefreshReason: reopen through G.11 if the teaching-use judgement, retention policy, lineage, or platform edition changes
  nextGoverningRelation: C.36
```

Use `C.36` for the question about adoption. The recording can supply the contrast for teaching even if adoption is unknown. If one of the stated changes makes refresh current, `G.11` becomes the next applicable pattern instead.

For the cooling modules, try recovering the trade-off in §6. Obtain the actual readings and the rule from the cited material. An entry recording the existence of the front alone would leave the comparison open.

```text
FrontRecord@Context:
  frontRef: cooling-module-maintainability-energy-front
  candidateSetRef: all three eligible cooling modules A, B and C in §6
  comparatorOrDominanceSetRef: minimise energy per cycle and service time by Pareto comparison
  admissibilityRef: safety and manufacturing constraints already admitted by project policy
  descriptorMapRef: thermal performance, service access, part count, manufacturing tolerance
  characteristicSpaceRef: product-family architecture characteristic space
  relationTokenSetRef: comparisons in §6 (A dominates B, C trades energy for time against each)
  excludedTelemetryRefs: tests outside the current temperature envelope
  currentnessAsOf: comparator, safety constraints, and test evidence reviewed through 2026-07-31
  currentStatus: active non-dominated front for the declared comparator
  stopOrRefreshReason: reopen if eligibility, comparator, dominance grounds, or evidence edition changes
  nextGoverningRelation: C.30
```

For this example's current question, the field names `C.30` as the next applicable pattern. Omit `selectedSetResultRef?` until an exact G.5 result exists. If declaring a selector outcome later becomes current, start a separate `G.5` use; if the front's basis changes, start `G.11` refresh.

For example, a completed harness-generation run may state:

```text
projectLocality:
  generationWorkOccurrenceRef: HarnessVariantGenerationRun-2026-07-31 : U.Work
  compositeProjectWorkOccurrenceRef: AgentHarnessProjectWork-2026 : U.Work
  governingRelationPatternRef: A.15.1
  exactGenerationToProjectRelationRef: OperationalPartOf_work(HarnessVariantGenerationRun-2026-07-31, AgentHarnessProjectWork-2026)
```

What places this run in the project? Under [§4.3](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1843---generation-and-downstream-use-record) recover the run and the project work, then establish that the run actually contributed as a part. If a later project merely used the variants from an independent run, citing that use would leave the claim of parthood unproved.

**Which setting did the generator use?** The developer asked to raise the sampling temperature. The same harness could be drawn at either temperature. Even an exact copy of that harness leaves the change unconfirmed. A record of the setting actually applied to this draw can answer the question in [§4.3](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1843---generation-and-downstream-use-record). A copy of the request alone cannot.

**Did a new design change the space?** [Compare the operations and criteria](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1843a---distinguish-exploration-inside-a-space-from-change-to-the-space) before and after the change. Take rectangular cooling layouts with the same connection operators and a fixed comparison of thermal performance and maintainability. A novel layout within those rules is exploratory. A validated curved channel and its operator expand the space if they enable previously impossible layouts under a comparable regime. A proposed operator supports a conditional claim. To use it, obtain, compose or develop it. C.39.RO helps make a working construction reusable. For a new adaptive retention rule to count as transformational, show by matching rules and examining reachability how it changes which successors qualify.

#### C.18:6.2 - A verdict, a repair and a change of test

Two requests have separate time limits. Times of six and ten milliseconds meet respective limits of eight and ten. In reverse order they fail with the same maximum. Under [§4.1](34-c-18---open-ended-search-archive-and-front-stewardship.md#c1841---archive-record) the maximum settles a common limit, yet swapping the readings shows what we lose when we separate the limits.

For the same requests, suppose the times repeat at six and ten milliseconds in some order. There is time to shorten just one by two milliseconds without affecting the other and none to measure again. To meet the common limit of eight, shorten the slower one. The maximum leaves open which request that is. Recording its identity suffices. If both take ten, even full timings leave no successful single change.

**Can we settle the change of test while membership stays open?** A disputed design and its only dominating rival share a supplier. When supplied, only one test admits the design and both admit the rival. Otherwise both designs leave. With no other dispute the tests agree either way, though the front changes. To name its members apply [§4.4.2, steps 1–3](34-c-18---open-ended-search-archive-and-front-stewardship.md#c18442---which-eligibility-questions-can-we-leave-open) across situations.

#### C.18:6.3 - What did the slower test leave ready?

[Compare the completed plans](34-c-18---open-ended-search-archive-and-front-stewardship.md#c18443---can-i-build-the-next-front-just-from-this-one). Run two tests back to back, one per property. For the first, A takes five minutes and B six. For the second, C takes six. Within each property, shorter dominates longer. Tests for different properties are incomparable. Compare plans by total time. Picking the fastest tests gives AC in eleven minutes. Five of C’s six minutes go to setup. Which test would leave that setup ready? Only B. With no other interaction, BC takes seven minutes. If sharing saved just one minute, dropping B would preserve the best time but lose a fastest plan. No pair exposes either loss. AB cannot cover both properties. Each other pair needs both tests.

**May we keep either test at a tie?** Restore the five-minute saving above and let B also take five minutes. A and B tie, yet with C the plan AC takes eleven minutes and BC only six.

Return to the original times (A takes five minutes and B six), keep the five-minute saving and add D, a one-minute alternative to C with no shared setup. With all four available and either second test acceptable, AD wins in six minutes. If the customer requires C and you keep it, B still wins (B.1.5.RS §4.3).

**When will the customer tell us which second test to run?** The customer will require C or D. We learn which after ordering, before starting. The fastest plans BC and AD require all four tests on hand. With three places you need C and D. Adding A costs four extra minutes with C. Adding B costs one with D. Choose BCD to minimize the worst delay. With notice before ordering, two tests suffice. If you must start the first test before notice, even four cannot guarantee both best times. BC and AD start differently.

#### C.18:6.4 - Where should we measure the cost of a cut?

Choose a procedure, then verify its result. Procedures X and Z each take two minutes on either workload. Y takes three. Verification takes six minutes, including five for setup if it has not already been done. X leaves that setup ready only on the first workload, Z only on the second, Y on both. Each complete method requires its own procedure. The time pairs in minutes including verification are `(3, 8)` with X, `(8, 3)` with Z and `(4, 4)` with Y. Dropping Y loses nothing at either extreme. At equal weights it raises the best score from 4 to 5.5 minutes. Even the full list of best **procedures** by their time before verification for every weight would omit Y.

[Try the quick guarantee in §4.4.4](34-c-18---open-ended-search-archive-and-front-stewardship.md#c18444---what-if-the-next-developer-changes-the-preference). For X and Z, use the endpoint minima of 3 minutes. A tolerance of 2.5 lets X cover through `p = 1/2` and Z take over there. At 2 minutes they leave a gap from 0.4 to 0.6, excluding the endpoints. **The gap calls for better evidence.** The actual Y costs 4. A missing method costing 3 throughout would fit the same endpoint data and make the loss at the middle 2.5.

The remaining lines cross at `p = 1/2`. The original minimum changes lines at `1/5` and `4/5`. Checking only those two changes and the ends would report zero loss. The largest loss is 1.5 minutes at the crossing of the remaining lines.

What if the promise covers every optimum? With just `(3, 8)` and `(3, 10)` both win at `p = 0`, although the first dominates the second. Giving only the first at that endpoint conceals a choice the customer could still make.

#### C.18:6.5 - Can the same withdrawals change two choices?

A team must pick a method from A and B. Another must pick from B and C. Both minimize the longest time, in seconds, over the remaining test sources. Each column gives the longest time among the tests from that source.

| Method | X | Y | Z |
| --- | --- | --- | --- |
| A | 90 | 30 | 5 |
| B | 80 | 70 | 10 |
| C | 85 | 60 | 40 |

Could they choose A and B respectively? By [§4.4.5](34-c-18---open-ended-search-archive-and-front-stewardship.md#c18445---which-choices-could-change-after-a-source-withdraws), A loses to B, forcing loss of X. Now A beats B but B loses to C, forcing loss of Y. On Z both choices hold. Each choice alone is possible with at most one loss. Together they require two.

What changes if one winner supplies the parent for the next attempt? [Run the search from the first changed decision](122-c-40---develop-branching-search-from-reusable-material.md#c40534---when-should-we-stop-counting-the-old-attempts). A time for a candidate we would no longer generate might still answer a question about the original trials.

#### C.18:6.6 - Which arrivals should start recovery?

Two archived programs could each run a requested comparison. A request comes after an announcement. A new program capable of the same comparison can arrive independently at any point. We must be ready to run the comparison on request. Fetching both archived programs takes one further arrival, with completion in time to use them on that arrival. We can keep either program ready or watch for the announcement.

What could we lack when the request arrives? Without the new program we fail only if **both** old ones are missing. In [§4.4.6](34-c-18---open-ended-search-archive-and-front-stewardship.md#c18446---what-can-i-set-aside-before-more-candidates-arrive) that pair is the minimal loss. Keeping either ready suffices. Keeping neither ready and watching only for the request would give just one mark. Watching for the announcement marks it and the request, so the programs are back in time even if the request comes next.

Now suppose the announcement itself always supplies the new program. Every possible collection with a request already has the means to run the comparison. We can dispense with both the reserve and the warning for this purpose. Testing a request without its prerequisite would have imposed a needless cost. If we also promised to reproduce the old programs’ results, ask again which programs and evidence that promise requires.

### C.18:7 - Bias-Annotation

Lexical and semiotic bias are controlled by keeping archive, front, telemetry, selected-set result declaration, audience publication, local choice, cultural-evolution case, architecture move, work permission, and evidence relations distinct. Mathematical descriptions of descriptor maps, fronts, distances, coverage, or novelty use the mathematical-lens pattern when lens adequacy matters.

### C.18:8 - Consequences

Positive consequences:

- you can check whether the proposed archive still lets you build the results you may need, given when you learn the request (§4.4.3). The choice of what to use remains separate.
- you can recover which candidates are undominated, which values they attain and when the choice of representatives matters (§4.4). A change of eligibility can leave the values intact while changing the candidates.
- architecture and cultural-variant generation become usable without creating parallel root kinds;
- refresh and source-currentness have clear loci.

Costs:

- keep archive and front accounts distinct when both returns are used; generation alone need not create either return;
- a later selection, choice, plan or measurement needs its own grounds and may need a reusable record;
- descriptor editions and distance definitions require maintenance.

### C.18:9 - Rationale

Current quality-diversity, illumination search, open-ended engineering, and evolutionary-engineering practice shows that retained diversity, stepping stones, archive lineage, and descriptor currentness often matter before a single choice is justified. FPF keeps that practical gain while preventing archive and front language from replacing comparison, selected-set result declaration, audience publication, architecture, cultural evolution, work, evidence, decision, or refresh patterns.

### C.18:10 - SoTA-Echoing

The cited editions contribute different parts of archive and front practice. Retention value, current dominance and a claim of open-ended change keep separate grounds.

| Source and scope | Contribution | Use boundary |
| --- | --- | --- |
| [Danilov, *Introduction to the theory of choice and stable contracts*, I §1, (1)](https://www.mathnet.ru/eng/rm10231) | Consistency and substitutability let us select again from the selections made separately. | §4.4.6 derives both conditions from the permission to keep just the selection on every offer. Keeping some rejected candidates can still allow a reduction where that permission fails. |
| [Litvakov (1985), p. 127, Theorem 5, first row](https://www.mathnet.ru/eng/at6893) and [MathEconLib, Substitute hull](https://mathecon.dev/docs/MathEconLib/Choice/SubstituteHull.html) | Take the candidates chosen on some larger offer, including the offer itself. This gives the least enlargement under which rejection persists with additions. | To choose again from that stock by the original rule, §4.4.6 also asks what removing rejected candidates can change. |
| [Sfikas, Liapis and Yannakakis](https://arxiv.org/abs/2104.08781) and [Calamita et al.](https://arxiv.org/abs/2611.06522) | The first use offspring survival in parent selection. In the second study a predictor of retention gave no gain when used to bias parent sampling. | Recover the actual sampling policy (§4.3). Persistence alone cannot establish the value of an edit to another lineage. |
| [Dowson, Gandibleux and Kof, *MultiObjectiveAlgorithms.jl*, §1.1](https://optimization-online.org/wp-content/uploads/2025/07/MOAjuly2025.pdf) | Separates efficient decisions, their nondominated objective images and representative decisions for those images. | State which of these the receiving use requires and the eligible domain of the claim. |
| [Tamby and Vanderpooten, *Enumeration of the Nondominated Set of Multiobjective Discrete Optimization Problems*](https://doi.org/10.1287/ijoc.2020.0953) | Rules out regions that could otherwise contain further nondominated points. | A valid exclusion argument can establish completeness without individually testing every candidate. |
| [Papadias et al., *Progressive Skyline Computation in Database Systems*](https://home.cse.ust.hk/~raywong/comp5331/References/ProgressiveSkylineComputationInDatabaseSystems.pdf), §§3.4 and 4.6 | Incremental maintenance after withdrawal and the skyband of points dominated by at most *k* others. | Section 4.4.1 derives what a developer can keep for bounded withdrawals. A bound on suppliers lost need not bound the number of candidates lost by the same amount. |
| [Hendriks et al., *Interface Modeling for Quality and Resource Management*, Corollary 3.10](https://lmcs.episciences.org/7513/pdf#page=8) and [Ji et al., *Automating Thinning Theorem*, Theorem 3.7](https://arxiv.org/pdf/2202.12208#page=15) | Dominance preservation and thinning in dynamic programming. | Section 4.4.3 derives a bound for constructions sharing one input pool. The target is every output front member. |
| [Buneman, Khanna and Tan, *Why and Where*, §5.2](https://homepages.inf.ed.ac.uk/opb/papers/ICDT2001.pdf#page=10) and [Wei, *Tutorials on Advanced Optimization Methods*, Definition C.7](https://optimization-online.org/wp-content/uploads/2020/07/7907.pdf#page=108) | Minimal witnesses and two-stage minimax regret. | In §4.4.3 recover sufficient inputs for construction, then choose what to retain before learning the request. |
| [Nemesch et al., *A survey of exact and approximation algorithms for linear-parametric optimization problems*, §3.1](https://doi.org/10.1007/s10898-025-01512-6) and [Roijers, *Efficient Methods for Multi-Objective Decision-Theoretic Planning*, §2](https://roijers.info/pub/dcijcai15DMR.pdf#page=1) | The Eisner–Severance construction and coverage of linear preferences by a set of solutions. | Section 4.4.4 uses the remaining methods to measure loss and the original methods to design a package. Preserving every tied method needs an additional check. |
| [Yi et al., *Efficient Maintenance of Materialized Top-k Views*](https://cse.hkust.edu.hk/~yike/topk/icde03.pdf) and [Marek, *Satisfiability*, p. 85](https://www.cs.uky.edu/~marek/satslides.pdf#page=85) | Keep extra ranked entries for deletions. In dual Horn reasoning one can find the largest set satisfying the implications. | In §4.4.5 rank whole sources and remove one only when no solution can keep it. The loss bound here is deterministic. |
| Lin et al., *Quality-Diversity Optimization as Multi-Objective Optimization*, arXiv:2602.00478v1 (2026-01-31) | Treats QD/Q-front comparison through declared objective components and dominance. | Cell filling or popularity does not supply the comparator. Keep the front, archive, selected-set declaration and publication uses separate. |
| Qin et al., *A survey on Quality-Diversity optimization: Approaches, applications, and challenges*, *Swarm and Evolutionary Computation* 100:102240 (2026), DOI `10.1016/j.swevo.2025.102240`, `https://www.sciencedirect.com/science/article/pii/S2210650225003979` | Surveys approaches, applications, archive/diversity use and open challenges. | Its taxonomy does not replace the retention, comparison or generation relations. G.5 governs a selected-set declaration; E.17/E.24.PUB govern its publication when needed. |
| Batra et al., *Quality Diversity for Robot Learning: Limitations and Future Directions*, arXiv:2407.17515v1 (2024-07-09) | Makes retained exploration value, generalization pressure and archive limitations relevant beyond current dominance. | Bounded archive occupancy alone does not establish usefulness or open-ended evolution. State the retention basis and cite telemetry only when the claim relies on it. |
| Zhang et al., *Darwin Godel Machine*, arXiv:2505.22954v3 (2026-03-12) | Connects generated agents, archive lineage and empirically evaluated changes. | An archive or generated change does not establish improvement. Repeated evaluation and source-currentness questions use their own conditions. |
| Novikov et al., *AlphaEvolve*, arXiv:2506.13131v1 (2025-06-16) | Connects generated algorithm candidates to evaluation and retained search results. | Generated text remains distinct from its Method, evaluation result, selected set and performed Work. The next question determines the needed subject rule. |
| Taylor, [*Evolutionary Innovations and Where to Find Them*](https://arxiv.org/abs/1806.01883), 2019; Di Bona et al., [higher-order novelties](https://www.nature.com/articles/s41467-024-55115-y), 2025; Kalambokidis et al., [diversity and open-ended evolution](https://www.nature.com/articles/s44260-026-00072-4), 2026 | Distinguishes exploration, expansion and transformation through the generator, evaluator, building blocks, retention/reproduction and environment. | A taxonomy or high novelty value does not establish space change in a transferred case. Section 4.3a requires the earlier/candidate relation and evidence limit; causal production uses C.28. |

### C.18:11 - Relations

Builds on: `C.16`, `A.19.CPM`, `A.19.SelectorMechanism`, and `E.18`.

Coordinates with:

- `C.40` for developing and examining variants, including a return to an earlier rejection;
- `C.19` for current-pool treatment;
- `C.11.CRC` for a finite configuration-relative comparison and `C.11` for local choice;
- `C.28` for causal support of a space-change claim;
- `G.5` for selected-set result declaration;
- `E.17` for a source-backed publication face and return to source, and `E.24.PUB` for the publication occurrence and audience availability;
- `G.9` for parity and benchmark comparison;
- `G.11` for refresh;
- `E.23` when an archived object version enters a declared quality-improvement loop;
- `E.18.1` for P2W carry-through;
- `C.30` family for architecture candidates;
- `C.32.P2S` for problem-to-structure carry-through, `C.32` for candidate palette admission, and `C.35` for generated or discovered result adequacy before archive or front use of architecture candidates;
- `C.36` for cultural-evolution cases;
- `F.17`, `F.18`, and `F.9` for term and bridge work;
- the A.15 family for planning or performed work.



### C.18:End
