## C.32.MWA - Synthesize an Architecture Account of Methods and Their Use

> **Tech-name:** `MethodArchitectureSynthesisFromSeveralStructures`
> **Plain-name:** connect methods with their performance, support and development in one usable architecture account
> **Type:** Method-description pattern under `C.32`
> **Status:** Stable
> **Normativity:** Normative unless marked informative

### C.32.MWA:1 - Problem frame

Use this pattern when a decision about related methods and their use depends on several structures that do not line up one-for-one: how methods are composed, how work is performed, what supports it, and how methods are developed or retained. The question may involve different wholes and relations even when one source shows them in aligned rows.

The subject is one or several related Methods considered together with their performance, support and development. Identify the relevant Methods, performed or planned Work, participating or supporting Systems, descriptions and models, capabilities and providers, and cultural relations separately. Select only what can change the decision. The account can include relations beyond a Method's constituents: using a platform to perform a Method does not make that platform part of the Method. Each precise C.30 architecture claim names its own holon and selected structure.

Here **method** is the main name for a reusable way of doing. **Practice** can name the same way, often emphasizing its established use, as E.10:0.2c.21a explains. A claim about performed Work, a community or a description requires those separately identified objects; the wording itself introduces no broader Practice whole.

The primary working reader is an architect, methodologist, practice designer, or domain-framework author who has already found useful source material but cannot safely copy its table, stack, lifecycle, or diagram as the architecture account.

**What has to change together?** If you are deciding how to divide a method, which changes to introduce together or how large a release to make, start with [the choices to leave to practitioners](84-c-32-mwa---synthesize-an-architecture-account-of-methods-and.md#c32mwa431---what-can-practitioners-adopt-separately).

**First useful move.** Decide what you need to establish about the arrangement. A service agreement in force can already reserve a reviewer, a tool or a time window for the first job. To describe how a job was actually done, recover that performance. For a proposed arrangement, establish what would make its contributions available together. Different parts of one account can have different status. Select the structures that can change the decision.

**What goes wrong if missed.** A source layout is mistaken for the arrangement it describes. A list becomes levels, a procedure becomes a hierarchy, overlapping activities become a sequence, a model becomes the thing modeled, or a future design acquires fictitious performed Work. A local repair may also look successful only because its unresolved burden moved to another structure or scope.

**What this buys in practice.** The reader can explain how the selected Methods and their use produce a result that the recipient needs. An account of a working practice can finish by showing which connections sustain it. When a design choice concerns a conflict or a transferred burden, trace that condition through the alternatives and show how it changes the conclusion. Use the form in which the recipient can recover those relations.

**Not this pattern when.**

- Use the Method, Work, subject, description, capability, provider, or cultural-change pattern when only one such claim is unclear.
- Use base `C.32` when the need is a palette of architecture candidates for one already grounded architecture question, rather than one coherent answer about Methods and their use from several non-isomorphic structures.
- Use `C.30.ILC` and `C.32.MLAO` when an already recovered cross-scope conflict or residual is the main subject.
- Do not use this pattern for one clear Method decomposition, one procedure order, a carrier index, a universal level stack, a mandatory record schema, domain filling, product-roster generation, or lifecycle design.
- A practitioner can use this Method to prepare evidence for a framework or project decision. Making that decision, establishing a product, publishing a description, or putting a proposed organization of Method use into effect remains separate work.

Use an adequate existing account directly when it answers the question under the present conditions. For the smaller question of what encompassing work is being done through one current action, start with **B.1.5.EW**. It can expose a missing constituent or a changed condition without requiring this full synthesis. Use **B.1.5.RS** when the difficulty is preserving encompassing uses while replacing one constituent. Return here when the answer depends on several structures that do not correspond one-for-one.

The result is an **architecture synthesis for Methods and their use**: a readable account connecting the selected Methods, Work and other identified objects through the relations relevant to one architecture question, with their consequences for the decision. The account describes how these objects fit together; whether any Methods form a composite Method remains a separate claim under B.1.5.

### C.32.MWA:2 - Problem

Professional-practice sources commonly mix several useful accounts. One may show Method order, another Work participation, another organizational or technical subjects, another capabilities and providers, another descriptions or models, and another cultural generation or retention. Their rows can look aligned while referring to different wholes and relations.

Three failures follow.

1. **Layout substitution.** The source's visible order or nesting is copied before the practitioner knows whether it means Method composition, Work order or overlap, subject composition, model grouping, provider dependency, cultural scale, or only chapter order.
2. **Present/future substitution.** A proposed organization of Method use is described as though a representative Work occurrence had already happened, so the architecture gains evidence it does not have.
3. **Local-success substitution.** A candidate resolves one visible conflict but hides the residual or burden it moves elsewhere. The account reports the gain and loses the trade-off.

A fourth failure appears only in some uses: a live product-boundary question is reduced to one favored publication arrangement, or a product comparison is forced into an architecture question that does not concern product identity. Both errors confuse a conditional comparison with a universal step.

### C.32.MWA:3 - Forces

| Force | Tension to hold |
| --- | --- |
| **One answer vs several structures** | The decision needs a coherent account, while the useful structures may remain non-isomorphic. |
| **Actual use and prospective design** | Performed Work has a history. An agreement can already be effective for future work. A proposal needs grounds for the realization or performance on which the receiving decision relies. |
| **Precision vs readable entry** | Exact kinds and relations prevent false claims; notation unfamiliar to the practitioner can make the Method unusable to the practitioner who needs it. |
| **Candidate breadth vs proportional effort** | The first source layout is rarely enough; an unlimited candidate search can delay the decision without changing it. |
| **Local gain vs moved burden** | One structure can improve while another inherits cost, delay, evidence burden, loss of control, or unresolved residual. |
| **Project choice vs cultural change** | A project can deliberately choose or change an arrangement; distributed generation, transmission, selection, retention, and loss are different claims. |
| **Reusable Method vs domain filling** | The action sequence transfers across domains; domain Methods, institutions, evidence, constraints, and cases remain with the receiving domain. |

### C.32.MWA:4 - Solution

To explain or design a practice architecture, begin with the work the whole practice must sustain. Identify which contributions must be available together, what can be supplied independently and how a change to one affects the others. For each relevant kind, follow its own constituent–whole relation to the extent the question requires. A model of one performance can explain a relation across several scales of that work. A reusable account of the Method has to identify the relation that carries across its admissible performances. Choose the ranges under C.39.SA when they are still open. Use C.37.MM:4.1.1 when the conclusion depends on several models together.

**A mantra for the architecture of a practice.** *What work must this arrangement sustain? Which contributions belong to one reusable method, and which can be supplied independently? What connects them in a particular performance? What must be available together? Who can perform, learn or obtain each contribution? What changes for the whole if one method, provider or means changes? Which distinctions must its description preserve for this use? What was proposed, what actually happened, and what reached the recipient?*

For the narrower question of bringing one known or missing way of working into use, follow the contribution through provision and performance.

**A mantra for following a method from a need to its use.** *What work is needed, and what is missing? Is there a way to do it? If several ways are available, how do we choose? Where can we find or develop a missing way? How will the way reach whoever needs it? What must the performer learn, what can the performer discover through inquiry or practice, and what help will be available? Which method fits this case, and what must be set or changed? Are the means and authority in place? Who did what? What did the work produce, what reached the recipient, how was it used, and what effect was observed?*

Use as much of the mantra as the job requires. If a cook already knows the recipe and has been denied access to the kitchen, the immediate task is to obtain entry from the agent authorized to grant it or find another available kitchen. Check readiness when the decision is whether the whole job can start. Develop an architecture account when the arrangement itself needs examination, for instance when changing who provides a step also changes who can learn or perform it. A methodologist can reconstruct a way of working from observations and examine the grounds for its applicability. A practitioner can find the same way in a discipline's literature, learn it from a demonstration or commission the work. Discovery by this practitioner establishes novelty for that practitioner. A claim of novelty for a discipline needs comparison with what its practice and sources already supply.

A discipline can describe one reusable method. If the decision calls for comparing several, recover what makes each one applicable. Call them a family when the grouping matters and its basis can be stated. A family catalogue may compare many methods. A.3.2 identifies a MethodDescription by the one Method it describes and what it says about doing it. To put a way into use, identify the method that fits the present requirements and the settings its applicability permits (A.3.1:4.7–4.8). Develop the missing way through C.39 if none fits. A description or demonstration may give the performer what is needed to try it. E.23.CDI:4.2.1 addresses acquiring the capability or obtaining continuing support. A.15.5 tests readiness for the particular job, and A.15.1 identifies its actual performance. Establish what the work produced, whether it reached the recipient, what the recipient did with it and what changed. A catalogue may exist before anyone receives it. A.6.P.WMR helps recover the particular relation when “result” leaves it open. If an accepted problem formulation is the starting point, E.18.1 carries its relevant claim to the particular decision that needs it. When teaching, show how each contribution depends on the preceding results it uses. In practice, begin with the gap that matters. An observed failure can take the practitioner back to the choice of a method, the help required or an unmet condition of the job.

#### C.32.MWA:4.1 - Eight actions

1. **Choose an entry.** For a claim about performed Work, start with an identified occurrence and recover its A.13 and A.15.1 grounds. For a claim about what can already be obtained, check the applicable agreement, qualification, access and availability. For a proposed organization of Method use, start with the intended use or WorkPlan and identify what must become effective. An approval can settle a design obligation before the first use. To establish performance or its effect, recover evidence for that claim.
2. **Name the subject and participants.** State the subject under discussion (`EntityOfConcern`) and the kinds of the participants before classifying rows or positions. A source word such as *practice*, *layer*, *role*, *model*, or *provider* does not settle those kinds.
3. **Build alternatives for the question.** State whether the alternatives are competing architecture accounts of the same arrangement, proposed changes to that arrangement, or both. Competing accounts can reveal a relation that a sequence-only description misses; proposed changes alter how the Methods would be used or supported. Keep those comparisons distinct. Develop or reuse alternatives that can change the decision or fail on different cases. When NQD is the current generation test, retain NQD-distinct candidates: their novelty is not a relabeling, their use-value preserves the declared constraints, and their diversity exposes different failure modes. A first layout needs examination against the question; retain it when it supplies an adequate answer. Do not turn NQD into one scalar score.
4. **Recover each relation used.** In the practitioner’s terms, state whether the source claim concerns Method composition or order, Work parthood or overlap, a subject relation, description or model use, a capability or provider dependency, cultural dynamics, or another admitted relation. Use the pattern that defines or constrains that relation when the claim matters to the answer. For structures of a Method and its uses, C.30.ASV:4.5a helps select the question before drawing its representation.
5. **Separate the described objects from their descriptions.** Keep identified Methods, Work, Systems and their relations distinct from the descriptions, models, views and coarse-grained accounts about them. A description can itself be used in Work; name that use separately from what it describes. State the correspondence and the distinctions each description preserves or loses.
6. **Resolve a whole-identity question when needed.** Use `B.2` when the current claim raises a consequential question about retaining the identified Method, Work, System or Discipline whole or identifying a new one. Keep the existing whole when a supported explanation is sufficient, and retain uncertainty when the needed basis is missing. Reidentify a selected structure under `A.22`'s four identity discriminators when the claim requires a different selected structure.
7. **Compare conflict and moved burden.** Follow the change to the people, agents or equipment that receive the work. Establish what their extra effort or waiting changes for the required result. A shorter drafting step can yield a later accepted release when the reviewer becomes available late (C.32:5.1). For elapsed work time use the actual start and finish. For a delivery promise compare the agreed dates or interval with what happened, counting from the start specified in the agreement. Acceptance dates delivery only where the agreement makes it so. If the claim concerns who designed the change, recover the choices already supplied and the ones that the performer made.
8. **Return to the work the arrangement must sustain.** Explain what the proposed connections would supply or which connections held in actual use. Follow a changed contribution through the obligations that depend on it. When the question extends to cultural change, distinguish the project’s deliberate intervention from the subsequent transmission, use and retention of the practice.

#### C.32.MWA:4.2 - Short working result

Write the first result as a short account that another practitioner can use without decoding a private ontology. This outline is a writing aid, not a mandatory schema:

```text
Current architecture question:
Entry: obtaining / possible-future organization of Method use; status of each relied-on claim
Grounds for actual performance, effective provision or proposed use:
Useful result at stake:
Selected structures and the relations used:
Correspondences between described objects and descriptions, with losses:
Alternatives: competing accounts / proposed arrangements / both
Main conflict and any moved residual or burden:
Alternative that changes the current decision:
Source-return or later-test condition:
```

Use a table, diagram, formula or prose in which practitioners can find the relations that change their choice. Explain any unfamiliar operation needed to use it. The result stops at architecture evidence; comparison, selection, decision, publication, evidence, assurance, or gate claims use their own patterns when those claims become current.

#### C.32.MWA:4.3 - Conditional product-boundary comparison

When deciding where practitioners should find and maintain domain guidance, compare the arrangements that could actually meet their need. Four possibilities have arisen in the FPF ecosystem:

1. one domain DPF;
2. independently maintained sibling DPFs;
3. direct use of FPF plus exact domain sources; and
4. a proposed common applied DPF.

For each serious possibility, state the recurring problem, the first useful result, who could maintain it, and what would be hidden or duplicated. A binding access condition can rule out an arrangement before it is developed further. Other products can have different useful boundaries. Identify alternatives from the uses and maintenance work of those products.

##### C.32.MWA:4.3.1 - What can practitioners adopt separately?

**Change the method in thought before dividing the work.** Who will do what differently? What must the next practitioner still be able to do? Locate the decision they can make without knowing how the previous practitioner worked. If they need only a property of the result, let the producer choose how to obtain it within that promise. If both shape the same judgement, find the part they have to settle together.

For two independent assessments, receiving two reports can be enough to compare conclusions. To count agreement as independent corroboration, find out how the assessments were formed. Letting the second assessor see the first verdict before judging may destroy that independence. Keep the judgements separate, agree on what to assess and arrange disclosure afterwards. A revised disclosure rule can change the work with exactly the same report forms. Conversely, moving the rule out of both instructions can take away a new assessor's means of learning it while experienced assessors continue as before.

**Derive the boundaries separately.** Take a change to an operation, a shared premise or the means of learning the method. Follow it to the first affected choice in each use.

* Which ways of working still fit together? If practitioners must remain free to mix them, [recover the groups that require joint choice](73-c-31---modularity-and-reusable-structure-characteristics.md#c31411---which-choices-can-remain-independent). To offer less freedom, derive [compatible menus](77-c-32-lca---construct-and-compare-a-control-architecture.md#c32lca44---derive-a-division-of-decisions-from-the-whole-dependence) and identify who may narrow them.
* Which results still have grounds? Reopen the uses that relied on the changed premise. Preserve an independently supported conclusion. Include the work of establishing that support.
* Who could still learn, carry out and revise the method? Check access to the [explanations and cues](../11-part-e---the-fpf-constitution-and-authoring-guides/22-e-8-ml---construct-a-pattern-language-for-connected-methods.md#e8ml431---can-i-move-an-explanation-out-of-two-patterns), capabilities, tools and authority when needed. An unchanged operation can require a new explanation.

**Is a finer division worth building?** Ask which improvements could now be tried, kept or abandoned separately. Compare the value of those choices with the cost of maintaining the promise between the parts. If both trials consume the same irreplaceable evidence, the new boundary alone cannot buy both opportunities. You may need to [change how evidence is obtained or preserved](99-c-39---find-and-develop-a-way-to-obtain-a-result.md#c394343---how-can-i-try-a-change-and-still-try-another).

**Does feedback force a joint release?** Distinguish a prerequisite, a method that calls for another to be performed within it, and a result that may prompt a return to earlier work. Two assessors can revise their judgements in response to objections after disclosure. That return creates no need to replace both assessment methods together if each can still interpret and answer the other's objections.

**From replacement to adoption.** Start with what practitioners use now. Try the first proposed change while others retain their methods. If the new operation needs a change elsewhere, provide that first, keep both ways working through the transition or change them together. For dependencies between pairs of old and new choices, [trace prerequisites and cycles](112-c-40---develop-branching-search-from-reusable-material.md#c404111---which-parts-must-i-change-together-to-obtain-a-compatible-child). A combination of three can fail even if every pair occurs in a working arrangement. Check what can actually coexist at each transfer, including staggered uptake, unfinished work and the return path if promised. A joint announcement cannot ensure joint adoption. If no intermediate state works, establish how to make the switch together or redesign the transition.

**How large a release?** The software [architectural quantum](../../dpfs/engineering-dpf-suite/syse/27-syse-6---decide-and-reopen-the-engineering-architecture.md#syse6441---identify-which-structure-each-name-constrains) ties functional cohesion to independent deployment. For a method, which changes suffice for one intended use while other work continues? Trace the contributions back to what is available now, allowing alternative suppliers. To find minimal sets, exclude from that comparison any set with a proper subset that works from the same starting point. Keep larger sets in the cost comparison. Several minimal sets can remain. Removing one change at a time can miss a smaller set when two changes are needed only for each other. If the comparison is too costly, prove necessity from the prerequisites or give a workable set and leave minimality open. A release can carry several such changes.

Compare feasible sequences for the same required uses and horizon. What would anyone gain from the earlier result before the rest arrives? Set that against extra preparation, repeated assessment, support for intermediate versions, relearning and rework. Include failures and displaced work on both sides ([E.4.PFAD §4.1.1](../11-part-e---the-fpf-constitution-and-authoring-guides/08-e-4-pfad---principle-framework-architecture-decision.md#e4pfad411---choose-a-contribution-through-attainable-use-and-its-whole-cost)). On a common value scale, split where the additional gain exceeds the additional burden of the split compared with waiting. A locally worthwhile split can still lose to another sequence.

For changes in a fixed order with additive costs including lost use while waiting, find the least costly grouping by asking where the **last** release begins. Start with zero cost for no changes. For each successive endpoint, try each feasible last group that follows a reachable earlier endpoint. Add its cost to the least cost of getting there. Keep a cheapest feasible result and its boundary, or mark this endpoint unreachable. Trace back from the desired end if reachable. When all ways to an endpoint leave identical conditions for later choices, a cheaper way to get there can replace a dearer one in any plan. Hence one cost comparison per interval suffices once its feasibility and cost are known. If uptake, timing or temporary support alters later possibilities, retain those differences or limit the comparison to justified alternatives. With several incomparable concerns discard dominated proposals and show which preference or missing estimate would change the choice.

#### C.32.MWA:4.4 - Stop, lower, and reopen

Stop when the short synthesis identifies the entry, selected structures and relations, consequential correspondences and losses, any conflict or moved burden, and the next useful action. Include different alternatives when the receiving question needs a comparison; an adequate account or retained arrangement can finish without inventing another option. Add a view only when it can change the answer.

Limit the conclusion that lacks its grounds. For performed work, identify the occurrence. For a right, booking or other effective provision, check its terms and availability. For a proposed arrangement, recover the intended use and what is still needed for it to work. Keep the other supported conclusions and obtain the particular missing source when the decision depends on it.

Reopen when representative Work contradicts the synthesis, a proposed organization of Method use is put into practice, a new structure changes the decision, a moved burden becomes material, a direct source changes a relied-on premise, or the product-boundary question enters or leaves scope.

### C.32.MWA:5 - Archetypal Grounding

**Preparing borscht for eighteen guests.** The cooking repertoire contains several established ways to prepare borscht. The host asks which regional style the guests prefer. Their stated preference helps the cook select a recipe. Eighteen portions determine a quantity. If the selected way admits that quantity and the pot has the required capacity, scaling ingredients is a setting of the same method. If the pot is too small, an allowed split into batches, another established method, or a trial of a changed order of heating are different responses. A trial may show whether the change works. On the day, access to the kitchen, ingredients, equipment and an available cook determine whether preparation can start. Serving eighteen bowls supplies evidence of delivery. To establish that the guests liked the dish requires evidence of their response.

**Checking a terminology collection.** A methodologist observing several editorial teams reconstructs how they test whether two terms denote the same kind. Another team can use the account to select a check for its language pair. A recording shows how an editor compared the criteria. The account and recording are available to the receiving team even if a contracted service performs the entire first check. Its returned list of incompatible definitions can meet the immediate editorial need. To establish the team's ability to repeat the check with its normal tools, examine the team's contribution on a representative assignment. The criterion for equivalent meanings may stay the same. If the current method already permits the extra test, using it is an allowed choice. Requiring a new independent test before accepting a match changes the operation or its stopping rule. Compare the revised way with the original under A.3.1:4.7.

**Methods and their social-dance use.** A five-minute social-dance occurrence sits inside a longer party. The architecture question connects dance methods, their performance, participant capabilities and the transmission of the style. Preparation has a first-then order, while movement regulation, figure performance, partner coordination, style-specific performance and event participation can overlap in time. A teaching diagram is a description; bodily and pair capabilities concern participating Systems; scene transmission and later style selection are cultural relations. The synthesis keeps these structures linked but not identical. A sequence-only stack loses simultaneity, while one culture-level stack loses the Work and subject relations.

**Which relations mattered during the integration run?** In a 90-minute power-converter integration run, model correction overlaps simulation, rig reconfiguration precedes closed-loop test, assurance overlaps later testing, and restoration of a simulation service overlaps the run without becoming part of the converter-integration Work. Reconfiguration changes the rig; the test uses that changed rig only after reconfiguration is complete and the rig is authorized for testing. Plant and controller models are descriptions used in the Work, not the converter or the Work. The team compares a sequence-only account with a linked account of Method, Work, subjects, models, platform service, capability, and evidence. The linked account wins for this question because it preserves the order and guarded enabling dependency between rig change and test, together with the overlapping activities. Those relations alone do not establish the internal organization of one Method or a transformation-flow structure. If evidence assembly is moved to the platform, the synthesis records platform availability and traceability as a moved burden rather than declaring an unqualified gain.

**What would support a future use of the proposed Method?** A five-day Method-adaptation sprint is obtaining Work. The candidate Method is described, but the proposed organization of its use has not yet been performed. The team anchors the architecture in the intended project use, the incumbent Method used during the sprint, the candidate MethodDescription, and a planned representative trial. It compares candidate organizations of Method parts, tool and description support, provider capability, trial Work, and later repertoire maintenance. It states which support and representative Work would put the proposed organization into use and what the trial must observe. It does not invent past Work enacting the candidate Method. If the question is only how the project will use the candidate, omit the product comparison; if the question becomes where an independently maintained Method family belongs, compare the applicable product arrangements.



### C.32.MWA:6 - Bias-Annotation

**Scope:** Limited to synthesizing one usable architecture account of Methods and their use when several selected structures do not line up one-for-one. This is not a universal ontology, a required view set, a product-selection Method, or a complete architecting lifecycle.

| Lens | Likely drift | Repair |
| --- | --- | --- |
| **Gov** | The synthesis is treated as a decision, authorization, accepted product boundary, published result, or current practice. | State the next use and apply the separate decision, publication, acceptance, or currentness pattern only when that claim is current. |
| **Arch** | One source stack, lifecycle, matrix, or preferred view becomes the architecture. | Select only structures that change the question; recover their relations and correspondences; retain non-isomorphism. |
| **Onto-Epist** | A model, description, row, level label, or future design is treated as the described object or an obtaining relation. | Name the subject and participant kinds, distinguish obtaining from prospective, and state what each description preserves and loses. |
| **Prag** | The synthesis becomes a large mandatory dossier or a relation inventory no decision uses. | Give direct access to the result and the grounds needed to use or check it. Supply other views when the work calls for them. |
| **Did** | A practitioner must master the author’s notation or reconstruct a proof to find out what to design. | Start from a choice in the work. Keep familiar professional notation. Explain or link any operation the practitioner still needs. |

### C.32.MWA:7 - Conformance Checklist

| Check | Passing observation |
| --- | --- |
| **CC-MWA-1 — Recognizable use** | The opening names a current decision that needs one answer across several structures, plus an ordinary non-use boundary. |
| **CC-MWA-2 — Entry status** | Each claim identifies its grounds. Performed Work has its occurrence. An existing right, reserved capacity or accepted design has the grounds that make it effective. A proposed arrangement has an intended use, the conditions it still needs and the evidence needed for any later claim of performance. |
| **CC-MWA-3 — Subject before layout** | The Methods under consideration and the Work, Systems or other objects needed to explain their performance, support and development are identified before source rows are interpreted. Practice may name the same reusable way as Method; neither that synonym nor the connected account introduces an encompassing Practice object. |
| **CC-MWA-4 — Candidate difference** | The synthesis distinguishes competing accounts of an arrangement from proposed changes to it. Alternatives differ by decision use or unlike-case failure, not merely labels or picture layout; a better account alone establishes no world-side change. When NQD is current, novelty, use-value and diversity remain distinct. |
| **CC-MWA-5 — Relation recovery** | Every relation used in the answer is stated by value and supported through its defining or constraining pattern when material. Order is not overlap; overlap is not parthood; co-use is not Method composition. |
| **CC-MWA-6 — Subject-description separation** | The identified Methods, Work, Systems and relations remain distinct from descriptions, models, views and coarse-graining. A description’s use in Work is separate from the objects it describes; important correspondences and losses are stated. |
| **CC-MWA-7 — Whole reidentification** | A consequential question about retaining or reidentifying a Method, Work, System or Discipline whole uses B.2; a new whole is asserted only on its required grounds. A changed selected-structure identity uses A.22. |
| **CC-MWA-8 — Conflict and moved burden** | When the work depends on a conflict, identify the conditions that cannot jointly hold. For a claimed improvement, account for material burdens the change moves to other participants or occasions. |
| **CC-MWA-9 — Conditional product branch** | A guidance-product boundary comparison develops the arrangements that could serve the receiving practice and explains any consequential exclusion. Other product boundaries have their own alternatives. |
| **CC-MWA-10 — Deliberate/distributed distinction** | Project choice and intervention remain distinct from cultural generation, transmission, recognition, selection, retention, and loss. |
| **CC-MWA-11 — Usable result** | A prepared reader new to this account can recover the short synthesis, any alternative required by the decision, the next use, and the stop or reopen condition without having to invent an operation. |

### C.32.MWA:8 - Common Anti-Patterns and How to Avoid Them

| Anti-pattern | Why it fails | Repair |
| --- | --- | --- |
| **Copy the source stack** | Printed order can be chapter order, explanation order, Method order, Work order, subject grouping, or nothing architectural. | Name the subject and recover each relation before retaining a structure. |
| **Fictitious representative Work** | Proposed Method use acquires false evidence and false actuality. | Use an intended-use case, `WorkPlan`, or other prospective account; state realization and later-test conditions. |
| **One view set for every practice** | A convenient template becomes a universal ontology and imports irrelevant work. | Always keep the identity-and-relation check; add other structures only when they change the decision. |
| **Synonyms as alternatives** | Several names hide one unchanged organization and create false diversity. | State what decision, relation, or unlike-case result differs; merge candidates that differ only by labels. |
| **Local win, invisible burden** | The apparent improvement exports cost, delay, evidence, control, or residual to another structure. | Name the receiving scope and compare the moved burden with the claimed gain. |
| **Product comparison everywhere** | A guidance-product decision is imposed on an unrelated architecture question. | Compare product boundaries when what practitioners can obtain or maintain depends on those boundaries. |
| **Product comparison nowhere** | One favored publication arrangement conceals an independent field or maintenance need. | Compare the arrangements that could meet that need and give the reasons to the product decision maker. |
| **Model equals its subject** | A view or matrix is treated as a world-side whole or relation. | State the described subject, model use, correspondence, and preserved and lost distinctions. |
| **Project choice equals cultural success** | A deliberate intervention is taken as proof of later recognition, spread, selection, or retention. | Keep the project claim and each cultural-change claim separate; use `C.36` for the latter. |
| **Notation without its use** | The account becomes precise but unusable to the practitioner who must act on it. | Which observations or design choices determine the values? What can the practitioner infer or change from the answer? |

### C.32.MWA:9 - Consequences

The Method preserves useful differences among Method, Work, subject, description, capability/provider, and cultural structures while producing one decision-ready account. It prevents source tables, lifecycle diagrams, and models from silently defining the objects and relations under discussion. It also makes prospective claims and moved burdens inspectable.

The cost includes recovering the relevant relations and, where choices remain open, constructing alternatives. Some proposed arrangements may remain unverified. Limit the account to structures and checks that bear on the receiving use.

Receiving domains supply their own Methods, institutions, evidence, constraints, providers, cases, and maintenance conditions. Reuse of this Method does not move those fillings into FPF.

### C.32.MWA:10 - Rationale

The eight actions follow the dependencies of a synthesis. The entry must distinguish obtaining from prospective before evidence is interpreted. Subjects and participant kinds must be known before a source layout is classified. Test the first layout against the receiving question and its required relations. Construct alternatives when that question needs them; the recovered relations and description correspondences then make those alternatives comparable. A whole-identity question is resolved on its own grounds. Conflict and moved-burden comparison expose the trade-off, and the final deliberate/distributed distinction prevents one project from being mistaken for cultural evolution.

Different views can serve different decisions. Connect them through the relations and correspondences the work requires. One diagram may suffice when it already shows them.

### C.32.MWA:11 - SoTA-Echoing

The sources below make complementary contributions; none is used as authority for the whole Method. The pattern composes only the bounded moves stated in the table, and the final row keeps current FPF distinctions authoritative.

| Source line | Contribution and limit | Decision and transfer into this pattern |
| --- | --- | --- |
| [ISO/IEC/IEEE 42010:2022](https://www.iso.org/standard/74393.html), current architecture-description standard | Distinguishes the architecture of an entity from an architecture description and supports concerns, viewpoints, model kinds, and correspondences. It explicitly does not specify an architecting Method and is not a system or practice ontology. | **Adopt narrowly:** keep subject, architecture, description, view, and correspondence distinct. **Reject:** treating standard conformance or a view set as the practice architecture. |
| Grootenboer and Edwards-Groves, [*The Theory of Practice Architectures* (2024)](https://link.springer.com/book/10.1007/978-981-99-7350-7), and Olney and Wood, [learning-design practice study (2023)](https://doi.org/10.3389/feduc.2023.1291032) | Current practice-research line showing that professional practice is shaped across multiple sites and material-economic, cultural-discursive, and social-political arrangements. It challenges procedure-only accounts on empirical grounds, but its three media are one theory's selected structures rather than universal FPF kinds. | **Adopt:** multi-site, enabling/constraining, and empirical-practice attention. **Adapt:** recover the Method, Work, subject, description, capability/provider, and cultural relations needed by the case. **Reject:** importing the three media as a mandatory universal view set. |
| Alter, [*Work System Theory* (2013)](https://aisel.aisnet.org/jais/vol14/iss2/1/), established work-system line | Provides a practitioner-readable way to examine participants, activities, information, technologies, products/services, customers, environment, infrastructure, and strategy together rather than reducing work to IT or a process chart. Its fixed framework is valuable for recognition but does not distinguish every FPF Method, Work, description, capability, and cultural relation. | **Adapt as recognition lineage:** start from useful Work and its result and look beyond one technical structure. **Reject:** treating the nine elements as a complete or mandatory practice ontology. |
| Bartolomei et al., [Engineering Systems Multiple-Domain Matrix (2012)](https://doi.org/10.1002/sys.20193), with DSM/DMM lineage | Organizes source-side node classes in diagonal blocks and relation types within and between those classes in off-diagonal blocks; it supports tagging, storing, retrieving, and analyzing engineering-system information. It is engineering-modeling lineage, not current authority for practice ontology, and its source categories are not universal FPF kinds. | **Adopt as lineage:** make the source-side class and relation type visible when several structures are compared. **Adapt:** recover each exact receiving relation or correspondence, state what it preserves and loses, and use a matrix where practitioners can read those connections from it. **Reject:** row alignment, matrix membership, or visual clustering as a world-side relation. |
| [Ralyté and Rolland on method assembly](https://cui.unige.ch/~ralyte/publications/CAISE01%28Ralyte-Rolland%29.pdf), [verification, validation and evaluation of modeling methods](https://doi.org/10.1007/s10270-025-01304-2) and [DBEmap](https://doi.org/10.1007/s10270-025-01335-9) | Assembly through products or integration where work overlaps. DBEmap §2.2.1 distinguishes condition, inclusion and feedback. Evaluation in use adds evidence. | Ask what the receiver needs from the product and its production. Test adoption separately from the internal fit of method components. |
| [Baldwin and Clark on options in modular design](https://www.hbs.edu/ris/Publication%20Files/01-075_3a180fce-22c4-4d49-97ed-956e3bdbccc8.pdf#page=5) | Separate experiments can give a designer the choice of adopting an improvement. | Find what can actually be tried and retained separately before valuing the options together. |
| [Ford et al., ch. 2, p. 28](https://api.pageplace.de/preview/DT0400.9781492086864_A49444518/preview-9781492086864_A49444518.pdf#page=46), [Sangwan et al. on release planning](https://www.sei.cmu.edu/library/optimization-of-software-release-planning-considering-architectural-dependencies-cost-and-value/) and [rollback safety](https://d1.awsstatic.com/builderslibrary/pdfs/ensuring-rollback-safety-during-deployments.pdf#page=3) | The software quantum joins functional cohesion, static dependencies and synchronous coupling to independent deployment. Release planning trades early value against dependency and rework. A temporary arrangement can keep a transition reversible. | Compare whole transitions for the people and other agents doing the work. Restoring a file can leave their work changed. |
| Current FPF `A.3.1`, `B.1.5`, `A.15.1`, `A.22`, `B.2`, `C.30`, `C.30.AD`, `C.30.ILC`, `C.32`, `C.32.MLAO`, and `C.36` | Supplies the maintained distinctions among Method, performed Work, selected-structure identity, whole reidentification, architecture, description, conflict, candidate synthesis, moved residual, and cultural change. | **Adopt and compose:** these patterns provide the tests used by the eight actions. C.32.MWA adds the obtaining/prospective discriminator, several-structure synthesis, conditional product comparison, and one readable result; it does not redefine the neighboring kinds or relations. |

Recheck these source uses when a newer applicable architecture-description standard, practice-architecture synthesis, work-system method, or multi-domain technique changes the practical move, or when unlike cases show that the eight actions no longer preserve a decision-relevant structure at proportional effort.

### C.32.MWA:12 - Relations

C.32.MWA.PP uses this multi-structure account to construct and compare feasible arrangements of Method performance and provision, including direct performance without an office, shared or specialized provision, federation and external supply. It adds the design of the result joins, combined demand, capability, means and authority needed to realize the selected network.

- **Builds on:** `A.3.1` for Method identity, `B.1.5` for Method order/composition and Work enactment distinctions, `A.13` and `A.15.1` for the bases and independent admission of performed Work, with `F.6` afterward when precise assignment-bound attribution is claimed, `A.22` for selected-structure identity, `B.2` for whole reidentification, `C.30` and `C.30.AD` for architecture and architecture-description distinctions, and `C.36` for cultural-change relations.
- **Coordinates with:** base `C.32` for general architecture candidate synthesis; `C.17` and `C.18` only when NQD generation, novelty/diversity, archive, or front claims are current; `C.30.STRAT` when level, layer, tier, stack or similar source wording leaves the relevant distinction unresolved; and `C.30.ILC` plus `C.32.MLAO` when a conflict, residual, or moved burden needs its own treatment.
- **Provides a result to:** `E.4.PFAD` when several practice structures change a framework-architecture answer; `E.4.DPF` when those structures change DPF identity, scope, pattern organization, first use, or use of named results; `E.4.DPF.DA` when package adequacy needs the resulting two-way sequence-versus-simultaneity evidence; and `E.23.CDI` only when target-practice architecture must be recovered or compared before capability development.
- **Does not replace:** the direct domain sources and Methods, `E.4` product-family decisions, explicit comparison or selection, project architecture decision, `E.24.PUB` publication occurrence and availability, evidence or assurance, or the currentness and refresh patterns.

### C.32.MWA:End
